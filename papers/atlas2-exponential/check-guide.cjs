// Run the actual inline guide script against small in-memory controls.
// Tests event handlers and output values, without relying on a browser layout.
'use strict';
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const html = fs.readFileSync(__dirname + '/pruvodce.html', 'utf8');
const readNumber = s => Number(String(s).replace(/\s/g, '').replace(',', '.'));
const elements = new Map();
const answers = new Map();
const presets = [...html.matchAll(/data-d="(\d+)"/g)].map(([,d]) => ({
  dataset: {d}, setAttribute(k,v) { this[k] = v; }
}));
function element(id) {
  const e = { setAttribute(k,v) { this[k] = v; } };
  elements.set(id,e);
  return e;
}
function get(id) {
  assert.ok(elements.has(id), 'Missing element ' + id);
  return elements.get(id);
}
for (const [,attrs,id] of html.matchAll(/<[^<>]*?\b([^<>]*\bid="([^"]+)"[^<>]*)>/g)) {
  const e = element(id);
  e.value = attrs.match(/\bvalue="(\d+)"/)?.[1];
  e.checked = /\bchecked\b/.test(attrs);
}
for (const [,id,options] of html.matchAll(/<select id="(\w+)">([\s\S]*?)<\/select>/g)) {
  const values = [...options.matchAll(/<option([^>]*)>([^<]+)<\/option>/g)];
  const chosen = values.find(o => o[1].includes('selected')) ?? values[0];
  get(id).value = chosen[1].match(/value="(\d+)"/)?.[1] ?? chosen[2];
}
let focused = false;
Object.defineProperty(get('questions'), 'innerHTML', {set(html) {
  answers.clear();
  assert.equal((html.match(/<fieldset>/g) ?? []).length,4);
  for (const [,id] of html.matchAll(/id="(reply\d+)"/g)) element(id).hidden = true;
}});
const document = {
  getElementById: get,
  querySelectorAll(q) { assert.equal(q,'[data-d]'); return presets; },
  querySelector(q) {
    if (q === '#questions input') return {focus() {focused = true;}};
    const [,i] = q.match(/^input\[name="q(\d+)"\]:checked$/);
    return answers.get(+i) ?? null;
  }
};
const context = vm.createContext({document});
// A lexical alias avoids crossing the VM boundary for each Math.min call.
vm.runInContext('const Math = globalThis.Math;', context);
const scripts = [...html.matchAll(/<script>([\s\S]+?)<\/script>/g)];
assert.equal(scripts.length,1);
vm.runInContext(scripts[0][1], context, {filename: 'pruvodce.html'});
const reference = fs.readFileSync(__dirname + '/build/complexity.bin');
const costs = Array.from(vm.runInContext('ensure(30000); costs', context));
assert.equal(costs.length,30001);
assert.deepEqual(costs, Array.from(reference));
assert.equal(get('start').value,'3019');
get('next').onclick();
assert.match(get('observation').textContent,/K ≥ 2/);
for (const m of [1,3,11,107,683,3019]) {
  get('start').value = String(m);
  get('start').onchange();
  get('again').onclick();
  assert.equal(get('again').disabled,true);
  get('all').onclick();
  assert.equal(get('next').disabled,true);
  const rows = [...get('rows').innerHTML.matchAll(/<tr[^>]*>(.*?)<\/tr>/g)];
  const expected = [];
  for (let j=0, n=m; j<=6 && n<=30000; ++j,n*=3) {
    expected.push([j,n,reference[n],reference[n]-3*j,j ? reference[n/3]+3-reference[n] : '—']);
  }
  const actual = rows.map(r => [...r[1].matchAll(/<td>(.*?)<\/td>/g)]
    .map(([,s]) => s === '—' ? s : readNumber(s)));
  assert.deepEqual(actual,expected);
}
console.log('Unpruned guide DP agrees with independent Python for 30,000 inputs. Six trajectories OK.');
assert.equal(presets.length,5);
for (const p of presets) {
  p.onclick();
  assert.equal(p['aria-pressed'],'true');
  assert.equal(get('budget').value,p.dataset.d);
}
assert.doesNotMatch(get('curves').innerHTML,/NaN|undefined|Infinity/);
for (let t=90;t<=600;++t) {
  get('budget').value = String(t);
  get('budget').oninput();
  const d=t/10;
  assert.equal(readNumber(get('lower').textContent),3**(Math.floor(d/3)-1));
  const b=4096*(d+2)**2*2**d;
  const label=get('upper').innerHTML;
  if (Number.isInteger(d) && d<=30) assert.equal(readNumber(label),b);
  else {
    const [,coeff,e] = label.match(/^≈ (.+) × 10<sup>(\d+)<\/sup>$/);
    assert.ok(Math.abs(readNumber(coeff)-b/10**Number(e))<=0.005001);
  }
  assert.equal(get('marker').innerHTML.match(/<circle /g).length,2);
  assert.doesNotMatch(get('marker').innerHTML,/NaN|undefined|Infinity/);
}
let tuples=0;
for (let r=2;r<=12;++r) for (let n=1;n<=4;++n)
for (let first=1;first<=3;++first) for (let q=1;q<=4;++q) {
  for (const [k,v] of Object.entries({count:r,n,q1:first,q})) {
    get(k).value=String(v);
    get(k).oninput();
  }
  const rest=Array(r-1).fill(q);
  assert.equal(readNumber(get('h').textContent),rest.reduce((v,t)=>v*t,n*first));
  assert.equal(readNumber(get('d0').textContent),rest.reduce((v,t)=>v+t,n+1+2*first));
  ++tuples;
}
get('optimal').onclick();
assert.equal(readNumber(get('h').textContent),3**12);
assert.equal(readNumber(get('d0').textContent),39);
console.log('Five presets, 511 budgets and ' + tuples + ' parameter settings OK.');
function digits(id) {
  return [...get(id).innerHTML.matchAll(/>([012])</g)].map(m=>m[1]).join('');
}
for (const i of [2,3,4]) for (const gap of [2,3,5]) {
  get('small').value=String(i);
  get('gap').value=String(gap);
  get('last').checked=false;
  get('last').onchange();
  assert.equal(get('residual').hidden,true);
  assert.match(get('price').textContent,/5 < 6/);
  assert.equal(parseInt(digits('digs1'),3),(3**i+2)*(3**(i+gap)+1)+1);
  get('last').checked=true;
  get('last').onchange();
  assert.equal(get('residual').hidden,false);
  assert.equal(digits('digs2'),'110');
  assert.match(get('price').textContent,/7 ≥ 6/);
}
for(let x=1;x<=729;++x) {
  get('borrow').value=String(x);
  get('borrow').oninput();
  assert.equal(digits('sub'),(x-1).toString(3).padStart(6,'0'));
  assert.equal(digits('comp'),(729-x).toString(3).padStart(6,'0'));
  assert.match(get('sumdigits').textContent,/ = 12\.$/);
}
[2,0,1,2].forEach((a,i)=>{
  answers.set(i,{value:(a+1)%3});
  get('questions').onchange();
  assert.equal(get('reply'+i).className,'warn');
  answers.set(i,{value:a});
  get('questions').onchange();
  assert.equal(get('reply'+i).className,'note');
});
assert.match(get('score').textContent,/4 ze 4/);
get('reset').onclick();
assert.equal(focused,true);
assert.match(get('score').textContent,/0 ze 4/);
console.log('Nine terminal-charge switches, 729 complements, quiz grading and reset OK.');
