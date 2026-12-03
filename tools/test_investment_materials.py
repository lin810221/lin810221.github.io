"""Original investing definitions, synthetic accounting and portable materials."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'investing'
class InvestmentMaterialsTests(unittest.TestCase):
    def test_local_definitions_and_original_course(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(20,80,60));self.assertEqual(len({v['visual'] for v in c['lessons']}),60);self.assertEqual(len({v['visualTask'] for v in c['lessons']}),80)
        for v in c['lessons']:
            s=(C/'chapters'/f"{v['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(s),1000);self.assertIn(v['visualTask'],s);self.assertGreaterEqual(s.count('\n## '),4);self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        topics=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['investing']['formulaSections']
        for ident in ['005-compound','006-discount','007-real-return','009-holding-return','010-averages','012-cashflow-performance','013-variance','014-covariance','016-tail-risk','021-bond-price','022-duration','026-dividend-value','027-dcf','030-premium','032-daily-reset','038-portfolio-variance','041-minimum-variance','042-frontier','045-capm','053-risk-budget','057-currency-return','058-hedging','068-self-financing','070-risk-adjusted','071-attribution','072-downside-report','077-stress']:self.assertIn(ident,topics)
    def test_original_accessible_figures(self):
        self.assertEqual(len(list((C/'assets/figures').glob('*.svg'))),60)
        for p in (C/'assets/figures').glob('*.svg'):
            root=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(root.attrib['viewBox'],'0 0 960 550');self.assertEqual(root.attrib['role'],'img');self.assertTrue(root.attrib['aria-labelledby']);self.assertTrue(root.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(root.find('{http://www.w3.org/2000/svg}desc').text)
        self.assertEqual(ET.fromstring((R/'assets/course-icons/investing.svg').read_text(encoding='utf-8')).attrib['viewBox'],'0 0 260 180')
    def test_executed_evidence_and_capital_conservation(self):
        p=C/'examples/verification';s=json.loads((p/'summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',s['provenance']);self.assertEqual(s['python'],'3.15.2');self.assertEqual(len(s['results']),12)
        for name,digest in s['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest)
        manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),11)
        for name,digest in manifest.items():self.assertEqual(hashlib.sha256((p/name).read_bytes()).hexdigest(),digest)
        for name,count in s['csv_rows'].items():
            with (p/(name+'.csv')).open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f));self.assertEqual(len(rows),count)
            if name=='ledger':
                for r in rows:self.assertAlmostEqual(float(r['closing']),float(r['opening'])+float(r['actual_flow'])-float(r['flow_fee'])-float(r['rebalance_fee'])+float(r['market_pnl'])-float(r['ongoing_fee']),places=6)
        with (p/'returns.csv').open(encoding='utf-8',newline='') as f:r=list(csv.DictReader(f))
        values=lambda name:sorted((float(v['equity']),float(v['bonds']),float(v['cash'])) for v in r if v['scenario']==name)
        self.assertEqual(values('early_crash'),values('late_crash'));self.assertTrue(all(v['unmet']==0 for v in s['results']))
    def test_sources_versions_and_privacy(self):
        s=(C/'study/sources.md').read_text(encoding='utf-8');self.assertIn('2026-12-03',s);self.assertIn('2027',s);self.assertIn('twse',s);self.assertIn('MIT',s)
        meta=json.loads((C/'examples/verification/summary.json').read_text(encoding='utf-8'));self.assertIn('No taxes',meta['limitations']);self.assertIn('pre-return',meta['policy']);self.assertIn('not observed',meta['provenance'])
        js=(C/'assets/overview.js').read_text(encoding='utf-8')+(C/'assets/investment-models.js').read_text(encoding='utf-8');self.assertNotRegex(js,r'\bfetch\s*\(|XMLHttpRequest|localStorage|sendBeacon|WebSocket')
    def test_downloads_source_parity_and_internal_links(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['investment_core.py','portfoliobench.py','run_examples.py','test_investment.py','requirements.txt','VERIFICATION.md','DATA_DICTIONARY.md','verification/manifest.json']:self.assertIn('examples/'+name,names)
            for name in names:
                self.assertNotIn('..',PurePosixPath(name).parts);self.assertFalse(any(p.startswith('.') or p=='__pycache__' for p in PurePosixPath(name).parts));self.assertEqual(z.read(name),(C/name).read_bytes())
                if name.endswith('.py'):ast.parse(z.read(name).decode('utf-8'))
        with ZipFile(C/'study-pack.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist());self.assertEqual(sum(n.endswith('.svg') for n in names),60)
            for stem in ['worksheet','answers']:self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/'+stem+'.md').decode('utf-8'),re.M)),80)
            self.assertEqual(len(re.findall(r'^## ',z.read('study-pack/study/glossary.md').decode('utf-8'),re.M)),116)
            for name in names:
                self.assertEqual(z.read(name),(C/name.removeprefix('study-pack/')).read_bytes())
                if name.endswith('.md'):
                    for link in re.findall(r'\]\(([^)]+)\)',z.read(name).decode('utf-8')):
                        if '://' not in link and not link.startswith('#'):self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names)
if __name__=='__main__':unittest.main()
