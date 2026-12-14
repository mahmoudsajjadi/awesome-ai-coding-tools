import unittest, json, xml.etree.ElementTree as ET
import v5_build as b
class TestV5(unittest.TestCase):
    def setUp(self):self.models=b.load_models()
    def test_sources(self):self.assertEqual(len(self.models),4);self.assertEqual(self.models[1]['heads'],4)
    def test_formula(self):self.assertAlmostEqual(b.estimate(self.models[1],b.DEFAULT),(7.61e9*4.5/8+2*28*4*128*2*8192)/2**30*1.2)
    def test_context_cap(self):self.assertIsNone(b.estimate(self.models[0],{**b.DEFAULT,'context':32769}))
    def test_headroom(self):self.assertEqual([b.state(x,10) for x in (8.5,9,11,None)],['Fits on paper','Tight headroom','Over budget','Context outside preset'])
    def test_monotonic_context(self):self.assertLess(b.estimate(self.models[0],b.DEFAULT),b.estimate(self.models[0],{**b.DEFAULT,'context':16384}))
    def test_static_output(self):
        pages=b.outputs();self.assertEqual(len(pages),2)
        self.assertIn('Qwen2.5-Coder-32B-Instruct',pages[b.OUT/'index.html'])
        self.assertIn('8–32 GiB',pages[b.OUT/'hardware-guide.html'])
    def test_deep_link(self):self.assertIn('params=7.61',b.detail(self.models[1],b.DEFAULT));self.assertTrue(b.detail(self.models[1],b.DEFAULT).endswith('#calculator'))
if __name__=='__main__':unittest.main()
