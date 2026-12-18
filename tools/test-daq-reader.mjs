import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {parseHTML, Event, HTMLElement} from '../.qa/vendor/linkedom.mjs';
import katex from '../.qa/vendor/katex.mjs';

const root = new URL('../', import.meta.url);
const slug = 'measurement-daq';
const {window, document} = parseHTML(await readFile(new URL(`${slug}/index.html`, root), 'utf8'));
const q = selector => document.querySelector(selector);
const location = {hash: ''};
const key = `learning-notes:${slug}:v1`;
const priorKey = 'learning-notes:power-electronics:v1';
const priorNotes = '{"notes":{"005-buck-ccm":"保留電力電子筆記"}}';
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
for (const path of ['assets/math.js', `${slug}/assets/course-data.js`, `${slug}/assets/measurement-data.js`, `${slug}/assets/overview.js`, 'assets/reader.js']) {
  await import(new URL(path, root).href);
}

function navigate(id) {
  location.hash = '#' + id;
  window.dispatchEvent(new Event('hashchange'));
}
function choose(id, value) {
  const select = q('#daq-' + id);
  Object.defineProperty(select, 'value', {value: String(value), configurable: true});
  select.dispatchEvent(new Event('change'));
}

assert.equal(document.querySelectorAll('.daq-roadmap a').length, 12);
assert.match(q('#daq-alias-status').textContent, /與 3 Hz/);
assert.equal(document.querySelectorAll('.daq-wave circle').length, 11);
choose('rate', 20);
assert.match(q('#daq-alias-status').textContent, /與 7 Hz/);
assert.equal(document.querySelectorAll('.daq-wave circle').length, 21);
assert.equal(document.querySelectorAll('#daq-validation tr').length, 3);
assert.match(q('#daq-report-status').textContent, /區間內/);
choose('case', 'drift');
assert.match(q('#daq-report-status').textContent, /超出示範區間/);
assert.match(q('#daq-report').textContent, /25\.512/);
choose('case', 'gaps');
assert.match(q('#daq-report-status').textContent, /品質需複驗/);
assert.match(q('#daq-report').textContent, /18 \/ 20/);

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
assert.ok(formulas >= 17);
q('#open-search').click();
q('#search-input').value = 'Pt100';
q('#search-input').dispatchEvent(new Event('input'));
assert.ok(q('.search-result'));
q('#close-search').click();
navigate('023-pt100-project');
q('#lesson-notes').value = '先校準到電阻，再反解溫度。';
q('#lesson-notes').dispatchEvent(new Event('input'));
q('#complete-lesson').click();
navigate('overview');
assert.ok(q('.daq-wave'));
navigate('023-pt100-project');
assert.equal(q('#lesson-notes').value, '先校準到電阻，再反解溫度。');
assert.ok(JSON.parse(storage.get(key)).completed.includes('023-pt100-project'));
assert.equal(storage.get(priorKey), priorNotes);
export const report = {slug, units:catalog.lessons.length, figures:figures.size, formulas, labScenarios:3};
