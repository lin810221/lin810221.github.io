"""Accounting source definitions, ledger provenance and portable downloads."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'accounting'
class AccountingMaterialsTests(unittest.TestCase):
    def test_units_define_their_own_math_and_figures(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(20,80,60));self.assertEqual(len({v['visual'] for v in c['lessons']}),60);self.assertEqual(len({v['visualTask'] for v in c['lessons']}),80)
        for v in c['lessons']:
            s=(C/'chapters'/f"{v['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(s),1000);self.assertIn(v['visualTask'],s);self.assertGreaterEqual(s.count('\n## '),4);self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        topics=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['accounting']['formulaSections']
        for ident in ['005-equation','026-allocation-progress','030-credit-loss','034-inventory-methods','038-depreciation','042-leases','046-eps','050-acquisition','051-elimination','059-profitability','061-cash-cycle','063-dupont','065-accrual-quality','076-case-reconcile']:self.assertIn(ident,topics)
    def test_original_accessible_figures(self):
        self.assertEqual(len(list((C/'assets/figures').glob('*.svg'))),60)
        for p in (C/'assets/figures').glob('*.svg'):
            root=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(root.attrib['viewBox'],'0 0 960 550');self.assertEqual(root.attrib['role'],'img');self.assertTrue(root.attrib['aria-labelledby']);self.assertTrue(root.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(root.find('{http://www.w3.org/2000/svg}desc').text)
        self.assertEqual(ET.fromstring((R/'assets/course-icons/accounting.svg').read_text(encoding='utf-8')).attrib['viewBox'],'0 0 260 180')
    def test_ledger_evidence_hashes_and_three_statement_links(self):
        p=C/'examples/verification';s=json.loads((p/'summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',s['provenance']);self.assertEqual(s['python'],'3.15.2');self.assertEqual(s['entry_count'],44)
        for name,digest in s['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest)
        manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),11)
        for name,digest in manifest.items():self.assertEqual(hashlib.sha256((p/name).read_bytes()).hexdigest(),digest)
        for name,count in s['csv_rows'].items():
            with (p/(name+'.csv')).open(encoding='utf-8',newline='') as f:self.assertEqual(len(list(csv.DictReader(f))),count)
        for v in s['statements']:self.assertEqual(v['assets'],v['liabilities']+v['equity']);self.assertEqual(v['cash'],v['opening_cash']+v['cfo']+v['cfi']+v['cff'])
        self.assertEqual(s['statements'][1]['net_income'],266736);self.assertEqual(s['statements'][1]['cfo'],305000);self.assertEqual(s['closing_balances']['Allowance'],-8580)
    def test_applicability_dates_and_local_only_labs(self):
        s=(C/'study/sources.md').read_text(encoding='utf-8');self.assertIn('2026-12-03',s);self.assertIn('2027',s);self.assertIn('2028',s);self.assertIn('twse',s)
        summary=json.loads((C/'examples/verification/summary.json').read_text(encoding='utf-8'));self.assertIn('not Taiwan',summary['tax']);self.assertIn('not credit loss twice',summary['policy']);self.assertIn('No claim',summary['standards'])
        js=(C/'assets/overview.js').read_text(encoding='utf-8')+(C/'assets/accounting-models.js').read_text(encoding='utf-8');self.assertNotRegex(js,r'\bfetch\s*\(|XMLHttpRequest|localStorage|sendBeacon|WebSocket')
    def test_downloads_match_source_and_have_no_broken_internal_links(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['accounting_core.py','ledgerlab.py','run_examples.py','test_accounting.py','requirements.txt','VERIFICATION.md','DATA_DICTIONARY.md','verification/manifest.json']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(sum(n.endswith('.svg') for n in names),60)
            for stem in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/'+stem+'.md').decode('utf-8'),re.M)),80)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),112)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)
if __name__=='__main__':unittest.main()
