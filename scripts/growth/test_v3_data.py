import unittest
from v3_data import evidence_errors,benchmark_errors
class V3Tests(unittest.TestCase):
    def setUp(self):
        self.catalog=[dict(name='Example',url='https://example.org')]
        self.e=dict(name='Example',catalog_url='https://example.org',interface='terminal',local_models=True,provider='Test',note='Test fixture',source='https://example.org/docs',reviewed_on='2020-01-01')
        self.r=dict(id='test',gpu='Test GPU',driver='1',model='Test',model_revision='test revision',quantization='test',runtime='test',runtime_version='1',workload='test',reviewed_by='test',model_state='cold',status='complete',returncode=0,reviewed_on='2020-01-01',evidence_url='https://example.org/run',total_mib=8192,configured_context_tokens=4096,baseline_samples=10,workload_samples=10,baseline_median_mib=200,workload_peak_sample_mib=5000)
    def test_evidence(self):self.assertEqual(evidence_errors({'schema_version':1,'tools':[self.e]},self.catalog),[])
    def test_identity(self):self.e['catalog_url']='https://wrong.org';self.assertTrue(evidence_errors({'schema_version':1,'tools':[self.e]},self.catalog))
    def test_bad_source(self):self.e['source']='javascript:alert(1)';self.assertTrue(evidence_errors({'schema_version':1,'tools':[self.e]},self.catalog))
    def test_empty_lab(self):self.assertEqual(benchmark_errors({'schema_version':1,'measurements':[]}),[])
    def test_complete(self):self.assertEqual(benchmark_errors({'schema_version':1,'measurements':[self.r]}),[])
    def test_failed(self):self.r['status']='failed';self.assertTrue(benchmark_errors({'schema_version':1,'measurements':[self.r]}))
    def test_impossible_memory(self):self.r['workload_peak_sample_mib']=999999;self.assertTrue(benchmark_errors({'schema_version':1,'measurements':[self.r]}))
