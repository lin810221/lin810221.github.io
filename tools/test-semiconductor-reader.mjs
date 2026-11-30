/* Full generated reader + 18 labs + cross-language models. DOM, not browser QA. */
import {readFile} from 'node:fs/promises';
import assert from 'node:assert/strict';
import {parseHTML,Event,HTMLElement} from '../.qa/vendor/linkedom.mjs';
import {parse} from '../.qa/vendor/acorn.mjs';
import katex from '../.qa/vendor/katex.mjs';
const root=new URL('../',import.meta.url),read=f=>readFile(new URL(f,root),'utf8');
for(const f of ['device-models','project-evidence','overview','course-data'])parse(await read(`semiconductors/assets/${f}.js`),{ecmaVersion:'latest'});
const {window,document}=parseHTML(await read('semiconductors/index.html'));
const old=JSON.stringify({completed:['001-scope'],notes:{'001-scope':'保留數位邏輯課筆記'}}),storage=new Map([['learning-notes:digital-logic:v1',old]]),location={hash:''},q=s=>document.querySelector(s);
HTMLElement.prototype.focus=function(){};HTMLElement.prototype.scrollIntoView=function(){};
window.scrollTo=()=>{};window.print=()=>{};q('#search-dialog').showModal=function(){this.open=true;};q('#search-dialog').close=function(){this.open=false;};
window.katex={render:(tex,el,options)=>{el.innerHTML=katex.renderToString(tex,options);}};
Object.assign(globalThis,{window,document,location,requestAnimationFrame:fn=>fn(),localStorage:{getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)}});
for(const f of ['assets/math.js','semiconductors/assets/course-data.js','semiconductors/assets/device-models.js','semiconductors/assets/project-evidence.js','semiconductors/assets/overview.js','assets/reader.js'])await import(new URL(f,root).href);
const m=window.Semiconductor,navigate=id=>{location.hash='#'+id;window.dispatchEvent(new Event('hashchange'));};
const output=id=>q('#sc-'+id+'-output').textContent;
function input(id,v){const el=q('#sc-'+id);assert.ok(el,id);if(el.tagName==='SELECT'){for(const o of el.querySelectorAll('option'))String(o.value)===String(v)?o.setAttribute('selected',''):o.removeAttribute('selected');}else el.value=String(v);el.dispatchEvent(new Event('input',{bubbles:true}));}
const near=(a,b,label='')=>assert.ok(Number.isFinite(a)&&Math.abs(a-b)<=1e-11*Math.max(Math.abs(b),1e-12),`${label}: ${a} vs ${b}`);
assert.equal(document.querySelectorAll('.chapter-link').length,72);assert.equal(document.querySelectorAll('.module-row').length,18);assert.equal(document.querySelectorAll('.sc-lab').length,18);assert.equal(document.querySelectorAll('.sc-atlas img').length,54);assert.equal(document.querySelectorAll('.sc-error').length,0,[...document.querySelectorAll('.sc-error')].map(e=>e.closest('.sc-lab').dataset.lab+': '+e.textContent).join('; '));
for(const el of document.querySelectorAll('.sc-controls input,.sc-controls select'))assert.ok(q(`label[for="${el.id}"]`));
input('units-thickness',20);assert.ok(output('units').includes('0.000032044'));
input('photon-lambda',1000);assert.ok(output('photon').includes('1.2398'));
input('fermi-e',0);assert.ok(output('fermi').includes('0.5'));
input('doping-na',2);assert.ok(output('doping').includes('10,000,000,000'));
input('drift-field',-100);assert.ok(output('drift').includes('13.5'));
input('lifetime-tau',4);assert.ok(output('lifetime').includes('109.54'));
input('debye-logn',16);assert.ok(output('debye').includes('40.885'));
input('pn-v',-3);assert.ok(output('pn').includes('0.774'));
input('diode-eta',2);assert.ok(output('diode').includes('0.00015841'));
input('contact-area',.5);assert.ok(output('contact').includes('200'));
input('mos-tox',20);assert.ok(output('mos').includes('VSB固定0'));
input('mosfet-vds',2);assert.ok(output('mosfet').includes('0.32'));assert.ok(output('mosfet').includes('夾止飽和'));
input('subthreshold-m',1);assert.ok(output('subthreshold').includes('59.526'));
input('bjt-gamma',.99);assert.ok(output('bjt').includes('αF'));
input('thermal-i',20);assert.ok(output('thermal').includes('96'));
input('opto-lambda',850);assert.ok(output('opto').includes('0.54846'));
input('eot-inter',.5);assert.ok(output('eot').includes('1.475'));
input('recorded-grid',1025);assert.ok(output('recorded').includes('1025節點'));assert.ok(output('recorded').includes('Python 3.15.2'));
// All bounded control extremes must remain finite and preserve labels.
for(const el of document.querySelectorAll('.sc-controls input[type="range"]')){const value=el.value;for(const endpoint of ['min','max']){el.value=el.getAttribute(endpoint);el.dispatchEvent(new Event('input',{bubbles:true}));assert.equal(document.querySelectorAll('.sc-error').length,0,el.id);assert.ok(!/NaN|Infinity|undefined/.test(el.closest('.sc-lab').querySelector('.sc-output').innerHTML),el.id);}el.value=value;el.dispatchEvent(new Event('input',{bubbles:true}));}
let equations=0;const visuals=new Set();
for(const lesson of window.COURSE.lessons){navigate(lesson.id);assert.equal(q('.lesson-header h1').textContent,lesson.title);assert.ok(q('.sc-task'));visuals.add(q('.sc-figure img').getAttribute('src'));assert.equal(document.querySelectorAll('.chapter-link[aria-current="page"]').length,1);for(const a of document.querySelectorAll('.toc-links a'))assert.ok(document.getElementById(a.getAttribute('href').split('/')[1]));const {document:d}=parseHTML(`<!doctype html><html><body>${lesson.html}</body></html>`);for(const el of d.querySelectorAll('.math-source,.math-block')){assert.ok(el.querySelector('.katex'));katex.renderToString(el.getAttribute('data-tex'),{throwOnError:true});equations++;}}
assert.equal(visuals.size,54);assert.ok(equations>=490);
navigate('001-scope');q('#complete-lesson').click();assert.equal(q('#progress-count').textContent,'1 / 72');q('#lesson-notes').value='先定方向、單位與邊界。';q('#lesson-notes').dispatchEvent(new Event('input'));navigate('069-devicebench-spec');navigate('001-scope');assert.equal(q('#lesson-notes').value,'先定方向、單位與邊界。');assert.equal(storage.get('learning-notes:digital-logic:v1'),old);
q('#open-search').click();for(const term of ['Poisson','DIBL','MOS','準費米','本質濃度']){q('#search-input').value=term;q('#search-input').dispatchEvent(new Event('input'));assert.ok(document.querySelectorAll('.search-result').length,term);}q('#close-search').click();q('#menu-toggle').click();assert.equal(q('#menu-toggle').getAttribute('aria-expanded'),'true');q('#sidebar-shade').click();assert.equal(q('#menu-toggle').getAttribute('aria-expanded'),'false');
navigate('overview');assert.equal(document.querySelectorAll('.sc-error').length,0);const ids=[...document.querySelectorAll('[id]')].map(el=>el.id);assert.equal(new Set(ids).size,ids.length);
for(const el of document.querySelectorAll('.sc-lab .math-block'))assert.ok(el.querySelector('.katex'));for(const el of document.querySelectorAll('.sc-lab svg.sc-plot')){assert.equal(el.getAttribute('role'),'img');assert.ok(el.querySelector('title'));assert.ok(!/NaN|Infinity/.test(el.innerHTML));}
const v=JSON.parse(await read('.qa/semiconductor-reference-vectors.json'));
for(const [d,n,p] of v.neutrality){const r=m.neutrality(d);near(r.n,n);near(r.p,p);}
for(const [e,t,r] of v.fermi)near(m.fermi(e,t),r);
for(const [na,nd,bias,r] of v.pn){const a=m.pn(na,nd,bias);for(const key of ['vbi','width','xp','xn','emax','capacitance'])near(a[key],r[key],key);}
for(const [bias,eta,r] of v.diode)near(m.diode(bias,1e-8,eta),r);
for(const [na,tox,vsb,r] of v.mos){const a=m.threshold(na,tox,0,vsb);for(const key of ['phi','cox','gamma','threshold'])near(a[key],r[key],key);}
for(const [vg,na,tox,r] of v.surface){const a=m.surface(vg,na,tox);near(a.psi,r.psi,'surface psi');near(a.charge,r.charge,'surface charge');assert.ok(Math.abs(a.residual)<1e-12);}
for(const [gs,ds,r] of v.current)near(m.mosCurrent(gs,ds),r);
for(const [fn,args] of [[m.thermal,[0]],[m.pn,[0,1e22]],[m.pn,[1e22,1e23,2]],[m.surface,[Infinity]],[m.mosCurrent,[1,-1]],[m.charge,[100]],[m.neutrality,[NaN]]])assert.throws(()=>fn(...args));
for(const record of window.SEMICONDUCTOR_EVIDENCE.profiles){assert.equal(record.rows.length,record.nodes);for(const [,psi,n,p] of record.rows){assert.ok(Number.isFinite(psi));near(n*p,m.ni*m.ni);}}
export const report={slug:'semiconductors',modules:18,units:72,figures:54,equations,labs:'18 mechanisms and bounded extremes PASS',models:'Python-SI fixtures, exact limits and recorded Poisson replay PASS',reader:'math/search/progress/notes/menu/remount PASS',isolation:'digital logic notes preserved',limit:'DOM and SVG previews; no connected browser'};
