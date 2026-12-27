/* The demo menu a QR code opens. Prices travel in the address after #, in cents: #600-850x-950-450 (x = sold out).
   Only digits are read from the address; the dishes come from the page. */
(function(){
  var m=document.querySelector('main'),d=JSON.parse(m.getAttribute('data-m')),ul=m.querySelector('ul');
  var euro=function(c){return (c/100).toLocaleString(d.lang==='el'?'el-GR':'en-GB',{minimumFractionDigits:2,maximumFractionDigits:2})+' €';};
  var draw=function(){
    var h=location.hash.slice(1),p=/^\d{1,4}x?(-\d{1,4}x?)*$/.test(h)?h.split('-'):[],n=0;ul.textContent='';
    d.items.forEach(function(it,i){
      var v=p.length===d.items.length?p[i]:String(it[1]);if(/x$/.test(v))return;n++;
      var li=document.createElement('li'),a=document.createElement('span'),b=document.createElement('b');
      a.textContent=it[0];b.textContent=euro(parseInt(v,10));li.appendChild(a);li.appendChild(b);ul.appendChild(li);});
    if(!n){var li=document.createElement('li');li.textContent=d.none;ul.appendChild(li);}
  };
  addEventListener('hashchange',draw);draw();
})();
