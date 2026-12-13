const {test}=require('node:test');
const assert=require('node:assert/strict');
const vm=require('node:vm');
const fs=require('node:fs');
const source=fs.readFileSync('apps/ui/static/ui/printing.js','utf8');
function runtime(responses={}) {
  const calls=[],notices=[],storage=new Map(); let browserPrints=0,printedHtml='';
  const document={currentScript:{dataset:{printCompany:'company-one',printConfig:'/configuration/impression/config/'}},
    querySelector:()=>null,createElement:()=>({style:{},contentDocument:{fonts:{ready:Promise.resolve()},images:[]},
      contentWindow:{focus(){},print(){browserPrints++;}},remove(){}}),
    body:{appendChild(frame){printedHtml=frame.srcdoc;queueMicrotask(()=>frame.onload());}}};
  const window={confirm:()=>false,BS:{toast:m=>notices.push(m)}};
  const context={document,window,localStorage:{getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v)},
    URL,AbortController,TextDecoder,atob,crypto:require('node:crypto').webcrypto,queueMicrotask,
    setTimeout:fn=>({fn}),clearTimeout(){},Option:class{},
    fetch:async(url,options={})=>{calls.push({url,options});let r=responses[url];if(r instanceof Error)throw r;
      return r||{ok:true,json:async()=>url.endsWith('/printers')?{printers:['Receipt']}:{printed:true}};}};
  vm.runInNewContext(source,context);return{api:window.BSPrint,window,document,calls,notices,get prints(){return browserPrints;},get html(){return printedHtml;}};
}
test('workstation setup can initialize a soft navigation only once',async()=>{
  const r=runtime(),bindings=[];
  const form={dataset:{},querySelector:s=>s==='[role=status]'?{}:{value:''},querySelectorAll:()=>[],
    addEventListener:(name,fn)=>bindings.push(name)};
  const root={querySelector:()=>form};
  assert.equal(typeof r.api.init,'function');await r.api.init(root);await r.api.init(root);
  assert.deepEqual(bindings,['submit']);
});
test('unmapped document uses browser without contacting a printer',async()=>{
  const r=runtime();await r.api.route('ticket','<p>Paid ticket</p>','job-1');
  assert.equal(r.prints,1);assert.equal(r.calls.length,0);
});
test('unavailable agent falls back before a print POST',async()=>{
  const r=runtime({'http://127.0.0.1:9113/printers':new Error('offline')});r.api.save({printers:{ticket:'Receipt'}});
  await r.api.route('ticket','receipt','job-2');assert.equal(r.prints,1);
  assert.deepEqual(r.calls.map(x=>x.options.method),['GET']);
});
test('ambiguous print POST never resends a payment or silently prints again',async()=>{
  const r=runtime({'http://127.0.0.1:9113/print':new Error('connection lost')});r.api.save({printers:{ticket:'Receipt'}});
  const result=await r.api.route('ticket','already paid','job-3');
  assert.equal(result.uncertain,true);assert.equal(r.prints,0);
  assert.deepEqual(r.calls.map(x=>new URL(x.url).pathname),['/printers','/print']);
  assert.equal(JSON.parse(r.calls[1].options.body).job_id,'job-3');
});
test('explicit reprint confirmation permits browser fallback after uncertainty',async()=>{
  const r=runtime({'http://127.0.0.1:9113/print':new Error('connection lost')});r.window.confirm=()=>true;
  r.api.save({printers:{ticket:'Receipt'}});await r.api.route('ticket','paid','job-4');assert.equal(r.prints,1);
  assert.equal(r.calls.filter(x=>x.options.method==='POST').length,1);
});
test('printer agent address is local and has no embedded credentials or paths',()=>{
  const r=runtime();for(const url of ['https://remote.example','http://user:pw@localhost','http://localhost/path','http://localhost/?x=1'])assert.throws(()=>r.api.agentUrl(url));
  assert.equal(r.api.agentUrl('http://127.0.0.1:9113'),'http://127.0.0.1:9113');
});

test('custom document print keeps complete HTML, accents and selected layout without branding fetch',async()=>{
  const r=runtime(),html='<html><body><b>Élodie — MOGHAMO</b><style>.grid{display:grid}</style></body></html>';
  const marker={dataset:{htmlSource:Buffer.from(html).toString('base64')}};
  const paper={querySelector:()=>marker};
  const scope={querySelector:()=>paper};
  const button={dataset:{printDoc:'payslip'},disabled:false,closest:()=>scope};
  await r.api.printElement(button);
  assert.equal(r.html,html);assert.equal(r.prints,1);assert.equal(r.calls.length,0);
  assert.equal(button.disabled,false);assert.equal(button.dataset.printBusy,undefined);
});
