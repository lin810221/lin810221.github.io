import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {parseHTML, Event, HTMLElement} from '../.qa/vendor/linkedom.mjs';
import katex from '../.qa/vendor/katex.mjs';

const root = new URL('../', import.meta.url);
const slug = 'power-electronics';
const {window, document} = parseHTML(await readFile(new URL(`${slug}/index.html`, root), 'utf8'));
const q = selector => document.querySelector(selector);
const location = {hash: ''};
const key = `learning-notes:${slug}:v1`;
const priorKey = 'learning-notes:embedded-systems:v1';
const priorNotes = '{"notes":{"001-architecture":"維持嵌入式課的筆記"}}';
const storage = new Map([[priorKey, priorNotes]]);
HTMLElement.prototype.focus = function () {};
HTMLElement.prototype.scrollIntoView = function () {};
window.scrollTo = () => {};
window.katex = {render: (tex, target, options) => {target.innerHTML = katex.renderToString(tex, options);}};
q('#search-dialog').showModal = function () {this.open = true;};
q('#search-dialog').close = function () {this.open = false;};
Object.assign(globalThis, {window, document, location, requestAnimationFrame: callback => callback(),
  localStorage: {getItem: name => storage.get(name) ?? null, setItem: (name, value) => storage.set(name, value)},
});
for (const path of ['assets/math.js', `${slug}/assets/course-data.js`, `${slug}/assets/buck-data.js`, `${slug}/assets/overview.js`, 'assets/reader.js']) {
  await import(new URL(path, root).href);
}

function navigate(id) {
  location.hash = '#' + id;
  window.dispatchEvent(new Event('hashchange'));
}
function choose(id, value) {
  const select = q('#power-' + id);
  Object.defineProperty(select, 'value', {value: String(value), configurable: true});
  select.dispatchEvent(new Event('change'));
}

assert.equal(window.BUCK_DESIGN.length,36);
assert.equal(document.querySelectorAll('.power-roadmap a').length,12);
assert.match(q('#power-mode').textContent,/0\.806 A/);
assert.match(q('#power-outcome').textContent,/符合/);
assert.equal(document.querySelectorAll('.power-wave polyline').length,2);
assert.equal(document.querySelectorAll('#power-losses meter').length,5);
choose('vin', 15);
choose('l', 10);
choose('current', 0.3);
assert.match(q('#power-mode').textContent,/CCM 假設失效/);
assert.equal(q('.power-wave'), null);
assert.equal(q('#power-losses').textContent, '');
choose('current', 1);
assert.match(q('#power-checks tr').textContent,/超過/);
choose('l', 15);
choose('c', 22);
assert.match(q('#power-checks tr:last-child').textContent,/260\.145 mV.*超過/);

const catalog = window.COURSE;
const figures = new Set();
let formulas = 0;
for (const lesson of catalog.lessons) {
  navigate(lesson.id);
  const figure = q('.lesson-content img');
  assert.ok(figure?.alt, lesson.id);
  figures.add(figure.getAttribute('src'));
  formulas += document.querySelectorAll('.lesson-content .katex-display').length;
}
assert.equal(figures.size, 12);
assert.ok(formulas >= 20);
q('#open-search').click();
q('#search-input').value = '伏秒';
q('#search-input').dispatchEvent(new Event('input'));
assert.ok(q('.search-result'));
q('#close-search').click();
navigate('005-buck-ccm');
q('#lesson-notes').value = '高側期間的電感電壓為正。';
q('#lesson-notes').dispatchEvent(new Event('input'));
q('#complete-lesson').click();
navigate('overview');
assert.ok(q('.power-wave'));
navigate('005-buck-ccm');
assert.equal(q('#lesson-notes').value, '高側期間的電感電壓為正。');
assert.ok(JSON.parse(storage.get(key)).completed.includes('005-buck-ccm'));
assert.equal(storage.get(priorKey), priorNotes);
export const report = {slug,units:catalog.lessons.length,figures:figures.size,formulas,labCorners:window.BUCK_DESIGN.length};
