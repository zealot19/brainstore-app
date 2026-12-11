const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
function runtime(){
  const fields={};for(const name of ['trip','ticket','owner_name','phone'])fields[name]={value:'',listeners:{},addEventListener(event,fn){this.listeners[event]=fn;}};
  fields.ticket.replaceChildren=function(){this.options=[];};fields.ticket.add=function(option){this.options.push(option);};
  const status={textContent:''};const form={dataset:{choices:'/choices'},elements:{namedItem:name=>fields[name]},querySelector:()=>status};
  const root={querySelectorAll:()=>[form]};const window={};const pending=[];
  vm.runInNewContext(fs.readFileSync('apps/ui/static/ui/courier-entry.js','utf8'),{window,Option:function(label,value){this.label=label;this.value=value;},fetch:()=>new Promise(r=>pending.push(r))});
  window.initCourierEntry(root);
  return{fields,status,form,root,window,respond(rows,index=0){pending[index]({ok:true,json:async()=>({tickets:rows})});}};
}
test('trip refresh keeps manual owner details and fills selected passenger',async()=>{
  const r=runtime();r.fields.owner_name.value='Manual owner';r.fields.phone.value='677000001';r.fields.trip.value='trip1';
  const pending=r.fields.trip.listeners.change();r.respond([{id:'t1',label:'Ticket 1',owner_name:'Passenger',phone:'699000001'}]);await pending;
  assert.equal(r.fields.owner_name.value,'Manual owner');
  r.fields.ticket.value='t1';r.fields.ticket.listeners.change();
  assert.equal(r.fields.owner_name.value,'Passenger');assert.equal(r.fields.phone.value,'699000001');
});
test('out of order passenger responses never overwrite current trip choices',async()=>{
  const r=runtime();r.fields.trip.value='old';const first=r.fields.trip.listeners.change();
  r.fields.trip.value='new';const second=r.fields.trip.listeners.change();
  r.respond([{id:'new-ticket',label:'New'}],1);await second;
  r.respond([{id:'old-ticket',label:'Old'}],0);await first;
  assert.equal(r.fields.ticket.options[1].value,'new-ticket');
});
test('server restored passenger options populate owner without a trip refresh',()=>{
  const r=runtime();r.fields.ticket.selectedOptions=[{value:'saved',dataset:{owner:'Saved passenger',phone:'688000001'}}];
  r.fields.ticket.value='saved';r.fields.ticket.listeners.change();
  assert.equal(r.fields.owner_name.value,'Saved passenger');
});
