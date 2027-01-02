/* PG AI Solutions — site.js: consent, theme, examples, contact form */
(function(){
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---- privacy-conscious analytics: GA4 loads only after explicit consent and only when configured ---- */
  var analytics=window.PG_ANALYTICS||{id:''}, consentKey='pg-analytics-consent';
  var getConsent=function(){try{return localStorage.getItem(consentKey)}catch(e){return null}};
  var track=function(name,params){if(getConsent()==='accepted'&&typeof gtag==='function')gtag('event',name,params||{})};
  var enableAnalytics=function(){
    if(!analytics.id||getConsent()!=='accepted'||document.querySelector('script[data-pg-ga]'))return;
    window.dataLayer=window.dataLayer||[];
    window.gtag=function(){window.dataLayer.push(arguments)};
    gtag('js',new Date());gtag('config',analytics.id,{anonymize_ip:true});
    var s=document.createElement('script');s.async=true;s.dataset.pgGa='';s.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(analytics.id);document.head.appendChild(s);
  };
  if(analytics.id){
    enableAnalytics();
    if(!getConsent()){
      var el=document.createElement('aside'), lang=document.documentElement.lang==='el'?'el':'en';
      el.className='analytics-consent';
      el.setAttribute('role','region');
      el.setAttribute('aria-label',lang==='el'?'Ρυθμίσεις στατιστικών':'Analytics consent');
      el.innerHTML=lang==='el'
        ?'<p>Χρησιμοποιούμε προαιρετικά στατιστικά Google Analytics για να βελτιώσουμε τον ιστότοπο.</p><button type="button" data-consent="accept">Αποδοχή</button><button type="button" data-consent="decline" class="line">Όχι</button><a href="privacy.html">Πολιτική απορρήτου</a>'
        :'<p>We use optional Google Analytics to improve this website.</p><button type="button" data-consent="accept">Accept</button><button type="button" data-consent="decline" class="line">Decline</button><a href="privacy.html">Privacy policy</a>';
      document.body.appendChild(el);
      el.addEventListener('click',function(e){
        var b=e.target.closest('[data-consent]');if(!b)return;
        var value=b.getAttribute('data-consent')==='accept'?'accepted':'declined';
        try{localStorage.setItem(consentKey,value)}catch(ex){}
        el.remove();if(value==='accepted')enableAnalytics();
      });
    }
  }

  /* ---- consent-gated meaningful interaction events ---- */
  document.querySelectorAll('a').forEach(function(a){
    a.addEventListener('click',function(){
      var href=a.getAttribute('href')||'', text=(a.textContent||'').trim().replace(/\s+/g,' ').slice(0,80);
      if(href.indexOf('tel:')===0)track('phone_click',{link_url:href});
      else if(href.indexOf('mailto:')===0)track('email_click',{link_url:href});
      else if(a.classList.contains('btn'))track('cta_click',{cta_text:text,link_url:href});
      else if(href.indexOf('work.html')===0||href.indexOf('#')===0&&a.closest('.wcard'))track('project_link_click',{link_url:href,link_text:text});
      else if(href.indexOf('services.html')===0)track('service_link_click',{link_url:href,link_text:text});
      else if(a.closest('nav'))track('navigation_click',{link_url:href,link_text:text});
    });
  });

  /* ---- night is the default, the switch remembers day ---- */
  var tb=document.querySelector('.theme');
  if(tb){var root=document.documentElement,meta=document.querySelector('meta[name=theme-color]'),day=function(){return root.getAttribute('data-theme')==='light';};
    var sync=function(){tb.setAttribute('aria-pressed',day()?'true':'false');if(meta)meta.content=day()?'#D5E3EF':'#06080F';};sync();
    tb.addEventListener('click',function(){var n=day()?'dark':'light';root.setAttribute('data-theme',n);try{localStorage.setItem('pg-theme',n)}catch(e){}sync();});}

  /* ---- the phone menu closes when a link on the same page is tapped ---- */
  var menu=document.getElementById('menu');
  if(menu&&menu.hidePopover)menu.addEventListener('click',function(e){if(e.target.closest('a')&&menu.matches(':popover-open'))menu.hidePopover();});
  /* browsers from before 2023: the button goes to the same links in the footer */
  else if(menu){var mb=document.querySelector('.mbtn');if(mb)mb.addEventListener('click',function(){document.querySelector('.ft').scrollIntoView();});}

  /* ---- services: one is always open, and a link to #s3 opens the third ---- */
  var svcs=[].slice.call(document.querySelectorAll('.svc'));
  if(svcs.length){
    var show=function(d){svcs.forEach(function(o){o.open=o===d;});};
    svcs.forEach(function(d){d.querySelector('summary').addEventListener('click',function(e){e.preventDefault();show(d);});});
    var jump=function(){var d=svcs.filter(function(o){return '#'+o.id===location.hash;})[0];if(d){show(d);d.scrollIntoView({block:matchMedia('(max-width:900px)').matches?'start':'center'});}};
    jump();addEventListener('hashchange',jump);
  }

  /* ---- AI agent example: pick a message, see the steps (fixed examples, no live model) ---- */
  document.querySelectorAll('.d-agent').forEach(function(d){var ex=JSON.parse(d.getAttribute('data-ex')),bs=d.querySelectorAll('.msgs button'),ol=d.querySelector('ol'),fl=d.querySelector('.flag');
    bs.forEach(function(b,i){b.addEventListener('click',function(){bs.forEach(function(o){o.setAttribute('aria-pressed',o===b?'true':'false');});ol.textContent='';
      ex[i].s.forEach(function(t,k){var li=document.createElement('li');li.textContent=t;li.style.setProperty('--d',k*140+'ms');ol.appendChild(li);});ol.className='run';fl.hidden=!ex[i].n;fl.textContent=ex[i].n;});});});

  /* ---- search result preview: runs in the browser, nothing is sent ---- */
  document.querySelectorAll('.d-seo').forEach(function(d){var inp=d.querySelectorAll('input'),st=d.querySelector('.st'),sd=d.querySelector('.sd'),fl=d.querySelector('.flag');
    var fill=function(t){inp.forEach(function(i){t=t.split('{'+i.getAttribute('data-k')+'}').join(i.value.trim()||'…');});return t;};
    var up=function(){var t=fill(d.getAttribute('data-title')),big=t.length>60;st.textContent=t;sd.textContent=fill(d.getAttribute('data-desc'));fl.textContent=d.getAttribute(big?'data-long':'data-ok');d.classList.toggle('long',big);};
    inp.forEach(function(i){i.addEventListener('input',up);});});

  /* ---- contact sentence: a service button fills in the first gap, gaps grow with their text ---- */
  var say=document.querySelector('.say-it');
  if(say){
    var pick=say.querySelector('select'),gaps=say.querySelectorAll('input'),grows=window.CSS&&CSS.supports('field-sizing','content');
    var fit=function(){if(grows)return;gaps.forEach(function(i){i.size=Math.max(3,(i.value||i.placeholder).length);});pick.style.width=(pick.options[pick.selectedIndex].text.length*.56+1.1)+'em';};
    fit();say.addEventListener('input',fit);pick.addEventListener('change',fit);
    document.querySelectorAll('[data-want]').forEach(function(b){b.addEventListener('click',function(){pick.selectedIndex=+b.getAttribute('data-want');pick.dispatchEvent(new Event('change'));});});
  }

  /* ---- contact form: AJAX with plain-POST fallback ---- */
  var f=document.querySelector('form.cf');
  if(f&&window.fetch&&window.FormData){
    var T=JSON.parse(f.getAttribute('data-t')),btn=f.querySelector('button[type=submit]'),lbl=btn.querySelector('span'),note=f.querySelector('.note');
    var submitKey='pg-form-submit-until', coolDown=45000;
    f.querySelector('[name="_form_started"]').value=String(Date.now());
    var lock=function(){
      var until=0;try{until=Number(localStorage.getItem(submitKey)||0)}catch(e){}
      if(until>Date.now()){
        btn.disabled=true;lbl.textContent=T.send;
        note.className='note err';note.textContent=document.documentElement.lang==='el'
          ?'Περιμένετε λίγο πριν στείλετε νέο μήνυμα.'
          :'Please wait before sending another message.';
        setTimeout(lock,Math.max(1000,until-Date.now()));
      }else{
        btn.disabled=false;note.textContent='';
      }
    };lock();

    var turnstileKey=window.PG_TURNSTILE_SITE_KEY||'';
    if(turnstileKey&&!document.querySelector('script[data-pg-turnstile]')){
      var ts=document.createElement('script');
      ts.src='https://challenges.cloudflare.com/turnstile/v0/api.js';
      ts.async=true;ts.defer=true;ts.dataset.pgTurnstile='';
      var wrap=document.createElement('div');
      wrap.className='cf-turnstile';wrap.dataset.turnstile=turnstileKey;f.insertBefore(wrap,btn);
      ts.onload=function(){if(window.turnstile)window.turnstile.render(wrap,{sitekey:turnstileKey})};
      document.head.appendChild(ts);
    }

    var want=f.querySelector('[name=Interest]'),subject=function(){f.querySelector('[name=_subject]').value=f.getAttribute(want.options[want.selectedIndex].hasAttribute('data-subj')?'data-subj2':'data-subj');};
    want.addEventListener('change',subject);
    f.addEventListener('submit',function(e){
      e.preventDefault();if(btn.disabled)return;
      var fd=new FormData(f);if(fd.get('_gotcha'))return;
      var started=Number(fd.get('_form_started')||0);
      if(!started||Date.now()-started<1500){note.className='note err';note.textContent=document.documentElement.lang==='el'?'Το μήνυμα δεν στάλθηκε. Προσπαθήστε ξανά.':'The message was not sent. Please try again.';return;}
      if(turnstileKey&&!fd.get('cf-turnstile-response')){note.className='note err';note.textContent=document.documentElement.lang==='el'?'Ολοκληρώστε τον έλεγχο ασφαλείας και δοκιμάστε ξανά.':'Complete the security check and try again.';return;}
      try{localStorage.setItem(submitKey,String(Date.now()+coolDown))}catch(ex){}
      btn.disabled=true;lbl.textContent=T.sending;note.className='note';note.textContent='';
      var controller=new AbortController(),timeout=setTimeout(function(){controller.abort()},15000);
      fetch(f.action,{method:'POST',headers:{Accept:'application/json'},body:fd,signal:controller.signal})
        .then(function(r){clearTimeout(timeout);return r})
        .then(function(r){if(!r.ok)throw 0;return r.json();})
        // Formspree answers {ok:true} when the message was accepted for delivery;
        // anything else (errors, limits) is shown as a failure, never as "sent".
        .then(function(j){if(!j||j.ok!==true)throw 0;track('form_submit_success',{form_name:'contact'});lbl.textContent=T.sent;note.className='note ok';note.textContent=T.thanks;f.reset();setTimeout(lock,coolDown);})
        .catch(function(){clearTimeout(timeout);track('form_submit_failure',{form_name:'contact'});lbl.textContent=T.send;note.className='note err';note.textContent=T.fail;setTimeout(lock,coolDown);});
    });
  }
})();
