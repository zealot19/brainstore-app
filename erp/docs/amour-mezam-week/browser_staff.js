async (page) => {
 const users=["am.admin", "am.direction", "am.manager.dla", "am.manager.bda", "am.ticket.dla", "am.ticket.bda", "am.cashier", "am.dispatch", "am.parcel.dla", "am.parcel.bda", "am.sales", "am.buyer", "am.store", "am.hr", "am.accountant", "am.finance", "am.employee", "am.driver.dla", "am.driver.bda"],results=[];
 for(const username of users){
  try {
   if(await page.getByRole('button',{name:'Mon compte',exact:true}).count()){
    await page.getByRole('button',{name:'Mon compte',exact:true}).dispatchEvent('click');
    await page.getByRole('button',{name:'Se déconnecter',exact:true}).dispatchEvent('click');
    await page.getByRole('textbox',{name:'Identifiant ou e-mail'}).waitFor();
   }
   await page.goto('http://127.0.0.1:8780/connexion/');
   await page.getByRole('textbox',{name:'Identifiant ou e-mail'}).fill(username);
   await page.getByRole('textbox',{name:'Mot de passe',exact:true}).fill('AmourWeek2026!');
   await page.getByRole('button',{name:'Se connecter',exact:true}).dispatchEvent('click');
   await page.waitForURL(url=>!url.pathname.includes('/connexion'));
   await page.getByRole('button',{name:'Mon compte',exact:true}).waitFor();
   const home=page.url(),heading=await page.locator('main h1').innerText();
   const identity=await page.getByRole('button',{name:'Mon compte',exact:true}).innerText();
   await page.goto('http://127.0.0.1:8780/moi/calendrier/');
   await page.getByRole('heading',{name:'Calendrier',exact:true}).waitFor();
   results.push({username,identity,home,heading,url:page.url(),calendar:true});
  } catch(e){results.push({username,error:String(e).slice(0,220),url:page.url()});break;}
 }
 return results;
}