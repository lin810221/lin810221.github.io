"""Financial definitions, official-year provenance and portable learning materials."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'personal-finance'
class FinanceMaterialsTests(unittest.TestCase):
    def test_complete_original_course_and_local_definitions(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(20,80,60));self.assertEqual({l['visual'] for l in c['lessons']},{v['id'] for v in c['visuals']});self.assertEqual(len({l['visualTask'] for l in c['lessons']}),80)
        for l in c['lessons']:
            s=(C/'chapters'/f"{l['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(s),1000);self.assertIn(l['visualTask'],s);self.assertGreaterEqual(s.count('\n## '),4);self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        sections=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['personal-finance']['formulaSections']
        for key in ['005-balance-sheet','007-financial-ratios','009-budget-methods','013-compound','014-present-value','015-inflation','016-saving-goal','018-deposit-insurance','021-emergency-target','022-runway','025-borrowing-cost','026-amortization','031-rent-buy','032-large-purchases','034-life-insurance','038-progressive-tax','041-asset-classes','042-total-return','043-loss-risk','044-fees','046-diversification','048-leverage-products','050-rebalance','059-sequence-risk','073-scenario-matrix']:self.assertIn(key,sections)
    def test_figures_are_accessible_and_original(self):
        self.assertEqual(len(list((C/'assets/figures').glob('*.svg'))),60)
        for p in (C/'assets/figures').glob('*.svg'):
            el=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(el.attrib['viewBox'],'0 0 960 550');self.assertEqual(el.attrib['role'],'img');self.assertTrue(el.attrib['aria-labelledby']);self.assertTrue(el.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(el.find('{http://www.w3.org/2000/svg}desc').text)
        el=ET.fromstring((R/'assets/course-icons/personal-finance.svg').read_text(encoding='utf-8'));self.assertEqual(el.attrib['viewBox'],'0 0 260 180')
    def test_evidence_hashes_and_unfunded_results_preserved(self):
        p=C/'examples/verification';s=json.loads((p/'summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',s['provenance']);self.assertEqual(s['python'],'3.15.2');self.assertEqual(len(s['scenario_results']),9)
        for name,digest in s['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest,name)
        manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),11)
        for name,digest in manifest.items():self.assertEqual(hashlib.sha256((p/name).read_bytes()).hexdigest(),digest,name)
        for name,count in s['csv_rows'].items():
            with (p/(name+'.csv')).open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f));self.assertEqual(len(rows),count)
            if name=='cashflow':
                for row in rows:self.assertAlmostEqual(float(row['opening'])+float(row['income'])-float(row['outflow']),float(row['closing']))
        row=next(r for r in s['scenario_results'] if r['household']=='family' and r['scenario']=='combined');self.assertEqual(row['first_unfunded_month'],4);self.assertLess(row['minimum_cash'],0);self.assertGreater(row['final_cash'],0)
    def test_official_years_and_not_a_personal_filing_engine(self):
        sources=(C/'study/sources.md').read_text(encoding='utf-8');self.assertIn('2026-12-01',sources);self.assertIn('2028',sources);self.assertIn('2027',sources);self.assertIn('2026所得',sources)
        summary=json.loads((C/'examples/verification/summary.json').read_text(encoding='utf-8'));self.assertIn('No eligibility',summary['tax_scope']);self.assertIn('not statutory',summary['housing_scope']);self.assertTrue(summary['cash_is_unfunded_plan_balance_not_automatic_credit'])
        js=(C/'assets/overview.js').read_text(encoding='utf-8')+(C/'assets/finance-models.js').read_text(encoding='utf-8');self.assertNotRegex(js,r'\bfetch\s*\(|XMLHttpRequest|localStorage|sendBeacon|WebSocket')
    def test_download_source_parity_and_safe_paths(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['finance_core.py','plannerbench.py','run_calculators.py','test_finance.py','requirements.txt','README.md','VERIFICATION.md','DATA_DICTIONARY.md','verification/manifest.json']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(sum(n.endswith('.svg') for n in names),60)
            for stem in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/'+stem+'.md').decode('utf-8'),re.M)),80)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),124)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)
if __name__=='__main__':unittest.main()
