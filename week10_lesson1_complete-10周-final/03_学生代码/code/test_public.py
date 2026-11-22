import unittest
from policy import parse_target,classify_response
class Public(unittest.TestCase):
    def test_target(self):self.assertEqual(parse_target('http://127.0.0.1:8765/model'),('127.0.0.1',8765,'/model'))
    def test_default(self):self.assertEqual(parse_target('http://example.test'),('example.test',80,'/'))
    def test_full(self):self.assertEqual(classify_response(200,{}),'full')
    def test_partial(self):self.assertEqual(classify_response(206,{'Content-Range':'bytes 4-9/10'}),'partial')
    def test_error(self):
        for s,h in [(404,{}),(503,{}),(206,{})]:self.assertEqual(classify_response(s,h),'error')
if __name__=='__main__':unittest.main()
