/* PG AI Solutions: the street map.
   .map.live  = home page. The PG mark turns into a route, the route is improved step by step, visitors add stops.
   .map.still = inner page headers. One solved route, no interaction.
   The last step is always the exact shortest open route from the start (Held-Karp over street distances). */
(function(){
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var MARK=['M12 54 V10 H30 A11 11 0 0 1 30 32 H12','M83 20 C80 14 74 10 66 10 C54 10 48 20 48 32 C48 44 54 54 66 54 C75 54 82 47 84 36 H68'];
  var io3=function(t){return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;},out4=function(t){return 1-Math.pow(1-t,4);};
  var clamp=function(v){return Math.max(0,Math.min(1,v));};

  function rng(s){return function(){s=(s*16807)%2147483647;return s/2147483647;};}

  function StreetMap(el){
    var live=el.classList.contains('live'),c=el.querySelector('canvas'),x=c.getContext('2d');
    var W,H,dpr,cell,nodes,adj,edges,safe,stops=[],order=[],SP={},N=420,col={},r=rng(live?77:4211);
    var cur,from,to,t0=0,dur=1,queue=[],phase='idle',street=0,raf=0,vis=false,started=false,run=0,exact=null,pop={},markIn=1,trav=0,last=0;

    function colors(){var g=getComputedStyle(document.documentElement);['street','avenue','ink','bg','sky','pink','glow'].forEach(function(k){col[k]=g.getPropertyValue('--'+k).trim();});}

    /* ---- streets: a turned city grid with missing blocks, wider avenues and one diagonal ---- */
    function build(){
      var b=el.getBoundingClientRect();W=Math.round(b.width);H=Math.round(b.height);dpr=Math.min(2,devicePixelRatio||1);
      c.width=W*dpr;c.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);
      var small=W<560;cell=small?38:58;var g=rng(small?911:2024),a=-.42,ca=Math.cos(a),sa=Math.sin(a),R=Math.ceil(Math.hypot(W,H)/cell/2)+2;
      nodes=[];var id={},i,j,k;
      for(i=-R;i<=R;i++)for(j=-R;j<=R;j++){var u=i*cell*1.18+(g()-.5)*cell*.16,v=j*cell*.86+(g()-.5)*cell*.16,px=W/2+u*ca-v*sa,py=H/2+u*sa+v*ca;
        if(px<-cell*1.5||py<-cell*1.5||px>W+cell*1.5||py>H+cell*1.5)continue;id[i+','+j]=nodes.length;nodes.push({x:px,y:py,i:i,j:j});}
      edges=[];adj=nodes.map(function(){return [];});
      var add=function(p,q,w){if(p===undefined||q===undefined)return;var d=Math.hypot(nodes[p].x-nodes[q].x,nodes[p].y-nodes[q].y);edges.push([p,q,w]);adj[p].push([q,d]);adj[q].push([p,d]);};
      nodes.forEach(function(n,p){var aj=(n.j%4+4)%4===0,ai=(n.i%4+4)%4===1;
        if(aj||g()>.17)add(p,id[(n.i+1)+','+n.j],aj?1:0);
        if(ai||g()>.17)add(p,id[n.i+','+(n.j+1)],ai?1:0);
        if(n.i-n.j===1)add(p,id[(n.i+1)+','+(n.j+1)],1);});
      safe={x0:W*(live?.07:.26),x1:W*.93,y0:H*.09,y1:H*(live?.82:.88)};
      if(!small&&live)safe={x0:W*.12,x1:W*.9,y0:H*.13,y1:H*.84};
      SP={};
    }
    function ok(n){return n.x>safe.x0&&n.x<safe.x1&&n.y>safe.y0&&n.y<safe.y1&&adj[nodes.indexOf(n)].length>1;}

    function paths(s){if(SP[s])return SP[s];var d=new Float64Array(nodes.length).fill(1e9),prev=new Int32Array(nodes.length).fill(-1),done=new Uint8Array(nodes.length),n=nodes.length,i,k;d[s]=0;
      for(k=0;k<n;k++){var u=-1,m=1e9;for(i=0;i<n;i++)if(!done[i]&&d[i]<m){m=d[i];u=i;}if(u<0)break;done[u]=1;adj[u].forEach(function(e){if(d[u]+e[1]<d[e[0]]){d[e[0]]=d[u]+e[1];prev[e[0]]=u;}});}
      return SP[s]={d:d,prev:prev};}
    function dist(a,b){return paths(a).d[b];}
    function len(o){var t=0;for(var i=1;i<o.length;i++)t+=dist(o[i-1],o[i]);return t;}

    function pick(n){var cand=nodes.filter(ok),sel=[],gap=cell*2.1,tries=0;
      while(sel.length<n&&tries++<900){var q=cand[Math.floor(r()*cand.length)];if(!q)break;var p=nodes.indexOf(q);if(sel.indexOf(p)<0&&sel.every(function(s){return Math.hypot(nodes[s].x-q.x,nodes[s].y-q.y)>gap*(tries>400?.55:1);})&&(!sel.length||dist(sel[0],p)<1e8))sel.push(p);}
      return sel;}

    /* exact shortest open route that starts at the first stop */
    function best(s){var n=s.length-1,full=1<<n,D=[],P=[],m,i,j;if(n<2)return s.slice();
      for(m=0;m<full;m++){D.push(new Float64Array(n).fill(1e9));P.push(new Int8Array(n).fill(-1));}
      for(i=0;i<n;i++)D[1<<i][i]=dist(s[0],s[i+1]);
      for(m=1;m<full;m++)for(i=0;i<n;i++){if(!(m>>i&1)||D[m][i]>1e8)continue;for(j=0;j<n;j++){if(m>>j&1)continue;var q=m|1<<j,v=D[m][i]+dist(s[i+1],s[j+1]);if(v<D[q][j]){D[q][j]=v;P[q][j]=i;}}}
      var e=0;for(i=1;i<n;i++)if(D[full-1][i]<D[full-1][e])e=i;var o=[],mm=full-1;while(e>=0){o.unshift(s[e+1]);var pe=P[mm][e];mm^=1<<e;e=pe;}
      return [s[0]].concat(o);}
    /* the visible improvement: each frame reverses the stretch that shortens the route most */
    function improve(o){var fr=[o.slice()],go=true;o=o.slice();
      while(go){go=false;var bv=1e-6,bi,bj,L0=len(o);for(var i=1;i<o.length-1;i++)for(var j=i+1;j<o.length;j++){var q=o.slice(0,i).concat(o.slice(i,j+1).reverse(),o.slice(j+1)),v=L0-len(q);if(v>bv){bv=v;bi=i;bj=j;go=true;}}
        if(go){o=o.slice(0,bi).concat(o.slice(bi,bj+1).reverse(),o.slice(bj+1));fr.push(o.slice());}}
      var z=best(o);if(len(o)-len(z)>1e-6)fr.push(z);return fr;}

    function corners(o){var pts=[nodes[o[0]]];for(var i=1;i<o.length;i++){var pr=paths(o[i-1]).prev,leg=[],k=o[i];while(k!==o[i-1]&&k>=0){leg.unshift(nodes[k]);k=pr[k];}pts=pts.concat(leg);}return pts;}
    function sample(pts){var L=0,cum=[0],i;for(i=1;i<pts.length;i++){L+=Math.hypot(pts[i].x-pts[i-1].x,pts[i].y-pts[i-1].y);cum.push(L);}
      var o=new Float32Array(N*3),k=1;for(i=0;i<N;i++){var d=L*i/(N-1);while(k<pts.length-1&&cum[k]<d)k++;var f=(d-cum[k-1])/((cum[k]-cum[k-1])||1);o[i*3]=pts[k-1].x+(pts[k].x-pts[k-1].x)*f;o[i*3+1]=pts[k-1].y+(pts[k].y-pts[k-1].y)*f;o[i*3+2]=1;}return o;}
    function mark(){var ns='http://www.w3.org/2000/svg',P=MARK.map(function(d){var p=document.createElementNS(ns,'path');p.setAttribute('d',d);return p;}),L=P.map(function(p){return p.getTotalLength();}),n0=Math.round(N*L[0]/(L[0]+L[1])),o=new Float32Array(N*3);
      var w=safe.x1-safe.x0,h=safe.y1-safe.y0,s=Math.min(w/78,h/48)*.86,ox=(safe.x0+safe.x1)/2-48*s,oy=(safe.y0+safe.y1)/2-32*s;
      for(var i=0;i<N;i++){var a=i<n0,p=P[a?0:1],q=p.getPointAtLength(a?L[0]*i/(n0-1):L[1]*(i-n0)/(N-n0-1));o[i*3]=ox+q.x*s;o[i*3+1]=oy+q.y*s;o[i*3+2]=i===n0?0:1;}return o;}

    /* ---- drawing ---- */
    function line(P,wd,al,upto){var i,n=upto||N;x.lineWidth=wd;x.globalAlpha=al;x.beginPath();x.moveTo(P[0],P[1]);for(i=1;i<n;i++){if(P[i*3+2]>.98)x.lineTo(P[i*3],P[i*3+1]);else x.moveTo(P[i*3],P[i*3+1]);}x.stroke();
      for(i=1;i<n;i++)if(P[i*3+2]<=.98&&P[i*3+2]>.02){x.globalAlpha=al*P[i*3+2];x.beginPath();x.moveTo(P[i*3-3],P[i*3-2]);x.lineTo(P[i*3],P[i*3+1]);x.stroke();}x.globalAlpha=1;}
    function draw(now){
      x.clearRect(0,0,W,H);x.lineCap='round';x.lineJoin='round';
      if(street>0){[0,1].forEach(function(w){x.strokeStyle=w?col.avenue:col.street;x.lineWidth=w?(W<560?4:6):(W<560?1.2:1.6);x.globalAlpha=street;x.beginPath();edges.forEach(function(e){if(e[2]===w){x.moveTo(nodes[e[0]].x,nodes[e[0]].y);x.lineTo(nodes[e[1]].x,nodes[e[1]].y);}});x.stroke();});x.globalAlpha=1;}
      if(cur){var g=x.createLinearGradient(safe.x0,0,safe.x1,0);g.addColorStop(0,col.sky);g.addColorStop(1,col.pink);x.strokeStyle=g;
        var n=markIn<1?Math.max(2,Math.round(N*markIn)):N,k=W<560?.8:1,rest=phase==='rest';
        line(cur,16*k,.07,n);line(cur,9*k,.12,n);
        if(rest&&exact){x.lineWidth=4*k;x.beginPath();exact.forEach(function(p,i){i?x.lineTo(p.x,p.y):x.moveTo(p.x,p.y);});x.stroke();}else line(cur,4*k,1,n);}
      stops.forEach(function(s,i){var p=nodes[s],a=clamp((now-(pop[s]||0))/420);if(a<=0||street<=0)return;var q=out4(a),R=(W<560?5:6.5)*(.6+.4*q);x.globalAlpha=q;
        if(a<1){x.strokeStyle=col.sky;x.lineWidth=2;x.globalAlpha=1-a;x.beginPath();x.arc(p.x,p.y,R+16*q,0,7);x.stroke();x.globalAlpha=q;}
        x.fillStyle=i?col.bg:col.sky;x.strokeStyle=i?col.ink:col.sky;x.lineWidth=2.5;x.beginPath();x.arc(p.x,p.y,R,0,7);x.fill();x.stroke();x.globalAlpha=1;});
      if(phase==='rest'&&!reduce&&live&&cur){var f=trav%N,i0=Math.floor(f),i1=Math.min(N-1,i0+1),u=f-i0,fx=cur[i0*3]+(cur[i1*3]-cur[i0*3])*u,fy=cur[i0*3+1]+(cur[i1*3+1]-cur[i0*3+1])*u,ed=clamp(Math.min(f,N-1-f)/16);
        x.globalAlpha=.25*ed;x.fillStyle=col.ink;x.beginPath();x.arc(fx,fy,11,0,7);x.fill();x.globalAlpha=ed;x.beginPath();x.arc(fx,fy,4.5,0,7);x.fill();x.globalAlpha=1;}
    }
    function mix(a,b,t){var o=new Float32Array(N*3);for(var i=0;i<N*3;i++)o[i]=a[i]+(b[i]-a[i])*t;return o;}
    function next(now){var q=queue.shift();if(!q){phase='rest';exact=corners(order);trav=0;return;}from=cur;to=sample(corners(q.o));order=q.o;t0=now+(q.wait||0);dur=q.d;phase='morph';}
    function tick(now){var dt=Math.min(50,now-last);last=now;
      if(phase==='mark'){var m=now-t0;markIn=clamp(m/450);markIn=out4(markIn);if(m>1050){queue=run;run=0;street=.001;stops.forEach(function(s,i){pop[s]=now+350+i*45;});next(now);}}
      else if(phase==='morph'){var k=clamp((now-t0)/dur);street=Math.min(1,street+dt/700);if(now>=t0)cur=mix(from,to,io3(k));if(k>=1){cur=to;next(now);}}
      else if(phase==='rest'){street=Math.min(1,street+dt/700);trav+=dt*N/9000;}
      draw(now);if(vis&&!(phase==='rest'&&(reduce||!live)&&street>=1&&settled(now)))raf=requestAnimationFrame(tick);else raf=0;}
    function settled(now){return stops.every(function(s){return now-(pop[s]||0)>450;});}
    function wake(){if(!raf&&vis){last=performance.now();raf=requestAnimationFrame(tick);}}

    function solve(start,first){var fr=improve(start);if(fr.length>8){var kf=[];for(var i=0;i<7;i++)kf.push(fr[Math.round(i*(fr.length-2)/6)]);kf.push(fr[fr.length-1]);fr=kf;}
      return fr.map(function(o,i){return {o:o,d:i===0?first:360,wait:i===0?0:130};});}
    function settle(){var o=improve(order);order=o[o.length-1];cur=sample(corners(order));exact=corners(order);phase='rest';street=1;queue=[];stops.forEach(function(s){pop[s]=-1e4;});}
    function begin(){build();colors();stops=pick(live?(W<560?8:10):7);order=stops.slice();
      if(reduce||!live||started){settle();}
      else{run=solve(order,900);cur=mark();markIn=0;phase='mark';t0=performance.now();}
      started=true;draw(performance.now());}

    function change(now){exact=null;if(reduce){settle();draw(now);return;}if(phase==='mark')return;queue=solve(order,420);next(now);wake();}
    if(live){
      c.addEventListener('click',function(e){if(phase==='mark')return;var b=c.getBoundingClientRect(),px=e.clientX-b.left,py=e.clientY-b.top,now=performance.now(),hit=-1;
        stops.forEach(function(s,i){if(i&&Math.hypot(nodes[s].x-px,nodes[s].y-py)<20)hit=s;});
        if(hit>=0){if(stops.length<4)return;stops=stops.filter(function(s){return s!==hit;});order=order.filter(function(s){return s!==hit;});}
        else{var bd=1e9,bn=-1;nodes.forEach(function(n,i){var d=Math.hypot(n.x-px,n.y-py);if(d<bd&&n.x>8&&n.x<W-8&&n.y>8&&n.y<H-8&&stops.indexOf(i)<0&&adj[i].length&&dist(stops[0],i)<1e8){bd=d;bn=i;}});if(bn<0)return;
          if(stops.length>=13){var old=stops[1];stops.splice(1,1);order=order.filter(function(s){return s!==old;});}
          stops.push(bn);order=order.concat([bn]);pop[bn]=now;}
        change(now);});
      el.querySelector('[data-again]').addEventListener('click',function(){if(phase==='mark')return;var now=performance.now();stops=pick(W<560?8:10);order=stops.slice();stops.forEach(function(s,i){pop[s]=now+i*35;});change(now);});
    }
    begin();
    var rt;addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){var b=el.getBoundingClientRect();if(b.width&&(Math.abs(b.width-W)>2||Math.abs(b.height-H)>2)){begin();wake();}},180);});
    if(document.fonts&&live)document.fonts.ready.then(function(){var b=el.getBoundingClientRect();if(Math.abs(b.height-H)>2||Math.abs(b.width-W)>2){started=false;begin();wake();}});
    new MutationObserver(function(){colors();draw(performance.now());}).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
    matchMedia('(prefers-color-scheme: light)').addEventListener('change',function(){colors();draw(performance.now());});
    new IntersectionObserver(function(en){vis=en[0].isIntersecting;if(vis)wake();else{cancelAnimationFrame(raf);raf=0;}}).observe(el);
  }
  document.querySelectorAll('.map').forEach(function(el){if(el.offsetWidth)StreetMap(el);else{var w=function(){if(el.offsetWidth){removeEventListener('resize',w);StreetMap(el);}};addEventListener('resize',w);}});
})();
