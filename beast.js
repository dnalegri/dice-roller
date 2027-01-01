/* The Beast: a scene whose own words turn on you. VTMBeast(DATA, STATE, mount)
DATA: text (put * in front of each word the Beast keeps), say (those words again, lines split with /), diff and title (the frenzy test), after (what the room looks like when she comes back), held (optional: one line once she has held on).
STATE: the same as VTMCheck. Hunger changes how red the page starts, never the odds. */
(function(){
var BASE=(document.currentScript&&document.currentScript.src||'').replace(/beast\.js.*$/,'');
var CSS=".vbst{--ink:#ebe5da;color-scheme:dark;background:#0b090a;color:var(--ink);font-family:Alegreya,Georgia,serif}.vbst .bc{position:relative;height:540px;overflow:hidden;background:#070506}.vbst .bt{position:absolute;inset:0;padding:44px 9% 0;font-size:20px;line-height:1.62;margin:0;z-index:2}.vbst .bt.long{font-size:18px;line-height:1.55;padding-top:32px}.vbst .bt span{transition:opacity 1s,color .5s}.vbst .bg{position:absolute;inset:0 0 40px;display:flex;flex-direction:column;justify-content:center;align-items:center;visibility:hidden}.vbst .bg div{display:flex;gap:.34em}.vbst .bg,.vbst .cl{font:var(--big,38px)/1.3 'Castoro Titling',Cinzel,serif;white-space:nowrap}.vbst .cl{position:absolute;left:0;top:0;z-index:3;transform-origin:0 0;color:#d8262f;transition:transform 1.2s cubic-bezier(.6,0,.2,1),color .6s,opacity .3s}.vbst .vn{position:absolute;inset:0;width:100%;height:100%;z-index:1;transition:opacity .9s}.vbst .vn path{fill:none;stroke:#7d1220;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 2.1s cubic-bezier(.3,.1,.3,1)}.vbst .dk{position:absolute;inset:0;background:#030202;opacity:0;z-index:4;pointer-events:none}.vbst canvas.mc{position:absolute;inset:0;width:100%;height:100%;z-index:5;pointer-events:none}.vbst .af{position:absolute;inset:0;z-index:7;display:flex;align-items:center;justify-content:center;padding:0 12%;text-align:center;font-size:22px;line-height:1.6;opacity:0;transition:opacity 1.3s;pointer-events:none;margin:0}.vbst .ba{position:absolute;left:0;right:0;bottom:148px;display:flex;gap:28px;justify-content:center;z-index:8}.vbst .ba.low{bottom:22px}.vbst button.b{background:none;border:0;border-bottom:1px solid #9c9082;border-radius:0;color:var(--ink);font:18px Alegreya,Georgia,serif;padding:6px 4px;height:auto;cursor:pointer}.vbst button.b:hover,.vbst button.b:focus-visible{border-color:#d8262f;color:#fff}.vbst .mu{position:absolute;right:12px;top:8px;z-index:9;background:none;border:0;color:#b3a796;font:15px Alegreya,Georgia,serif;padding:6px;height:auto;cursor:pointer}.vbst .er{text-align:center;color:#d8958f;font-size:15px;min-height:1.4em;margin:0;padding:4px}.vbst .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}@media(max-width:480px){.vbst .bt{font-size:17px;line-height:1.48;padding-top:34px}.vbst .bt.long{font-size:16px;line-height:1.42}}";
function BeastMouth(T,cv,W,H,opt){
 opt=opt||{};const S=Math.max(.62,Math.min(1.12,W/680)),far=820;
 const r=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true});r.setPixelRatio(Math.min(2,window.devicePixelRatio||1));r.setSize(W,H,false);
 const sc=new T.Scene(),cam=new T.PerspectiveCamera(2*Math.atan(H/2/far)*180/Math.PI,W/H,50,2400);cam.position.z=far;
 (function(){const s=new T.Scene(),b=new T.BoxGeometry();[[-4,5,4,4,.3,3,14],[5,2,3,.3,4,2,5],[0,-5,2,6,.3,2,1.5],[-5,-1,1,.3,3,3,3]].forEach(b1=>{const m=new T.Mesh(b,new T.MeshBasicMaterial({color:new T.Color(b1[6],b1[6]*.95,b1[6]*.88)}));m.position.set(b1[0],b1[1],b1[2]);m.scale.set(b1[3],b1[4],b1[5]);s.add(m)});const p=new T.PMREMGenerator(r);sc.environment=p.fromScene(s,.03).texture;p.dispose()})();
 const sun=new T.DirectionalLight(0xfff1e0,2.2);sun.position.set(-.5,.7,.62);sc.add(sun);
 const red={value:0},dim={value:1};
 const mat=new T.MeshPhysicalMaterial({color:opt.color||0x1b1a20,roughness:opt.color?.26:.17,clearcoat:1,clearcoatRoughness:.08,envMapIntensity:opt.env||1.7,transparent:true});
 mat.onBeforeCompile=s=>{s.uniforms.uRed=red;s.uniforms.uDim=dim;
  s.vertexShader='attribute float aT;varying float vT;varying vec3 vO;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvT=aT;vO=position;');
  s.fragmentShader='uniform float uRed,uDim;varying float vT;varying vec3 vO;float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}\n'+s.fragmentShader
  .replace('#include <color_fragment>','#include <color_fragment>\nfloat bl=smoothstep(0.,.45,uRed*1.6-(1.-vT)+(n2(vO.xy*vec2(.09,.03))-.5)*.35);diffuseColor.rgb*=mix(vec3(.62,.5,.36),vec3(1.),smoothstep(.1,.75,vT))*(.94+.06*n2(vO.xy*vec2(.5,.06)));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.27,.003,.012),bl);')
  .replace('#include <opaque_fragment>','#include <opaque_fragment>\nfloat fd=smoothstep(.0,.42,vT);gl_FragColor.rgb*=fd*uDim;gl_FragColor.a=smoothstep(.02,.22,vT);if(gl_FragColor.a<.3)discard;')};
 function tooth(k,w,h,lean){const N=56,M=44,P=[],A=[],I=[];for(let i=0;i<=N;i++){const t=i/N;let rx,rz;
   if(k==='c'){const q=Math.pow(Math.max(0,1-Math.pow(t,1.9)),.8);rx=w/2*(.92+.12*Math.sin(Math.min(1,t*2.4)*Math.PI))*q;rz=rx*.92}
   else{const e=Math.max(0,(t-.8)/.2),q=Math.pow(Math.max(0,1-Math.pow(e,3)),.45);rx=w/2*(.8+.2*Math.sin(Math.min(1,t*1.25)*1.57))*q;rz=w/2*(.72-.5*t)*Math.pow(Math.max(0,1-Math.pow(e,2)),.5)}
   const cx=lean*t*t,cz=k==='c'?-h*.05*t*t+h*.05*Math.sin(t*Math.PI):h*.04*Math.sin(t*Math.PI);
   for(let j=0;j<=M;j++){const a=j/M*Math.PI*2,c=Math.cos(a),s=Math.sin(a),p=k==='i'?.72:.95;P.push(cx+rx*Math.sign(c)*Math.pow(Math.abs(c),p),-h*t,cz+rz*Math.sign(s)*Math.pow(Math.abs(s),p));A.push(t)}}
  for(let i=0;i<N;i++)for(let j=0;j<M;j++){const a=i*(M+1)+j,b=a+M+1;I.push(a,a+1,b,b,a+1,b+1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('aT',new T.Float32BufferAttribute(A,1));g.setIndex(I);g.computeVertexNormals();
  const nm=g.attributes.normal;for(let i=0;i<=N;i++){const a=i*(M+1),b=a+M;for(const q of['X','Y','Z']){const v=(nm['get'+q](a)+nm['get'+q](b))/2;nm['set'+q](a,v);nm['set'+q](b,v)}}
  return g}
 const root=new T.Group(),up=new T.Group(),lo=new T.Group();root.add(up,lo);sc.add(root);
 const K=1.36,HZ=-520,R=300;
 const put=(g,k,x,w,h,z,flip,lean)=>[-1,1].forEach(s=>{const m=new T.Mesh(tooth(k,w,h,-lean*s),mat),th=Math.asin(x/R);m.position.set(x*s,0,R*Math.cos(th)-R+z-HZ);m.rotation.y=th*s*.8;if(flip)m.rotation.z=Math.PI;m.rotation.order='YXZ';g.add(m);m.userData.h=h;m.position.y=(flip?-1:1)*0});
 put(up,'i',31,60,88,6,0,1);put(up,'i',87,50,78,4,0,2);put(up,'c',145,60,176,8,0,10);
 put(lo,'i',22,42,64,-14,1,1);put(lo,'i',65,42,66,-14,1,1);put(lo,'c',113,46,112,-40,1,3);
 up.children.forEach(m=>m.position.y=88+(m.userData.h===78?-3:0));lo.children.forEach(m=>m.position.y=-50+(m.userData.h===118?-2:0));
 up.position.z=lo.position.z=HZ;
 const bm=new T.MeshPhysicalMaterial({color:0x7a0712,roughness:.1,clearcoat:1,clearcoatRoughness:.04,envMapIntensity:.75,emissive:0x1c0104}),drips=[];
 function dripGeo(w){const p=[],n=60,L=900;for(let i=0;i<=n;i++){const y=i/n;let q;if(y<.5){const a=y/.5;q=w*Math.sqrt(Math.max(0,1-Math.pow(1-Math.min(1,a*1.18),2)))*(a<.85?1:1)}else{q=0}p.push([q,y])}
  const pts=[];for(let i=0;i<=26;i++){const a=i/26*Math.PI*.72;pts.push(new T.Vector2(Math.max(.01,Math.sin(a)*w),-Math.cos(a)*w*1.12))}
  const l=pts[pts.length-1],y0=l.y;for(let i=1;i<=22;i++){const t=i/22,e=t*t*(3-2*t);pts.push(new T.Vector2(l.x+(w*.42-l.x)*Math.min(1,e*1.0),y0+w*3.4*t))}
  const y1=pts[pts.length-1].y;for(let i=1;i<=30;i++){const t=i/30;pts.push(new T.Vector2(w*(.42+.55*t*t+.05*Math.sin(t*17+w)),y1+(L-y1)*t))}
  return new T.LatheGeometry(pts,28)}
 return{S,
  set(q){const a=q.open*(W<480?.45:.29);up.rotation.x=-a;lo.rotation.x=a*1.02;root.scale.setScalar(S*K*(q.zoom||1));root.position.set(0,(q.y||0),(q.z||0));root.visible=q.vis>0;dim.value=q.vis;red.value=q.red||0},
  bleed(t0){const n=Math.max(7,Math.round(W/40));for(let i=0;i<n;i++){const k=Math.random(),w=(5+Math.pow(Math.random(),1.7)*13)*Math.max(.8,S),m=new T.Mesh(dripGeo(w),bm);m.position.set((i+.5+(Math.random()-.5)*.8)*W/n-W/2,H,Math.random()*40-60);m.userData={t:t0+Math.random()*1500,s:2100+Math.random()*2900,l:k>.84?H*.86:H*(.1+k*.62)};sc.add(m);drips.push(m)}},
  clear(){drips.splice(0).forEach(m=>{sc.remove(m);m.geometry.dispose()})},
  draw(now){drips.forEach(m=>{const u=m.userData,e=Math.max(0,now-u.t)/u.s,p=e<1?1-Math.pow(1-e,2.4):1;m.position.y=H/2*1.09+20-(u.l+30)*p-Math.min(12,Math.max(0,e-1)*5)});r.render(sc,cam)},
  dispose(){r.dispose()}}}

var three=null;function need3(){if(window.THREE)return Promise.resolve();return three||(three=new Promise(function(r){var s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js';s.integrity='sha384-qOkzR5Ke/XkQxuGVJ9hpFEpDlcoLtWwVYhnJf06cLIZa2vaIptSqaubivErzmD5O';s.crossOrigin='anonymous';s.onload=r;s.onerror=r;document.head.appendChild(s);setTimeout(r,6000);}));}
var rolls=null;function needDice(){if(window.VTMCheck)return Promise.resolve();return rolls||(rolls=new Promise(function(r){var s=document.createElement('script');s.src=BASE+'roller.js';s.onload=r;s.onerror=r;document.head.appendChild(s);}));}
function Sound(){var C=window.AudioContext||window.webkitAudioContext,x=null,out,on=true,room=null,low=null;
 try{on=localStorage.getItem('vtm-beast-mute')!=='1';}catch(e){}
 function go(){if(!on||!C)return null;if(!x){try{x=new C();out=x.createGain();out.gain.value=.8;var lim=x.createDynamicsCompressor();lim.threshold.value=-5;lim.knee.value=2;lim.ratio.value=14;lim.attack.value=.001;lim.release.value=.12;out.connect(lim);lim.connect(x.destination);}catch(e){return null;}}if(x.state==='suspended')x.resume();return x;}
 function noise(s){var b=x.createBuffer(1,x.sampleRate*s,x.sampleRate),d=b.getChannelData(0),l=0;for(var i=0;i<d.length;i++){l=l*.97+(Math.random()*2-1)*.03;d[i]=l*9;}var n=x.createBufferSource();n.buffer=b;return n;}
 function env(g,p){var t=x.currentTime;g.gain.setValueAtTime(.0001,t);p.forEach(function(a){g.gain.linearRampToValueAtTime(a[1],t+a[0]);});}
 return{get on(){return on;},toggle:function(){on=!on;try{localStorage.setItem('vtm-beast-mute',on?'0':'1');}catch(e){}if(out)out.gain.value=on?.8:0;return on;},
  room:function(){if(!go())return;var n=noise(3),f=x.createBiquadFilter(),g=x.createGain(),h=x.createOscillator(),hg=x.createGain();n.loop=true;f.type='lowpass';f.frequency.value=420;h.frequency.value=120;hg.gain.value=.018;env(g,[[.6,.16]]);n.connect(f);f.connect(g);h.connect(hg);hg.connect(g);g.connect(out);n.start();h.start();room={g:g,n:n,h:h,f:f};},
/* The hum under the page never stops dead: it sinks, and the growl comes up out of it. */
  sink:function(a,b){if(!room)return;var r=room,t=x.currentTime,G=r.g.gain,v=Math.max(.05,G.value);room=null;G.cancelScheduledValues(t);G.setValueAtTime(v,t);G.linearRampToValueAtTime(.3,t+a);G.linearRampToValueAtTime(.0001,t+a+b);r.f.frequency.setValueAtTime(420,t);r.f.frequency.exponentialRampToValueAtTime(170,t+a);r.h.frequency.setValueAtTime(120,t);r.h.frequency.exponentialRampToValueAtTime(52,t+a);r.n.stop(t+a+b+.1);r.h.stop(t+a+b+.1);},
  /* Still there, in its throat, while she decides. */
  purr:function(d){if(!go()||low)return;var t=x.currentTime+(d||0),e=t+90,g=x.createGain(),br=x.createGain(),f=x.createBiquadFilter(),sh=x.createWaveShaper(),am=x.createGain(),lf=x.createOscillator(),lg=x.createGain(),bl=x.createOscillator(),bg=x.createGain(),c=new Float32Array(257),N=[];for(var i=0;i<257;i++)c[i]=Math.tanh((i/128-1)*2.6);sh.curve=c;f.type='lowpass';f.frequency.value=230;f.Q.value=2;am.gain.value=.6;lf.frequency.value=14;lg.gain.value=.4;lf.connect(lg);lg.connect(am.gain);br.gain.value=.7;bl.frequency.value=.27;bg.gain.value=.3;bl.connect(bg);bg.connect(br.gain);
   [40,42.3,61].forEach(function(q){var o=x.createOscillator();o.type='sawtooth';o.frequency.value=q;o.connect(sh);N.push(o);});var n=noise(4),ng=x.createGain();n.loop=true;ng.gain.value=.7;n.connect(ng);ng.connect(sh);sh.connect(f);f.connect(am);am.connect(br);br.connect(g);g.connect(out);N.push(n,lf,bl);N.forEach(function(o){o.start(t);o.stop(e);});
   g.gain.setValueAtTime(0,x.currentTime);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.2,t+1.6);g.gain.setValueAtTime(.2,e-4);g.gain.linearRampToValueAtTime(0,e-.1);low={g:g,N:N};},
  settle:function(v,d){if(!low)return;var q=low,t=x.currentTime,G=q.g.gain,k=G.value;G.cancelScheduledValues(t);G.setValueAtTime(k,t);G.linearRampToValueAtTime(v,t+d);if(!v){low=null;q.N.forEach(function(o){try{o.stop(t+d+.1);}catch(e){}});}},
  growl:function(s){if(!go())return;var t=x.currentTime,g=x.createGain(),f=x.createBiquadFilter(),sh=x.createWaveShaper(),am=x.createGain(),lfo=x.createOscillator(),lg=x.createGain(),c=new Float32Array(257);for(var i=0;i<257;i++)c[i]=Math.tanh((i/128-1)*3.2);sh.curve=c;f.type='lowpass';f.frequency.setValueAtTime(s>2?250:170,t);f.frequency.linearRampToValueAtTime(430,t+s*.55);f.frequency.linearRampToValueAtTime(140,t+s);f.Q.value=3;am.gain.value=.55;lfo.frequency.setValueAtTime(17,t);lfo.frequency.linearRampToValueAtTime(26,t+s*.5);lfo.frequency.linearRampToValueAtTime(13,t+s);lg.gain.value=.45;lfo.connect(lg);lg.connect(am.gain);
   [41,43.7,62].forEach(function(q){var o=x.createOscillator();o.type='sawtooth';o.frequency.setValueAtTime(q,t);o.frequency.linearRampToValueAtTime(q*1.18,t+s*.5);o.frequency.linearRampToValueAtTime(q*.85,t+s);o.connect(sh);o.start(t);o.stop(t+s+.1);});
   var n=noise(s+.2),ng=x.createGain();ng.gain.value=.9;n.connect(ng);ng.connect(sh);n.start(t);sh.connect(f);f.connect(am);am.connect(g);g.connect(out);env(g,s>2?[[.45,.5],[s*.36,.55],[s*.66,.42],[s,.0001]]:[[s*.35,.5],[s*.7,.38],[s,.0001]]);lfo.start(t);lfo.stop(t+s+.1);},
  /* A bite: dry cracks, teeth meeting, gristle, and weight. No pitch slides, which sound like a toy. */
  snap:function(){if(!go())return;var t=x.currentTime+.01;
   [[0,1,.007],[.009,.55,.005],[.023,.8,.009],[.041,.35,.006],[.07,.5,.012],[.118,.28,.008],[.171,.2,.01]].forEach(function(a){hit(t+a[0],a[1]*1.5,a[2],'highpass',1500+Math.random()*900,.8,.3);hit(t+a[0],a[1],a[2]*2.6,'bandpass',760+Math.random()*320,2.2,.25);});
   [[640,1.5],[1130,1.1],[1870,.8],[2930,.5]].forEach(function(a){hit(t,a[1]*2.2,.05,'bandpass',a[0],16,.5);});
   hit(t,2.4,.16,'lowpass',150,.8,.6);hit(t+.012,1.3,.4,'lowpass',62,1.4,.5);
   for(var q=.1,v=.5;q<.75;q+=.012+Math.random()*.045){hit(t+q,v*(.3+Math.random()*.7),.006+Math.random()*.012,'bandpass',420+Math.random()*900,3,.35);v*=.93;}},
  /* One heavy drop on a hard floor, in a big empty room. */
  drip:function(q){if(!go())return;var t=x.currentTime+.01;q=(q||1)*1.7;hit(t,.5*q,.011,'bandpass',1250+Math.random()*500,1.2,1.5);hit(t+.002,1.1*q,.034,'lowpass',330,1.1,1.3);if(Math.random()<.4)hit(t+.07+Math.random()*.05,.16*q,.007,'bandpass',1900,1.5,1.4);}};
 function white(){if(white.b)return white.b;var b=x.createBuffer(1,x.sampleRate,x.sampleRate),d=b.getChannelData(0);for(var i=0;i<d.length;i++)d[i]=Math.random()*2-1;return white.b=b;}
 function hall(){if(hall.n)return hall.n;var L=x.sampleRate*2.6,b=x.createBuffer(2,L,x.sampleRate);for(var c=0;c<2;c++){var d=b.getChannelData(c),l=0;for(var i=0;i<L;i++){var k=i/L,a=.55-.47*Math.min(1,k*2.2);l+=a*((Math.random()*2-1)-l);d[i]=l*Math.pow(1-k,3.4)*(i<x.sampleRate*.012?0:1);}}var n=x.createConvolver(),g=x.createGain();n.buffer=b;g.gain.value=1.5;n.connect(g);g.connect(out);return hall.n=n;}
 function hit(t,v,dec,type,f,q,wet){var n=x.createBufferSource(),b=x.createBiquadFilter(),g=x.createGain(),w=x.createGain();n.buffer=white();b.type=type;b.frequency.value=f;b.Q.value=q;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.0008);g.gain.setTargetAtTime(0,t+.0008,dec);w.gain.value=wet;n.connect(b);b.connect(g);g.connect(out);g.connect(w);w.connect(hall());n.start(t,Math.random()*.4);n.stop(t+dec*9+.05);}
}
window.VTMBeastSound=Sound;
window.VTMBeast=function(D,STATE,mount){
mount=mount||document.getElementById('vtm')||document.body;D=D||{};STATE=STATE||{};
var st=document.createElement('style');st.textContent=CSS;document.head.appendChild(st);
var lk=document.createElement('link');lk.rel='stylesheet';lk.href='https://fonts.googleapis.com/css2?family=Castoro+Titling&family=Alegreya:ital,wght@0,400;0,500;1,400&display=swap';document.head.appendChild(lk);
mount.innerHTML='<div class="vbst"><h2 class="sr">A scene, and the Beast reading it with you</h2><div class="bc"><svg class="vn" aria-hidden="true"></svg><p class="bt"></p><div class="bg" aria-hidden="true"></div><div class="dk"></div><canvas class="mc" aria-hidden="true"></canvas><p class="af" aria-live="polite"></p><div class="ba"></div><button type="button" class="mu"></button></div><p class="er" aria-live="polite"></p><div class="dice"></div></div>';
var $=function(c){return mount.querySelector('.vbst .'+c);},all=function(q){return [].slice.call(mount.querySelectorAll('.vbst '+q));},H=540,NS='http://www.w3.org/2000/svg';
var still=document.documentElement.hasAttribute('data-reduce-motion')||matchMedia('(prefers-reduced-motion: reduce)').matches,F=1,W=680,M=null,o=1.5,z=1,vis=0,red=0,black=0,by=0,cl=[],hun=Math.max(0,Math.min(5,STATE.hunger||0)),snd=Sound(),busy=true;
var KEY='vtm-beast:'+(D.id||'')+JSON.stringify([D.text,D.diff,D.title]),saved=null;try{saved=localStorage.getItem(KEY);}catch(e){}
var save=function(v){try{localStorage.setItem(KEY,v);}catch(e){}},ss=function(a,b,x){x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x);},io=function(p){return p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;};
var wait=function(ms){return new Promise(function(r){setTimeout(r,still?0:ms*F);});};
function btns(a,low){$('ba').textContent='';$('ba').className='ba'+(low?' low':'');a.forEach(function(q){var b=document.createElement('button');b.type='button';b.className='b';b.textContent=q[0];b.onclick=q[1];$('ba').appendChild(b);});}
function mu(){$('mu').textContent=snd.on?'Sound on':'Sound off';}$('mu').onclick=function(){snd.toggle();mu();};mu();
function draw(n){$('dk').style.opacity=black;if(!M)return;M.set({open:o,zoom:z,vis:vis,red:red,y:by});M.draw(n);}
function go(ms,f,e){return new Promise(function(r){if(still){f(1);draw(1e9);return r();}ms*=F;var s=performance.now(),t=function(n){if(!mount.isConnected)return;var p=Math.min(1,Math.max(0,(n-s)/ms));f(e?e(p):p);draw(n);if(p<1)requestAnimationFrame(t);else r();};requestAnimationFrame(t);});}
/* The page. Kept words come from the text; "say" only says where the lines break. */
var n=0;String(D.text||'').split(/\s+/).forEach(function(w){var s=document.createElement('span'),m=w.match(/^([^\w*]*)\*([\w\u00C0-\u024F]+(?:['\u2019\-][\w\u00C0-\u024F]+)*)(.*)$/);if(m){if(m[1]){var q=document.createElement('span');q.textContent=m[1];$('bt').append(q);}s.textContent=m[2];s.className='k';n++;var r=document.createElement('span');r.textContent=m[3]+' ';$('bt').append(s,r);}else{s.textContent=w+' ';$('bt').append(s);}});
if(String(D.text||'').length>470)$('bt').className='bt long';
var ks=all('.bt .k'),L=String(D.say||'').split('/').map(function(l){return l.trim()?l.trim().split(/\s+/).length:0;}).filter(Boolean);
if(L.reduce(function(a,b){return a+b;},0)!==ks.length){L=[];for(var i=ks.length;i>0;i-=4)L.push(Math.min(4,i));}
var wide=1,c0=0;L.forEach(function(c){var d=document.createElement('div'),len=0;for(var i=0;i<c;i++){var s=document.createElement('b');s.style.fontWeight=400;s.textContent=ks[c0++].textContent;len+=s.textContent.length+1;d.append(s);}wide=Math.max(wide,len);$('bg').append(d);});
var fit=function(){W=$('bc').clientWidth||680;mount.querySelector('.vbst').style.setProperty('--big',Math.max(15,Math.min(38,W*.62/(wide*.72),215/(L.length*1.3))).toFixed(1)+'px');};fit();
function veins(per,k,far){var B=$('bc').getBoundingClientRect(),v=$('vn'),ps=[];v.setAttribute('viewBox','0 0 '+B.width+' '+B.height);
 var grow=function(x,y,a,len,w,dl){var d='M'+x.toFixed(1)+','+y.toFixed(1),n=Math.round(len/12);for(var i=0;i<n;i++){a+=(Math.random()-.5)*.8;x+=Math.cos(a)*12;y+=Math.sin(a)*12;d+=' L'+x.toFixed(1)+','+y.toFixed(1);if(w>.6&&Math.random()<.3)grow(x,y,a+(Math.random()<.5?1:-1)*(.5+Math.random()*.6),len*.5,w*.55,dl+i*70);}var q=document.createElementNS(NS,'path');q.setAttribute('d',d);q.setAttribute('pathLength','1');q.setAttribute('stroke-width',w.toFixed(1));q.style.transitionDelay=(still?0:dl)+'ms';v.append(q);ps.push(q);};
 ks.slice(0,k).forEach(function(e){var r=e.getBoundingClientRect();for(var i=0;i<per;i++)grow(r.left-B.left+r.width/2,r.top-B.top+r.height/2,Math.random()*6.28,(110+Math.random()*130)*far,2,Math.random()*400);});
 v.getBoundingClientRect();ps.forEach(function(q){q.style.strokeDashoffset=0;});}
/* Hungry nights start red. */
var early=Math.min(ks.length,[0,0,0,2,4,99][hun]);
function begin(){ks.forEach(function(k,i){if(i<early)k.style.color=hun>4?'#d8262f':'#b0454a';});if(hun>3)veins(1,early,hun>4?.8:.45);btns([['Keep reading',wake]],1);busy=false;}
async function wake(){if(busy)return;busy=true;F=hun>3?.68:.8;btns([]);snd.room();await wait(500);
 for(var i=0;i<ks.length;i++){ks[i].style.color='#d8262f';await wait(i<early?90:290);}
 snd.sink((550+1750+1400)*F/1000,2.6);veins(hun>3?3:2,ks.length,1);await wait(550);all('.bt span:not(.k)').forEach(function(s){setTimeout(function(){s.style.opacity=0;},still?0:Math.random()*1300*F);});await wait(1750);
 var B=$('bc').getBoundingClientRect(),tg=all('.bg b');ks.forEach(function(k,i){var a=k.getBoundingClientRect(),b=tg[i].getBoundingClientRect(),c=document.createElement('span');c.className='cl';c.textContent=k.textContent;c.style.transform='translate('+(a.left-B.left)+'px,'+(a.top-B.top)+'px) scale('+a.height/b.height+')';$('bc').append(c);cl.push(c);k.style.opacity=0;c.getBoundingClientRect();c.style.transform='translate('+(b.left-B.left)+'px,'+(b.top-B.top)+'px) scale(1)';});
 await wait(1400);cl.forEach(function(c){c.style.color='#f7f0e2';});$('vn').style.opacity=.55;snd.growl(3.8);snd.purr(2.1);await go(2300,function(p){vis=ss(0,.7,p);o=1.5-.5*p;},io);
 btns([['Hold it back',hold],['Let it in',function(){if(busy)return;busy=true;btns([]);save('in');bite(true);}]]);busy=false;}
async function hold(){if(busy)return;busy=true;btns([]);F=.7;snd.settle(.09,1.2);save('hold');go(900,function(p){o=1+.16*p;},io);await needDice();check();}
function check(){if(!window.VTMCheck){$('er').textContent='The dice could not load. Tell the Storyteller you are holding it back.';return;}
 var d=$('dice');window.VTMCheck({type:'frenzy',title:D.title||'Frenzy test',diff:D.diff||3,scene:D.scene||'Hold on to yourself.',done:function(r){save(r==='win'||r==='crit'||r==='messy'?'won':'lost');if(r==='win'||r==='crit'||r==='messy')calm();else bite(false);}},STATE,d);
 if(!saved&&d.scrollIntoView)d.scrollIntoView({block:'nearest',behavior:still?'auto':'smooth'});}
async function calm(){F=.7;snd.settle(0,1.8);$('vn').style.opacity=0;cl.forEach(function(c){c.style.opacity=0;});await go(1100,function(p){o=1.16+.5*p;vis=1-p;},io);page();}
function page(){all('.bt span').forEach(function(s){s.style.opacity=1;s.style.color='';});var a=ks.length>4?Math.floor(ks.length*.6):Math.max(0,ks.length-2);ks.slice(a,a+2).forEach(function(k){k.style.color='#d8262f';});if(D.held){var p=document.createElement('p');p.textContent=D.held;p.style.cssText='position:absolute;left:9%;right:9%;bottom:14px;margin:0;font-size:18px;z-index:6;color:#d8ccb8';$('bc').append(p);}}
async function bite(chose){F=.68;$('bc').scrollIntoView&&!chose&&$('bc').scrollIntoView({block:'nearest',behavior:still?'auto':'smooth'});if(!chose)await wait(500);
 var o1=o;snd.settle(0,.5);snd.growl(1.1);await go(800,function(p){o=o1+(1.2-o1)*p;z=1-.05*p;},io);await go(250,function(p){o=1.2*(1-p);z=.95+.3*p;black=ss(.2,1,p);},function(p){return p*p*p;});snd.snap();
 cl.forEach(function(c){c.style.opacity=0;});$('vn').style.opacity=0;all('.bt span').forEach(function(s){s.style.opacity=0;});
 await go(260,function(p){by=Math.sin(p*18)*7*(1-p);z=1.25;});await go(1500,function(p){red=p;z=1.25+.03*p;},io);await go(700,function(p){vis=1-p;});await wait(900);
 z=1.06;if(M)M.bleed(still?-9e4:performance.now()+350);[1500,2850,3500,5300,7700].forEach(function(t,i){setTimeout(function(){snd.drip(1-i*.13);},t+Math.random()*350);});
 setTimeout(function(){$('af').textContent=D.after||'';$('af').style.opacity=1;},still?0:3400);if(chose)setTimeout(more,still?0:4800);
 await go(3200,function(p){vis=ss(0,.3,p)*(1-ss(.6,1,p));o=1.5*ss(.12,1,p);});vis=0;F=1;go(6000,function(){});}
function more(){var b=[['Go on',function(){try{sendPrompt('[The Beast] Let it in. She frenzied without a roll. | '+(D.title||'Frenzy')+' | The Beast said: "'+(D.say?String(D.say).replace(/\s*\/\s*/g,'. '):ks.map(function(k){return k.textContent;}).join(' '))+'"');save('sent');btns([]);}catch(e){$('er').textContent='Could not reach the Storyteller. Type "I let it in."';}}]];btns(b,1);}
need3().then(function(){fit();try{M=window.THREE?BeastMouth(THREE,$('mc'),W,H,{}):null;}catch(e){M=null;}
 /* Reopened chats show how it ended, and can't play it again. */
 if(saved==='in'||saved==='sent'||saved==='lost'){all('.bt span').forEach(function(s){s.style.opacity=0;});black=1;if(M)M.bleed(-9e4);draw(1e9);$('af').textContent=D.after||'';$('af').style.opacity=1;if(saved==='in')more();}
 else if(saved==='won')page();else if(saved!=='hold')begin();
 if(saved==='hold'||saved==='won'||saved==='lost')needDice().then(check);});
};
})();
