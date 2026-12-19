"""Read-only PJ List REST client. Set PJLIST_API_KEY in the process environment."""
import json, os, urllib.request
from urllib.parse import urlencode, quote

def get(resource, *segments, **query):
    path='/'.join(quote(str(s),safe='') for s in (resource,*segments))
    if any(s in ('','.','..') for s in path.split('/')):
        raise ValueError('Invalid path')
    url='https://www.pjlist.com/api/v1/'+path
    request=urllib.request.Request(url+('?' + urlencode(query) if query else ''),
                                   headers={'Authorization':'Bearer '+os.environ['PJLIST_API_KEY']})
    with urllib.request.build_opener(NoRedirect).open(request,timeout=15) as response:
        return json.load(response)

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None

if __name__=='__main__':
    print(json.dumps(get('airports','KTEB'),indent=2))


def call_tool(name, arguments):
    """One read-only call on PJ List's stateless JSON transport."""
    opener = urllib.request.build_opener(NoRedirect)
    headers = {'Authorization': 'Bearer ' + os.environ['PJLIST_API_KEY'],
               'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream'}

    def rpc(method, params, number=None):
        message = {'jsonrpc': '2.0', 'method': method, 'params': params}
        if number is not None:
            message['id'] = number
        req = urllib.request.Request('https://www.pjlist.com/api/mcp',
                                     data=json.dumps(message).encode(), headers=headers)
        with opener.open(req, timeout=30) as res:
            if number is None:
                return
            body = json.load(res)
        if body.get('id') != number or 'error' in body:
            raise RuntimeError('PJ List RPC error in ' + method)
        return body['result']

    version = '2025-11-25'
    hello = rpc('initialize', {'protocolVersion': version, 'capabilities': {},
                               'clientInfo': {'name': 'pjlist-python', 'version': '1.0.0'}}, 1)
    if hello['protocolVersion'] != version:
        raise RuntimeError('Unsupported MCP version')
    headers['MCP-Protocol-Version'] = version
    rpc('notifications/initialized', {})
    result = rpc('tools/call', {'name': name, 'arguments': arguments}, 2)
    if result.get('isError'):
        raise RuntimeError('PJ List tool call failed')
    return result['structuredContent']
