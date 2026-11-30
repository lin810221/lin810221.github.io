"""Course diagrams, portable evidence and real downloadable source contracts."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'semiconductors'


class SemiconductorMaterialsTests(unittest.TestCase):
    def test_complete_course_and_math_topics(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(18,72,54))
        self.assertEqual({l['visual'] for l in c['lessons']},{f['id'] for f in c['visuals']});self.assertEqual(len({l['visualTask'] for l in c['lessons']}),72)
        for lesson in c['lessons']:
            source=(C/'chapters'/f"{lesson['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(source),900);self.assertIn(lesson['visualTask'],source);self.assertNotRegex(source,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        coverage=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['semiconductors']['formulaSections']
        for key in ['003-energy-potential','011-intrinsic','018-diffusion','025-poisson','029-built-in','030-depletion-width','034-shockley','043-mos-charge','046-mosfet-current','055-bjt-regions','070-newton-poisson']:self.assertIn(key,coverage)
    def test_accessible_mechanism_figures(self):
        for p in (C/'assets/figures').glob('*.svg'):
            el=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(el.attrib['role'],'img');self.assertEqual(el.attrib['viewBox'],'0 0 960 550');self.assertTrue(el.attrib['aria-labelledby']);self.assertTrue(el.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(el.find('{http://www.w3.org/2000/svg}desc').text)
        self.assertIn('金屬區只標費米能階',(C/'assets/figures/28.svg').read_text(encoding='utf-8'));self.assertIn('Newton',(C/'assets/figures/52.svg').read_text(encoding='utf-8'))
    def test_actual_poisson_and_portable_hashes(self):
        d=json.loads((C/'examples/verification/summary.json').read_text(encoding='utf-8'));self.assertEqual(d['python'],'3.15.2');self.assertEqual(d['reference_nodes'],2049);self.assertEqual([r['nodes'] for r in d['grid_records']],[257,513,1025])
        errors=d['potential_max_difference_to_reference_V'];self.assertTrue(errors[2]<errors[1]<errors[0]);self.assertLess(errors[-1],3e-5)
        for row in d['grid_records']:self.assertLess(row['normalized_residual'],2e-10);self.assertLess(row['gauss_error'],1e-8);self.assertLess(row['mass_action_error'],1e-14)
        for name,digest in d['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest)
        manifest=json.loads((C/'examples/verification/manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),7)
        for name,digest in manifest.items():self.assertEqual(hashlib.sha256((C/'examples/verification'/name).read_bytes()).hexdigest(),digest,name)
        for n in [257,513,1025]:
            with (C/f'examples/verification/pn-{n}.csv').open(encoding='utf-8') as f:rows=list(csv.DictReader(f))
            self.assertEqual(len(rows),n)
            for row in rows:self.assertAlmostEqual(float(row['n_m3'])*float(row['p_m3'])/1e32,1,13)
        v=json.loads((C/'study/versions.json').read_text(encoding='utf-8'));self.assertEqual(v['hardware'],'not measured');self.assertEqual(v['biasedTCAD'],'not executed');self.assertEqual(v['coreTests'],47)
    def test_complete_clean_example_archive(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for f in ['device_core.py','devicebench.py','run_models.py','test_examples.py','VERIFICATION.md','DATA_DICTIONARY.md','verification/summary.json','verification/pn-1025.csv','verification/field-1025.csv','verification/manifest.json']:self.assertIn('examples/'+f,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertFalse(name.endswith(('.exe','.dll','.env')));self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))
    def test_complete_study_archive(self):
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(len([n for n in names if n.endswith('.svg')]),54)
            for stem in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/'+stem+'.md').decode('utf-8'),re.M)),72)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),109)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)


if __name__=='__main__':unittest.main()
