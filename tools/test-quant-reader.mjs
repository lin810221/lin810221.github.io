/* Regression for course navigation, timeline and the archived transaction viewer. */
import {readFile} from 'node:fs/promises';
import assert from 'node:assert/strict';
import {parseHTML,Event,HTMLElement} from '../.qa/vendor/linkedom.mjs';
import katex from '../.qa/vendor/katex.mjs';

const root=new URL('../',import.meta.url);
const slug='quant-backtesting';
const {window,document}=parseHTML(await readFile(new URL(`${slug}/index.html`,root),'utf8'));
const q=selector=>document.querySelector(selector);
const location={hash:''};
const oldKey='learning-notes:financial-econometrics:v1';
const oldState='{"notes":{"001-scope":"保留原課筆記"}}';
const storage=new Map([[oldKey,oldState]]);
HTMLElement.prototype.focus=function(){};
HTMLElement.prototype.scrollIntoView=function(){};
window.scrollTo=()=>{};
q('#search-dialog').showModal=function(){this.open=true;};
q('#search-dialog').close=function(){this.open=false;};
window.katex={render:(tex,el,options)=>{el.innerHTML=katex.renderToString(tex,options);}};
Object.assign(globalThis,{window,document,location,requestAnimationFrame:fn=>fn(),localStorage:{
  getItem:key=>storage.get(key)??null,setItem:(key,value)=>storage.set(key,value),
}});
for(const file of ['assets/math.js',`${slug}/assets/course-data.js`,`${slug}/assets/replay-data.js`,`${slug}/assets/overview.js`,'assets/reader.js']) {
  await import(new URL(file,root).href);
}

function navigate(id){
  location.hash='#'+id;
  window.dispatchEvent(new Event('hashchange'));
}
function input(id,value){
  const field=q('#quant-'+id);
  if(field.tagName==='SELECT'){
    for(const option of field.querySelectorAll('option')){
      if(String(option.value)===String(value))option.setAttribute('selected','');
      else option.removeAttribute('selected');
    }
  }else field.value=String(value);
  field.dispatchEvent(new Event('input',{bubbles:true}));
}
const panel=id=>q(`[data-lab="${id}"]`);
const result=id=>Number(panel(id).querySelector('.quant-result strong').getAttribute('data-value'));
assert.equal(document.querySelectorAll('.quant-lab').length,6);
assert.match(panel('asof').textContent,/尚無已發布/);
input('asof-cutoff',1);
assert.equal(result('asof'),100);
input('asof-cutoff',2);
assert.equal(result('asof'),108);
input('asof-cutoff',3);
assert.equal(result('asof'),105);
assert.equal(result('split'),20);
input('auction-quantity',100);input('auction-volume',1000);input('auction-cap',15);input('auction-cash',1000);
assert.equal(result('auction'),9);
input('auction-volume',0);
assert.equal(result('auction'),0);
assert.equal(result('drawdown'),-25);
for(const [scenario,metrics] of Object.entries(window.REPLAYBENCH.summary.models)){
  input('archive-model',scenario);
  input('archive-step',119);
  assert.equal(result('archive'),metrics.final_nav/100);
  input('archive-step',86);
  assert.match(panel('archive').textContent,/退市回收/);
}
input('walk-cutoff',100);
assert.match(panel('walk').textContent,/60 至 99/);
for(const field of document.querySelectorAll('.quant-controls [type="range"]')){
  for(const endpoint of ['min','max']){
    input(field.id.slice(6),field.getAttribute(endpoint));
    assert.doesNotMatch(field.closest('[data-lab]').querySelector('.quant-output').textContent,/NaN|Infinity|undefined/);
  }
}
assert.equal(storage.size,1);
let formulas=0;
const figures=new Set();
assert.equal(window.COURSE.lessons.length,42);
assert.equal(window.COURSE.groups.length,14);
for(const lesson of window.COURSE.lessons){
  navigate(lesson.id);
  assert.equal(q('.lesson-header h1').textContent,lesson.title);
  figures.add(q('.quant-figure img').getAttribute('src'));
  for(const node of document.querySelectorAll('.lesson-content [data-tex]')){
    assert.ok(node.querySelector('.katex'));
    katex.renderToString(node.getAttribute('data-tex'),{throwOnError:true});
    formulas++;
  }
}
assert.equal(figures.size,14);
assert.ok(formulas>=100);
navigate('001-scope');
q('#complete-lesson').click();
assert.equal(q('#progress-count').textContent,'1 / 42');
q('#lesson-notes').value='當日收盤，下一次拍賣成交。';
q('#lesson-notes').dispatchEvent(new Event('input'));
navigate('042-sources');navigate('001-scope');
assert.equal(q('#lesson-notes').value,'當日收盤，下一次拍賣成交。');
assert.equal(storage.get(oldKey),oldState);
q('#open-search').click();q('#search-input').value='滑價';q('#search-input').dispatchEvent(new Event('input'));
assert.ok(q('.search-result'));
q('#close-search').click();navigate('overview');
for(const a of document.querySelectorAll('.quant-hero a[href^="#"],.module-row')){
  const id=a.getAttribute('href').slice(1);
  assert.ok(id.startsWith('overview/')||window.COURSE.lessons.some(l=>l.id===id),id);
}
export const report={slug,units:42,figures:figures.size,formulas,panels:6,archives:4,reader:'search, notes, preview and progress passed'};
