"""Circuit content, independent schematics, formulas and portable sources."""
import ast
import json
import posixpath
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[1]
C=ROOT/'circuits'


class CircuitsMaterialsTests(unittest.TestCase):
    def test_units_figures_and_specific_tasks(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'))
        self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(16,96,50))
        self.assertEqual(len({l['visualTask'] for l in c['lessons']}),96)
        self.assertEqual({l['visual'] for l in c['lessons']},{f['id'] for f in c['visuals']})
        for l in c['lessons']:
            source=(C/'chapters'/f"{l['id']}.md").read_text(encoding='utf-8')
            self.assertGreater(len(source),1200);self.assertIn(l['visualTask'],source)
            self.assertNotRegex(source,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        # These topics must use relevant mechanism figures, not adjacent filler.
        byid={l['id']:l for l in c['lessons']}
        for lid,fig in [('038-inductor-law','cir-20'),('035-delta-star','cir-49'),('077-cascade-loading','cir-50'),('088-mutual-transformer','cir-44')]:self.assertEqual(byid[lid]['visual'],fig)

    def test_portable_optional_calculations_and_trusted_netlists(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            self.assertEqual(len([n for n in names if re.fullmatch(r'examples/lab\d\d\.py',n)]),24)
            self.assertEqual(len([n for n in names if n.endswith('.cir')]),14)
            for name in ['circuit_core.py','project.py','run_lab.py','test_examples.py','spice_compare.py','netlists/cases.json','spice-results.json','README.md','requirements.txt','VERIFICATION.md','DATA_DICTIONARY.md']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts)
                self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts))
                self.assertFalse(name.endswith(('.exe','.7z','.dll','.env')))
                self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))

    def test_offline_study_links_and_accessible_original_svg(self):
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            self.assertEqual(len([n for n in names if n.endswith('.svg')]),50)
            for file in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read(f'study-pack/study/{file}.md').decode('utf-8'),re.M)),96)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),129)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)
                if name.endswith('.svg'):
                    node=ET.fromstring(z.read(name));self.assertEqual(node.attrib['role'],'img');self.assertTrue(node.attrib['aria-labelledby'])
                    self.assertTrue(node.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(node.find('{http://www.w3.org/2000/svg}desc').text)

    def test_actual_version_evidence_and_quantitative_topics(self):
        v=json.loads((C/'study/versions.json').read_text(encoding='utf-8'))
        self.assertEqual((v['checked'],v['python'],v['ngspice'],v['core_tests']),('2026-11-30','3.15.2','47',51))
        self.assertEqual(v['hardware'],'not measured');self.assertEqual(v['dependencies'],{})
        self.assertRegex(v['spiceArchive']['archive_sha256'],r'^[a-f0-9]{64}$')
        self.assertNotIn('executable',v['spiceArchive']);self.assertNotIn('resolved_url',v['spiceArchive'])
        results=json.loads((C/'examples/spice-results.json').read_text(encoding='utf-8'))
        self.assertEqual(len(results['cases']),14)
        cases=json.loads((C/'examples/netlists/cases.json').read_text(encoding='utf-8'))
        for row in results['cases']:self.assertGreater(row['rows'],0);self.assertLess(row['max_absolute_error'],.0001)
        coverage=json.loads((ROOT/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['circuits']['formulaSections']
        for lid in ['004-passive-sign','020-supernode','033-test-source','037-capacitor-law','044-rc-step','056-rlc-roots','068-complex-power','077-cascade-loading','080-initial-sources','083-value-theorems','088-mutual-transformer','090-abcd-loading']:
            self.assertIn(lid,coverage)
        self.assertIn('exampleFileExtensions',json.loads((C/'course.json').read_text(encoding='utf-8')))


if __name__=='__main__':unittest.main()
