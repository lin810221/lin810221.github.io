"""Fixed-income local definitions, original curve evidence and offline delivery."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'fixed-income'
class RatesMaterialsTests(unittest.TestCase):
    def test_local_quantitative_definitions_and_original_units(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(20,80,60));self.assertEqual(len({v['visual'] for v in c['lessons']}),60);self.assertEqual(len({v['visualTask'] for v in c['lessons']}),80)
        for v in c['lessons']:
            s=(C/'chapters'/f"{v['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(s),1000);self.assertIn(v['visualTask'],s);self.assertGreaterEqual(s.count('\n## '),4);self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        topics=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['fixed-income']['formulaSections']
        for ident in ['005-units','006-daycount','007-clean-dirty','009-cashflows','010-yield-price','011-yield-measures','012-realized-return','013-discount-factors','014-zero-par','015-bootstrap','016-interpolation','017-forward-rates','021-macaulay','022-modified','023-dv01','024-convexity','025-effective','026-key-rate','028-portfolio-risk','030-expected-loss','031-spreads','032-zspread-oas','033-default-recovery','034-cds','037-money-market','038-repo','039-haircut','041-frn','042-overnight','043-inflation-linked','044-breakeven','045-call-put','046-mbs','050-par-swap','051-swap-value','052-multicurve','053-fra','054-rate-futures','055-bond-futures','056-options','057-duration-hedge','058-keyrate-hedge','061-ladder-bullet-barbell','062-liability-match','063-immunization','069-parallel','072-scenarios','074-case-positions']:self.assertIn(ident,topics)
    def test_accessible_original_svg_and_cover(self):
        self.assertEqual(len(list((C/'assets/figures').glob('*.svg'))),60)
        for p in (C/'assets/figures').glob('*.svg'):
            root=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(root.attrib['viewBox'],'0 0 960 550');self.assertEqual(root.attrib['role'],'img');self.assertTrue(root.attrib['aria-labelledby']);self.assertTrue(root.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(root.find('{http://www.w3.org/2000/svg}desc').text)
        self.assertEqual(ET.fromstring((R/'assets/course-icons/fixed-income.svg').read_text(encoding='utf-8')).attrib['viewBox'],'0 0 260 180')
    def test_executed_source_hashes_curve_and_matching_evidence(self):
        p=C/'examples/verification';s=json.loads((p/'summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',s['provenance']);self.assertEqual(s['python'],'3.15.2');self.assertEqual(len(s['results']),36)
        for name,digest in s['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),digest)
        manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),11)
        for name,digest in manifest.items():self.assertEqual(hashlib.sha256((p/name).read_bytes()).hexdigest(),digest)
        for name,count in s['csv_rows'].items():
            with (p/(name+'.csv')).open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f));self.assertEqual(len(rows),count)
            if name=='bootstrap':
                for r in rows:self.assertAlmostEqual(float(r['repriced_par']),100,places=8);self.assertAlmostEqual(float(r['discount']),float(r['source_discount']),places=10)
            if name=='cashflows':
                self.assertEqual(count,45)
                for r in rows:
                    if r['strategy']=='cashflow_match':self.assertEqual(float(r['asset_cash']),float(r['liability_cash']))
        for r in s['results']:
            self.assertAlmostEqual(r['initial_assets'],r['initial_liabilities'],places=8);self.assertAlmostEqual(r['surplus'],r['shocked_assets']-r['shocked_liabilities'],places=8)
            if r['strategy']=='duration_match':self.assertAlmostEqual(r['asset_duration'],r['liability_duration'],places=10)
            if r['strategy']=='cashflow_match':self.assertAlmostEqual(r['surplus'],0,places=9)
            self.assertEqual(r['parallel_second_surplus'] is None,r['shock']=='twist')
    def test_sources_versions_boundaries_and_privacy(self):
        text=(C/'study/sources.md').read_text(encoding='utf-8');self.assertIn('2026-12-04',text);self.assertIn('newyorkfed',text);self.assertIn('ecb.europa.eu',text);self.assertIn('全文開啟受限',text)
        s=json.loads((C/'examples/verification/summary.json').read_text(encoding='utf-8'));self.assertIn('Instantaneous time-zero',s['policy']);self.assertIn('recovery deferred to maturity',s['limitations']);self.assertIn('no observed market data',s['provenance'])
        js=(C/'assets/overview.js').read_text(encoding='utf-8')+(C/'assets/rates-models.js').read_text(encoding='utf-8');self.assertNotRegex(js,r'\bfetch\s*\(|XMLHttpRequest|localStorage|sendBeacon|WebSocket')
    def test_archives_source_parity_links_and_private_exclusions(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['rates_core.py','bondbench.py','run_examples.py','test_rates.py','requirements.txt','VERIFICATION.md','DATA_DICTIONARY.md','verification/manifest.json']:self.assertIn('examples/'+name,names)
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
