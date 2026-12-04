"""International-finance definitions, original figures and portable evidence."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'international-finance'


class FxMaterialsTests(unittest.TestCase):
    def test_local_topics_encoding_and_visual_tasks(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'))
        self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(20,80,60))
        self.assertEqual(len({v['visualTask'] for v in c['lessons']}),80)
        topics=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['international-finance']['formulaSections']
        for ident in ['002-quote-direction','003-bid-ask','005-inverse','006-cross','007-triangle','010-balance-of-payments','011-niip','014-intervention','016-reserves','017-cip-simple','018-cip-continuous','019-executable-band','020-covered-return','022-forward-value','023-settlement-types','026-implied-funding','027-basis','028-cross-currency-swap','029-absolute-ppp','030-relative-ppp','031-real-exchange-rate','032-effective-indices','033-uip','034-carry','036-forecast-validation','041-export-forward','042-money-market-hedge','043-currency-options','044-garman-kohlhagen','045-margin','046-facility','047-unfunded-close','049-international-return','051-currency-covariance','052-attribution','057-currency-mismatch','065-fxbench-inputs','066-fxbench-events','067-fxbench-ledger','070-data-effective','074-independent-validation']:
            self.assertIn(ident,topics)
        for lesson in c['lessons']:
            s=(C/'chapters'/f"{lesson['id']}.md").read_text(encoding='utf-8')
            self.assertGreater(len(s),1000);self.assertIn(lesson['visualTask'],s)
            self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')

    def test_original_accessible_figures_and_cover(self):
        paths=list((C/'assets/figures').glob('*.svg'));self.assertEqual(len(paths),60)
        for p in paths:
            root=ET.fromstring(p.read_text(encoding='utf-8'))
            self.assertEqual(root.attrib['viewBox'],'0 0 960 550');self.assertEqual(root.attrib['role'],'img')
            self.assertTrue(root.attrib['aria-labelledby']);self.assertTrue(root.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(root.find('{http://www.w3.org/2000/svg}desc').text)
        self.assertEqual(ET.fromstring((R/'assets/course-icons/international-finance.svg').read_text(encoding='utf-8')).attrib['viewBox'],'0 0 260 180')

    def test_frozen_sources_results_and_cash_identities(self):
        p=C/'examples/verification';s=json.loads((p/'summary.json').read_text(encoding='utf-8'))
        self.assertEqual(s['python'],'3.15.2');self.assertIn('synthetic',s['data_kind']);self.assertEqual(len(s['results']),36)
        for name,h in s['source_sha256_lf'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),h)
        manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),11)
        for name,h in manifest.items():
            raw=(p/name).read_bytes();self.assertEqual(hashlib.sha256(raw).hexdigest(),h)
            if name.endswith('.csv'):self.assertEqual(raw.count(b'\n'),raw.count(b'\r\n'))
            else:self.assertNotIn(b'\r',raw)
        for name,count in s['csv_rows'].items():
            with (p/name).open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f))
            self.assertEqual(len(rows),count)
            if name=='ledger.csv':
                self.assertEqual(count,468)
                for r in rows:
                    vals={k:float(r[k]) for k in ['cash','collateral','loan_debt','loan_principal','trade_payable','derivative_mark','net_value','identity_residual']}
                    self.assertAlmostEqual(vals['net_value'],vals['cash']+vals['collateral']+vals['derivative_mark']-vals['loan_debt']-vals['trade_payable'],places=7)
                    self.assertLess(abs(vals['identity_residual']),1e-7);self.assertGreaterEqual(vals['cash'],-1e-8);self.assertLessEqual(vals['loan_principal'],500+1e-8)
        cancelled=next(r for r in s['results'] if r['end_spot']==45 and r['receipts']==0 and r['policy']=='forward')
        self.assertEqual(cancelled['status'],'closed_on_shortfall');self.assertGreater(cancelled['trade_payable'],0);self.assertLess(cancelled['net_value'],0)

    def test_versions_scope_sources_and_no_network_or_input_storage(self):
        s=(C/'study/sources.md').read_text(encoding='utf-8')
        for term in ['2026-12-04','2025-03-20','2024','2026年6月','Libor','cbc.gov.tw','globalfxc.org']:self.assertIn(term,s)
        js=(C/'assets/overview.js').read_text(encoding='utf-8')+(C/'assets/fx-models.js').read_text(encoding='utf-8')
        self.assertNotRegex(js,r'\bfetch\s*\(|XMLHttpRequest|localStorage|sendBeacon|WebSocket')
        self.assertIn('已執行Python存檔',js);self.assertIn('本幣現金結算',(C/'examples/DATA_DICTIONARY.md').read_text(encoding='utf-8'))

    def test_download_archive_parity_links_and_generated_exclusions(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['fx_core.py','fxbench.py','run_examples.py','test_fx.py','requirements.txt','VERIFICATION.md','DATA_DICTIONARY.md','verification/manifest.json']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p in ('__pycache__','reports') for p in PurePosixPath(name).parts))
                self.assertEqual(z.read(name),(C/name).read_bytes())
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
