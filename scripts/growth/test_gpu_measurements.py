import unittest
from measure_gpu import summarize
from report_gpu import aggregate, FIELDS

class Tests(unittest.TestCase):
    def test_peak(self):
        s=summarize([100,120,110],[200,500,300])
        self.assertEqual(s['baseline_median_mib'],110)
        self.assertEqual(s['workload_peak_sample_mib'],500)
        self.assertEqual(s['delta_from_baseline_mib'],390)
    def test_empty(self):
        with self.assertRaises(ValueError): summarize([100],[])
    def test_negative_delta_retained(self):
        self.assertEqual(summarize([500],[400])['delta_from_baseline_mib'],-100)
    def test_group_and_exclusion(self):
        record={k:'example' for k in FIELDS} | dict(status='complete',returncode=0,workload_peak_sample_mib=500,delta_from_baseline_mib=300,workload_samples=9)
        second=record | dict(workload_peak_sample_mib=700,delta_from_baseline_mib=500)
        rows,excluded=aggregate([record,second,{'status':'failed'}])
        self.assertEqual(excluded,1)
        self.assertEqual(rows[0]['runs'],2)
        self.assertEqual(rows[0]['median_peak_mib'],600)
    def test_different_context(self):
        record={k:'example' for k in FIELDS} | dict(status='complete',returncode=0,workload_peak_sample_mib=500,delta_from_baseline_mib=300,workload_samples=9)
        rows,_=aggregate([record,record | {'configured_context_tokens':2048}])
        self.assertEqual(len(rows),2)
