/* Exercise the local reader, calculator boundaries and the archived forecast viewer. */
import {readFile} from 'node:fs/promises';
import assert from 'node:assert/strict';
import {parseHTML,Event,HTMLElement} from '../.qa/vendor/linkedom.mjs';
import katex from '../.qa/vendor/katex.mjs';

const root=new URL('../',import.meta.url);
const slug='financial-econometrics';
const {window,document}=parseHTML(await readFile(new URL(`${slug}/index.html`,root),'utf8'));
const q=selector=>document.querySelector(selector);
const location={hash:''};
const oldKey='learning-notes:time-series:v1';
const storage=new Map([[oldKey,'{"notes":{"001-scope":"原有筆記"}}']]);
const startState=storage.get(oldKey);
HTMLElement.prototype.focus=function(){};
HTMLElement.prototype.scrollIntoView=function(){};
window.scrollTo=()=>{};
q('#search-dialog').showModal=function(){this.open=true;};
q('#search-dialog').close=function(){this.open=false;};
window.katex={render:(tex,el,options)=>{el.innerHTML=katex.renderToString(tex,options);}};
Object.assign(globalThis,{window,document,location,requestAnimationFrame:fn=>fn(),localStorage:{
  getItem:key=>storage.get(key)??null,setItem:(key,value)=>storage.set(key,value),
}});
for (const file of ['assets/math.js',`${slug}/assets/course-data.js`,`${slug}/assets/riskbench-data.js`,`${slug}/assets/overview.js`,'assets/reader.js']) {
  await import(new URL(file,root).href);
}

function navigate(id) {
  location.hash='#'+id;
  window.dispatchEvent(new Event('hashchange'));
}
function input(id,value) {
  const field=q('#risk-'+id);
  if (field.tagName==='SELECT') {
    for (const option of field.querySelectorAll('option')) {
      if(String(option.value)===String(value)) option.setAttribute('selected','');
      else option.removeAttribute('selected');
    }
  } else field.value=String(value);
  field.dispatchEvent(new Event('input',{bubbles:true}));
}
const result=id=>Number(q(`[data-lab="${id}"] .risk-result strong`).getAttribute('data-value'));
assert.equal(document.querySelectorAll('.chapter-link').length,48);
assert.equal(document.querySelectorAll('.risk-lab').length,6);
for (const a of document.querySelectorAll('.risk-hero a[href^="#"],.module-row')) {
  const id=a.getAttribute('href').slice(1);
  assert.ok(id.startsWith('overview/')||window.COURSE.lessons.some(l=>l.id===id),id);
}
assert.equal(result('tail'),3);
const tailResults=q('[data-lab="tail"]').querySelectorAll('.risk-result strong');
assert.ok(Math.abs(Number(tailResults[1].getAttribute('data-value'))-11.5/1.5)<1e-10);
assert.equal(result('credit'),8);
input('correlation-coef',-1);
assert.equal(result('correlation'),0);
assert.ok(Math.abs(result('stress')-22.48125)<1e-10);
for(const [model,d] of Object.entries(window.RISKBENCH.summary.diagnostics)) {
  input('archive-model',model);
  assert.equal(result('archive'),d.hits);
  for (const windowKey of ['all','first','second']) {
    input('archive-window',windowKey);
    assert.ok(q('[data-lab="archive"] svg').querySelector('desc'));
    assert.doesNotMatch(q('[data-lab="archive"] .risk-output').innerHTML,/NaN|Infinity|undefined/);
  }
}
for (const control of document.querySelectorAll('.risk-controls [type="range"]')) {
  for (const endpoint of ['min','max']) {
    input(control.id.slice(5),control.getAttribute(endpoint));
    assert.doesNotMatch(control.closest('[data-lab]').querySelector('.risk-output').textContent,/NaN|Infinity|undefined/);
  }
}
assert.equal(storage.size,1,'Calculator inputs should remain in the page');
let formulas=0;
const figures=new Set();
for(const lesson of window.COURSE.lessons) {
  navigate(lesson.id);
  assert.equal(q('.lesson-header h1').textContent,lesson.title);
  figures.add(q('.risk-figure img').getAttribute('src'));
  for(const node of document.querySelectorAll('.lesson-content [data-tex]')) {
    assert.ok(node.querySelector('.katex'));
    katex.renderToString(node.getAttribute('data-tex'),{throwOnError:true});
    formulas++;
  }
}
assert.equal(figures.size,16);
assert.ok(formulas>=100);
navigate('001-scope');
q('#complete-lesson').click();
assert.equal(q('#progress-count').textContent,'1 / 48');
q('#lesson-notes').value='只用預測時可見資料';
q('#lesson-notes').dispatchEvent(new Event('input'));
navigate('048-sources');
navigate('001-scope');
assert.equal(q('#lesson-notes').value,'只用預測時可見資料');
assert.equal(storage.get(oldKey),startState);
q('#open-search').click();
q('#search-input').value='GARCH';
q('#search-input').dispatchEvent(new Event('input'));
assert.ok(q('.search-result'));
q('#close-search').click();
navigate('overview');
assert.equal(document.querySelectorAll('.risk-lab').length,6);
export const report={slug,units:48,figures:figures.size,formulas,panels:6,archiveModels:4,reader:'search, notes, progress and overview passed'};
