import json, tempfile, threading, unittest
from pathlib import Path
from urllib.request import Request, build_opener, ProxyHandler
from urllib.error import HTTPError
import student_policy as p
from service import make_server

class PolicyTests(unittest.TestCase):
    def test_valid_copy(self):
        v=[1,2,3]; result=p.validate({'values':v}); self.assertEqual(result,v); self.assertIsNot(result,v)
    def test_rejects_bool(self):
        with self.assertRaises(ValueError): p.validate({'values':[True]})
    def test_rejects_empty(self):
        with self.assertRaises(ValueError): p.validate({'values':[]})
    def test_rejects_out_of_range(self):
        with self.assertRaises(ValueError): p.validate({'values':[101]})
    def test_rejects_extra(self):
        with self.assertRaises(ValueError): p.validate({'values':[1],'other':1})
    def test_predict(self): self.assertEqual(p.predict([1,2,3]),14)

class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/'records.jsonl'; self.srv=make_server(0,self.path)
        self.t=threading.Thread(target=self.srv.serve_forever,daemon=True); self.t.start()
        self.addCleanup(self.close); self.base=f'http://127.0.0.1:{self.srv.server_port}'
    def close(self): self.srv.shutdown(); self.srv.server_close(); self.t.join()
    def request(self,path,data=None):
        r=Request(self.base+path,data=json.dumps(data).encode() if data is not None else None,headers={'Content-Type':'application/json'})
        try: response=build_opener(ProxyHandler({})).open(r,timeout=3)
        except HTTPError as e: response=e
        with response: return response.status,json.loads(response.read())
    def test_health(self): self.assertEqual(self.request('/health'),(200,{'status':'ok'}))
    def test_success_persist(self):
        status,obj=self.request('/predict',{'values':[1,2,3]}); self.assertEqual((status,obj['result']),(200,14)); self.assertEqual(json.loads(self.path.read_text()),obj)
    def test_invalid_not_saved(self): self.assertEqual(self.request('/predict',{'values':[True]})[0],400); self.assertFalse(self.path.exists())
    def test_missing(self): self.assertEqual(self.request('/missing')[0],404)
if __name__=='__main__': unittest.main(verbosity=2)
