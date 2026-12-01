"""Validate downloadable package learning resources and actual synthetic evidence."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'packaging-reliability'


class PackageMaterialsTests(unittest.TestCase):
    def test_complete_and_readable_course(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(22,88,66));self.assertEqual({l['visual'] for l in c['lessons']},{f['id'] for f in c['visuals']});self.assertEqual(len({l['visualTask'] for l in c['lessons']}),88)
        for l in c['lessons']:
            s=(C/'chapters'/f"{l['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(s),1000);self.assertIn(l['visualTask'],s);self.assertGreaterEqual(s.count('\n## '),4);self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        coverage=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['packaging-reliability']['formulaSections']
        for k in ['017-wire-bond','033-interposer-bridge','045-thermal-metrics','047-thermal-network','049-cte-dnp','061-guardband','062-test-errors','078-censoring-km','079-weibull','080-censored-mle','081-arrhenius','082-zero-fail']:self.assertIn(k,coverage)
    def test_accessible_original_figures(self):
        for p in (C/'assets/figures').glob('*.svg'):
            el=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(el.attrib.get('role'),'img');self.assertEqual(el.attrib.get('viewBox'),'0 0 960 550');self.assertTrue(el.attrib.get('aria-labelledby'));self.assertTrue(el.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(el.find('{http://www.w3.org/2000/svg}desc').text)
        self.assertIn('兩側引線接至分離引腳',(C/'assets/figures/04.svg').read_text(encoding='utf-8'))
        self.assertIn('帶電DUT',(C/'assets/figures/57.svg').read_text(encoding='utf-8'))
    def test_provenance_and_saved_results(self):
        s=json.loads((C/'examples/verification/summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',s['provenance']);self.assertEqual(s['python'],'3.15.2');self.assertEqual((s['life_units'],s['life_failures'],s['life_censored'],s['thermal_rows'],s['screening_units']),(64,32,32,301,61));self.assertLess(abs(s['right_censored_weibull_mle']['score']),1e-12);self.assertGreater(s['right_censored_weibull_mle']['eta'],s['incorrect_dropped_censor_fit']['eta'])
        errs=[r['max_junction_difference_to_half_second_k'] for r in s['thermal_convergence']];self.assertTrue(errs[0]>errs[1]>errs[2]);self.assertLess(max(r['max_discrete_balance_error_j'] for r in s['thermal_convergence']),1e-8)
        for name,digest in s['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest,name)
        manifest=json.loads((C/'examples/verification/manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),7)
        for name,digest in manifest.items():self.assertEqual(hashlib.sha256((C/'examples/verification'/name).read_bytes()).hexdigest(),digest,name)
        v=json.loads((C/'study/versions.json').read_text(encoding='utf-8'));self.assertEqual(v['qualification'],'not executed');self.assertEqual(v['physicalATE'],'not executed');self.assertEqual(v['glossaryTerms'],179)
    def test_example_archive_is_complete_and_clean(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['package_core.py','packagebench.py','run_models.py','test_examples.py','README.md','VERIFICATION.md','DATA_DICTIONARY.md','verification/life.csv','verification/thermal.csv','verification/guard_sweep.csv','verification/manifest.json']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertFalse(name.endswith(('.exe','.dll','.env')));self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))
    def test_learning_archive_links_and_parity(self):
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(sum(n.endswith('.svg') for n in names),66)
            for stem in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/'+stem+'.md').decode('utf-8'),re.M)),88)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),179)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)


if __name__=='__main__':unittest.main()
