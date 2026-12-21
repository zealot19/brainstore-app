// Run with: node --test apps/ui/tests/client_ui.test.cjs
const { test } = require('node:test');
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const source = fs.readFileSync('apps/ui/static/ui/ui.js', 'utf8');
function runtime() {
  const listeners = {};
  class Element {
    constructor() { this.dataset = {}; this.attrs = {}; this.children = []; this.isConnected = true; this.disabled = false; this.classList = { add(){}, remove(){}, toggle(){}, contains(){return false;} }; }
    querySelector(s) { return this.querySelectorAll(s)[0] || null; }
    querySelectorAll() { return []; }
    setAttribute(k,v) { this.attrs[k] = String(v); }
    getAttribute(k) { return this.attrs[k] || null; }
    removeAttribute(k) { delete this.attrs[k]; }
    addEventListener(k, fn) { (this.listeners ||= {})[k] = fn; }
    appendChild(e) { this.children.push(e); e.parentNode = this; return e; }
    get lastElementChild() { return this.children.at(-1); }
    contains(e) { return this === e || this.children.includes(e); }
    remove() { this.isConnected = false; if(this.parentNode) this.parentNode.children = this.parentNode.children.filter(x=>x!==this); }
    focus() { document.activeElement = this; }
    closest() { return null; }
    matches() { return false; }
    getClientRects() { return [1]; }
    dispatchEvent() { return true; }
  }
  const body = new Element(), layer = new Element();
  const document = { body, cookie:'', documentElement:new Element(), activeElement:new Element(), createElement:()=>new Element(),
    querySelector:s=>s==='#layer'?layer:null, querySelectorAll:()=>[],
    addEventListener(k, fn) { (listeners[k] ||= []).push(fn); },
    removeEventListener(k, fn) { listeners[k] = listeners[k].filter(x=>x!==fn); }
  };
  const window = {crypto:require("node:crypto").webcrypto};
  const context = { document, window, URL, URLSearchParams, AbortController, CustomEvent: class { constructor(type, options) { this.type=type; Object.assign(this,options); } }, FormData:class {constructor(f,s){this.form=f;this.submitter=s;this.values=new Map();} append(k,v){this.values.set(k,v);} has(k){return this.values.has(k);} get(k){return this.values.get(k);}},
    location:{href:'http://example.test/list/',origin:'http://example.test',pathname:'/list/',search:''},
    localStorage:{getItem(){return null;}}, matchMedia:()=>({matches:false}), addEventListener(){},
    setTimeout:()=>1, clearTimeout(){}, setInterval:()=>1, clearInterval(){}, fetch:async()=>{throw new Error('offline');} };
  vm.runInNewContext(source, context);
  const messages = []; window.BS.toast = m=>messages.push(m);
  return { E:window.BS, context, listeners, document, Element, layer, messages,
    submit: e=>Promise.all(listeners.submit.map(fn=>fn(e))),
    click: e=>listeners.click.forEach(fn=>fn(e)) };
}
function form(r) {
  const f = new r.Element(), buttons = [new r.Element(), new r.Element(), new r.Element()];
  buttons.forEach(b=>b.type="submit"); buttons[2].disabled = true;
  f.elements = buttons; f.matches = s=>s==='form[data-ajax]';
  f.querySelectorAll = s=>s.includes('submit') ? buttons : [];
  f.reportValidity = ()=>true;
  return {f, buttons, event:{target:f,submitter:buttons[1],preventDefault(){}}};
}
test('transaction forms show server errors inline after rejected submission',async()=>{
  const r=runtime(),{f,event}=form(r),error=new r.Element();f.noValidate=true;
  f.querySelector=s=>s==='[data-form-error]'?error:null;
  r.E.post=async()=>({error:'Le siège vient d’être vendu.'});
  await r.submit(event);assert.equal(error.textContent,'Le siège vient d’être vendu.');assert.equal(f._busy,false);
});
test('form confirmation blocks concurrent submits and restores all submit buttons', async()=>{
  const r=runtime(), {f,buttons,event}=form(r); f.dataset.submitConfirm='Save?';
  let confirm, finish; let dialogs=0, posts=0;
  r.E.alert=()=>{dialogs++; return new Promise(resolve=>confirm=resolve);};
  r.E.post=()=>{posts++;return new Promise(resolve=>finish=resolve);};
  const first=r.submit(event); const second=r.submit(event);
  assert.equal(dialogs,1);
  confirm(true); await new Promise(resolve=>setImmediate(resolve));
  assert.deepEqual(buttons.map(b=>b.disabled),[true,true,true]);
  assert.equal(f.getAttribute('aria-busy'),'true');
  finish(); await first; await second;
  assert.equal(posts,1); assert.deepEqual(buttons.map(b=>b.disabled),[false,false,true]);
  assert.equal(f.getAttribute('aria-busy'),null);
});
test('invalid native forms never post or enter pending state',async()=>{
  const r=runtime(), {f,event}=form(r); let posts=0;
  f.reportValidity=()=>false; r.E.post=()=>posts++;
  await r.submit(event); assert.equal(posts,0); assert.ok(!f._busy);
});
test('action confirmation blocks repeated clicks',async()=>{
  const r=runtime(), el=new r.Element(); el.dataset={post:'/post/',confirm:'Save?'};
  el.closest=()=>el; let dialogs=0, finish;
  r.E.alert=()=>{dialogs++;return new Promise(resolve=>finish=resolve);};
  r.E.post=async()=>{};
  r.click({target:el,preventDefault(){}}); r.click({target:el,preventDefault(){}});
  assert.equal(dialogs,1); finish(false); await Promise.resolve();
  assert.equal(el.disabled,false);
});
test('network failure never claims that a financial action was not recorded',async()=>{
  const r=runtime(); await r.E.post('/post/');
  assert.ok(r.messages[0].includes('Vérifiez')); assert.ok(!r.messages[0].includes("rien n'a été enregistré"));
});
test('unnamed HTTP JSON errors receive useful status',async()=>{
  const r=runtime(); r.context.fetch=async()=>({status:500,ok:false,headers:{get:()=> 'application/json'},json:async()=>({})});
  await r.E.post('/post/'); assert.equal(r.messages.length,1);
});
test('modal traps focus, closes only once and returns focus to opener',()=>{
  const r=runtime(), opener=r.document.activeElement; let closed=0;
  const modal=r.E.openModal('<div></div>',()=>closed++);
  const first=new r.Element(), last=new r.Element();
  modal.querySelectorAll=()=>[first,last];
  last.focus(); let prevented=false;
  r.listeners.keydown.forEach(fn=>fn({key:'Tab',preventDefault(){prevented=true;}}));
  assert.equal(r.document.activeElement,first); assert.equal(prevented,true);
  modal._close(); modal._close(); assert.equal(closed,1); assert.equal(r.document.activeElement,opener);
});
test('calculation errors are visible and retryable',async()=>{
  const r=runtime(), f=new r.Element(), box=new r.Element(), root=new r.Element(); f.dataset.calc='/calc/';
  f.querySelector=s=>s==='[data-calc-box]'?box:null;
  root.querySelectorAll=s=>s==='form[data-calc]'?[f]:[];
  let requests=[]; r.context.fetch=()=>new Promise(resolve=>requests.push(resolve));
  r.E.initWidgets(root); requests[0]({ok:false,status:500});
  await new Promise(resolve=>setImmediate(resolve));
  assert.match(box.innerHTML,/data-calc-retry/); assert.equal(box.getAttribute('aria-busy'),null);
});

