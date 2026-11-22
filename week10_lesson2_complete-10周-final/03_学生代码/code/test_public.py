import unittest
from policy import range_headers,write_mode
class Public(unittest.TestCase):
    def test_headers(self):self.assertEqual(range_headers(400000)['Range'],'bytes=400000-');self.assertNotIn('Range',range_headers(0))
    def test_negative(self):
        with self.assertRaises(ValueError):range_headers(-1)
    def test_full(self):self.assertEqual(write_mode(200,{},400000),'wb')
    def test_append(self):self.assertEqual(write_mode(206,{'Content-Range':'bytes 4-9/10','Content-Length':'6'},4),'ab')
    def test_zero(self):self.assertEqual(write_mode(206,{'Content-Range':'bytes 0-9/10','Content-Length':'10'},0),'wb')
    def test_bad(self):
        for s,h in [(416,{}),(503,{}),(206,{}),(206,{'Content-Range':'bytes 5-9/10','Content-Length':'5'})]:
            with self.assertRaises(ValueError):write_mode(s,h,4)
if __name__=='__main__':unittest.main()
