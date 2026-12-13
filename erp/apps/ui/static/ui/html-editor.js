(function(){
  'use strict';
  window.initHtmlEditor=function(root){
    if(!root||root._htmlEditor)return;root._htmlEditor=true;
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
    save.addEventListener('click',async()=>{if(save.disabled)return;save.disabled=true;error.hidden=true;try{const result=await window.BS.post(root.dataset.saveUrl,{source:source.value});if(result&&!result.ok&&result.error){error.textContent=result.error;error.hidden=false;}}catch(e){error.textContent='Enregistrement non confirmé. Vérifiez la version avant de réessayer.';error.hidden=false;}finally{if(root.isConnected)save.disabled=false;}});
    if(window.ResizeObserver){const observer=new ResizeObserver(()=>{if(root.isConnected)fit();else observer.disconnect();});observer.observe(stage);}
    preview();
  };
})();
