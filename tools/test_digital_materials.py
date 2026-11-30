"""Digital logic source, publication and actual-event evidence contracts."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'digital-logic'


class DigitalMaterialsTests(unittest.TestCase):
    def test_complete_original_course_and_related_visuals(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(16,80,51))
        self.assertEqual({l['visual'] for l in c['lessons']},{f['id'] for f in c['visuals']});self.assertEqual(len({l['visualTask'] for l in c['lessons']}),80)
        for lesson in c['lessons']:
            source=(C/'chapters'/f"{lesson['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(source),900);self.assertIn(lesson['visualTask'],source);self.assertNotRegex(source,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        coverage=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['digital-logic']['formulaSections']
        for key in ['003-binary-weights','006-twos-complement','007-overflow','015-canonical','027-ripple-adder','042-timing-equations','051-metastability','058-ready-valid','060-fifo','071-power']:self.assertIn(key,coverage)

    def test_accessible_original_mechanism_figures(self):
        for p in (C/'assets/figures').glob('*.svg'):
            el=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(el.attrib['role'],'img');self.assertEqual(el.attrib['viewBox'],'0 0 960 550');self.assertTrue(el.attrib['aria-labelledby']);self.assertTrue(el.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(el.find('{http://www.w3.org/2000/svg}desc').text)
        self.assertIn('不連接',(C/'assets/figures/19.svg').read_text(encoding='utf-8'));self.assertIn('反向回傳',(C/'assets/figures/48.svg').read_text(encoding='utf-8'))

    def test_verified_event_evidence_matches_portable_source(self):
        data=json.loads((C/'examples/verification/summary.json').read_text(encoding='utf-8'));self.assertEqual(len(data['cases']),12);self.assertEqual(sum(c['checks'] for c in data['cases']),8697);self.assertEqual(data['checks'],8697)
        self.assertEqual((data['trace_rows'],len(data['trace_pairs'])),(303,6));self.assertTrue(all(c['result']=='PASS' and c['checks']>0 for c in data['cases']));self.assertIn('normalized',data['source_hash_mode'])
        self.assertEqual(len(data['source_sha256']),13)
        for p,digest in data['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest,p)
        with (C/'examples/verification/gcd-trace.csv').open(encoding='utf-8') as f:rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),303);self.assertEqual({(int(r['a']),int(r['b'])) for r in rows},{tuple(p) for p in data['trace_pairs']})
        mutations=json.loads((C/'examples/verification/mutations.json').read_text(encoding='utf-8'));self.assertEqual(len(mutations['mutations']),3);self.assertTrue(all('expected checker failure' in c['result'] for c in mutations['mutations']))
        v=json.loads((C/'study/versions.json').read_text(encoding='utf-8'));self.assertEqual((v['checked'],v['icarus'],v['vvp'],v['coreTests']),('2026-11-30','13.0 stable','13.0',45));self.assertEqual(v['hardware'],'not measured');self.assertEqual(v['synthesisPlaceRouteSTA'],'not executed');self.assertNotIn('executable',v);self.assertNotIn('D:\\DSPBD',json.dumps(v))

    def test_hdl_archive_has_complete_trusted_sources(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(len([n for n in names if n.endswith('.sv')]),13)
            for f in ['rtl/logic.sv','cases.json','logic_core.py','run_models.py','test_examples.py','verify_hdl.py','verify_mutations.py','VERIFICATION.md','DATA_DICTIONARY.md','verification/summary.json','verification/gcd-trace.csv']:self.assertIn('examples/'+f,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertFalse(name.endswith(('.exe','.dll','.vcd','.vvp','.env','.tar.zst')));self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))

    def test_study_archive_and_worksheet_are_complete_and_portable(self):
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(len([n for n in names if n.endswith('.svg')]),51)
            for stem in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/'+stem+'.md').decode('utf-8'),re.M)),80)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),139)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)


if __name__=='__main__':unittest.main()
