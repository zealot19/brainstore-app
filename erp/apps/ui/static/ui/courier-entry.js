(function(){
  'use strict';
  window.initCourierEntry=function(root){
    root.querySelectorAll('form[data-courier-entry="baggage"]').forEach(form=>{
      if(form._courierEntry)return;form._courierEntry=true;
      const field=name=>form.elements.namedItem(name),trip=field('trip'),ticket=field('ticket');
      if(!trip||!ticket)return;
      let version=0,passengers=[];
      const status=form.querySelector('[data-passenger-status]');
      ticket.addEventListener('change',()=>{
        const option=ticket.selectedOptions&&ticket.selectedOptions[0];
        const passenger=passengers.find(row=>row.id===ticket.value)||(option?.dataset?.owner?{owner_name:option.dataset.owner,phone:option.dataset.phone}:null);
        if(passenger){field('owner_name').value=passenger.owner_name;field('phone').value=passenger.phone;}
      });
      trip.addEventListener('change',async()=>{
        const current=++version;
        passengers=[];ticket.replaceChildren();ticket.add(new Option('Sans billet',''));
        if(status)status.textContent='Chargement des voyageurs…';
        try{
          const response=await fetch(form.dataset.choices+'?trip='+encodeURIComponent(trip.value));
          if(!response.ok)throw new Error('Voyageurs indisponibles. Réessayez en sélectionnant le voyage.');
          const data=await response.json();if(current!==version)return;
          passengers=data.tickets;
          for(const row of passengers)ticket.add(new Option(row.label,row.id));
          if(status)status.textContent=passengers.length?'Sélectionnez le billet du voyageur, ou saisissez son nom et téléphone.':'Sans billet : saisissez le nom et le téléphone du voyageur.';
        }catch(error){if(current===version&&status)status.textContent=error.message;}
      });
    });
  };
})();
