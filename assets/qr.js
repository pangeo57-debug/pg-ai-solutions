/* A small QR code writer: text in, SVG path out. Bytes, error correction M, versions 1 to 10 (up to 213 bytes).
   Follows ISO/IEC 18004. Checked by reading the codes back with an independent reader. */
window.pgQR=(function(){
  var ECC=[0,10,16,26,18,24,16,18,22,22,26],BLK=[0,1,1,1,2,2,4,4,4,5,5];
  var mul=function(x,y){var z=0;for(var i=7;i>=0;i--){z=(z<<1)^((z>>>7)*0x11D);z^=((y>>>i)&1)*x;}return z;};
  var gen=function(n){var r=[],i,j,root=1;for(i=0;i<n;i++)r.push(i===n-1?1:0);
    for(i=0;i<n;i++){for(j=0;j<n;j++){r[j]=mul(r[j],root);if(j+1<n)r[j]^=r[j+1];}root=mul(root,2);}return r;};
  var rem=function(data,g){var r=g.map(function(){return 0;});data.forEach(function(b){var f=b^r.shift();r.push(0);g.forEach(function(c,i){r[i]^=mul(c,f);});});return r;};
  var raw=function(v){var n=(16*v+128)*v+64;if(v>1){var a=Math.floor(v/7)+2;n-=(25*a-10)*a-55;if(v>6)n-=36;}return n;};
  var cap=function(v){return Math.floor(raw(v)/8)-ECC[v]*BLK[v];};

  return function(text){
    var bytes=Array.prototype.slice.call(new TextEncoder().encode(text)),v=1,i,j,k;
    while(v<=10&&bytes.length*8+4+(v<10?8:16)>cap(v)*8)v++;
    if(v>10)return null;
    /* data */
    var bits=[],put=function(val,n){for(var q=n-1;q>=0;q--)bits.push((val>>>q)&1);};
    put(4,4);put(bytes.length,v<10?8:16);bytes.forEach(function(b){put(b,8);});
    var room=cap(v)*8;put(0,Math.min(4,room-bits.length));put(0,(8-bits.length%8)%8);
    for(i=0xEC;bits.length<room;i^=0xEC^0x11)put(i,8);
    var cw=[];for(i=0;i<bits.length;i+=8)cw.push(parseInt(bits.slice(i,i+8).join(''),2));
    /* error correction, interleaved */
    var nb=BLK[v],el=ECC[v],tot=Math.floor(raw(v)/8),short=nb-tot%nb,len=Math.floor(tot/nb),g=gen(el),bl=[],p=0;
    for(i=0;i<nb;i++){var d=cw.slice(p,p+len-el+(i<short?0:1));p+=d.length;var e=rem(d,g);if(i<short)d.push(null);bl.push(d.concat(e));}
    var all=[];for(i=0;i<bl[0].length;i++)for(j=0;j<nb;j++)if(bl[j][i]!==null)all.push(bl[j][i]);
    /* modules */
    var n=v*4+17,m=[],f=[];for(i=0;i<n;i++){m.push(new Array(n).fill(0));f.push(new Array(n).fill(0));}
    var set=function(x,y,on){if(x<0||y<0||x>=n||y>=n)return;m[y][x]=on?1:0;f[y][x]=1;};
    for(i=0;i<n;i++){set(6,i,i%2===0);set(i,6,i%2===0);}
    var finder=function(cx,cy){for(var y=-4;y<5;y++)for(var x=-4;x<5;x++){var r=Math.max(Math.abs(x),Math.abs(y));set(cx+x,cy+y,r!==2&&r!==4);}};
    finder(3,3);finder(n-4,3);finder(3,n-4);
    var pos=[];if(v>1){var na=Math.floor(v/7)+2,step=Math.ceil((v*4+4)/(na*2-2))*2;pos=[6];for(i=n-7;pos.length<na;i-=step)pos.splice(1,0,i);}
    pos.forEach(function(ay,a){pos.forEach(function(ax,b){var l=pos.length-1;if((a===0&&b===0)||(a===0&&b===l)||(a===l&&b===0))return;
      for(var y=-2;y<3;y++)for(var x=-2;x<3;x++)set(ax+x,ay+y,Math.max(Math.abs(x),Math.abs(y))!==1);});});
    var format=function(mask){var data=mask,r=data;/* M = 00 */for(var q=0;q<10;q++)r=(r<<1)^((r>>>9)*0x537);var b=(data<<10|r)^0x5412,at=function(s){return (b>>>s)&1;};
      for(q=0;q<6;q++)set(8,q,at(q));set(8,7,at(6));set(8,8,at(7));set(7,8,at(8));for(q=9;q<15;q++)set(14-q,8,at(q));
      for(q=0;q<8;q++)set(n-1-q,8,at(q));for(q=8;q<15;q++)set(8,n-15+q,at(q));set(8,n-8,1);};
    format(0);
    if(v>6){var r=v;for(i=0;i<12;i++)r=(r<<1)^((r>>>11)*0x1F25);var vb=v<<12|r;for(i=0;i<18;i++){var on=(vb>>>i)&1,a=n-11+i%3,b=Math.floor(i/3);set(a,b,on);set(b,a,on);}}
    k=0;for(var right=n-1;right>=1;right-=2){if(right===6)right=5;for(var vert=0;vert<n;vert++)for(j=0;j<2;j++){var x=right-j,up=((right+1)&2)===0,y=up?n-1-vert:vert;
      if(!f[y][x]&&k<all.length*8){m[y][x]=(all[k>>>3]>>>(7-(k&7)))&1;k++;}}}
    /* the mask with the lowest penalty */
    var rule=[function(x,y){return (x+y)%2;},function(x,y){return y%2;},function(x){return x%3;},function(x,y){return (x+y)%3;},function(x,y){return (Math.floor(x/3)+Math.floor(y/2))%2;},function(x,y){return x*y%2+x*y%3;},function(x,y){return (x*y%2+x*y%3)%2;},function(x,y){return ((x+y)%2+x*y%3)%2;}];
    var flip=function(q){for(var y=0;y<n;y++)for(var x=0;x<n;x++)if(!f[y][x]&&rule[q](x,y)===0)m[y][x]^=1;};
    var score=function(){var s=0,dark=0,x,y,line,look=function(l){var run=1,t=l.join('');for(var q=1;q<=n;q++){if(q<n&&l[q]===l[q-1])run++;else{if(run>4)s+=run-2;run=1;}}
        for(q=0;q+11<=n;q++){var c=t.substr(q,11);if(c==='10111010000'||c==='00001011101')s+=40;}};
      for(y=0;y<n;y++){look(m[y]);line=[];for(x=0;x<n;x++){line.push(m[x][y]);dark+=m[y][x];if(x&&y&&m[y][x]===m[y-1][x]&&m[y][x]===m[y][x-1]&&m[y][x]===m[y-1][x-1])s+=3;}look(line);}
      return s+Math.floor(Math.abs(dark*20-n*n*10)/(n*n))*10;};
    var best=0,low=Infinity;for(i=0;i<8;i++){flip(i);format(i);var sc=score();if(sc<low){low=sc;best=i;}flip(i);}
    flip(best);format(best);
    var path='';for(i=0;i<n;i++)for(j=0;j<n;j++)if(m[i][j])path+='M'+(j+4)+' '+(i+4)+'h1v1h-1z';
    return {size:n+8,path:path,rows:m};
  };
})();
