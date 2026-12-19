import io,os,unittest,json
from unittest.mock import patch
from pjlist import get

class ClientTest(unittest.TestCase):
    @patch.dict(os.environ,PJLIST_API_KEY='test')
    @patch('urllib.request.build_opener')
    def test_airport(self,build):
        build.return_value.open.return_value=io.BytesIO(b'{"icao":"KTEB"}')
        self.assertEqual(get('airports','KTEB')['icao'],'KTEB')
        req=build.return_value.open.call_args.args[0]
        self.assertEqual(req.full_url,'https://www.pjlist.com/api/v1/airports/KTEB')
        self.assertEqual(req.get_header('Authorization'),'Bearer test')
    def test_examples(self):
        with open('tools.json') as f:
            tools=json.load(f)['tools']
        for t in tools:
            self.assertTrue(set(t['example'])<={p['name'] for p in t['params']},t['name'])
            self.assertTrue(all(p['name'] in t['example'] for p in t['params'] if p['required']),t['name'])
    @patch.dict(os.environ,PJLIST_API_KEY='test')
    @patch('urllib.request.build_opener')
    def test_mcp(self,build):
        from pjlist import call_tool
        transport=build.return_value.open
        transport.side_effect=[io.BytesIO(b'{"id":1,"result":{"protocolVersion":"2025-11-25"}}'),
                               io.BytesIO(),io.BytesIO(b'{"id":2,"result":{"structuredContent":{"ok":true}}}')]
        self.assertTrue(call_tool('get_airport',{'icao':'KTEB'})['ok'])
        calls=[json.loads(c.args[0].data) for c in transport.call_args_list]
        self.assertEqual([c['method'] for c in calls],['initialize','notifications/initialized','tools/call'])
        self.assertNotIn('id',calls[1])
        self.assertEqual(calls[2]['params']['arguments'],{'icao':'KTEB'})
