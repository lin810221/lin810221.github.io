"""Validate mathematical course coverage and reproducible CSV/PCM study artifacts."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest,wave
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'signals-systems'

class SignalsMaterialsTests(unittest.TestCase):
    def test_complete_course_and_quantitative_definitions(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(24,96,72));self.assertEqual({l['visual'] for l in c['lessons']},{v['id'] for v in c['visuals']});self.assertEqual(len({l['visualTask'] for l in c['lessons']}),96)
        for l in c['lessons']:
            s=(C/'chapters'/f"{l['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(s),1000);self.assertIn(l['visualTask'],s);self.assertGreaterEqual(s.count('\n## '),4);self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        d=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['signals-systems']['formulaSections']
        for key in ['003-energy-power','029-ct-convolution','033-dt-convolution','045-ctft','057-dft-bins','061-sampling-replicas','070-laplace-sidedness','073-unilateral-laplace','078-z-sidedness','082-unilateral-z','085-fir-design','090-zoh-euler']:self.assertIn(key,d)
    def test_accessible_original_figures_and_audio_contract(self):
        for p in (C/'assets/figures').glob('*.svg'):
            el=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(el.attrib.get('role'),'img');self.assertEqual(el.attrib.get('viewBox'),'0 0 960 550');self.assertTrue(el.attrib.get('aria-labelledby'));self.assertTrue(el.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(el.find('{http://www.w3.org/2000/svg}desc').text)
        for name,count in [('input.wav',4096),('filtered.wav',4160)]:
            with wave.open(str(C/'assets/audio'/name),'rb') as f:self.assertEqual((f.getnchannels(),f.getsampwidth(),f.getframerate(),f.getnframes()),(1,2,8192,count))
            self.assertEqual((C/'assets/audio'/name).read_bytes(),(C/'examples/verification'/name).read_bytes())
    def test_actual_results_and_source_hashes(self):
        p=C/'examples/verification';s=json.loads((p/'summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',s['provenance']);self.assertEqual(s['python'],'3.15.2');self.assertEqual((s['input_samples'],s['full_output_samples'],s['fir_delay_samples']),(4096,4160,32));self.assertLess(s['max_fft_linear_convolution_error'],1e-10);self.assertLess(s['parseval_absolute_error'],1e-8)
        for name,digest in s['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest,name)
        manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),9)
        for name,digest in manifest.items():self.assertEqual(hashlib.sha256((p/name).read_bytes()).hexdigest(),digest,name)
        for name,n in [('waveforms',4160),('spectrum',1025),('aliasing',64),('ct_convergence',5),('window',513),('rc_response',101)]:
            with (p/(name+'.csv')).open(encoding='utf-8',newline='') as f:self.assertEqual(len(list(csv.DictReader(f))),n)
        v=json.loads((C/'study/versions.json').read_text(encoding='utf-8'));self.assertEqual(v['physicalMeasurement'],'not executed');self.assertEqual(v['tests'],66)
    def test_examples_zip_complete_and_safe(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['signal_core.py','signalbench.py','run_models.py','test_examples.py','README.md','VERIFICATION.md','DATA_DICTIONARY.md','verification/manifest.json','verification/input.wav','verification/filtered.wav']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertFalse(name.endswith(('.exe','.dll','.env')));self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))
    def test_study_zip_links_and_source_parity(self):
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(sum(n.endswith('.svg') for n in names),72)
            for stem in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/'+stem+'.md').decode('utf-8'),re.M)),96)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),132)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)

if __name__=='__main__':unittest.main()