test('soft navigation errors preserve the current page and announce failure',async()=>{
  const r=runtime(); r.context.fetch=async()=>({status:503,ok:false});
  await r.E.softNav('/list/?q=a'); assert.equal(r.messages.length,1);
});
test('late calculation response cannot replace a newer result',async()=>{
  const r=runtime(), f=new r.Element(), box=new r.Element(), root=new r.Element(); f.dataset.calc='/calc/';
  f.querySelector=s=>s==='[data-calc-box]'?box:null;
  root.querySelectorAll=s=>s==='form[data-calc]'?[f]:[];
  const timers=[]; r.context.setTimeout=fn=>timers.push(fn);
  const requests=[]; r.context.fetch=()=>new Promise(resolve=>requests.push(resolve));
  r.E.initWidgets(root); f.listeners.input(); timers.at(-1)();
  requests[1]({ok:true,status:200,text:async()=> 'latest'});
  await new Promise(resolve=>setImmediate(resolve)); assert.equal(box.innerHTML,'latest');
  requests[0]({ok:true,status:200,text:async()=> 'old'});
  await new Promise(resolve=>setImmediate(resolve)); assert.equal(box.innerHTML,'latest');
});

test('financial form retries reuse the request key after an ambiguous response',async()=>{
  const r=runtime(), {f,event}=form(r); const keys=[];
  r.E.post=async(url,fd)=>{keys.push(fd.get('_request_key'));};
  await r.submit(event); await r.submit(event);
  assert.match(keys[0],/^[0-9a-f-]{32,36}$/); assert.equal(keys[0],keys[1]);
});
test('ordinary POST forms block a second navigation submission',async()=>{
  const r=runtime(), {f,event}=form(r); f.matches=()=>false; f.method='post';
  let prevented=0; event.preventDefault=()=>prevented++;
  await r.submit(event); assert.equal(prevented,0);
  await r.submit(event); assert.equal(prevented,1); assert.equal(f.getAttribute('aria-busy'),'true');
});
test('interrupted sheet response exits loading and offers retry',async()=>{
  const r=runtime(), sheet=new r.Element(), retry=new r.Element();
  sheet.querySelector=()=>retry;
  r.context.fetch=async()=>({status:200,ok:true,headers:{get:()=> 'text/html'},text:async()=>{throw new Error('interrupted');}});
  await r.E.openSheet('/form/',sheet); assert.match(sheet.innerHTML,/data-retry/);
});

