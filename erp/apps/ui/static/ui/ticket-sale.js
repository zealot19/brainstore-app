(function(){
  'use strict';
  const f=document.getElementById('ticket-sale');if(!f)return;
  const input=name=>f.elements.namedItem(name);
  let data=JSON.parse(document.getElementById('ticket-sale-data').textContent),held=null,ready=false,version=0;
  const status=document.getElementById('sale-seat-state'),error=document.getElementById('sale-error');
  const money=value=>Number(value).toLocaleString('fr-FR')+' XAF';
  function payment(){const option=input('mode').selectedOptions[0],paid=option?.dataset.required==='1',cash=option?.dataset.cash==='CASH';
    document.getElementById('sale-reference').hidden=!paid||cash;
    document.getElementById('sale-total').textContent=money(paid?data.price:0);
    document.getElementById('sale-submit').disabled=!ready||!!data.error||(paid&&!data.session);
    const reserve=document.getElementById('sale-reserve');if(reserve)reserve.disabled=!ready||!!data.error;
  }
  function options(select,rows,selected,empty){select.replaceChildren();if(!rows.length)select.add(new Option(empty,''));for(const row of rows){const o=new Option(row.label,row.id);o.disabled=!!row.disabled;select.add(o);}select.value=selected||'';}
  function show(){options(input('dest'),data.destinations,data.destination,'Aucune destination');options(input('trip'),data.trips,data.trip,'Aucun départ disponible');
    options(input('seat'),[{id:'',label:'Choisir un siège'},...data.seats.map(n=>({id:String(n),label:'Siège '+n}))],'','Aucun siège disponible');
    if(input('rtrip')){options(input('rtrip'),data.return_trips||[],data.return_trip,'Aucun voyage retour ce jour');if(input('rdate')&&!input('rdate').value)input('rdate').value=data.rdate||'';}
    // Automatic attribution: the next free seat is taken in order and cannot be changed here.
    const seat=input('seat');seat.disabled=!!data.auto;
    if(data.auto&&data.seats.length){seat.value=String(data.seats[0]);setTimeout(hold,0);}
    document.getElementById('sale-session').textContent=data.session?'Session '+data.session:'Aucune session ouverte : ouvrez la caisse.';
    error.textContent=data.error||(!data.trip?'Aucun départ disponible pour ces critères.':'');ready=false;status.textContent='';payment();}
  async function release(){if(!held)return;const old=held;held=null;try{const body=new FormData();body.set('seat',old.seat);body.set('release','1');await fetch(old.url,{method:'POST',body,headers:{'X-CSRFToken':input('csrfmiddlewaretoken').value}});}catch(_){/* expires automatically */}}
  async function refresh(){const current=++version;ready=false;payment();await release();const q=new URLSearchParams({format:'json'});for(const name of ['dep','cls','tt','date','dest','trip','desk','rmode','rdate','rtrip'])if(input(name))q.set(name,input(name).value);
    try{const response=await fetch(f.dataset.choices+'?'+q);if(!response.ok)throw new Error('Choix indisponibles. Réessayez.');const next=await response.json();if(current!==version)return;data=next;show();}catch(e){if(current===version)error.textContent=e.message;}}
  async function hold(){const current=++version,seat=input('seat').value;ready=false;payment();if(held&&held.seat!==seat)await release();if(current!==version||!seat)return;status.textContent='Réservation temporaire du siège…';
    try{const body=new FormData();body.set('seat',seat);const response=await fetch(data.hold_url,{method:'POST',body,headers:{'X-CSRFToken':input('csrfmiddlewaretoken').value}});const result=await response.json();if(current!==version||input('seat').value!==seat)return;if(!response.ok||!result.ok)throw new Error(result.error||'Siège indisponible');held={seat,url:data.hold_url};ready=true;status.textContent='Siège disponible, maintenu pendant la saisie.';}catch(e){status.textContent=e.message;ready=false;}payment();}
  f.querySelectorAll('[data-trip-choice]').forEach(el=>el.addEventListener('change',refresh));input('seat').addEventListener('change',hold);input('mode').addEventListener('change',payment);
  let customerRequest=0;input('phone').addEventListener('change',async()=>{const current=++customerRequest;try{const response=await fetch(f.dataset.lookup+'?phone='+encodeURIComponent(input('phone').value));const result=await response.json();if(current!==customerRequest)return;const label=document.getElementById('sale-loyalty');label.textContent=result.found?'Client fidèle '+result.code+' · '+result.points+' point(s)':'';if(result.found){input('name').value=result.name;input('id_type').value=result.id_type;input('id_number').value=result.id_number;}}catch(_){}});
  const renew=setInterval(()=>{if(!f.isConnected){clearInterval(renew);return;}if(held&&!f._busy)hold();},40000);
  show();const auto=document.getElementById('ticket-auto-print');if(auto&&window.BSPrint){const url=new URL(location.href);url.searchParams.delete('printed');history.replaceState(null,'',url);window.BSPrint.printElement(auto);}
})();
