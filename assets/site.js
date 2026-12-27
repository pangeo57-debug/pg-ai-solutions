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

  /* ---- theme toggle: light / dark, remembered per visitor ---- */
  var tb=document.querySelector('.theme');
  if(tb){var root=document.documentElement,cur=function(){return root.getAttribute('data-theme')||(matchMedia('(prefers-color-scheme: light)').matches?'light':'dark');};
    var sync=function(){tb.setAttribute('aria-pressed',cur()==='light'?'true':'false');};sync();
    tb.addEventListener('click',function(){var n=cur()==='light'?'dark':'light';root.setAttribute('data-theme',n);try{localStorage.setItem('pg-theme',n)}catch(e){}sync();});}

  /* ---- headline: one gradient across the accent phrase, sliced per word ---- */
  var paint=function(){document.querySelectorAll('.h1').forEach(function(h){var g=h.querySelectorAll('.g');if(!g.length)return;
    var L=Infinity,R=-Infinity;g.forEach(function(w){var b=w.getBoundingClientRect();L=Math.min(L,b.left);R=Math.max(R,b.right);});
    g.forEach(function(w){w.style.backgroundSize=(R-L)+'px 100%';w.style.backgroundPosition=(L-w.getBoundingClientRect().left)+'px 0';});});};
  paint();addEventListener('resize',paint);if(document.fonts)document.fonts.ready.then(paint);

  /* ---- AI agent example: pick a message, see the steps (fixed examples, no live model) ---- */
  document.querySelectorAll('.d-agent').forEach(function(d){var ex=JSON.parse(d.getAttribute('data-ex')),bs=d.querySelectorAll('.msgs button'),ol=d.querySelector('ol'),fl=d.querySelector('.flag');
    bs.forEach(function(b,i){b.addEventListener('click',function(){bs.forEach(function(o){o.setAttribute('aria-pressed',o===b?'true':'false');});ol.textContent='';
      ex[i].s.forEach(function(t,k){var li=document.createElement('li');li.textContent=t;li.style.setProperty('--d',k*140+'ms');ol.appendChild(li);});ol.className='run';fl.hidden=!ex[i].n;fl.textContent=ex[i].n;});});});

  /* ---- search result preview: runs in the browser, nothing is sent ---- */
  document.querySelectorAll('.d-seo').forEach(function(d){var inp=d.querySelectorAll('input'),st=d.querySelector('.st'),sd=d.querySelector('.sd'),fl=d.querySelector('.flag');
    var fill=function(t){inp.forEach(function(i){t=t.split('{'+i.getAttribute('data-k')+'}').join(i.value.trim()||'…');});return t;};
    var up=function(){var t=fill(d.getAttribute('data-title')),big=t.length>60;st.textContent=t;sd.textContent=fill(d.getAttribute('data-desc'));fl.textContent=d.getAttribute(big?'data-long':'data-ok');d.classList.toggle('long',big);};
    inp.forEach(function(i){i.addEventListener('input',up);});});

  /* ---- buttons that start the message for the visitor ---- */
  var start=function(text){var m=document.getElementById('f-msg');if(!m)return;
    if(!m.value||m.value===m._start)m.value=m._start=text;
    else if(m.value.indexOf(text.trim())<0)m.value=text.trim()+'\n\n'+m.value; // keep what the visitor has written
    return m;};
  document.querySelectorAll('[data-msg]').forEach(function(b){b.addEventListener('click',function(){
    if(b.closest('.starters')){var t=document.getElementById('f-msg');if(t&&t.value&&t.value!==t._start){t.focus();return;}}
    var m=start(b.getAttribute('data-msg'));if(m&&b.tagName==='BUTTON'){m.focus();m.setSelectionRange(m.value.length,m.value.length);}});});
  /* a sample site sends its visitor back here: samples.html?like=barber#contact */
  var like=/[?&]like=([a-z]+)/.exec(location.search),card=like&&document.querySelector('[data-like="'+like[1]+'"]');
  if(card)start(card.getAttribute('data-msg'));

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

    f.querySelectorAll('.who input').forEach(function(r){r.addEventListener('change',function(){f.querySelector('[name=_subject]').value=r.getAttribute('data-subj');});});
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
