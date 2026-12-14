const {test}=require('node:test');
const assert=require('node:assert/strict');
const vm=require('node:vm');
const fs=require('node:fs');
const source=fs.readFileSync('apps/ui/static/ui/html-editor.js','utf8');
function runtime({reject=false}={}) {
  function element(extra={}) {
    return {listeners:{},value:'',textContent:'',checked:false,disabled:false,style:{},dataset:{},
      addEventListener(name,fn){this.listeners[name]=fn;},
      async fire(name){await this.listeners[name]?.({});},
      focus(){this.focused=true;},select(){this.selected=true;},...extra};
  }
  const expressions=['{{ entreprise.nom }}','{{ ticket.passenger_name }}','{% for line in lines %}\n{{ line.label }}\n{% endfor %}'];
  const rows=expressions.map(value=>{
    const checkbox=element(),insert=element({dataset:{var:value}}),copy=element();
    return {checkbox,insert,copy,querySelector:s=>({'[data-variable-select]':checkbox,'[data-var]':insert,'[data-copy-variable]':copy})[s]};
  });
  const details={open:false},reference=element({closest:()=>details});
  const controls={'[data-select-all-variables]':element(),'[data-copy-selected-variables]':element(),
    '[data-copy-all-variables]':element(),'#tpl-variable-list':reference,'[data-variable-copy-status]':element(),
    '#tpl-src':element({value:'Original HTML',selectionStart:0,selectionEnd:0,setRangeText(value){this.value=value+this.value;}}),
    iframe:element(),'#tpl-prev':element({clientWidth:300}),'#tpl-state':element(),'#tpl-error':element(),'#tpl-ok':element(),'#tpl-rs':element()};
  const root={isConnected:true,dataset:{paperWidth:80,paperHeight:200},querySelector:s=>controls[s],
    querySelectorAll:s=>s==='[data-variable-row]'?rows:s==='[data-var]'?rows.map(row=>row.insert):[]};
  const writes=[],window={};
  vm.runInNewContext(source,{window,navigator:{clipboard:{writeText:async value=>{if(reject)throw new Error('denied');writes.push(value);}}},
    document:{body:{dataset:{csrf:'test'}}},AbortController,FormData:class{append(){}},setTimeout:()=>1,clearTimeout(){},fetch:async()=>({ok:false,status:503})});
  window.initHtmlEditor(root);
  return {rows,controls,reference,details,writes,expressions,root,init:()=>window.initHtmlEditor(root)};
}
test('copying one property copies its expression without editing HTML; insertion remains available',async()=>{
  const r=runtime();await r.rows[1].copy.fire('click');
  assert.deepEqual(r.writes,['{{ ticket.passenger_name }}']);
  assert.equal(r.controls['#tpl-src'].value,'Original HTML');
  await r.rows[1].insert.fire('click');assert.equal(r.controls['#tpl-src'].value,'{{ ticket.passenger_name }}Original HTML');
});
test('selecting several properties copies only those, including complete multiline list syntax',async()=>{
  const r=runtime();r.rows[0].checkbox.checked=true;await r.rows[0].checkbox.fire('change');
  r.rows[2].checkbox.checked=true;await r.rows[2].checkbox.fire('change');
  assert.equal(r.controls['[data-select-all-variables]'].indeterminate,true);
  assert.equal(r.controls['[data-copy-selected-variables]'].textContent,'Copier la sélection (2)');
  await r.controls['[data-copy-selected-variables]'].fire('click');
  assert.deepEqual(r.writes,[r.expressions[0]+'\n'+r.expressions[2]]);
  assert.equal(r.reference.value,r.writes[0]);
});
test('copy all ignores a partial selection; select all and clear keep controls consistent',async()=>{
  const r=runtime();r.rows[0].checkbox.checked=true;await r.rows[0].checkbox.fire('change');
  await r.controls['[data-copy-all-variables]'].fire('click');assert.deepEqual(r.writes,[r.expressions.join('\n')]);
  const all=r.controls['[data-select-all-variables]'];all.checked=true;await all.fire('change');
  assert.ok(r.rows.every(row=>row.checkbox.checked));assert.equal(all.indeterminate,false);
  all.checked=false;await all.fire('change');assert.ok(r.rows.every(row=>!row.checkbox.checked));
  assert.equal(r.controls['[data-copy-selected-variables]'].disabled,true);assert.equal(r.reference.value,r.expressions.join('\n'));
  await r.controls['[data-copy-selected-variables]'].fire('click');assert.equal(r.writes.length,1);
});
test('clipboard refusal opens and selects the exact text for manual copying',async()=>{
  const r=runtime({reject:true});await r.rows[2].copy.fire('click');
  assert.equal(r.details.open,true);assert.equal(r.reference.value,r.expressions[2]);assert.equal(r.reference.focused,true);assert.equal(r.reference.selected,true);
  assert.match(r.controls['[data-variable-copy-status]'].textContent,/Ctrl\+C/);assert.equal(r.writes.length,0);
});
test('reopening widget initialization does not reset selected properties',async()=>{
  const r=runtime();r.rows[1].checkbox.checked=true;await r.rows[1].checkbox.fire('change');r.init();
  assert.equal(r.reference.value,r.expressions[1]);assert.equal(r.controls['[data-copy-selected-variables]'].disabled,false);
});
