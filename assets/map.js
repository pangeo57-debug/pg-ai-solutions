/* PG AI Solutions: the street map.
   .map.live  = home page. A small white city: the PG mark is written on its streets (video when it may autoplay,
                canvas when not), lifts off and lands on the stops. Then the search shows: two colours spread from the left
                and the right end along every street until they meet, and only the shortest route stays. Visitors add stops.
                Layers, bottom to top: ground, route canvas, buildings with their shadows, stops canvas, video.
   .map.still = inner page headers. One solved route, no interaction.
   The last step is always the exact shortest open route from the start (Held-Karp over street distances). */
(function(){
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var MARK=['M12 54 V10 H30 A11 11 0 0 1 30 32 H12','M83 20 C80 14 74 10 66 10 C54 10 48 20 48 32 C48 44 54 54 66 54 C75 54 82 47 84 36 H68'];
  var io3=function(t){return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;},out4=function(t){return 1-Math.pow(1-t,4);},io2=function(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;};
  var clamp=function(v){return Math.max(0,Math.min(1,v));};

  function rng(s){return function(){s=(s*16807)%2147483647;return s/2147483647;};}

  /* the city on the home page: street positions and camera of the pictures in assets/city (d: over 900px, p: phones) */
  var CX=[-158.85,-140.4,-121.75,-102.64,-85.19,-63.9,-38.82,-21.31,0,17.62,35.9,60.63,79.25,98.41,117.54,137.65],
      CZ=[-144.65,-127.29,-109.42,-90.41,-73.01,-57.25,-34.85,-15.22,0,16.82,32.57,54.03,69.33,86.5,107.05,126.89],
      EYE=[-46.6513,229.8133,189.1082],AT=[0,0,2],CAM={d:{w:1920,h:1114,fov:29.5,shift:.235},p:{w:1080,h:1108,fov:31,shift:0}},ROAD=4.725,ZOOM=1.75;
  function camera(k,W,H){var cam=CAM[k],n=function(v){var l=Math.hypot(v[0],v[1],v[2]);return [v[0]/l,v[1]/l,v[2]/l];},dot=function(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];};
    var f=n([AT[0]-EYE[0],AT[1]-EYE[1],AT[2]-EYE[2]]),rt=n([-f[2],0,f[0]]),up=[rt[1]*f[2]-rt[2]*f[1],rt[2]*f[0]-rt[0]*f[2],rt[0]*f[1]-rt[1]*f[0]];
    var q=cam.h/2/Math.tan(cam.fov*Math.PI/360),z=Math.max(W/cam.w,H/cam.h),ox=(W-cam.w*z)/2,oy=(H-cam.h*z)/2;   /* same as background-size:cover */
    return function(X,Z,Y){var v=[X-EYE[0],(Y||0)-EYE[1],Z-EYE[2]],d=dot(v,f),u=q/d;return {x:ox+(cam.w*(.5+cam.shift)+dot(v,rt)*u)*z,y:oy+(cam.h/2-dot(v,up)*u)*z,s:u*z};};}

  function StreetMap(el){
    var live=el.classList.contains('live'),box=el.querySelector('.stage')||el,cs=box.querySelectorAll('canvas'),c=cs[0],x=c.getContext('2d'),c2=cs[1]||null,x2=c2?c2.getContext('2d'):x,top=box.querySelector('.city.top');
    var W,H,dpr,cell,nodes,adj,edges,safe,stops=[],order=[],SP={},N=420,col={},r=rng(live?77:4211);
    var cur,from,to,gx=[0,1],t0=0,dur=1,sea=null,unit=1,phase='idle',street=0,raf=0,vis=false,started=false,exact=null,pop={},markIn=1,trav=0,last=0,at,kind='',lift=0,flat=0,wrote=450,hold=600,dirty=true,takes=0,passed=[],film=null,wait=0;

    function colors(){var g=getComputedStyle(document.documentElement);['street','avenue','ink','bg','sky','pink','glow'].forEach(function(k){col[k]=g.getPropertyValue('--'+k).trim();});}

    /* ---- streets: a turned city grid with missing blocks, wider avenues and one diagonal ---- */
    function build(){
      var b=box.getBoundingClientRect();W=Math.round(b.width);H=Math.round(b.height);dpr=Math.min(2,devicePixelRatio||1);
      cs.forEach(function(k){k.width=W*dpr;k.height=H*dpr;k.getContext('2d').setTransform(dpr,0,0,dpr,0,0);});dirty=true;SP={};
      if(live){city();return;}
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
      safe={x0:W*.26,x1:W*.93,y0:H*.09,y1:H*.88};
    }
    /* ---- the streets of the city pictures, seen through the same camera ---- */
    function city(){
      kind=matchMedia('(max-width:900px)').matches?'p':'d';at=camera(kind,W,H);nodes=[];edges=[];var n=CZ.length;
      CX.forEach(function(X,i){CZ.forEach(function(Z,j){var q=at(X,Z);nodes.push({x:q.x,y:q.y,s:q.s,i:i,j:j});});});adj=nodes.map(function(){return [];});
      var add=function(p,q,d){adj[p].push([q,d]);adj[q].push([p,d]);};
      CX.forEach(function(X,i){CZ.forEach(function(Z,j){var p=i*n+j;if(i<CX.length-1)add(p,p+n,CX[i+1]-X);if(j<n-1)add(p,p+1,CZ[j+1]-Z);});});
      unit=at(0,0).s;cell=kind==='p'?W*.066:W*.034;safe=kind==='p'?{x0:W*.06,x1:W*.94,y0:H*.17,y1:H*.86}:{x0:W*.5,x1:W*.965,y0:H*.1,y1:Math.min(H*.84,H-95)};
    }
    function ok(n){return n.x>safe.x0&&n.x<safe.x1&&n.y>safe.y0&&n.y<safe.y1&&adj[nodes.indexOf(n)].length>1;}

    function paths(s){if(SP[s])return SP[s];var d=new Float64Array(nodes.length).fill(1e9),prev=new Int32Array(nodes.length).fill(-1),done=new Uint8Array(nodes.length),n=nodes.length,i,k;d[s]=0;
      for(k=0;k<n;k++){var u=-1,m=1e9;for(i=0;i<n;i++)if(!done[i]&&d[i]<m){m=d[i];u=i;}if(u<0)break;done[u]=1;adj[u].forEach(function(e){if(d[u]+e[1]<d[e[0]]){d[e[0]]=d[u]+e[1];prev[e[0]]=u;}});}
      return SP[s]={d:d,prev:prev};}
    function dist(a,b){return paths(a).d[b];}

    function pick(n){var cand=nodes.filter(ok),sel=[],gap=cell*2.1,tries=0;
      while(sel.length<n&&tries++<900){var q=cand[Math.floor(r()*cand.length)];if(!q)break;var p=nodes.indexOf(q);if(sel.indexOf(p)<0&&sel.every(function(s){return Math.hypot(nodes[s].x-q.x,nodes[s].y-q.y)>gap*(tries>400?.55:1);})&&(!sel.length||dist(sel[0],p)<1e8))sel.push(p);}
      return sel;}

    /* stops on the home page: first the left end, then the right end, then the rest */
    function deal(n){var s=pick(n);if(!live)return s;var by=s.slice().sort(function(a,b){return nodes[a].x-nodes[b].x;}),a=by[0],b=by[by.length-1];return [a,b].concat(s.filter(function(q){return q!==a&&q!==b;}));}
    function lineup(){return live?[stops[0]].concat(stops.slice(2),[stops[1]]):stops.slice();}
    /* exact shortest route that starts at the first stop and, on the home page, ends at the last one */
    function best(s){var n=s.length-1,full=1<<n,D=[],P=[],m,i,j;if(n<2)return s.slice();
      for(m=0;m<full;m++){D.push(new Float64Array(n).fill(1e9));P.push(new Int8Array(n).fill(-1));}
      for(i=0;i<n;i++)D[1<<i][i]=dist(s[0],s[i+1]);
      for(m=1;m<full;m++)for(i=0;i<n;i++){if(!(m>>i&1)||D[m][i]>1e8)continue;for(j=0;j<n;j++){if(m>>j&1)continue;var q=m|1<<j,v=D[m][i]+dist(s[i+1],s[j+1]);if(v<D[q][j]){D[q][j]=v;P[q][j]=i;}}}
      var e=live?n-1:0;if(!live)for(i=1;i<n;i++)if(D[full-1][i]<D[full-1][e])e=i;var o=[],mm=full-1;while(e>=0){o.unshift(s[e+1]);var pe=P[mm][e];mm^=1<<e;e=pe;}
      return [s[0]].concat(o);}
    function corners(o){var pts=[nodes[o[0]]];for(var i=1;i<o.length;i++){var pr=paths(o[i-1]).prev,leg=[],k=o[i];while(k!==o[i-1]&&k>=0){leg.unshift(nodes[k]);k=pr[k];}pts=pts.concat(leg);}return pts;}
    function sample(pts){var L=0,cum=[0],i;for(i=1;i<pts.length;i++){L+=Math.hypot(pts[i].x-pts[i-1].x,pts[i].y-pts[i-1].y);cum.push(L);}
      var o=new Float32Array(N*4),k=1;for(i=0;i<N;i++){var d=L*i/(N-1);while(k<pts.length-1&&cum[k]<d)k++;var f=(d-cum[k-1])/((cum[k]-cum[k-1])||1);o[i*4]=pts[k-1].x+(pts[k].x-pts[k-1].x)*f;o[i*4+1]=pts[k-1].y+(pts[k].y-pts[k-1].y)*f;o[i*4+2]=1;o[i*4+3]=wide(pts[k-1])+(wide(pts[k])-wide(pts[k-1]))*f;}
      /* where along the line each stop is, so that it answers when the dot passes */
      passed=stops.map(function(s){var m=1e9,b=0,q=nodes[s];for(var i=0;i<N;i++){var e=Math.hypot(o[i*4]-q.x,o[i*4+1]-q.y);if(e<m-.5){m=e;b=i;}}return b;});return o;}
    function wide(p){return live?Math.max(p.s*1.05,kind==='p'?3.4:4):4*(W<560?.8:1);}
    function mark(){var ns='http://www.w3.org/2000/svg',P=MARK.map(function(d){var p=document.createElementNS(ns,'path');p.setAttribute('d',d);return p;}),L=P.map(function(p){return p.getTotalLength();}),n0=Math.round(N*L[0]/(L[0]+L[1])),o=new Float32Array(N*4);
      for(var i=0;i<N;i++){var a=i<n0,p=P[a?0:1],q=p.getPointAtLength(a?L[0]*i/(n0-1):L[1]*(i-n0)/(N-n0-1)),g=at((q.x-48)*ZOOM,(q.y-32)*ZOOM,1.2);o[i*4]=g.x;o[i*4+1]=g.y;o[i*4+2]=i===n0?0:1;o[i*4+3]=g.s*ROAD;}return o;}

    /* ---- drawing ---- */
    function line(g,P,k,al,upto,since){var i,n=upto||N;g.globalAlpha=al;
      if(!live){g.lineWidth=P[3]*k;g.beginPath();g.moveTo(P[0],P[1]);for(i=1;i<n;i++)g.lineTo(P[i*4],P[i*4+1]);g.stroke();g.globalAlpha=1;return;}
      for(i=(since||0)+1;i<n;i++){var pen=P[i*4+2];if(pen<=.02)continue;g.globalAlpha=al*(pen>.98?1:pen);g.lineWidth=P[i*4+3]*k;g.beginPath();g.moveTo(P[i*4-4],P[i*4-3]);g.lineTo(P[i*4],P[i*4+1]);g.stroke();}
      g.globalAlpha=1;}
    function legs(g){g.globalAlpha=1;exact.forEach(function(p,i){if(!i)return;var o=exact[i-1];g.lineWidth=(wide(o)+wide(p))/2;g.beginPath();g.moveTo(o.x,o.y);g.lineTo(p.x,p.y);g.stroke();});}
    /* the two square ends of the mark, lying on the street */
    function ends(g,al,upto){if(al<=0)return;var h=ROAD*.875*al;[[12,54,0],[68,36,N]].forEach(function(e){if(upto<e[2])return;var X=(e[0]-48)*ZOOM,Z=(e[1]-32)*ZOOM;g.beginPath();[[-h,-h],[h,-h],[h,h],[-h,h]].forEach(function(d){var q=at(X+d[0],Z+d[1],1.2);g.lineTo(q.x,q.y);});g.closePath();g.fill();});}
    function paint(g){var q=g.createLinearGradient(gx[0],0,gx[1],0);q.addColorStop(0,col.sky);q.addColorStop(1,col.pink);g.strokeStyle=g.fillStyle=q;g.lineCap=g.lineJoin='round';}
    /* the search: every half street that the nearer end has reached, freshest on top */
    function flood(now,ms){var a=paths(stops[0]).d,b=paths(stops[1]).d,d=nodes.map(function(n,i){return Math.min(a[i],b[i]);}),own=nodes.map(function(n,i){return b[i]<a[i]?1:0;}),hs=[],far=0;
      stops.forEach(function(s){far=Math.max(far,d[s]);});
      nodes.forEach(function(n,p){adj[p].forEach(function(e){var m=(e[1]+d[e[0]]-d[p])/2;if(m>.01)hs.push([n,nodes[e[0]],m/e[1],d[p],m,own[p]]);});});
      if(sea)cur=null;sea={d:d,own:own,hs:hs,far:far*1.05+4,t:0,al:1,got:{}};lift=0;flat=1;exact=null;phase='flood';t0=now;dur=ms;}
    function tide(g){var B=[[],[],[],[],[],[]],w=Math.max(unit*.55,1.8),tip=[[],[]];
      sea.hs.forEach(function(h){var q=sea.t-h[3];if(q<=0)return;var f=Math.min(1,q/h[4])*h[2],X=h[0].x+(h[1].x-h[0].x)*f,Y=h[0].y+(h[1].y-h[0].y)*f,age=q-h[4]/2;B[h[5]*3+(age<28?2:age<75?1:0)].push([h[0].x,h[0].y,X,Y]);if(q<h[4])tip[h[5]].push([X,Y]);});
      [0,3,1,4,2,5].forEach(function(b){var l=b%3;g.strokeStyle=b<3?col.sky:col.pink;g.globalAlpha=sea.al*[.45,.72,1][l];g.lineWidth=w*[1,1.2,1.6][l];g.beginPath();B[b].forEach(function(q){g.moveTo(q[0],q[1]);g.lineTo(q[2],q[3]);});g.stroke();});
      tip.forEach(function(T,k){g.fillStyle=k?col.pink:col.sky;g.globalAlpha=sea.al;g.beginPath();T.forEach(function(q){g.moveTo(q[0],q[1]);g.arc(q[0],q[1],w*1.5,0,7);});g.fill();});g.globalAlpha=1;}
    function draw(now){
      var rest=phase==='rest',n=markIn<1?Math.max(2,Math.round(N*markIn)):N,join=phase==='join'?io3(clamp((now-t0)/dur)):1,left=phase==='flood'?1-clamp((now-t0)/380):1;
      if(dirty||!rest){x.clearRect(0,0,W,H);x.lineCap=x.lineJoin='round';gx=[safe.x0,safe.x1];
        if(!live&&street>0){[0,1].forEach(function(w){x.strokeStyle=w?col.avenue:col.street;x.lineWidth=w?(W<560?4:6):(W<560?1.2:1.6);x.globalAlpha=street;x.beginPath();edges.forEach(function(e){if(e[2]===w){x.moveTo(nodes[e[0]].x,nodes[e[0]].y);x.lineTo(nodes[e[1]].x,nodes[e[1]].y);}});x.stroke();});x.globalAlpha=1;}
        if(sea&&phase==='join')tide(x);
        if(cur&&left>0){paint(x);
          if(!live){line(x,cur,4,.07);line(x,cur,2.25,.12);}
          if(rest&&exact)legs(x);
          else if(join<1){var half=Math.max(1,Math.ceil(N*join/2));line(x,cur,1,1,half);line(x,cur,1,1,N,N-half);}   /* the route is drawn from both ends */
          else line(x,cur,1,1,n);
          if(live)ends(x,1-flat,n);
          if(left<1){x.globalCompositeOperation='destination-in';x.globalAlpha=left;x.fillRect(0,0,W,H);x.globalCompositeOperation='source-over';x.globalAlpha=1;}}
        if(sea&&phase==='flood')tide(x);
        dirty=!rest;}
      if(c2){x2.clearRect(0,0,W,H);
        /* in the air while the mark changes; on the ground a faint trace shows what runs behind a building */
        var trace=Math.max(lift,(sea?.3:.42)*flat);if(trace>0){x2.globalAlpha=trace;x2.drawImage(c,0,0,W,H);x2.globalAlpha=1;}}
      var f=trav%N;
      stops.forEach(function(s,i){var p=nodes[s],a=clamp((now-(pop[s]||0))/420);if(a<=0||street<=0)return;var q=out4(a),R=(W<560?6:live?8:6.5)*(.6+.4*q),hit=rest&&live&&!reduce?f-(passed[i]||0):-1,go=hit>=0&&hit<34?1-hit/34:0,g=x2,end=!i?col.sky:live&&i===1?col.pink:'',got=sea&&sea.got[s];g.globalAlpha=q;
        if(a<1){g.strokeStyle=col.sky;g.lineWidth=2;g.globalAlpha=1-a;g.beginPath();g.arc(p.x,p.y,R+16*q,0,7);g.stroke();g.globalAlpha=q;}
        if(go){g.strokeStyle=col.ink;g.lineWidth=2;g.globalAlpha=go*.7;g.beginPath();g.arc(p.x,p.y,R+18*out4(1-go),0,7);g.stroke();g.globalAlpha=1;R+=3*go;}
        g.fillStyle=end||col.bg;g.strokeStyle=end||col.ink;g.lineWidth=live?3:2.5;g.beginPath();g.arc(p.x,p.y,R,0,7);g.fill();g.stroke();
        /* a stop takes the colour that reached it, until the route is found */
        if(got){var k=clamp((now-got)/600),tint=sea.own[s]?col.pink:col.sky;g.fillStyle=g.strokeStyle=tint;g.globalAlpha=sea.al*clamp(k*6);g.beginPath();g.arc(p.x,p.y,R+3*(1-out4(k)),0,7);g.fill();g.stroke();if(k<1){g.globalAlpha=(1-k)*.8;g.lineWidth=2.5;g.beginPath();g.arc(p.x,p.y,R+24*out4(k),0,7);g.stroke();}}
        g.globalAlpha=1;});
      if(rest&&!reduce&&live&&cur){var i0=Math.floor(f),i1=Math.min(N-1,i0+1),u=f-i0,fx=cur[i0*4]+(cur[i1*4]-cur[i0*4])*u,fy=cur[i0*4+1]+(cur[i1*4+1]-cur[i0*4+1])*u,ed=clamp(Math.min(f,N-1-f)/16);
        x2.globalAlpha=.25*ed;x2.fillStyle=col.ink;x2.beginPath();x2.arc(fx,fy,12,0,7);x2.fill();x2.globalAlpha=ed;x2.beginPath();x2.arc(fx,fy,5,0,7);x2.fill();x2.globalAlpha=1;}
    }
    function mix(a,b,t){var o=new Float32Array(N*4);for(var i=0;i<N*4;i++)o[i]=a[i]+(b[i]-a[i])*t;return o;}
    function tick(now){var dt=Math.min(50,now-last);last=now;
      if(phase==='film'){raf=0;return;}
      if(phase==='mark'){var m=now-t0;markIn=io2(clamp(m/wrote));if(m>wrote+hold){street=.001;stops.forEach(function(s,i){pop[s]=now+350+i*45;});from=cur;to=sample(corners(order));t0=now;dur=1100;phase='morph';}}
      else if(phase==='morph'){var k=clamp((now-t0)/dur);street=Math.min(1,street+dt/700);if(now>=t0){cur=mix(from,to,io3(k));lift=Math.sqrt(Math.sin(Math.PI*k));flat=Math.max(flat,io3(k));}if(k>=1){cur=to;flood(now+200,2200);}}
      else if(phase==='flood'){var a=clamp((now-t0)/dur);sea.t=sea.far*(.45*a+.55*io2(a));stops.forEach(function(s){if(!sea.got[s]&&sea.t>0&&sea.t>=sea.d[s])sea.got[s]=now;});if(a>=1){order=best(lineup());cur=sample(corners(order));phase='join';t0=now+150;dur=850;}}
      else if(phase==='join'){var z=clamp((now-t0)/dur);sea.al=1-io2(z);if(z>=1){sea=null;exact=corners(order);trav=0;dirty=true;phase='rest';}}
      else if(phase==='rest'){street=Math.min(1,street+dt/700);trav+=dt*N/9000;}
      draw(now);if(vis&&!(phase==='rest'&&(reduce||!live)&&street>=1&&settled(now)))raf=requestAnimationFrame(tick);else raf=0;}
    function settled(now){return stops.every(function(s){return now-(pop[s]||0)>450;});}
    function wake(){if(!raf&&vis){last=performance.now();raf=requestAnimationFrame(tick);}}

    function settle(){sea=null;order=best(lineup());cur=sample(corners(order));exact=corners(order);phase='rest';street=1;lift=0;flat=1;markIn=1;dirty=true;stops.forEach(function(s){pop[s]=-1e4;});}
    function begin(){build();colors();stops=deal(live?(W<560?8:10):7);order=lineup();
      if(reduce||!live||started){settle();if(live)show();}
      else{cur=mark();markIn=0;open();}
      started=true;draw(performance.now());}
    function show(){el.classList.add('on');}
    /* the opening: the video if the browser lets it play, else the canvas writes the mark and the city comes up with it */
    function open(){
      var over=false,mine=++takes,dark=getComputedStyle(document.documentElement).colorScheme.indexOf('dark')>=0,nc=navigator.connection;
      var write=function(filmed){if(over||mine!==takes)return;over=true;clearTimeout(wait);show();cur=mark();phase='mark';markIn=0;
        if(filmed){wrote=1;hold=500;film.classList.add('off');setTimeout(function(){film&&film.remove();film=null;},420);}
        else{wrote=1500;hold=450;if(film){film.remove();film=null;}el.classList.add('write');}
        t0=performance.now();wake();};
      phase='film';wait=setTimeout(write,1800);
      if(nc&&nc.saveData){write();return;}
      film=document.createElement('video');film.muted=true;film.playsInline=true;film.setAttribute('muted','');film.setAttribute('playsinline','');film.setAttribute('aria-hidden','true');film.tabIndex=-1;film.preload='auto';
      film.src=c.getAttribute('data-film')+kind+'-'+(dark?'dark':'light')+'.mp4';
      film.addEventListener('playing',function(){if(over)return;clearTimeout(wait);film.classList.add('run');wait=setTimeout(function(){write(true);},5000);},{once:true});
      film.addEventListener('ended',function(){write(true);});film.addEventListener('error',function(){write();});
      box.appendChild(film);var p=film.play();if(p)p.catch(function(){write();});}

    function change(now){exact=null;if(reduce){settle();draw(now);return;}if(phase==='mark'||phase==='film')return;flood(now,1500);wake();}
    if(live){
      box.addEventListener('click',function(e){if(phase==='mark'||phase==='film')return;var b=c.getBoundingClientRect(),px=e.clientX-b.left,py=e.clientY-b.top,now=performance.now(),hit=-1;
        stops.forEach(function(s,i){if(i>1&&Math.hypot(nodes[s].x-px,nodes[s].y-py)<20)hit=s;});
        if(hit>=0){if(stops.length<4)return;stops=stops.filter(function(s){return s!==hit;});}
        else{var bd=1e9,bn=-1;nodes.forEach(function(n,i){var d=Math.hypot(n.x-px,n.y-py);if(d<bd&&(kind!=='p'||n.y>H*.12&&n.y<H*.88)&&n.x>(kind==='d'?W*.44:8)&&n.x<W-8&&n.y>8&&n.y<H-8&&stops.indexOf(i)<0&&adj[i].length&&dist(stops[0],i)<1e8){bd=d;bn=i;}});if(bn<0)return;
          if(stops.length>=13)stops.splice(2,1);
          stops.push(bn);pop[bn]=now;}
        change(now);});
      el.querySelector('[data-again]').addEventListener('click',function(){if(phase==='mark'||phase==='film')return;var now=performance.now();stops=deal(W<560?8:10);cur=null;stops.forEach(function(s,i){pop[s]=now+i*35;});change(now);});
    }
    begin();
    var rt;addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){var b=box.getBoundingClientRect();if(b.width&&(Math.abs(b.width-W)>2||Math.abs(b.height-H)>2)){takes++;clearTimeout(wait);if(film){film.remove();film=null;}begin();wake();}},180);});
    if(document.fonts&&live)document.fonts.ready.then(function(){var b=box.getBoundingClientRect();if(Math.abs(b.height-H)>2||Math.abs(b.width-W)>2){if(phase==='film'||phase==='mark'){build();cur=mark();return;}started=false;begin();wake();}});
    new MutationObserver(function(){colors();dirty=true;draw(performance.now());}).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
    matchMedia('(prefers-color-scheme: light)').addEventListener('change',function(){colors();dirty=true;draw(performance.now());});
    new IntersectionObserver(function(en){vis=en[0].isIntersecting;if(vis)wake();else{cancelAnimationFrame(raf);raf=0;}}).observe(el);
  }
  document.querySelectorAll('.map').forEach(function(el){if(el.offsetWidth)StreetMap(el);else{var w=function(){if(el.offsetWidth){removeEventListener('resize',w);StreetMap(el);}};addEventListener('resize',w);}});
})();