test('reloading a payment sheet removes the old form before the response arrives',async()=>{
  const r=runtime(), sheet=new r.Element();
  sheet.innerHTML='<form><button type="submit">Pay old customer</button></form>';
  let respond;
  r.context.fetch=()=>new Promise(resolve=>respond=resolve);
  const loading=r.E.openSheet('/form/?customer=new',sheet);
  assert.ok(!sheet.innerHTML.includes('<form'), 'The previous customer form must not remain usable');
  respond({status:200,ok:true,headers:{get:()=> 'text/html'},text:async()=>'<form>New customer</form>'});
  await loading;
  assert.equal(sheet.innerHTML,'<form>New customer</form>');
});

test('a late sheet response cannot replace a more recent customer selection',async()=>{
  const r=runtime(), sheet=new r.Element(), requests=[];
  r.context.fetch=()=>new Promise(resolve=>requests.push(resolve));
  const first=r.E.openSheet('/form/?customer=first',sheet);
  const second=r.E.openSheet('/form/?customer=second',sheet);
  const response=html=>({status:200,ok:true,headers:{get:()=> 'text/html'},text:async()=>html});
  requests[1](response('<form>Second customer</form>')); await second;
  requests[0](response('<form>First customer</form>')); await first;
  assert.equal(sheet.innerHTML,'<form>Second customer</form>');
});

test('conditional licence marker follows driver types and blank-type legacy fallback',()=>{
  const r=runtime(), root=new r.Element(), f=new r.Element(), star=new r.Element();
  const fields={crew_type:{value:'',type:'select-one'},role:{value:'ATTENDANT',type:'select-one'}};
  star.dataset.reqIf='crew_type=driver-1|driver-2||crew_type=&&role=DRIVER';
  star.closest=()=>f;
  f.querySelectorAll=s=>{const m=s.match(/^\[name="([^"]+)"\]$/);return m&&fields[m[1]]?[fields[m[1]]]:[];};
  root.querySelectorAll=s=>s==='[data-req-if]'?[star]:[];
  r.E.initWidgets(root);
  assert.equal(star.hidden,true);
  fields.crew_type.value='driver-2';f.listeners.change();assert.equal(star.hidden,false);
  fields.crew_type.value='assistant';fields.role.value='DRIVER';f.listeners.change();assert.equal(star.hidden,true);
  fields.crew_type.value='';f.listeners.change();assert.equal(star.hidden,false);
  fields.role.value='ATTENDANT';f.listeners.change();assert.equal(star.hidden,true);
});

test('single-field conditional markers retain pipe-separated alternatives',()=>{
  const r=runtime(),root=new r.Element(),f=new r.Element(),star=new r.Element(),field={value:'MANUAL',type:'select-one'};
  star.dataset.reqIf='type=MANUAL|CUSTOM';star.closest=()=>f;
  f.querySelectorAll=s=>s==='[name="type"]'?[field]:[];
  root.querySelectorAll=s=>s==='[data-req-if]'?[star]:[];
  r.E.initWidgets(root);assert.equal(star.hidden,false);
  field.value='CUSTOM';f.listeners.change();assert.equal(star.hidden,false);
  field.value='AUTO';f.listeners.change();assert.equal(star.hidden,true);
});


test('native file download forms remain available for the next private file', async()=>{
  const r=runtime(), {f,event}=form(r);
  f.method='post';
  f.matches=selector=>selector.includes('[data-download-form]');
  await r.submit(event);
  assert.ok(!f._busy, 'A download does not navigate the page or dispatch pageshow');
  assert.equal(f.getAttribute('aria-busy'),null);
});
