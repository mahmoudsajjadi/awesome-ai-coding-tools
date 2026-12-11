import unittest, datetime
import build
class BuildTests(unittest.TestCase):
    def data(self):
        return {'toolCount':1,'tools':[dict(name='Example',url='https://example.com',source='https://example.com',category='Terminal & CLI Pair Programmers',description='<script>bad</script>',pricing='free',license='MIT',maintenance_status='active',open_source=True,last_verified=datetime.date.today().isoformat())]}
    def test_valid(self):self.assertEqual(build.validate(self.data()),([],[]))
    def test_bad_url(self):
        d=self.data();d['tools'][0]['url']='javascript:alert(1)';self.assertTrue(build.validate(d)[0])
    def test_count(self):
        d=self.data();d['toolCount']=2;self.assertTrue(build.validate(d)[0])
    def test_escape(self):
        p=build.outputs(self.data())[build.OUT/'free-tools.html'];self.assertIn('&lt;script&gt;',p);self.assertNotIn('<script>bad</script>',p)
    def test_duplicate(self):
        d=self.data();d['tools']*=2;d['toolCount']=2;self.assertTrue(build.validate(d)[0])
    def test_all_tools_includes_inactive(self):
        d=self.data();d['tools'][0]['maintenance_status']='inactive';out=build.outputs(d)
        self.assertIn('Example',out[build.OUT/'all-tools.html'])
        self.assertNotIn('Example',out[build.OUT/'free-tools.html'])
    def test_sitemap_lists_all_tools(self):
        self.assertIn('growth/all-tools.html',build.outputs(self.data())[build.DOCS/'growth-sitemap.xml'])
if __name__=='__main__':unittest.main()
