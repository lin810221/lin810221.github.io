"""Derivative local math definitions, executed ledgers and portable resources."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import ast,csv,hashlib,json,posixpath,re,unittest
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];C=R/'derivatives'
class DerivativeMaterialsTests(unittest.TestCase):
    def test_local_definitions_original_units_and_encoding(self):
        c=json.loads((C/'course.json').read_text(encoding='utf-8'));self.assertEqual((len(c['groups']),len(c['lessons']),len(c['visuals'])),(20,80,60));self.assertEqual(len({v['visual'] for v in c['lessons']}),60);self.assertEqual(len({v['visualTask'] for v in c['lessons']}),80)
        for v in c['lessons']:
            s=(C/'chapters'/f"{v['id']}.md").read_text(encoding='utf-8');self.assertGreater(len(s),1000);self.assertIn(v['visualTask'],s);self.assertGreaterEqual(s.count('\n## '),4);self.assertNotRegex(s,r'\?{2,}|\ufffd|[\x00-\x08\x0b\x0c\x0e-\x1f]')
        topics=json.loads((R/'tools/math-topic-coverage.json').read_text(encoding='utf-8'))['courses']['derivatives']['formulaSections']
        for ident in ['006-carry','007-forward-value','010-margin','012-minimum-variance','013-call-put','014-option-profit','015-bounds','016-parity','021-replication','022-risk-neutral','023-binomial-tree','024-american','026-bsm-price','028-degeneracy','029-delta','030-gamma','031-vega','032-theta-rho','033-implied-vol','037-self-financing','038-discrete-hedge','041-swap-legs','042-swap-value','043-rate-options','046-pde','047-monte-carlo','050-var','051-es','052-parametric','057-exposure','058-netting','059-cva','062-margin-liquidity']:self.assertIn(ident,topics)
    def test_accessible_original_figures_and_cover(self):
        self.assertEqual(len(list((C/'assets/figures').glob('*.svg'))),60)
        for p in (C/'assets/figures').glob('*.svg'):
            root=ET.fromstring(p.read_text(encoding='utf-8'));self.assertEqual(root.attrib['viewBox'],'0 0 960 550');self.assertEqual(root.attrib['role'],'img');self.assertTrue(root.attrib['aria-labelledby']);self.assertTrue(root.find('{http://www.w3.org/2000/svg}title').text);self.assertTrue(root.find('{http://www.w3.org/2000/svg}desc').text)
        self.assertEqual(ET.fromstring((R/'assets/course-icons/derivatives.svg').read_text(encoding='utf-8')).attrib['viewBox'],'0 0 260 180')
    def test_executed_hashes_ledger_and_margin_identities(self):
        p=C/'examples/verification';s=json.loads((p/'summary.json').read_text(encoding='utf-8'));self.assertIn('synthetic',s['provenance']);self.assertEqual(s['python'],'3.15.2');self.assertEqual(len(s['results']),24)
        for name,h in s['source_sha256'].items():self.assertEqual(hashlib.sha256((C/'examples'/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest(),h)
        manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'));self.assertEqual(len(manifest),11)
        for name,h in manifest.items():self.assertEqual(hashlib.sha256((p/name).read_bytes()).hexdigest(),h)
        for name,count in s['csv_rows'].items():
            with (p/(name+'.csv')).open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f));self.assertEqual(len(rows),count)
            if name=='ledger':
                self.assertEqual(count,288)
                for r in rows:
                    self.assertAlmostEqual(float(r['wealth']),float(r['cash'])+float(r['shares'])*float(r['spot'])-float(r['liability']),places=9);self.assertAlmostEqual(float(r['identity_residual']),0,places=9)
                    if r['step']=='12':self.assertEqual(float(r['shares']),0);self.assertEqual(float(r['liability']),0)
            if name=='margin':
                self.assertEqual(count,36)
                for r in rows:self.assertAlmostEqual(float(r['identity_residual']),0,places=9);self.assertAlmostEqual(float(r['requested']),float(r['paid'])+float(r['unmet']),places=9)
            if name=='var_es':
                r=next(v for v in rows if v['sample']=='mixed' and v['alpha']=='0.75');self.assertEqual(float(r['var']),10);self.assertEqual(float(r['es']),34)
                self.assertTrue(all(float(v['es'])<0 for v in rows if v['sample']=='all_gains'))
        for r in s['results']:self.assertAlmostEqual(r['initial_wealth'],-r['initial_fee']);self.assertGreaterEqual(r['max_assumed_borrowing'],0)
    def test_sources_versions_model_boundaries_and_privacy(self):
        text=(C/'study/sources.md').read_text(encoding='utf-8');self.assertIn('2026-12-04',text);self.assertIn('June 2024',text);self.assertIn('taifex.com.tw',text);self.assertIn('ocw.mit.edu',text)
        s=json.loads((C/'examples/verification/summary.json').read_text(encoding='utf-8'));self.assertIn('Negative cash is assumed borrowing',s['policy']);self.assertIn('no option margin',s['limitations']);self.assertIn('no observed market data',s['provenance'])
        js=(C/'assets/overview.js').read_text(encoding='utf-8')+(C/'assets/derivative-models.js').read_text(encoding='utf-8');self.assertNotRegex(js,r'\bfetch\s*\(|XMLHttpRequest|localStorage|sendBeacon|WebSocket')
    def test_archives_source_parity_links_and_exclusions(self):
        with ZipFile(C/'examples.zip') as z:
            self.assertIsNone(z.testzip());names=set(z.namelist())
            for name in ['derivative_core.py','hedgebench.py','run_examples.py','test_derivatives.py','requirements.txt','VERIFICATION.md','DATA_DICTIONARY.md','verification/manifest.json']:self.assertIn('examples/'+name,names)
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
