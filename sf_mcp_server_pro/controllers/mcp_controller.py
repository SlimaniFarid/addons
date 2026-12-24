import json
import time

from odoo import http
from odoo.http import request
from werkzeug.exceptions import Unauthorized


class McpController(http.Controller):

    def _check_auth(self, server, headers):
        expected = 'Bearer %s' % (server.api_key or '')
        auth = headers.get('Authorization', '')
        if not server.api_key or auth != expected:
            raise Unauthorized('Invalid API key')

    def _build_domain(self, Model, kwargs):
        domain = []
        for key, value in (kwargs or {}).items():
            if key in ('limit', 'fields', 'order', 'model', 'id'):
                continue
            if key in Model._fields:
                domain.append((key, '=', value))
        return domain

    def _resolve_model(self, server, tool_name, params):
        params = params or {}
        explicit = params.get('model')
        if explicit and server.is_model_allowed(explicit):
            return explicit
        for prefix in ('search_', 'read_'):
            if tool_name.startswith(prefix):
                candidate = tool_name[len(prefix):]
                # try direct dot name first
                if server.is_model_allowed(candidate):
                    return candidate
                # convert underscores to dots (res_partner -> res.partner)
                dotted = candidate.replace('_', '.')
                if server.is_model_allowed(dotted):
                    return dotted
                # try matching against allowed models by normalized name
                for allowed in server.get_model_list():
                    if allowed.replace('.', '_') == candidate:
                        return allowed
        return None

    def _search(self, server, model_name, kwargs):
        if not server.is_model_allowed(model_name):
            return {'error': 'model_not_allowed'}
        Model = request.env[model_name].sudo()
        domain = self._build_domain(Model, kwargs or {})
        limit = min(int((kwargs or {}).get('limit', 10)), 100)
        fields_ = (kwargs or {}).get('fields')
        recs = Model.search(domain, limit=limit)
        return {
            'count': len(recs),
            'records': recs.read(fields_) if fields_ else recs.read(),
        }

    def _read(self, server, model_name, rec_id):
        if not server.is_model_allowed(model_name):
            return {'error': 'model_not_allowed'}
        if not rec_id:
            return {'error': 'missing_id'}
        Model = request.env[model_name].sudo()
        rec = Model.browse(int(rec_id))
        return rec.read() if rec.exists() else {'error': 'record_not_found'}

    def _handle_tool(self, server, name, params):
        params = params or {}
        model_name = self._resolve_model(server, name or '', params)
        if not model_name:
            return {'error': 'unknown_tool_or_model'}
        if (name or '').startswith('read_'):
            return self._read(server, model_name, params.get('id'))
        if (name or '').startswith('search_'):
            return self._search(server, model_name, params)
        return {'error': 'unknown_tool'}

    @http.route('/mcp/<string:code>/json', type='http', auth='public', methods=['POST'], csrf=False)
    def mcp_json(self, code, **kw):
        server = request.env['mcp.server'].sudo().search([('code', '=', code), ('active', '=', True)], limit=1)
        if not server:
            return request.make_response(
                json.dumps({'error': 'server_not_found'}),
                [('Content-Type', 'application/json')], status=404)
        try:
            self._check_auth(server, request.httprequest.headers)
        except Unauthorized:
            return request.make_response(
                json.dumps({'error': 'unauthorized'}),
                [('Content-Type', 'application/json')], status=401)

        start = time.time()
        try:
            payload = json.loads(request.httprequest.data or b'{}')
        except (ValueError, TypeError):
            return request.make_response(
                json.dumps({'error': 'invalid_json'}),
                [('Content-Type', 'application/json')], status=400)

        tool = payload.get('tool', '')
        params = payload.get('params', {}) or {}
        result = self._handle_tool(server, tool, params)
        elapsed = int((time.time() - start) * 1000)
        model_name = self._resolve_model(server, tool, params) or ''
        status = 'error' if isinstance(result, dict) and result.get('error') else 'success'
        try:
            request.env['mcp.request.log'].sudo().create({
                'server_id': server.id,
                'tool': tool,
                'model': model_name,
                'params': json.dumps(params)[:2000],
                'result': json.dumps(result, default=str)[:2000],
                'status': status,
                'response_ms': elapsed,
            })
        except Exception:
            # Logging must not break the API response.
            pass
        return request.make_response(
            json.dumps({'result': result}, default=str),
            [('Content-Type', 'application/json')])
