import unittest, v4_build as v
class V4Tests(unittest.TestCase):
    def test_memory(self):self.assertAlmostEqual(v.estimate(v.DEFAULT,4096),4.662999165058136,places=6)
    def test_context_growth(self):self.assertGreater(v.estimate(v.DEFAULT,131072),v.estimate(v.DEFAULT,2048))
    def test_url_security(self):
        for s in ('javascript:alert(1)','https://user:pass@example.com','http://example.com',None):self.assertFalse(v.safe(s))
    def test_escaped(self):self.assertEqual(v.esc('<script>'),'&lt;script&gt;')
    def test_static_matrix(self):self.assertEqual(v.memory_page().count('scope="row"'),7)
    def test_no_false_evidence(self):
        t={'name':'X','url':'https://example.com','maintenance_status':'active'};e={'name':'X','catalog_url':'https://other.com','local_models':True}
        self.assertIn('0 documented local-provider candidates',v.local_page([t],[e]))
    def test_inactive(self):
        t={'name':'X','url':'https://example.com','maintenance_status':'inactive'};e={'name':'X','catalog_url':t['url'],'local_models':True}
        self.assertIn('0 documented local-provider candidates',v.local_page([t],[e]))
