const {test}=require('node:test');const assert=require('node:assert/strict');const vm=require('node:vm');const fs=require('node:fs');
function runtime(){
 const els={};const el=id=>els[id]||(els[id]={value:'',textContent:'',listeners:{},addEventListener(k,fn){this.listeners[k]=fn;},replaceChildren(){this.options=[];},add(o){this.options.push(o);}});
 const data={trip:'trip',trips:[{id:'trip',label:'Trip'}],destinations:[{id:'dest',label:'Dest'}],destination:'dest',seats:[1,2],price:6000,session:'S1',hold_url:'/hold'};
 el('ticket-sale-data').textContent=JSON.stringify(data);el('mode').selectedOptions=[{dataset:{required:'1',cash:'CASH'}}];
 const f={elements:{namedItem:el},querySelectorAll:()=>[],dataset:{},isConnected:true};els['ticket-sale']=f;
 const requests=[];const window={};const document={getElementById:id=>id==='ticket-auto-print'?null:el(id)};
 vm.runInNewContext(fs.readFileSync('apps/ui/static/ui/ticket-sale.js','utf8'),{document,window,setInterval:()=>1,clearInterval(){},fetch:async(url,opts)=>{requests.push({url,body:opts.body});return{ok:true,json:async()=>({ok:true})};},FormData,URLSearchParams,Option:function(label,id){this.label=label;this.value=id;}});
 return{el,requests};
}
test('changing seat releases previous hold before holding new seat',async()=>{
 const r=runtime();r.el('seat').value='1';await r.el('seat').listeners.change();
 r.el('seat').value='2';await r.el('seat').listeners.change();
 assert.equal(r.requests.length,3);
 assert.equal(r.requests[1].body.get('release'),'1');assert.equal(r.requests[1].body.get('seat'),'1');
 assert.equal(r.requests[2].body.get('seat'),'2');
});
