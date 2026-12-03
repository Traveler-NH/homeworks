import unittest
import student_metrics as s

class MetricTests(unittest.TestCase):
    def test_simple(self):
        x=s.summarize([10,20,30,40],2,1); self.assertEqual((x['success'],x['failures'],x['throughput_rps'],x['p95_ms']),(4,1,2,40))
    def test_20_nearest_rank(self): self.assertEqual(s.summarize(list(range(1,21)),1,0)['p95_ms'],19)
    def test_sort(self): self.assertEqual(s.summarize([4,1,3,2],1,0)['p95_ms'],4)
    def test_reject_empty(self):
        with self.assertRaises(ValueError): s.summarize([],1,0)
    def test_reject_elapsed(self):
        with self.assertRaises(ValueError): s.summarize([1],0,0)
    def test_reject_bool(self):
        with self.assertRaises(ValueError): s.summarize([True],1,0)
    def test_reject_negative(self):
        with self.assertRaises(ValueError): s.summarize([-1],1,0)
    def test_reject_bad_failures(self):
        with self.assertRaises(ValueError): s.summarize([1],1,-1)
    def test_reject_nan(self):
        with self.assertRaises(ValueError): s.summarize([float('nan')],1,0)
if __name__=='__main__': unittest.main(verbosity=2)
