"""Original time-series definitions, diagrams, provenance and portable downloads."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'time-series'
class TimeSeriesMaterialsTests(unittest.TestCase):
    def test_complete_course_and_quantitative_definitions(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(24,96,72));self.assertEqual({l['visual'] for l in c['lessons']},{v['id'] for v in c['visuals']});self.assertEqual(len({l['visualTask'] for l in c['lessons']}),96)
        for l in c['lessons']:
            s=(C/'chapters'/f"{l['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(s),1000);self.assertIn(l['visualTask'],s);self.assertGreaterEqual(s.count('\n## '),4);self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        d=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['time-series']['formulaSections']
        for key in ['001-scope','013-transform','015-differencing','018-stationarity','020-unit-root-tests','021-acf','023-ljung-box','029-point-loss','030-scaled-errors','031-quantile-score','032-interval-score','042-holt','044-ets','045-ar','046-ma','049-arima','050-seasonal-arima','054-kalman','060-cointegration','062-periodogram','066-garch','075-conformal','079-reconciliation','082-intermittent','086-cusum']:self.assertIn(key,d)
    def test_accessible_original_figures(self):
        files=list((C/'assets/figures').glob('*.svg'));self.assertEqual(len(files),72)
        for p in files:
            el=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(el.attrib.get('role'),'img');self.assertEqual(el.attrib.get('viewBox'),'0 0 960 550');self.assertTrue(el.attrib.get('aria-labelledby'));self.assertTrue(el.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(el.find('{http://www.w3.org/2000/svg}desc').text)
        el=ET.fromstring((R/'assets/course-icons/time-series.svg').read_text(encoding='utf-8'));self.assertEqual(el.attrib['viewBox'],'0 0 260 180')
    def test_actual_results_versions_and_source_hashes(self):
        p=C/'examples/verification';s=json.loads((p/'summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',s['provenance']);self.assertEqual(s['python'],'3.15.2');self.assertEqual(s['n'],240);self.assertEqual(s['validation_train_sizes'],[120,144,168]);self.assertEqual(s['test_train_sizes'],[192,204,216,228]);self.assertEqual(s['selected_by_validation'],'dynamic');self.assertLess(s['stl_train_only_reconstruction_error'],1e-10);self.assertEqual(s['garch']['convergence_flag'],0);self.assertTrue(s['multivariate']['var_stable']);self.assertEqual(len(s['models']),11)
        for name,digest in s['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest,name)
        manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),11)
        for name,digest in manifest.items():self.assertEqual(hashlib.sha256((p/name).read_bytes()).hexdigest(),digest,name)
        for name,n in [('series',240),('predictions',924),('fold_scores',77),('validation_ranking',11),('by_horizon',132),('decomposition',192),('kalman',60),('periodogram',61),('volatility',12),('vintages',40)]:
            with (p/(name+'.csv')).open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f));self.assertEqual(len(rows),n)
            if name=='predictions':
                for row in rows:self.assertEqual(int(row['origin'])+int(row['horizon']),int(row['target']))
            if name=='fold_scores':self.assertEqual(float(next(r for r in rows if r['method']=='dynamic' and r['origin']=='215')['coverage90']),0)
        v=json.loads((C/'study/versions.json').read_text(encoding='utf-8'));self.assertEqual(v['realBusinessDeployment'],'not executed');self.assertEqual(v['coreTests']+v['scientificTests'],82);self.assertEqual(v['packages'],s['packages'])
    def test_examples_zip_complete_safe_and_source_parity(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['ts_core.py','scientific_models.py','forecastbench.py','run_models.py','test_core.py','test_scientific.py','requirements.txt','requirements-lock.txt','README.md','VERIFICATION.md','DATA_DICTIONARY.md','verification/manifest.json','verification/predictions.csv']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertFalse(name.endswith(('.exe','.dll','.env')));self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))
    def test_study_zip_links_and_source_parity(self):
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(sum(n.endswith('.svg') for n in names),72)
            for stem in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/'+stem+'.md').decode('utf-8'),re.M)),96)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),201)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)
if __name__=='__main__':unittest.main()
