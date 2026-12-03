"""Corporate-finance source definitions, reproducible statements and portable learning."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'corporate-finance'
class CorporateMaterialsTests(unittest.TestCase):
    def test_original_units_and_local_mathematical_definitions(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(20,80,60));self.assertEqual(len({v['visual'] for v in c['lessons']}),60);self.assertEqual(len({v['visualTask'] for v in c['lessons']}),80)
        for v in c['lessons']:
            s=(C/'chapters'/f"{v['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(s),1000);self.assertIn(v['visualTask'],s);self.assertGreaterEqual(s.count('\n## '),4);self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        topics=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['corporate-finance']['formulaSections']
        for ident in ['005-time-value','009-nopat','010-fcff','011-fcfe','013-npv','014-irr-mirr','018-depreciation-tax','021-breakeven','026-cost-equity','027-beta','029-wacc','034-equity-issue','037-mm','040-apv','042-buybacks','045-cash-cycle','047-cash-budget','048-liquidity-covenants','051-reinvestment-growth','053-explicit-dcf','054-terminal-value','055-equity-bridge','056-fcfe-consistency','058-ev-multiples','059-equity-multiples','061-economic-profit','065-synergy','066-acquisition-price','068-lbo','070-reverse-dcf','071-scenario-probability','074-case-forecast']:self.assertIn(ident,topics)
    def test_accessible_original_figures(self):
        self.assertEqual(len(list((C/'assets/figures').glob('*.svg'))),60)
        for p in (C/'assets/figures').glob('*.svg'):
            root=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(root.attrib['viewBox'],'0 0 960 550');self.assertEqual(root.attrib['role'],'img');self.assertTrue(root.attrib['aria-labelledby']);self.assertTrue(root.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(root.find('{http://www.w3.org/2000/svg}desc').text)
        self.assertEqual(ET.fromstring((R/'assets/course-icons/corporate-finance.svg').read_text(encoding='utf-8')).attrib['viewBox'],'0 0 260 180')
    def test_actual_evidence_hashes_and_statement_identities(self):
        p=C/'examples/verification';s=json.loads((p/'summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',s['provenance']);self.assertEqual(s['python'],'3.15.2');self.assertEqual(len(s['results']),9)
        for name,digest in s['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest)
        manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),11)
        for name,digest in manifest.items():self.assertEqual(hashlib.sha256((p/name).read_bytes()).hexdigest(),digest)
        for name,count in s['csv_rows'].items():
            with (p/(name+'.csv')).open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f));self.assertEqual(len(rows),count)
            if name=='forecast':
                self.assertEqual(count,45)
                for r in rows:
                    v=lambda k:float(r[k]);self.assertAlmostEqual(v('assets'),v('liabilities')+v('equity'),places=6);self.assertAlmostEqual(v('cash'),v('opening_cash')+v('cfo')+v('cfi')+v('cff'),places=6);self.assertAlmostEqual(v('fcff'),v('nopat')-v('invested_capital')+v('opening_capital'),places=6);self.assertAlmostEqual(v('fcfe'),v('fcff')-v('interest')+v('actual_interest_shield')+v('new_borrowing'),places=6)
        for v in s['results']:self.assertAlmostEqual(v['enterprise'],v['economic_profit_value'],places=6)
    def test_official_sources_versions_and_local_privacy(self):
        text=(C/'study/sources.md').read_text(encoding='utf-8');self.assertIn('2026-12-03',text);self.assertIn('MIT',text);self.assertIn('mops.twse.com.tw',text);self.assertIn('第二版',text)
        s=json.loads((C/'examples/verification/summary.json').read_text(encoding='utf-8'));self.assertIn('unlimited hypothetical',s['policy']);self.assertIn('constant-Ke',s['limitations']);self.assertIn('target-market WACC',s['valuation_scope'])
        js=(C/'assets/overview.js').read_text(encoding='utf-8')+(C/'assets/corporate-models.js').read_text(encoding='utf-8');self.assertNotRegex(js,r'\bfetch\s*\(|XMLHttpRequest|localStorage|sendBeacon|WebSocket')
    def test_archives_exact_sources_links_and_no_private_files(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['corporate_core.py','valuationbench.py','run_examples.py','test_corporate.py','requirements.txt','VERIFICATION.md','DATA_DICTIONARY.md','verification/manifest.json']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(sum(n.endswith('.svg') for n in names),60)
            for stem in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/'+stem+'.md').decode('utf-8'),re.M)),80)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),100)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)
if __name__=='__main__':unittest.main()
