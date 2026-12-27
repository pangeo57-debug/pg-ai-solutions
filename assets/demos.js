/* PG AI Solutions: the things visitors try (bookings, cart, menu, before and after, request list).
   Everything runs in the browser and nothing is sent. Texts come from the page (scripts/samples.py, scripts/build.py). */
(function(){
  var each=function(q,f,r){Array.prototype.forEach.call((r||document).querySelectorAll(q),f);};
  var el=function(tag,cls,text){var e=document.createElement(tag);if(cls)e.className=cls;if(text!=null)e.textContent=text;return e;};
  var btn=function(cls,text,label){var b=el('button',cls,text);b.type='button';if(label)b.setAttribute('aria-label',label);return b;};
  var euro=function(c,lang){return (c/100).toLocaleString(lang==='el'?'el-GR':'en-GB',{minimumFractionDigits:2,maximumFractionDigits:2})+' €';};
  var fill=function(t,o){return t.replace(/\{(\w)\}/g,function(m,k){return k in o?o[k]:m;});};
  var uid=0;
  /* 'New site' inside a sentence is 'new site'; E-shop, AI and SEO stay */
  var low=function(t){return /^.[a-zά-ώ ]/.test(t)?t.charAt(0).toLowerCase()+t.slice(1):t;};
  /* one choice out of a few, as real radio buttons */
  var radios=function(box,labels,on,pick){var n='d'+(++uid);labels.forEach(function(l,i){var a=el('label'),r=el('input');r.type='radio';r.name=n;r.checked=i===on;r.addEventListener('change',function(){pick(i);});a.appendChild(r);a.appendChild(el('span','',l));box.appendChild(a);});};

  /* ---- bookings: half-hour steps from 10:00 to 18:00; a time shows only if the whole service fits ---- */
  each('.d-book',function(d){
    var B=JSON.parse(d.getAttribute('data-b')),SLOTS=16,s=0,day=0,at=-1,booked=[],q=function(x){return d.querySelector(x);},box={};
    each('[data-g]',function(g){box[g.getAttribute('data-g')]=g;},d);
    var clock=function(i){return (10+Math.floor(i/2))+':'+(i%2?'30':'00');};
    var busy=function(){return B.taken[day].concat(booked.filter(function(x){return x[3]===day;}));};
    var fits=function(i){var end=i+B.services[s][1];return end<=SLOTS&&busy().every(function(x){return end<=x[0]||i>=x[0]+x[1];});};
    var block=function(ol,x,cls){var li=el('li',cls);li.style.gridRow=(x[0]+1)+' / span '+x[1];li.appendChild(el('b','',clock(x[0])));li.appendChild(el('span','',x[2]));ol.appendChild(li);};
    var draw=function(msg){
      var free=[],i;for(i=0;i<SLOTS;i++)if(fits(i))free.push(i);if(free.indexOf(at)<0)at=-1;
      box.time.textContent='';free.forEach(function(i){var b=btn('',clock(i));b.setAttribute('aria-pressed',i===at?'true':'false');b.setAttribute('data-i',i);box.time.appendChild(b);});
      if(!free.length)box.time.appendChild(el('p','',B.none));
      var o={s:B.services[s][0],d:B.days[day],t:clock(at)};
      q('.say').textContent=msg||(at<0?(free.length?B.pick:''):fill(B.ready,o));q('[data-go]').disabled=at<0;q('[data-again]').hidden=!booked.length;
      q('.cal .dl b').textContent=B.days[day];var ol=q('.cal ol');ol.textContent='';
      for(i=0;i<SLOTS;i+=2){var h=el('li','hr',clock(i));h.style.gridRow=(i+1)+' / span 2';ol.appendChild(h);}
      busy().forEach(function(x){block(ol,x,x.length>3?'ap mine':'ap');});
      if(at>=0)block(ol,[at,B.services[s][1],B.mine+', '+B.services[s][0].toLowerCase()],'ap maybe');
    };
    radios(box.service,B.services.map(function(x){return x[0]+', '+x[1]*30+' '+B.min;}),0,function(i){s=i;draw();});
    radios(box.day,B.days,0,function(i){day=i;at=-1;draw();});
    box.time.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;at=+b.getAttribute('data-i');draw();var n=box.time.querySelector('[aria-pressed=true]');if(n)n.focus();});
    q('[data-go]').addEventListener('click',function(){if(at<0)return;var o={d:B.days[day],t:clock(at)};booked.push([at,B.services[s][1],B.mine+', '+B.services[s][0].toLowerCase(),day]);at=-1;draw(fill(B.done,o));q('[data-again]').focus();});
    q('[data-again]').addEventListener('click',function(){booked=[];at=-1;draw();});
    draw();
  });

  /* ---- cart: whole cents, never more than the stock ---- */
  each('.d-cart',function(d){
    var C=JSON.parse(d.getAttribute('data-c')),lang=d.getAttribute('data-lang'),n=C.start.slice(),way=1,ul=d.querySelector('.lines'),sum=d.querySelector('.sum'),hint=d.querySelector('.hint');
    var rows=C.items.map(function(it,i){
      var li=el('li'),a=el('div'),st=el('div','step'),less=btn('','−',C.less+': '+it[0]),q=el('output','',''),more=btn('','+',C.more+': '+it[0]),left=el('small');
      a.appendChild(el('b','',it[0]));a.appendChild(el('span','',euro(it[1],lang)+' '+C.each));a.appendChild(left);
      less.addEventListener('click',function(){if(n[i]>0){n[i]--;draw();}});more.addEventListener('click',function(){if(n[i]<it[2]){n[i]++;draw();}});
      st.appendChild(less);st.appendChild(q);st.appendChild(more);li.appendChild(a);li.appendChild(st);ul.appendChild(li);return {less:less,more:more,q:q,left:left};});
    var line=function(a,b,cls){var w=el('div',cls);w.appendChild(el('dt','',a));w.appendChild(el('dd','',b));sum.appendChild(w);};
    var draw=function(){
      var goods=0;rows.forEach(function(r,i){goods+=n[i]*C.items[i][1];r.q.textContent=n[i];r.less.setAttribute('aria-disabled',n[i]<1);r.more.setAttribute('aria-disabled',n[i]>=C.items[i][2]);
        var l=C.items[i][2]-n[i];r.left.textContent=l<1?C.all:l<4?fill(C.left,{n:l}):'';});
      var fee=way===1&&goods>0&&goods<C.free?C.fee:0;sum.textContent='';
      line(C.goods,euro(goods,lang));line(C.ship,fee?euro(fee,lang):C.zero);line(C.total,euro(goods+fee,lang),'tot');
      hint.textContent=!goods?C.empty:way===0?'':goods<C.free?fill(C.hint,{n:euro(C.free-goods,lang)}):C.ok;};
    radios(d.querySelector('.opts'),C.ways,1,function(i){way=i;draw();});draw();
  });

  /* ---- menu: what the shop changes, what the customer sees, and a QR code that opens it ---- */
  each('.d-menu',function(d){
    var M=JSON.parse(d.getAttribute('data-m')),lang=d.getAttribute('data-lang'),it=M.items.map(function(x){return {name:x[0],c:x[1],out:false};}),own=d.querySelector('.own ul'),see=d.querySelector('.paper ul'),code=d.querySelector('.qr span');
    var rows=it.map(function(x){
      var li=el('li'),st=el('div','step'),less=btn('','−',M.less+': '+x.name),p=el('output'),more=btn('','+',M.more+': '+x.name),lab=el('label'),ch=el('input');
      ch.type='checkbox';ch.setAttribute('aria-label',M.out+': '+x.name);less.addEventListener('click',function(){if(x.c>50){x.c-=50;draw();}});more.addEventListener('click',function(){if(x.c<9950){x.c+=50;draw();}});ch.addEventListener('change',function(){x.out=ch.checked;draw();});
      lab.appendChild(ch);lab.appendChild(el('span','',M.out));st.appendChild(less);st.appendChild(p);st.appendChild(more);li.appendChild(el('b','',x.name));li.appendChild(st);li.appendChild(lab);own.appendChild(li);return p;});
    var draw=function(){
      see.textContent='';it.forEach(function(x,i){rows[i].textContent=euro(x.c,lang);if(x.out)return;var li=el('li');li.appendChild(el('span','',x.name));li.appendChild(el('b','',euro(x.c,lang)));see.appendChild(li);});
      if(!see.children.length)see.appendChild(el('li','',M.none));
      var hash='#'+it.map(function(x){return x.c+(x.out?'x':'');}).join('-'),href=new URL('demo/menu.html'+hash,location.href).href,q=window.pgQR&&window.pgQR(href);
      each('.qr a',function(a){a.setAttribute('href','demo/menu.html'+hash);},d);
      code.textContent='';if(q){var s=document.createElementNS('http://www.w3.org/2000/svg','svg'),p=document.createElementNS('http://www.w3.org/2000/svg','path');s.setAttribute('viewBox','0 0 '+q.size+' '+q.size);s.setAttribute('shape-rendering','crispEdges');p.setAttribute('d',q.path);s.appendChild(p);code.appendChild(s);}
    };draw();
  });

  /* ---- before and after ---- */
  each('.cmp input',function(r){var w=r.parentNode,f=function(){w.style.setProperty('--p',r.value+'%');};r.addEventListener('input',f);f();});

  /* ---- the request list ---- */
  each('form.plan',function(f){
    var P=JSON.parse(f.getAttribute('data-p')),req=f.querySelector('.req'),ul=f.querySelector('.res ul'),use=f.querySelector('[data-use]'),cp=f.querySelector('[data-copy]'),text='';
    var on=function(n){return Array.prototype.map.call(f.querySelectorAll('input[name="'+n+'"]:checked'),function(i){return +i.value;});};
    var draw=function(){
      var k=P.kind[1][on('p-kind')[0]],does=on('p-does').map(function(i){return P.does[1][i];}),have=on('p-have'),need=[];
      var lines=[P.want+': '+low(k[1])+', '+low(P.pages[1][on('p-pages')[0]])+'.'];
      if(does.length)lines.push(P.does_l+': '+does.map(function(x){return low(x[1]);}).join(', ')+'.');
      if(have.length)lines.push(P.have_l+': '+have.map(function(i){return low(P.have[1][i][1]);}).join(', ')+'.');
      [k].concat(does).forEach(function(x){if(x[2])need.push(x[2]);});P.have[1].forEach(function(x,i){if(x[2]&&have.indexOf(i)<0)need.push(x[2]);});
      text=lines.join('\n');req.textContent=text;ul.textContent='';need.forEach(function(x){ul.appendChild(el('li','',x));});use.setAttribute('data-msg',text+'\n\n'+P.biz);cp.textContent=P.copy;};
    f.addEventListener('change',draw);f.addEventListener('submit',function(e){e.preventDefault();});
    cp.addEventListener('click',function(){var no=function(){cp.textContent=P.nocopy;};if(!navigator.clipboard)return no();navigator.clipboard.writeText(text).then(function(){cp.textContent=P.copied;},no);});
    draw();
  });
})();
