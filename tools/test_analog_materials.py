"""Independent analog course source, units, schematics and portable evidence."""
import ast,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
R=Path(__file__).resolve().parents[1];C=R/'analog-electronics'


class AnalogMaterialsTests(unittest.TestCase):
    def test_original_units_and_related_visual_tasks(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(16,80,49))
        self.assertEqual(len({l['visualTask'] for l in c['lessons']}),80);self.assertEqual({l['visual'] for l in c['lessons']},{v['id'] for v in c['visuals']})
        for l in c['lessons']:
            text=(C/'chapters'/f"{l['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(text),1200);self.assertIn(l['visualTask'],text);self.assertNotRegex(text,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        coverage=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['analog-electronics']['formulaSections']
        for key in ['007-shockley','021-divider-bias','028-emitter-degeneration','032-mos-square-law','047-tanh-steering','052-opamp-bandwidth','058-phase-margin','061-active-filter','066-noise-density','069-thd-fft']:
            self.assertIn(key,coverage)

    def test_semiconductor_arrows_and_original_accessible_figures(self):
        for p in (C/'assets/figures').glob('*.svg'):
            n=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(n.attrib['role'],'img');self.assertTrue(n.attrib['aria-labelledby']);self.assertTrue(n.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(n.find('{http://www.w3.org/2000/svg}desc').text)
        # These source arrows must match the NPN hybrid-pi and tail-sink equations.
        self.assertIn('M600 271.0L600 309.0',(C/'assets/figures/16.svg').read_text(encoding='utf-8'))
        self.assertIn('M495 401.0L495 439.0',(C/'assets/figures/28.svg').read_text(encoding='utf-8'))
        self.assertIn('Wien',(C/'assets/figures/49.svg').read_text(encoding='utf-8'))

    def test_complete_calculation_archive_and_reviewed_models(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            self.assertEqual(len([p for p in names if re.fullmatch('examples/lab\\d\\d.py',p)]),24)
            self.assertEqual(len([p for p in names if p.endswith('.cir')]),20)
            for f in ['analog_core.py','run_lab.py','project.py','test_examples.py','spice_runner.py','teaching.lib','netlists/cases.json','verification/spice-results.json','verification/analogbench-summary.json','README.md','VERIFICATION.md','DATA_DICTIONARY.md']:self.assertIn('examples/'+f,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertFalse(name.endswith(('.exe','.dll','.7z','.env')))
                self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))

    def test_offline_study_bundle_parity_and_links(self):
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(len([n for n in names if n.endswith('.svg')]),49)
            for f in ['worksheet','answers']:self.assertEqual(len(re.findall('^## ',z.read(f'study-pack/study/{f}.md').decode('utf-8'),re.M)),80)
            self.assertEqual(len(re.findall('^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),137)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)

    def test_real_execution_evidence_is_not_vendor_or_hardware_claim(self):
        v=json.loads((C/'study/versions.json').read_text(encoding='utf-8'));self.assertEqual((v['checked'],v['python'],v['ngspice'],v['core_tests']),('2026-11-30','3.15.2','47',49));self.assertEqual(v['hardware'],'not measured');self.assertEqual(v['dependencies'],{})
        self.assertNotIn('executable',v['verifiedBinary']);self.assertNotIn('resolved_url',v['verifiedBinary'])
        cases=json.loads((C/'examples/verification/spice-results.json').read_text(encoding='utf-8'))['cases'];self.assertEqual(len(cases),19)
        for row in cases:
            self.assertGreater(row['rows'],0)
            if row['acceptance']=='declared operating bounds':self.assertIsNone(row['max_absolute_error']);self.assertIsNone(row['error_unit'])
            for comparison in row['comparisons']:self.assertTrue(comparison['unit'])
        d=json.loads((C/'examples/verification/analogbench-summary.json').read_text(encoding='utf-8'))
        self.assertLess(abs(d['dc']['kcl_residual_a']),1e-8);self.assertGreater(d['transient']['large']['thd'],3*d['transient']['small']['thd']);self.assertIn('not 2N3904',d['scope'])


if __name__=='__main__':unittest.main()
