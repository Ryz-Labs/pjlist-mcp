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
