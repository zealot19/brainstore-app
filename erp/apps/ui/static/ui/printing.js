/* Per-workstation print routing. Payment requests never travel through this module. */
(function () {
  'use strict';
  const script = document.currentScript;
  const company = script.dataset.printCompany || 'default';
  const configUrl = script.dataset.printConfig;
  const key = 'brainstore:printing:' + company;
  const legacy = {parcel_receipt:'recu_colis',parcel_label:'etiquette_colis',parcel_manifest:'bordereau_colis',baggage_ticket:'ticket_bagage',baggage_label:'etiquette_bagage'};
  const defaults = {url:'http://127.0.0.1:9113',token:'',printers:{}};
  let cachedConfig;
  function read() {
    try { const value = JSON.parse(localStorage.getItem(key) || '{}'); return {...defaults,...value,printers:value.printers || {}}; }
    catch (_) { return {...defaults,printers:{}}; }
  }
  function save(value) { localStorage.setItem(key, JSON.stringify(value)); }
  function agentUrl(raw) {
    const url = new URL(raw || defaults.url);
    if (!['http:','https:'].includes(url.protocol) || !['localhost','127.0.0.1','[::1]'].includes(url.hostname) || url.username || url.password || url.pathname !== '/' || url.search || url.hash) throw new Error('Choisissez l’adresse locale de l’agent de ce poste.');
    return url.origin;
  }
  async function agent(path, body, timeout=5000) {
    const prefs=read(), controller=new AbortController();
    const timer=setTimeout(()=>controller.abort(),timeout);
    try {
      const response=await fetch(agentUrl(prefs.url)+path,{method:body?'POST':'GET',headers:{'Content-Type':'application/json','X-Print-Token':prefs.token},body:body?JSON.stringify(body):undefined,signal:controller.signal,credentials:'omit'});
      const result=await response.json();
      if(!response.ok) { const error=new Error(result.error || 'Agent indisponible.'); error.uncertain=!!result.uncertain; throw error; }
      return result;
    } finally { clearTimeout(timer); }
  }
  const esc = value => String(value || '').replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  async function config() {
    if(!cachedConfig) cachedConfig=fetch(configUrl,{credentials:'same-origin'}).then(async r=>r.ok?r.json():{}).catch(()=>({}));
    return cachedConfig;
  }
  async function printable(element,code) {
    if(element.dataset.printUrl) {
      const response=await fetch(element.dataset.printUrl,{credentials:'same-origin'});
      if(!response.ok) throw new Error('Le document ne peut pas être chargé.');
      return response.text();
    }
    const scope=element.closest('.sheet') || document;
    const paper=scope.querySelector('.paper');
    if(!paper) throw new Error('Ouvrez d’abord l’aperçu du document.');
    const custom=paper.querySelector('[data-html-source]');
    if(custom) return new TextDecoder().decode(Uint8Array.from(atob(custom.dataset.htmlSource),c=>c.charCodeAt(0)));
    const body=paper.cloneNode(true);
    body.querySelectorAll('script,iframe,object,embed,input,button,select,textarea').forEach(n=>n.remove());
    body.querySelectorAll('*').forEach(n=>Array.from(n.attributes).filter(a=>a.name.startsWith('on')).forEach(a=>n.removeAttribute(a.name)));
    const c=await config(), size=c.paper && c.paper[code] || {width:210,height:297};
    const link=document.querySelector('link[href*="ui/app.css"]');
    const css=link?await fetch(link.href).then(r=>r.text()):'';
    const signatures=(['trip_manifest','trip_ledger'].includes(code)?c.trip_signatures:code.startsWith('parcel_')||code.startsWith('baggage_')?c.courier_signatures:[])||[];
    return '<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>'+esc(c.name || 'Document')+'</title><style>'+css+'</style><style>@page{size:'+Number(size.width)+'mm '+(Number(size.height)?Number(size.height)+'mm':'auto')+';margin:4mm}html,body{background:white!important;color:'+esc(c.ink || '#111111')+'!important;margin:0;font:11px Arial,sans-serif}.paper{margin:0!important;padding:0!important;border:0!important;box-shadow:none!important;width:auto!important;max-width:100%!important}table{width:100%;max-width:100%}td,th{overflow-wrap:anywhere}.print-head{display:flex;gap:12px;border-bottom:2px solid '+esc(c.accent || '#999999')+';padding:5px;margin-bottom:10px}.print-head img{max-height:40px;max-width:100px}.print-signatures{display:flex;justify-content:space-around;margin-top:30px}.print-signatures span{border-top:1px solid #aaa;padding:5px}.print-footer{text-align:center;font-size:9px;margin-top:15px}</style></head><body><header class="print-head">'+(c.logo?'<img alt="Logo" src="'+esc(c.logo)+'">':'')+'<div><strong>'+esc(c.name)+'</strong><div>'+esc(c.slogan)+'</div><div>'+esc(c.address)+' '+esc(c.phone)+'</div></div></header>'+body.outerHTML+'<div class="print-signatures">'+signatures.map(s=>'<span>'+esc(s)+'</span>').join('')+'</div><footer class="print-footer">'+esc(c.footer)+(c.generated?'<div>Généré le '+esc(new Date().toLocaleString())+'</div>':'')+'</footer></body></html>';
  }
  function browserPrint(html) {
    return new Promise((resolve,reject)=>{
      const frame=document.createElement('iframe');
      frame.title='Document à imprimer'; frame.style.cssText='position:fixed;width:1px;height:1px;left:-10000px;border:0';
      frame.onload=async()=>{
        try {
          const doc=frame.contentDocument;
          if(doc.fonts) await doc.fonts.ready;
          await Promise.all(Array.from(doc.images).map(img=>img.complete?Promise.resolve():new Promise(r=>{img.onload=r;img.onerror=r;})));
          frame.contentWindow.focus();frame.contentWindow.print();resolve({submitted:false,browser:true});
          setTimeout(()=>frame.remove(),60000);
        } catch(error) { frame.remove();reject(error); }
      };
      frame.srcdoc=html;document.body.appendChild(frame);
    });
  }
  function notice(message) {
    if(window.BS && window.BS.toast) window.BS.toast(message,'info');
    else window.alert(message);
  }
  async function route(code,html,jobId) {
    const prefs=read();
    const printer=prefs.printers[code];
    if(!printer) return browserPrint(html);
    // Failures before POST are safe to fall back automatically. After POST, paper may already be queued.
    try { const result=await agent('/printers');if(!Array.isArray(result.printers)||!result.printers.includes(printer)) throw new Error('Imprimante absente.'); }
    catch(error) { notice('Agent indisponible : ouverture de la boîte d’impression du navigateur.');return browserPrint(html); }
    try {
      const result=await agent('/print',{job_id:jobId,printer,html},100000);
      if(!result.printed && !result.submitted) throw new Error('Envoi non confirmé.');
      notice('Document transmis à '+printer+'. Vérifiez la sortie papier.');
      return {submitted:true,printer,job_id:jobId};
    } catch(error) {
      if(window.confirm('L’impression n’est pas confirmée. Vérifiez la file et la sortie papier pour éviter un doublon. Ouvrir la boîte du navigateur pour réimprimer ?')) return browserPrint(html);
      return {submitted:false,uncertain:true,job_id:jobId};
    }
  }
  async function printElement(element) {
    if(element.dataset.printBusy) return;
    element.dataset.printBusy='1';const disabled=element.disabled;element.disabled=true;
    const code=element.dataset.printDoc || (element.closest('[data-print-doc]')||{}).dataset?.printDoc || 'report';
    try {return await route(code,await printable(element,code),crypto.randomUUID());}
    catch(error) {notice(error.message || 'Impression impossible.');}
    finally {delete element.dataset.printBusy;element.disabled=disabled;}
  }
  async function setup(root) {
    const form=root.querySelector('[data-printer-settings]');if(!form)return;
    if(form.dataset.printReady)return;
    form.dataset.printReady='1';
    let prefs=read();
    const url=form.querySelector('[name=agent_url]'),token=form.querySelector('[name=pairing_token]'),status=form.querySelector('[role=status]');
    url.value=prefs.url;token.value=prefs.token;
    form.addEventListener('submit',async e=>{
      e.preventDefault();
      try {prefs={...read(),url:agentUrl(url.value),token:token.value.trim()};save(prefs);status.textContent='Connexion…';
        const result=await agent('/printers');if(!Array.isArray(result.printers))throw new Error('Réponse invalide.');
        form.querySelectorAll('[data-printer-code]').forEach(select=>{
          const code=select.dataset.printerCode;select.replaceChildren(new Option('Boîte d’impression du navigateur',''));
          result.printers.forEach(name=>select.add(new Option(name,name)));
          if(prefs.printers[code] && !result.printers.includes(prefs.printers[code])) select.add(new Option(prefs.printers[code]+' (indisponible)',prefs.printers[code]));
          select.value=prefs.printers[code]||'';select.disabled=false;
        });status.textContent=result.printers.length+' imprimante(s) disponible(s).';
      }catch(error){status.textContent='Agent injoignable ou jumelage refusé. Vérifiez le code, les permissions du navigateur et le démarrage de l’agent.';}
    });
    form.querySelectorAll('[data-printer-code]').forEach(select=>{
      const selected=prefs.printers[select.dataset.printerCode];if(selected){select.add(new Option(selected,selected));select.value=selected;}
      select.addEventListener('change',()=>{const next=read();next.printers[select.dataset.printerCode]=select.value;save(next);status.textContent='Choix enregistré sur ce poste.';});
    });
  }
  window.BSPrint={printElement,route,browserPrint,read,save,agentUrl,init:setup};
  setup(document);
})();
