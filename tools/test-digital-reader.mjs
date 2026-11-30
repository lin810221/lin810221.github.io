/* Whole generated reader and live labs in isolated DOM; not browser visual QA. */
import {readFile} from 'node:fs/promises';
import assert from 'node:assert/strict';
import {parseHTML,Event,HTMLElement} from '../.qa/vendor/linkedom.mjs';
import {parse} from '../.qa/vendor/acorn.mjs';
import katex from '../.qa/vendor/katex.mjs';
const root=new URL('../',import.meta.url),read=f=>readFile(new URL(f,root),'utf8');
for(const f of ['logic-models','project-evidence','overview','course-data'])parse(await read(`digital-logic/assets/${f}.js`),{ecmaVersion:'latest'});
const {window,document}=parseHTML(await read('digital-logic/index.html'));
const old=JSON.stringify({completed:['001-scope'],notes:{'001-scope':'保留類比課筆記'}}),storage=new Map([['learning-notes:analog-electronics:v1',old]]),location={hash:''},q=s=>document.querySelector(s);
HTMLElement.prototype.focus=function(){};HTMLElement.prototype.scrollIntoView=function(){};
Object.defineProperty(HTMLElement.prototype,'checked',{configurable:true,get(){return this.hasAttribute('checked');},set(v){v?this.setAttribute('checked',''):this.removeAttribute('checked');}});
window.scrollTo=()=>{};window.print=()=>{};q('#search-dialog').showModal=function(){this.open=true;};q('#search-dialog').close=function(){this.open=false;};
window.katex={render:(tex,el,options)=>{el.innerHTML=katex.renderToString(tex,options);}};
Object.assign(globalThis,{window,document,location,requestAnimationFrame:fn=>fn(),localStorage:{getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)}});
for(const f of ['assets/math.js','digital-logic/assets/course-data.js','digital-logic/assets/logic-models.js','digital-logic/assets/project-evidence.js','digital-logic/assets/overview.js','assets/reader.js'])await import(new URL(f,root).href);
const m=window.DigitalLogic,navigate=id=>{location.hash='#'+id;window.dispatchEvent(new Event('hashchange'));};
function input(id,value){const el=q('#dl-'+id);assert.ok(el,id);if(el.tagName==='SELECT'){for(const o of el.querySelectorAll('option'))String(o.value)===String(value)?o.setAttribute('selected',''):o.removeAttribute('selected');}else if(el.getAttribute('type')==='checkbox')el.checked=value;else el.value=String(value);el.dispatchEvent(new Event('input',{bubbles:true}));}
const output=id=>q('#dl-'+id+'-output').textContent,click=id=>q('#dl-'+id).click(),shownBits=id=>q(`#dl-${id}-output .dl-bits`).getAttribute('aria-label');
assert.equal(document.querySelectorAll('.chapter-link').length,80);assert.equal(document.querySelectorAll('.module-row').length,16);assert.equal(document.querySelectorAll('.dl-lab').length,18);assert.equal(document.querySelectorAll('.dl-atlas img').length,51);assert.equal(document.querySelectorAll('.dl-error').length,0);
for(const el of document.querySelectorAll('.dl-controls input,.dl-controls select'))assert.ok(q(`label[for="${el.id}"]`));
input('numbers-n',255);assert.ok(output('numbers').includes('-1'));input('add-a',15);input('add-b',1);assert.equal(shownBits('add'),'0000');
input('gates-gate','mux');input('gates-a','1');input('gates-b','1');input('gates-s','X');assert.ok(output('gates').includes('mux'));assert.equal(m.mux('X','1','1'),'1');
input('demorgan-a',1);input('demorgan-b',1);assert.ok(output('demorgan').includes('是'));
click('kmap-cell-1');assert.ok(output('kmap').includes('1'));assert.equal(document.querySelectorAll('.dl-kmap button').length,8);
input('mux-data',10);input('mux-s',1);assert.ok(output('mux').includes('D1'));
input('alu-a',8);input('alu-b',1);input('alu-op',1);assert.equal(m.alu(8,1,1).overflow,1);
input('storage-d',1);input('storage-en',true);assert.ok(output('storage').includes('X'));click('storage-reset');assert.ok(!output('storage').includes('X'));click('storage-tick');assert.ok(output('storage').includes('1'));
click('counter-tick');assert.equal(shownBits('counter'),'0001');input('counter-en',false);click('counter-tick');assert.equal(shownBits('counter'),'0001');input('counter-mod',3);assert.equal(shownBits('counter'),'0000');
input('setup-period',20);assert.ok(output('setup').includes('12.10'));input('hold-comb',1);assert.ok(output('hold').includes('0.50'));
input('detector-bits','1011011');assert.equal(q('#dl-detector-hits').textContent,'4、7');input('detector-bits','10X1');assert.ok(q('#dl-detector-output .dl-error'));input('detector-bits','1011');assert.equal(q('#dl-detector-hits').textContent,'4');
input('pulse-width',9);assert.ok(output('pulse').includes('1'));assert.equal(m.pulse(2,2).observed,0);assert.equal(m.pulse(2,9).observed,1);assert.equal(m.pulse(0,8).boundaries,2);
click('elastic-tick');input('elastic-data',8);click('elastic-tick');assert.ok(output('elastic').includes('7'));input('elastic-ready',true);click('elastic-tick');assert.ok(output('elastic').includes('8'));click('elastic-reset');
for(let i=0;i<4;i++){input('fifo-data',i+1);click('fifo-tick');}input('fifo-pop',true);input('fifo-data',9);click('fifo-tick');assert.ok(output('fifo').includes('2 → 3 → 4 → 9'));click('fifo-reset');assert.ok(output('fifo').includes('空'));
input('lfsr-seed',7);assert.equal(m.lfsr(7).length,15);input('gcd-a',0);input('gcd-b',27);assert.ok(output('gcd').includes('27'));assert.equal(m.gcd(0,27).at(-1).result,27);
input('recorded-pair',3);click('recorded-next');assert.ok(output('recorded').includes('255'));assert.ok(output('recorded').includes('Icarus'));assert.equal(q('#dl-recorded-edge').value,'1');
let equations=0;const visuals=new Set();
for(const lesson of window.COURSE.lessons){navigate(lesson.id);assert.equal(q('.lesson-header h1').textContent,lesson.title);assert.ok(q('.dl-task'));visuals.add(q('.dl-figure img').getAttribute('src'));assert.equal(document.querySelectorAll('.chapter-link[aria-current="page"]').length,1);for(const a of document.querySelectorAll('.toc-links a'))assert.ok(document.getElementById(a.getAttribute('href').split('/')[1]));const {document:d}=parseHTML(`<!doctype html><html><body>${lesson.html}</body></html>`);for(const el of d.querySelectorAll('.math-source,.math-block')){assert.ok(el.querySelector('.katex'));katex.renderToString(el.getAttribute('data-tex'),{throwOnError:true});equations++;}}
assert.equal(visuals.size,51);assert.ok(equations>=100);
navigate('001-scope');q('#complete-lesson').click();assert.equal(q('#progress-count').textContent,'1 / 80');q('#lesson-notes').value='先定功能、狀態與取樣邊緣。';q('#lesson-notes').dispatchEvent(new Event('input'));navigate('076-logicbench-spec');navigate('001-scope');assert.equal(q('#lesson-notes').value,'先定功能、狀態與取樣邊緣。');assert.equal(storage.get('learning-notes:analog-electronics:v1'),old);
q('#open-search').click();for(const term of ['setup','hold','CDC','二補數','8697','303']){q('#search-input').value=term;q('#search-input').dispatchEvent(new Event('input'));assert.ok(document.querySelectorAll('.search-result').length,term);}q('#close-search').click();q('#menu-toggle').click();assert.equal(q('#menu-toggle').getAttribute('aria-expanded'),'true');q('#sidebar-shade').click();assert.equal(q('#menu-toggle').getAttribute('aria-expanded'),'false');
navigate('overview');assert.equal(document.querySelectorAll('.dl-error').length,0);assert.equal(shownBits('counter'),'0000');const ids=[...document.querySelectorAll('[id]')].map(el=>el.id);assert.equal(new Set(ids).size,ids.length);
for(const el of document.querySelectorAll('.dl-lab .math-block'))assert.ok(el.querySelector('.katex'));for(const el of document.querySelectorAll('.dl-lab svg.dl-wave,.dl-lab svg.dl-slacks')){assert.equal(el.getAttribute('role'),'img');assert.ok(el.querySelector('title'));assert.ok(!/NaN|Infinity/.test(el.innerHTML));}
for(const [fn,args] of [[m.add,[16,0]],[m.sub,[-1,0]],[m.alu,[1,1,8]],[m.decode,[256,8]],[m.kmap,[1,1]],[m.lfsr,[0]],[m.gcd,[256,1]],[m.detector,['X']],[m.pulse,[8,1]],[m.integer,[true,0,1]],[m.gate,['and',0,'1']],[m.timing,[{skew:NaN}]]])assert.throws(()=>fn(...args),RangeError);
for(const record of window.DIGITAL_EVIDENCE)assert.deepEqual(m.gcd(record.a,record.b),record.rows);
// Cross-language fixtures are generated from the independent Python reference.
const fixtures=JSON.parse(await read('.qa/digital-reference-vectors.json'));
for(const [a,b,c,r]of fixtures.add)assert.deepEqual(m.add(a,b,c),r);for(const [a,b,r]of fixtures.sub)assert.deepEqual(m.sub(a,b),r);for(const [a,b,op,r]of fixtures.alu)assert.deepEqual(m.alu(a,b,op),r);for(const [op,a,b,r]of fixtures.gates)assert.equal(m.gate(op,a,b),r);for(const [mask,expected]of fixtures.kmap){const actual=m.kmap(mask);assert.equal(actual.length,expected.length);assert.equal(actual.join('').replaceAll('-','').length,expected.join('').replaceAll('-','').length);for(let n=0;n<8;n++)assert.equal(actual.some(p=>[...p].every((c,i)=>c==='-'||Number(c)===((n>>(2-i))&1))),Boolean(mask>>n&1));}
export const report={slug:'digital-logic',modules:16,units:80,figures:51,equations,labs:'18 interactive mechanisms with stepped storage/FIFO/handshake and recorded HDL PASS',models:'bounded properties and six actual HDL traces PASS',reader:'math/search/progress/notes/downloads/menu/remount PASS',isolation:'analog notes preserved',limit:'DOM and SVG preview; actual browser unavailable'};
