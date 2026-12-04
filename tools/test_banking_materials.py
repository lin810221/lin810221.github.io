"""Banking local definitions, original double-entry evidence and portable resources."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'banking'
class BankingMaterialsTests(unittest.TestCase):
    def test_local_definitions_original_units_and_encoding(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(20,80,60));self.assertEqual(len({v['visual'] for v in c['lessons']}),60);self.assertEqual(len({v['visualTask'] for v in c['lessons']}),80)
        for v in c['lessons']:
            s=(C/'chapters'/f"{v['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(s),1000);self.assertIn(v['visualTask'],s);self.assertGreaterEqual(s.count('\n## '),4);self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        topics=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['banking']['formulaSections']
        for ident in ['006-money-hierarchy','007-aggregates','009-balance-sheet','010-double-entry','012-consolidation','013-loan-creation','014-repayment','015-interest-income','018-cross-bank','019-cash-withdrawal','020-net-settlement','023-centralbank-loan','024-collateral','025-liquidity-solvency','026-interest-risk','027-credit-loss','028-concentration','029-nim','030-roa-roe','031-rwa','032-lcr-nsfr','044-qe-qt','049-prices','050-real-rate','051-money-velocity','054-bop','058-fire-sales','059-insurance','067-bench-stress']:self.assertIn(ident,topics)
    def test_accessible_original_figures_and_cover(self):
        self.assertEqual(len(list((C/'assets/figures').glob('*.svg'))),60)
        for p in (C/'assets/figures').glob('*.svg'):
            root=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(root.attrib['viewBox'],'0 0 960 550');self.assertEqual(root.attrib['role'],'img');self.assertTrue(root.attrib['aria-labelledby']);self.assertTrue(root.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(root.find('{http://www.w3.org/2000/svg}desc').text)
        self.assertEqual(ET.fromstring((R/'assets/course-icons/banking.svg').read_text(encoding='utf-8')).attrib['viewBox'],'0 0 260 180')
    def test_source_hashes_double_entry_and_unpaid_claims(self):
        p=C/'examples/verification';s=json.loads((p/'summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',s['provenance']);self.assertEqual(s['python'],'3.15.2');self.assertEqual(len(s['results']),24)
        for name,h in s['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),h)
        manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),11)
        for name,h in manifest.items():self.assertEqual(hashlib.sha256((p/name).read_bytes()).hexdigest(),h)
        for name,count in s['csv_rows'].items():
            with (p/(name+'.csv')).open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f));self.assertEqual(len(rows),count)
            if name in ('bank_sheets','central_bank'):
                for r in rows:self.assertAlmostEqual(float(r['residual']),0,places=8)
            if name=='policy_ops':
                bank=next(r for r in rows if r['event']=='qe_bank');nonbank=next(r for r in rows if r['event']=='qe_nonbank');self.assertEqual(float(bank['delta_broad']),0);self.assertEqual(float(nonbank['delta_broad']),20)
            if name=='consolidation':
                for r in rows:self.assertAlmostEqual(float(r['external_assets']),float(r['external_liabilities'])+float(r['equity']),places=8)
        for r in s['results']:
            self.assertAlmostEqual(r['requested'],r['paid']+r['unmet']);self.assertAlmostEqual(r['remaining_deposits'],594-r['paid']);self.assertAlmostEqual(r['identity_residual'],0,places=8)
            if r['loss_rate']==.25:self.assertTrue(r['insolvent']);self.assertEqual(r['new_cb_borrow'],0)
        v=next(r for r in s['results'] if r['loss_rate']==0 and r['run_rate']==.5 and r['policy']=='reserves_only');self.assertEqual(v['paid'],80);self.assertEqual(v['unmet'],217);self.assertEqual(v['equity'],81)
    def test_sources_versions_scope_and_privacy(self):
        text=(C/'study/sources.md').read_text(encoding='utf-8');self.assertIn('2026-12-04',text);self.assertIn('2014',text);self.assertIn('2025-03-20',text);self.assertIn('開啟受限',text);self.assertIn('cdic.gov.tw',text)
        s=json.loads((C/'examples/verification/summary.json').read_text(encoding='utf-8'));self.assertIn('no invisible borrowing',s['policy']);self.assertIn('equity is not regulatory CET1',s['limitations']);self.assertIn('no observed financial institutions',s['provenance'])
        js=(C/'assets/overview.js').read_text(encoding='utf-8')+(C/'assets/banking-models.js').read_text(encoding='utf-8');self.assertNotRegex(js,r'\bfetch\s*\(|XMLHttpRequest|localStorage|sendBeacon|WebSocket')
    def test_archives_source_parity_links_and_exclusions(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['banking_core.py','bankbench.py','run_examples.py','test_banking.py','requirements.txt','VERIFICATION.md','DATA_DICTIONARY.md','verification/manifest.json']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p in ('__pycache__','reports') for p in PurePosixPath(name).parts));self.assertEqual(z.read(name),(C/name).read_bytes())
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
