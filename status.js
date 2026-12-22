/* VTM V5 status strip. Usage: VTMStatus(STATUS) after a <div id="vtm"></div> mount. Optional: STATUS.masq={sup,agg} (Masquerade track, 5 marks) and STATUS.heat (city heat 0-5). */
(function(){
var CSS=".strip{--ink:#ebe5da;--dim:#b3a796;--faint:#8f8476;--rule:#4a4340;--bg:#0b090a;--blood:#c9202a;--glow:#c4161c;--verdict:#ef5a5a;--pip:#f2ede4;color-scheme:dark;background:var(--bg);color:var(--ink);padding:20px 16px 12px;font:400 17px/1.45 'Alegreya',Georgia,serif;text-align:left}\n.strip .cz{font-family:'Castoro Titling','Cinzel',serif;font-weight:400}\n.strip .who{display:flex;flex-wrap:wrap;align-items:baseline;gap:0 10px;margin-bottom:6px}.strip .who .cz{font-size:20px}.strip #scene{color:var(--dim);font-size:16px}\n.strip .stat{position:relative;isolation:isolate;display:flex;flex-wrap:wrap;align-items:center;gap:2px 12px;min-height:34px}\n.strip .lbl{color:var(--dim);font-size:16px;min-width:6.4em}\n.strip .marks{display:inline-flex;flex-wrap:wrap;align-items:center;gap:3px}.strip .marks svg{width:15px;height:19px;flex:none}\n.strip #meter svg{width:15px;height:20px}\n.strip .hw{color:var(--dim);font-size:16px;margin-left:6px}.strip .mq{color:var(--verdict);font-size:16px;margin-left:6px}\n.strip .changed::before{content:'';position:absolute;z-index:-1;inset:2px 0;border-radius:50%;background:var(--glow);filter:blur(16px);opacity:.3;animation:vtm-glow 2.6s ease-out}\n@keyframes vtm-glow{0%{opacity:0}25%{opacity:.75}100%{opacity:.3}}\n@keyframes fill{0%{transform:translateY(-20px) scale(.6);opacity:0}60%{transform:translateY(2px) scale(1.2);opacity:1}100%{transform:none}}\n.strip.off .marks{opacity:.5}\n.strip .note{color:var(--faint);font-size:15px;margin-top:8px}.strip .note:empty{display:none}\n.strip .opts{display:flex;justify-content:center;margin-top:6px}\n.strip .opts button{height:auto!important;min-height:44px;padding:0 8px!important;border:0!important;border-radius:2px!important;box-shadow:none!important;background:none!important;color:var(--dim)!important;font:500 16px 'Alegreya',Georgia,serif!important;cursor:pointer}\n.strip .opts button:hover{text-decoration:underline;text-underline-offset:4px}.strip .opts button:focus-visible{outline:2px solid var(--ink);outline-offset:-2px}\n.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}";
var HTML="<h2 class=\"sr-only\">Anika's current status: Hunger, Willpower, Health, and Humanity, with a dice mode switch.</h2>\n<div class=\"strip\">\n<div class=\"who\"><span class=\"cz\">Anika</span><span id=\"scene\"></span></div>\n<div class=\"stat\" id=\"st-hunger\"><span class=\"lbl\">Hunger</span><span class=\"marks\" id=\"meter\" role=\"img\"></span></div>\n<div class=\"stat\" id=\"st-wp\"><span class=\"lbl\">Willpower</span><span class=\"marks\" id=\"wp\" role=\"img\"></span></div>\n<div class=\"stat\" id=\"st-hp\"><span class=\"lbl\">Health</span><span class=\"marks\" id=\"hp\" role=\"img\"></span></div>\n<div class=\"stat\" id=\"st-hum\"><span class=\"lbl\">Humanity</span><span class=\"marks\" id=\"hum\" role=\"img\"></span></div>\n<div class=\"note\" id=\"note\"></div>\n<div class=\"opts\" id=\"opts\"><button type=\"button\" class=\"sw\" id=\"sw\" role=\"switch\"><span id=\"swl\"></span></button></div>\n</div>";
window.VTMStatus=function(STATUS,mount){
mount=mount||document.getElementById('vtm')||document.body;
var st=document.createElement('style');st.textContent=CSS;document.head.appendChild(st);var lk=document.createElement('link');lk.rel='stylesheet';lk.href='https://fonts.googleapis.com/css2?family=Castoro+Titling&family=Alegreya:ital,wght@0,400;0,500;1,400&display=swap';document.head.appendChild(lk);
mount.innerHTML=HTML;

const $=id=>mount.querySelector('#'+id);const NS='http://www.w3.org/2000/svg';
const DROP='M12 1C12 1 2 14 2 21a10 10 0 0 0 20 0C22 14 12 1 12 1Z';
/* Marks drawn like the roller's pips: a gem per box, an ankh per Humanity dot. Each kind differs in fill and colour, not only in shape. */
const GEM='M6 3h12l5 8-11 16L1 11Z',ANKH='M12 14C6.6 9.6 7.2 3 12 3s5.4 6.6 0 11ZM4.5 15.5h15M12 14v13.5';
const MARK={ok:'<path d="'+GEM+'" fill="var(--pip)"/>',sup:'<path d="'+GEM+'" fill="none" stroke="var(--pip)" stroke-width="2"/><path d="M5 25L19 5" stroke="var(--pip)" stroke-width="2.6"/>',agg:'<path d="'+GEM+'" fill="var(--blood)"/><path d="M8.5 9l7 10M15.5 9l-7 10" stroke="var(--bg)" stroke-width="2.6"/>',
 hum:'<path d="'+ANKH+'" fill="none" stroke="var(--pip)" stroke-width="3"/>',none:'<path d="'+ANKH+'" fill="none" stroke="var(--pip)" stroke-width="3" opacity=".28"/>',stain:'<path d="'+ANKH+'" fill="none" stroke="var(--pip)" stroke-width="3" opacity=".28"/><path d="M4 27L20 3" stroke="var(--blood)" stroke-width="3"/>',
 on:'<path d="'+GEM+'" fill="var(--blood)"/>',off:'<path d="'+GEM+'" fill="var(--pip)" opacity=".28"/>'};
function mark(el,kind){const b=document.createElementNS(NS,'svg');b.setAttribute('viewBox','0 0 24 30');b.setAttribute('class','bx '+kind);b.innerHTML=MARK[kind];el.appendChild(b);}
const ch=STATUS.change||{};
$('scene').textContent=STATUS.scene;
const from=ch.trait==='hunger'&&STATUS.hungerFrom!==undefined?STATUS.hungerFrom:STATUS.hunger;
for(let i=0;i<5;i++){const s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','0 0 24 32');s.setAttribute('width','13');s.setAttribute('height','17');s.innerHTML='<path d="'+DROP+'" fill="'+(i<STATUS.hunger?'var(--blood)':'none')+'" stroke="var(--blood)" stroke-width="2"/>';if(i>=from&&i<STATUS.hunger)s.style.animation='fill .6s cubic-bezier(.2,1.4,.4,1) '+(.3+(i-from)*.2)+'s both';$('meter').appendChild(s);}
function track(id,max,sup,agg,name){const el=$(id);for(let i=0;i<max;i++)mark(el,i<agg?'agg':i<agg+sup?'sup':'ok');el.setAttribute('aria-label',name+': '+max+' boxes, '+sup+' superficial, '+agg+' aggravated');}
track('wp',STATUS.wpMax,STATUS.wpSup,STATUS.wpAgg,'Willpower');track('hp',STATUS.hpMax,STATUS.hpSup,STATUS.hpAgg,'Health');$('meter').setAttribute('aria-label','Hunger '+STATUS.hunger+' of 5');
const hum=$('hum');for(let i=0;i<10;i++)mark(hum,i<STATUS.humanity?'hum':i>=10-STATUS.stains?'stain':'none');hum.setAttribute('aria-label','Humanity '+STATUS.humanity+', '+(STATUS.stains|0)+' stains');
const HEAT=['Quiet','Curious','Suspicious','Paranoid','Panic','Purge'];
const sw0=$('note');
if(STATUS.masq){const d=document.createElement('div');d.className='stat';d.id='st-masq';d.innerHTML='<span class="lbl">Masquerade</span><span class="marks" id="masq" role="img"></span>';sw0.parentNode.insertBefore(d,sw0);
 const m=STATUS.masq,ms=Math.max(0,m.sup|0),ma=Math.max(0,m.agg|0);track('masq',5,ms,ma,'Masquerade');
 const full=ms+ma>=5,burned=ma>=5;
 if(full){const t=document.createElement('span');t.className='mq';t.textContent=burned?'Burned':'Exposed';d.appendChild(t);}}
if(STATUS.heat!==undefined&&STATUS.heat!==null){const h=Math.max(0,Math.min(5,STATUS.heat|0));const d=document.createElement('div');d.className='stat';d.id='st-heat';
 d.innerHTML='<span class="lbl">City heat</span><span class="marks heat" role="img" aria-label="City heat '+h+' of 5, '+HEAT[h]+'"></span>';sw0.parentNode.insertBefore(d,sw0);
 const hm=d.querySelector('.heat');for(let i=0;i<5;i++)mark(hm,i<h?'on':'off');const w=document.createElement('span');w.className='hw';w.textContent=HEAT[h];hm.appendChild(w);}
const map={hunger:'st-hunger',wp:'st-wp',hp:'st-hp',hum:'st-hum',masq:'st-masq',heat:'st-heat'};if(map[ch.trait])$(map[ch.trait]).classList.add('changed');
let on=STATUS.dice;
function noteText(){const n=ch.note;const base=on?'':'Stats are frozen while dice mode is off.';return (n?n+(base?' ':''):'')+base;}
function paint(){const sw=$('sw');sw.classList.toggle('on',on);sw.setAttribute('aria-checked',String(on));$('swl').textContent=on?'Dice mode on':'Dice mode off';mount.querySelector('.strip').classList.toggle('off',!on);$('note').textContent=noteText();}
paint();
$('sw').onclick=()=>{try{sendPrompt(!on?'[Dice mode ON] Please call for rolls at key moments again.':'[Dice mode OFF] Please resolve checks narratively from here.');}catch(e){return}on=!on;paint();};

};
})();
