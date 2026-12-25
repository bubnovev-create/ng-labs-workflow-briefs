"use strict";
// Run with node test.cjs. No packages or network required.
const fs = require("node:fs");
const assert = require("node:assert/strict");
const vm = require("node:vm");
const html = fs.readFileSync(require("node:path").join(__dirname, "compare.html"), "utf8");
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => new vm.Script(m[1]));
assert.equal(scripts.length, 2);
assert.doesNotMatch(html, /https?:\/\/|\s(?:src|href|action)=|\bfetch\(/);
const nodes = new Map();
class Element {
  constructor() { this.children = []; }
  set id(value) { this.key = value; nodes.set(value, this); }
  get id() { return this.key; }
  set defaultValue(value) { this.original = this.value = value; }
  get defaultValue() { return this.original; }
  setAttribute(key, value) { this[key] = value; }
  removeAttribute(key) { delete this[key]; }
  replaceChildren() { this.children = []; }
  appendChild(el) { this.children.push(el); return el; }
  insertRow() { return this.appendChild(new Element()); }
  insertCell() { return this.appendChild(new Element()); }
  focus() { this.focused = true; }
  select() { this.selected = true; }
}
const get = id => nodes.get(id);
for (const match of html.matchAll(/ id="([^"]+)"(?: value="([^"]+)")?/g)) {
  const el = new Element();
  el.id = match[1];
  el.defaultValue = match[2] || "";
}
const context = vm.createContext({
  document: { getElementById:get, createElement:() => new Element(), addEventListener() {} },
  navigator: {}
});
for (const script of scripts) script.runInContext(context);
const put = (id, val) => { get(id).value = val; context.render(); };
const reset = () => get("reset").onclick();
const brief = () => get("brief").value;
const verdict = () => get("verdict").textContent;
const cross = () => get("cross").textContent;
const totals = () => get("rows").children.at(-1).children.slice(1).map(e => e.textContent);

assert.deepEqual(totals(), ["$18,000", "$20,400"]);
assert.equal(verdict(),"CSV import saves $2,400 over 12 months");
assert.match(cross(), /Live API saves \$300 per month\. Totals tie at month 20\. Live API costs less from month 21/);
assert.match(brief(),/Recurring USD\/month = 100/);
put("months","20");
assert.deepEqual(totals(), ["$22,000", "$22,000"]);
assert.equal(verdict(),"Equal costs at 20 months");
put("months","21");
assert.equal(verdict(),"Live API saves $300 over 21 months");
reset();
put("runs","80");
assert.deepEqual(totals(), ["$24,000", "$21,600"]);
assert.equal(verdict(),"Live API saves $2,400 over 12 months");
assert.match(cross(), /less from month 9/);
assert.doesNotMatch(cross(), /tie/);
put("runs","0");
assert.deepEqual(totals(), ["$12,000", "$19,200"]);
assert.match(cross(), /CSV import saves \$100 per month.*also costs less upfront/);
put("fees1","0");
assert.match(cross(), /Monthly costs match. CSV import stays cheaper/);
put("once0","6000");
assert.match(cross(), /same at launch and every month/);
put("fees1","100");
assert.match(cross(), /Upfront costs match.*less from month 1\./);
put("once0","7000");
assert.match(cross(), /tie at month 10. CSV import costs less from month 11/);
put("dev0","0");
assert.deepEqual(totals(), ["$7,000","$19,200"]);
reset();
put("minutes0","30"); put("runs","1"); put("staff0","0.01");
put("hours0","0.01"); put("dev0","0.50"); put("once0","0.01");
assert.deepEqual(totals(), ["$0.14","$19,230"]);
reset();
for (const key of ["hours","dev","once","fees","minutes","staff"]) {
  for (const i of [0,1]) put(key+i, "0");
}
assert.deepEqual(totals(), ["$0","$0"]);
reset();
const inputs = [...nodes.keys()].filter(k => /^(?:months|runs|(?:hours|dev|once|fees|minutes|staff)[01])$/.test(k));
assert.equal(inputs.length,14);
let rejected = 0;
for (const key of inputs) {
  for (const value of ["", " ", "-1", "1,000", "1.006", "2x", "NaN", "1e3", "999999999", "5%", ...(key === "months" ? ["0","1.5","121"] : key === "runs" ? ["1.5","100001"] : [])]) {
    put(key,value);
    assert.ok(get("results").hidden);
    assert.equal(brief(),"");
    assert.ok(get("copy").disabled);
    assert.ok(get("problem").textContent);
    assert.equal(get(key)["aria-invalid"],"true");
    assert.equal(cross().includes("$"),false);
    reset();
    assert.equal(get(key)["aria-invalid"],undefined);
    assert.deepEqual(totals(), ["$18,000", "$20,400"]);
    rejected++;
  }
}
(async () => {
  await get("copy").onclick();
  assert.ok(get("brief").selected && get("brief").focused);
  let result;
  context.navigator.clipboard = { writeText: async text => { result = text; } };
  await get("copy").onclick();
  assert.equal(result,brief());
  console.log("Passed cost, crossover, rounding, zero, reset, mock copy/fallback and " + rejected + " invalid-input cases.");
})().catch(e => {console.error(e);process.exitCode = 1;});
