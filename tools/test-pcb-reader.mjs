import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {parseHTML, Event, HTMLElement} from '../.qa/vendor/linkedom.mjs';
import katex from '../.qa/vendor/katex.mjs';

const root = new URL('../', import.meta.url);
const slug = 'pcb-si-pi';
const {window, document} = parseHTML(await readFile(new URL(`${slug}/index.html`, root), 'utf8'));
const q = selector => document.querySelector(selector);
const location = {hash: ''};
const key = `learning-notes:${slug}:v1`;
const priorKey = 'learning-notes:measurement-daq:v1';
const priorNotes = '{"notes":{"023-pt100-project":"保留量測鏈筆記"}}';
const storage = new Map([[priorKey, priorNotes]]);
HTMLElement.prototype.focus = function () {};
HTMLElement.prototype.scrollIntoView = function () {};
window.scrollTo = () => {};
window.katex = {render: (tex, target, options) => {target.innerHTML = katex.renderToString(tex, options);}};
q('#search-dialog').showModal = function () {this.open = true;};
q('#search-dialog').close = function () {this.open = false;};
Object.assign(globalThis, {
  window, document, location, requestAnimationFrame: callback => callback(),
  localStorage: {getItem: name => storage.get(name) ?? null, setItem: (name, value) => storage.set(name, value)},
});
for (const path of ['assets/math.js', `${slug}/assets/course-data.js`, `${slug}/assets/board-data.js`, `${slug}/assets/overview.js`, 'assets/reader.js']) {
  await import(new URL(path, root).href);
}

function navigate(id) {
  location.hash = '#' + id;
  window.dispatchEvent(new Event('hashchange'));
}
function choose(id, value) {
  const select = q('#pcb-' + id);
  Object.defineProperty(select, 'value', {value: String(value), configurable: true});
  select.dispatchEvent(new Event('change'));
}

assert.equal(document.querySelectorAll('.pcb-roadmap a').length, 12);
assert.match(q('#pcb-si-status').textContent, /1\.091 ns.*1\.667 V/);
assert.ok(q('#pcb-si-chart svg path[stroke="#92dfc8"]'));
choose('source', 50);
assert.match(q('#pcb-si-status').textContent, /升至 1 V/);
choose('length', 60);
assert.match(q('#pcb-si-status').textContent, /0\.364 ns/);
choose('load', 50);
assert.match(q('#pcb-si-status').textContent, /升至 0\.5 V.*終值 0\.5 V/);
assert.match(q('#pcb-pdn-status').textContent, /686\.828 mΩ.*超過/);
assert.equal(document.querySelectorAll('#pcb-pdn-chart polyline').length, 3);
choose('cap', 'damped');
assert.match(q('#pcb-pdn-status').textContent, /97\.111 mΩ.*符合/);
assert.match(q('#pcb-tdr-status').textContent, /0\.2.*0\.8 ns/);
choose('distance', 132);
choose('impedance', 30);
assert.match(q('#pcb-tdr-status').textContent, /-0\.25.*1\.6 ns/);
assert.match(q('#pcb-tdr-result').textContent, /132 mm/);
assert.match(q('#pcb-tdr-result').textContent, /30 Ω/);

const catalog = window.COURSE;
const figures = new Set();
let formulas = 0;
let inlineFormulas = 0;
assert.equal(catalog.lessons.length, 24);
for (const lesson of catalog.lessons) {
  navigate(lesson.id);
  const figure = q('.lesson-content img');
  assert.ok(figure?.alt, lesson.id);
  figures.add(figure.getAttribute('src'));
  formulas += document.querySelectorAll('.lesson-content .katex-display').length;
  inlineFormulas += document.querySelectorAll('.lesson-content :not(.katex-display) > .katex').length;
  assert.equal(q('.lesson-content .katex-error'), null, lesson.id);
}
assert.equal(figures.size, 12);
assert.ok(formulas >= 17);
assert.ok(inlineFormulas > 20);
q('#open-search').click();
q('#search-input').value = '反共振';
q('#search-input').dispatchEvent(new Event('input'));
assert.ok(q('.search-result'));
q('#close-search').click();
navigate('024-board-pi');
q('#lesson-notes').value = '重測板端阻抗與負載步階。';
q('#lesson-notes').dispatchEvent(new Event('input'));
q('#complete-lesson').click();
navigate('overview');
assert.ok(q('#pcb-si-chart svg'));
navigate('024-board-pi');
assert.equal(q('#lesson-notes').value, '重測板端阻抗與負載步階。');
assert.ok(JSON.parse(storage.get(key)).completed.includes('024-board-pi'));
assert.equal(storage.get(priorKey), priorNotes);
export const report = {slug, units: catalog.lessons.length, figures: figures.size, formulas, inlineFormulas, labs: 3};
