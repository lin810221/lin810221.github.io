"""Original fabrication course, honest synthetic provenance and portable downloads."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'ic-fabrication'


class FabricationMaterialsTests(unittest.TestCase):
    def test_complete_course_and_formula_topics(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(20,80,60));self.assertEqual({l['visual'] for l in c['lessons']},{f['id'] for f in c['visuals']});self.assertEqual(len({l['visualTask'] for l in c['lessons']}),80)
        for l in c['lessons']:
            t=(C/'chapters'/f"{l['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(t),900);self.assertIn(l['visualTask'],t);self.assertNotRegex(t,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        coverage=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['ic-fabrication']['formulaSections']
        for key in ['013-vacuum','022-deal-grove','030-rayleigh','038-selectivity','042-diffusion','044-thermal-budget','059-barrier-size','066-capability','070-yield-models','077-fabbench-spec','078-qr-fit']:self.assertIn(key,coverage)
    def test_accessible_physical_figures(self):
        for p in (C/'assets/figures').glob('*.svg'):
            el=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(el.attrib['role'],'img');self.assertEqual(el.attrib['viewBox'],'0 0 960 550');self.assertTrue(el.attrib['aria-labelledby']);self.assertTrue(el.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(el.find('{http://www.w3.org/2000/svg}desc').text)
        self.assertIn('相同待蝕刻Si',(C/'assets/figures/28.svg').read_text(encoding='utf-8'));self.assertIn('未把互連孔誤畫成蝕入矽',(C/'assets/figures/43.svg').read_text(encoding='utf-8'))
    def test_real_analysis_and_synthetic_provenance(self):
        d=json.loads((C/'examples/verification/summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',d['provenance']);self.assertEqual(d['python'],'3.15.2');self.assertEqual((d['design_rows'],d['holdout_rows'],d['grid_rows'],d['passing_grid_points']),(18,5,1681,987));self.assertGreater(d['linear_cd_max_error_nm'],2);self.assertLess(d['quadratic_cd_max_error_nm'],1e-10)
        for name,digest in d['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest)
        manifest=json.loads((C/'examples/verification/manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),4)
        for name,digest in manifest.items():self.assertEqual(hashlib.sha256((C/'examples/verification'/name).read_bytes()).hexdigest(),digest,name)
        with (C/'examples/verification/window.csv').open(encoding='utf-8') as f:rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),1681);self.assertEqual(sum(int(r['passes']) for r in rows),987)
        v=json.loads((C/'study/versions.json').read_text(encoding='utf-8'));self.assertEqual(v['waferFabrication'],'not executed');self.assertEqual(v['calibratedTCAD'],'not executed');self.assertEqual(v['coreTests'],46)
    def test_complete_example_archive(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['fab_core.py','fabbench.py','run_models.py','test_examples.py','VERIFICATION.md','DATA_DICTIONARY.md','verification/design.csv','verification/holdouts.csv','verification/window.csv','verification/summary.json','verification/manifest.json']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertFalse(name.endswith(('.exe','.dll','.env')));self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))
    def test_complete_study_archive(self):
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(sum(n.endswith('.svg') for n in names),60)
            for stem in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/'+stem+'.md').decode('utf-8'),re.M)),80)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),123)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)


if __name__=='__main__':unittest.main()
