(function(){
  'use strict';
  function initVariables(root){
    const rows=Array.from(root.querySelectorAll('[data-variable-row]'));
    const all=root.querySelector('[data-select-all-variables]'),selected=root.querySelector('[data-copy-selected-variables]'),reference=root.querySelector('#tpl-variable-list'),status=root.querySelector('[data-variable-copy-status]');
    if(!all||!selected||!reference||!status)return;
    const checked=row=>row.querySelector('[data-variable-select]').checked;
    const text=items=>Array.from(new Set(items.map(row=>row.querySelector('[data-var]').dataset.var))).join('\n');
    function update(){const selection=rows.filter(checked);all.checked=rows.length>0&&selection.length===rows.length;all.indeterminate=selection.length>0&&selection.length<rows.length;selected.disabled=!selection.length;selected.textContent='Copier la sélection ('+selection.length+')';reference.value=text(selection.length?selection:rows);status.textContent=selection.length+' variable(s) sélectionnée(s).';}
    async function copy(value){
      try{await navigator.clipboard.writeText(value);status.textContent='Copié dans le presse-papiers.';}
      catch(_){reference.closest('details').open=true;reference.value=value;reference.focus();reference.select();status.textContent='Copie automatique indisponible. Le texte est sélectionné : utilisez Ctrl+C ou ⌘C.';}
    }
    rows.forEach(row=>{row.querySelector('[data-variable-select]').addEventListener('change',update);row.querySelector('[data-copy-variable]').addEventListener('click',()=>copy(text([row])));});
    all.addEventListener('change',()=>{rows.forEach(row=>{row.querySelector('[data-variable-select]').checked=all.checked;});update();});
    selected.addEventListener('click',()=>{const selection=rows.filter(checked);if(selection.length)copy(text(selection));});
    root.querySelector('[data-copy-all-variables]').addEventListener('click',()=>copy(text(rows)));
    update();
  }
  window.initHtmlEditor=function(root){
    if(!root||root._htmlEditor)return;root._htmlEditor=true;
    initVariables(root);
    const source=root.querySelector('#tpl-src'),frame=root.querySelector('iframe'),stage=root.querySelector('#tpl-prev'),status=root.querySelector('#tpl-state'),error=root.querySelector('#tpl-error'),save=root.querySelector('#tpl-ok');
    const original=source.value;let timer,version=0,controller;
    function fit(){const width=Number(root.dataset.paperWidth)*96/25.4,height=Number(root.dataset.paperHeight)*96/25.4,scale=Math.min(1,stage.clientWidth/width);frame.style.width=width+'px';frame.style.height=height+'px';frame.style.transform='scale('+scale+')';stage.style.height=(height*scale)+'px';}
    async function preview(){const current=++version;if(controller)controller.abort();controller=new AbortController();status.textContent='Actualisation…';
      try{const body=new FormData();body.append('source',source.value);const response=await fetch(root.dataset.renderUrl,{method:'POST',body,signal:controller.signal,headers:{'X-CSRFToken':document.body.dataset.csrf,'X-Requested-With':'fetch'}});if(!response.ok)throw new Error('Aperçu indisponible ('+response.status+').');const html=await response.text();if(current!==version||!root.isConnected)return;frame.srcdoc=html;fit();status.textContent='Aperçu actualisé';}
      catch(e){if(e.name!=='AbortError'&&current===version)status.textContent=e.message;}}
    function schedule(){clearTimeout(timer);timer=setTimeout(preview,250);}
    source.addEventListener('input',schedule);
    source.addEventListener('keydown',event=>{if(event.key==='Tab'){event.preventDefault();source.setRangeText('  ',source.selectionStart,source.selectionEnd,'end');schedule();}});
    root.querySelectorAll('[data-var]').forEach(button=>button.addEventListener('click',()=>{source.setRangeText(button.dataset.var,source.selectionStart,source.selectionEnd,'end');source.focus();schedule();}));
    root.querySelector('#tpl-rs').addEventListener('click',()=>{source.value=original;schedule();});
    save.addEventListener('click',async()=>{if(save.disabled)return;save.disabled=true;error.hidden=true;try{const result=await window.BS.post(root.dataset.saveUrl,{source:source.value,activate:(root.querySelector('[name=activate]')||{}).checked?'1':''});if(result&&!result.ok&&result.error){error.textContent=result.error;error.hidden=false;}}catch(e){error.textContent='Enregistrement non confirmé. Vérifiez la version avant de réessayer.';error.hidden=false;}finally{if(root.isConnected)save.disabled=false;}});
    if(window.ResizeObserver){const observer=new ResizeObserver(()=>{if(root.isConnected)fit();else observer.disconnect();});observer.observe(stage);}
    preview();
  };
})();
