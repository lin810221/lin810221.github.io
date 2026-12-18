import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {parseHTML, Event, HTMLElement} from '../.qa/vendor/linkedom.mjs';
import katex from '../.qa/vendor/katex.mjs';

const root = new URL('../', import.meta.url);
const slug = 'embedded-systems';
const {window, document} = parseHTML(await readFile(new URL(`${slug}/index.html`, root), 'utf8'));
const q = selector => document.querySelector(selector);
const location = {hash: ''};
const key = `learning-notes:${slug}:v1`;
const earlierKey = 'learning-notes:digital-logic:v1';
const earlierNotes = '{"notes":{"001-scope":"早期數位邏輯筆記"}}';
const storage = new Map([[earlierKey, earlierNotes]]);
HTMLElement.prototype.focus = function () {};
HTMLElement.prototype.scrollIntoView = function () {};
window.scrollTo = () => {};
window.katex = {render: (tex, target, options) => {target.innerHTML = katex.renderToString(tex, options);}};
q('#search-dialog').showModal = function () {this.open = true;};
q('#search-dialog').close = function () {this.open = false;};
Object.assign(globalThis, {window, document, location, requestAnimationFrame: callback => callback(),
  localStorage: {getItem: name => storage.get(name) ?? null, setItem: (name, value) => storage.set(name, value)},
});
for (const path of ['assets/math.js', `${slug}/assets/course-data.js`, `${slug}/assets/overview.js`, 'assets/reader.js']) {
  await import(new URL(path, root).href);
}

function navigate(id) {
  location.hash = '#' + id;
  window.dispatchEvent(new Event('hashchange'));
}

function choose(selector, value, event = 'change') {
  const control = q(selector);
  Object.defineProperty(control, 'value', {value: String(value), configurable: true});
  control.dispatchEvent(new Event(event));
}

assert.equal(document.querySelectorAll('.embedded-module').length, 12);
assert.match(q('#debounce-status').textContent, /29 毫秒/);
choose('#debounce-ms', 5);
assert.match(q('#debounce-status').textContent, /14 毫秒/);
assert.match(q('#timing-status').textContent, /跳過 2 個/);
choose('#loop-resume', 315);
assert.match(q('#timing-status').textContent, /跳過 0 個/);
assert.match(q('#adc-result').textContent, /2048／4095/);
choose('#adc-bits', 2);
choose('#adc-voltage', 3300, 'input');
assert.match(q('#adc-result').textContent, /輸出碼 3／3/);

const catalog = window.COURSE;
const figures = new Set();
let formulaCount = 0;
for (const lesson of catalog.lessons) {
  navigate(lesson.id);
  const figure = q('.lesson-content img');
  assert.ok(figure?.alt, lesson.id);
  figures.add(figure.getAttribute('src'));
  formulaCount += document.querySelectorAll('.lesson-content .katex-display').length;
}
assert.equal(figures.size, 12);
assert.ok(formulaCount >= 10);
q('#open-search').click();
q('#search-input').value = 'PWM';
q('#search-input').dispatchEvent(new Event('input'));
assert.ok(q('.search-result'));
q('#close-search').click();
navigate('011-debounce');
q('#lesson-notes').value = '確認時間為 29 毫秒。';
q('#lesson-notes').dispatchEvent(new Event('input'));
q('#complete-lesson').click();
navigate('overview');
assert.match(q('#debounce-status').textContent, /29 毫秒/);
navigate('011-debounce');
assert.equal(q('#lesson-notes').value, '確認時間為 29 毫秒。');
assert.equal(q('#progress-count').textContent, '1 / 36');
assert.ok(JSON.parse(storage.get(key)).completed.includes('011-debounce'));
assert.equal(storage.get(earlierKey), earlierNotes);

export const report = {slug, units: catalog.lessons.length, figures: figures.size, formulaCount, labs: 3};
