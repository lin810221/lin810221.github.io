"""Causal course formulas, diagrams, raw provenance and portable downloads."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'causal-inference'

class CausalMaterialsTests(unittest.TestCase):
    def test_complete_course_and_quantitative_definitions(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(24,96,72));self.assertEqual({l['visual'] for l in c['lessons']},{v['id'] for v in c['visuals']});self.assertEqual(len({l['visualTask'] for l in c['lessons']}),96)
        for l in c['lessons']:
            s=(C/'chapters'/f"{l['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(s),1000);self.assertIn(l['visualTask'],s);self.assertGreaterEqual(s.count('\n## '),4);self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        d=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['causal-inference']['formulaSections']
        for key in ['003-estimands','017-backdoor','018-frontdoor','020-do-calculus','025-randomization-test','030-gcomputation','041-ht-hajek','045-aipw','049-dml','053-did-definition','058-twfe','062-local-linear','066-late','074-longitudinal-gformula','077-mediation-definitions','086-e-value','087-bounds']:self.assertIn(key,d)
    def test_accessible_original_diagrams(self):
        files=list((C/'assets/figures').glob('*.svg'));self.assertEqual(len(files),72)
        for p in files:
            el=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(el.attrib.get('role'),'img');self.assertEqual(el.attrib.get('viewBox'),'0 0 960 550');self.assertTrue(el.attrib.get('aria-labelledby'));self.assertTrue(el.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(el.find('{http://www.w3.org/2000/svg}desc').text)
        cover=ET.fromstring((R/'assets/course-icons/causal-inference.svg').read_text(encoding='utf-8'));self.assertEqual(cover.attrib['viewBox'],'0 0 260 180')
    def test_actual_synthetic_results_and_source_hashes(self):
        p=C/'examples/verification';s=json.loads((p/'summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',s['provenance']);self.assertEqual(s['python'],'3.15.2');self.assertEqual((s['observational_n'],s['randomized_n'],s['crossfit_folds']),(2400,2400,4));self.assertEqual(s['population_ate'],1.75);self.assertGreater(s['estimates'][0]['estimate'],4);self.assertAlmostEqual(s['did_parallel'],2);self.assertAlmostEqual(s['did_differential_trend'],3.2);self.assertLess(s['staggered_min_treated_weight'],0);self.assertLess(s['staggered_group_time_max_truth_error'],1e-12)
        for name,digest in s['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest,name)
        manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),11)
        for name,digest in manifest.items():self.assertEqual(hashlib.sha256((p/name).read_bytes()).hexdigest(),digest,name)
        for name,n in [('cohort',4800),('nuisance',2400),('estimates',10),('double_robustness',4),('did_panel',1024),('staggered',18),('rd_data',400),('rd_bandwidth',5),('iv_scenarios',6),('sensitivity',21)]:
            with (p/(name+'.csv')).open(encoding='utf-8',newline='') as f:self.assertEqual(len(list(csv.DictReader(f))),n)
        v=json.loads((C/'study/versions.json').read_text(encoding='utf-8'));self.assertEqual(v['realPolicyEvaluation'],'not executed');self.assertEqual(v['rdRobustBiasCorrectedInference'],'not executed');self.assertEqual(v['tests'],80)
    def test_examples_zip_complete_and_safe(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['causal_core.py','causalbench.py','run_models.py','test_examples.py','README.md','VERIFICATION.md','DATA_DICTIONARY.md','verification/manifest.json','verification/cohort.csv']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertFalse(name.endswith(('.exe','.dll','.env')));self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))
    def test_study_zip_links_and_source_parity(self):
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(sum(n.endswith('.svg') for n in names),72)
            for stem in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/'+stem+'.md').decode('utf-8'),re.M)),96)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),190)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)

if __name__=='__main__':unittest.main()
