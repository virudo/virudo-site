// Virudo: rule search, video play, copy buttons, debt race. No tracking.
{
const $=(s,r=document)=>[...r.querySelectorAll(s)];
// search
const box=document.getElementById('q');
if(box){const hits=document.getElementById('hits'),D=JSON.parse(document.getElementById('rules-data').textContent),first=hits.innerHTML;
 const syn={boss:'employer job work',salary:'pay wage',wage:'pay',cheque:'check',plane:'flight airline',ticket:'flight',kid:'son family',daughter:'son family',mom:'family',grandson:'son family',fired:'pay job',stolen:'lost card',fraud:'scam card',chatgpt:'chatbot ai',hired:'job',refund:'flight airline canceled',loan:'debt',collections:'debt collector',collection:'debt collector',score:'credit report',expire:'expired',recruiter:'job scam'};
 const find=()=>{const w=box.value.toLowerCase().replace(/[^a-z0-9 ]/g,' ').split(/\s+/).filter(x=>x.length>1&&!/^(the|my|is|an|can|me|do|to|for|of|and|it|in|on|if|was|are|how|what|with|they|he|she|we|you|did|has|have|that|this|them|his|her)$/.test(x));
  if(!w.length){hits.innerHTML=first;return}
  const r=D.map(d=>{const T=d.q.toLowerCase(),X=d.x.toLowerCase();let s=0;for(const k of w){const st=k.length>4?k.replace(/(ing|ed|es|s)$/,''):k;if(T.includes(st))s+=5;else if(X.includes(st))s+=2;for(const y of(syn[k]||'').split(' '))if(y&&(T.includes(y)))s+=2}return[s,d]}).filter(a=>a[0]>1).sort((a,b)=>b[0]-a[0]).filter((a,i,r)=>a[0]>=r[0][0]*.4).slice(0,5);
  hits.replaceChildren(...(r.length?r.map(([,d])=>{const li=document.createElement('li'),a=document.createElement('a');a.className=d.c;a.href=d.u;a.textContent=d.q;li.append(a);return li}):[Object.assign(document.createElement('li'),{className:'none',textContent:'No rule for that yet. Try one word, like “debt”, “flight” or “job”.'})]))};
 box.addEventListener('input',find);box.form.addEventListener('submit',e=>{e.preventDefault();const a=hits.querySelector('a');if(a&&box.value.trim())location.href=a.href});if(box.value)find()}
// videos: the file loads only after a tap
$('.vid button').forEach(b=>b.addEventListener('click',()=>{$('.vid video').forEach(v=>v.pause());const v=document.createElement('video');v.src=b.dataset.v;v.controls=v.playsInline=true;v.setAttribute('aria-label',b.getAttribute('aria-label'));b.closest('.fr').append(v);b.remove();v.play().catch(()=>{});v.focus()}));
// copy
$('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{const c=b.closest('.card,.say,.bub'),t=c.querySelector('.t,q').cloneNode(true),src=$('input',c);$('input',t).forEach((i,n)=>i.replaceWith(src[n].value.trim()||'['+src[n].placeholder+']'));const old=b.textContent;try{await navigator.clipboard.writeText(t.textContent.replace(/[“”]/g,'').trim());b.textContent='Copied'}catch{const r=document.createRange();r.selectNodeContents(c.querySelector('.t,q'));getSelection().removeAllRanges();getSelection().addRange(r);b.textContent='Selected. Press copy.'}setTimeout(()=>b.textContent=old,1800)}));
$('.card input').forEach(i=>{const f=()=>i.style.width=Math.max(i.placeholder.length,i.value.length,3)+3+'ch';i.addEventListener('input',f);f()});
// debt race
const f=document.getElementById('debt');
if(f){const usd=n=>'$'+Math.round(n).toLocaleString('en-US'),tm=m=>{const y=Math.floor(m/12),k=m%12;return[y&&y+(y>1?' years':' year'),k&&k+(k>1?' months':' month')].filter(Boolean).join(', ')};
 const run=(b,a,pay)=>{let i=0,m=0;const s=b;while(b>.005&&m<1200){const x=b*a/1200,p=Math.min(b+x,pay(b,x));if(p<=x)return null;b+=x-p;i+=x;m++}return m<1200?{m,i,s}:null};
 const row=(id,t,r,mx)=>{const e=document.getElementById(id);e.querySelector('b').textContent=t;e.querySelector('u').style.width=r?r.s/mx*100+'%':'0';e.querySelector('s').style.width=r?r.i/mx*100+'%':'100%';e.querySelector('span').textContent=r?`Paid off in ${tm(r.m)}. Interest: ${usd(r.i)}.`:'Never paid off. This payment doesn’t cover the interest.'};
 const go=()=>{const v=k=>Math.max(0,parseFloat(f[k].value.replace(/[^0-9.]/g,''))||0),B=Math.min(v('balance'),1e6),A=Math.min(v('apr'),99),P=v('pay'),h=document.getElementById('res');if(!B){h.textContent='Enter a balance to start.';return}
  const mn=run(B,A,(b,x)=>Math.max(35,b*.01+x)),fx=run(B,A,()=>P),mx=Math.max(B+(mn?mn.i:0),B+(fx?fx.i:0));row('r1','Minimum payment only',mn,mx);row('r2',usd(P)+' every month',fx,mx);
  h.textContent=!fx?'That payment never pays it off.':mn&&fx.i<mn.i?`Paying ${usd(P)} a month saves ${usd(mn.i-fx.i)} in interest.`:'The minimum starts higher than that payment.'};
 f.addEventListener('input',go);f.addEventListener('submit',e=>e.preventDefault());go()}
}
// newsletter: the chosen list sets where the form goes. Without a list yet (preview), nothing is sent.
{
for(const f of document.querySelectorAll('.mail form')){
 f.addEventListener('change',e=>{if(e.target.name=='list'&&e.target.dataset.to){f.action=e.target.dataset.to;f.method='post'}});
 f.addEventListener('submit',e=>{if(f.hasAttribute('data-preview')){e.preventDefault();f.querySelector('small').textContent='Preview only. Nothing was sent.'}})}
}
// home: tap what happened, get the line
{
const H=document.getElementById('chips');
if(H)H.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;for(const x of H.children)x.setAttribute('aria-pressed',x==b);document.getElementById('line').textContent=b.dataset.say;const m=document.getElementById('more');m.href=b.dataset.to;m.textContent=b.dataset.more});
// the series: the guess is kept in this browser only
// Kit or systeme.io: one tap, one answer
const PK=[...document.querySelectorAll('[data-pk]')];
if(PK.length){const M={kit:['Pick Kit.','It’s made for newsletters, and the free plan has room for 10,000 people.','#kit','See how Kit works'],sio:['Pick systeme.io.','The page, the payment and the course are in one place.','#sio','See how systeme.io works'],no:['Start with Kit.','A list of people who want to hear from you is useful whatever you sell later.','#kit','See how Kit works']},r=document.getElementById('pkr');
 for(const b of PK)b.addEventListener('click',()=>{for(const x of PK)x.setAttribute('aria-pressed',x==b);const m=M[b.dataset.pk],a=document.createElement('a'),q=document.createElement('b');q.textContent=m[0];a.href=m[2];a.textContent=m[3];r.replaceChildren(q,' '+m[1]+' ',a)})}
// letters
const D=document.getElementById('letters-data');
if(D){const L=JSON.parse(D.textContent),$=i=>document.getElementById(i),V={},F=$('lform'),P=$('paper');let cur;
 const today=new Date().toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric'});
 const val=k=>(V[k]||'').trim().replace(/[.]+$/,k=='why'||k=='what'?'':'$&');
 const paint=()=>{const lab=Object.fromEntries(cur.f.map(f=>[f[0],f[1]])),put=k=>{const t=val(k);if(t)P.append(t);else{const m=document.createElement('mark');m.textContent='['+lab[k]+']';P.append(m)}};
  P.textContent='';put('name');P.append('\n');put('addr');P.append('\n\n'+today+'\n\n');put('co');P.append('\n');if(lab.caddr){put('caddr');P.append('\n')}P.append('\n');
  for(const p of (cur.b+'\n\nSincerely,\n\n\n{name}').split(/(\{\w+\})/))/^\{\w+\}$/.test(p)?put(p.slice(1,-1)):P.append(p)};
 const open=id=>{cur=L.find(l=>l.id==id)||L[0];for(const a of document.querySelectorAll('[data-l]')){const on=a.dataset.l==cur.id;on?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current');if(on&&a.parentNode.scrollWidth>a.parentNode.clientWidth)a.parentNode.scrollLeft=a.offsetLeft-20}
  F.replaceChildren(...cur.f.map(([k,t,ex])=>{const l=document.createElement('label'),i=document.createElement('input');i.placeholder=ex;i.value=V[k]||'';i.autocomplete=k=='name'?'name':k=='addr'&&t!='Your email'?'street-address':'off';i.addEventListener('input',()=>{V[k]=i.value;paint()});l.append(t,i);return l}));
  const N=$('lnote'),h=document.createElement('h2'),u=document.createElement('ul'),p=document.createElement('p'),a=document.createElement('a');h.textContent='How to send it';u.append(...cur.n.map(t=>Object.assign(document.createElement('li'),{textContent:t})));a.href=cur.s[1];a.textContent=cur.s[0];p.append('Source: ',a);N.replaceChildren(h,u,p);paint()};
 F.addEventListener('submit',e=>e.preventDefault());$('lprint').addEventListener('click',()=>print());
 $('lcopy').addEventListener('click',async e=>{const b=e.target,o=b.textContent;try{await navigator.clipboard.writeText(P.textContent);b.textContent='Copied'}catch{const r=document.createRange();r.selectNodeContents(P);getSelection().removeAllRanges();getSelection().addRange(r);b.textContent='Selected. Press copy.'}setTimeout(()=>b.textContent=o,1800)});
 document.querySelector('.lpick').addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;e.preventDefault();history.replaceState(null,'','#'+a.dataset.l);open(a.dataset.l)});
 addEventListener('hashchange',()=>open(location.hash.slice(1)));open(location.hash.slice(1))}
}

// opening scene: the flashlight follows the finger, the cord (or the button) turns the light on, a name points the light at that person
{
const B=document.getElementById('bay');
if(B){const S=B.querySelector('.set'),C=document.getElementById('cord'),L=document.getElementById('light'),A=document.getElementById('ask'),I=document.getElementById('alibi'),calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
 let lit=false,own=false,seen=true;const set=(k,v)=>B.style.setProperty(k,v),beam=()=>Math.min(innerWidth*.3,190);
 const aim=(cx,cy)=>{const r=S.getBoundingClientRect();set('--mx',cx-r.left+'px');set('--my',cy-r.top+'px')};
 const on=()=>{if(lit)return;lit=true;B.classList.add('on','asked');set('--r',Math.hypot(S.offsetWidth,S.offsetHeight)*2+'px');L.hidden=true;C.hidden=true;A.hidden=false};
 set('--r',beam()+'px');
 // until someone touches it, the light searches the room by itself
 const drift=t=>{if(lit||own)return;if(seen){const r=B.getBoundingClientRect(),m=innerWidth<821;aim(r.left+r.width*((m?.5:.7)+(m?.3:.2)*Math.sin(t/1500)),r.top+r.height*((m?.62:.52)+.07*Math.sin(t/900)))}requestAnimationFrame(drift)};
 if(calm)aim(innerWidth*(innerWidth<821?.25:.62),B.offsetTop+B.offsetHeight*.6);else requestAnimationFrame(drift);
 new IntersectionObserver(e=>seen=e[0].isIntersecting).observe(B);
 for(const n of['pointermove','pointerdown'])B.addEventListener(n,e=>{if(lit||e.target.closest('.cord,.btn'))return;own=true;aim(e.clientX,e.clientY)});
 L.addEventListener('click',()=>{on();A.querySelector('button').focus({preventScroll:true})});C.addEventListener('click',on);
 let y0=null;C.addEventListener('pointerdown',e=>{y0=e.clientY;C.classList.add('held');C.setPointerCapture(e.pointerId)});
 C.addEventListener('pointermove',e=>{if(y0!==null)set('--p',Math.max(0,Math.min(90,e.clientY-y0))+'px')});
 for(const n of['pointerup','pointercancel'])C.addEventListener(n,e=>{if(y0===null)return;const d=e.clientY-y0;y0=null;C.classList.remove('held');set('--p','0px');if(d>25)on()});
 const at={m:{sam:[20,61],leo:[37,51],boss:[69,51],kyle:[80,61]},d:{sam:[56,50],leo:[69,46],boss:[80,48],kyle:[91,50]}};
 A.addEventListener('click',e=>{const b=e.target.closest('[data-w]');if(!b)return;for(const x of A.querySelectorAll('[data-w]'))x.setAttribute('aria-pressed',x==b);
  const p=at[innerWidth<821?'m':'d'][b.dataset.w];B.classList.remove('on');B.classList.add('picked');set('--mx',p[0]+'%');set('--my',p[1]+'%');set('--r',(innerWidth<821?.27:.13)*S.offsetWidth+'px');
  I.querySelector('q').textContent=b.dataset.q;I.querySelector('p').textContent=b.dataset.t;I.hidden=false})}
// the case files tilt as you swipe
const G=document.querySelector('.cg');
if(G&&!matchMedia('(prefers-reduced-motion:reduce)').matches){const f=()=>{const r=G.getBoundingClientRect(),m=r.left+r.width/2;for(const a of G.children){const d=Math.max(-1,Math.min(1,(a.offsetLeft-G.scrollLeft+a.offsetWidth/2+(a.offsetParent==G?r.left:0)-m)/a.offsetWidth));a.style.setProperty('--t',-18*d+'deg');a.style.setProperty('--s',1-.08*Math.abs(d))}};G.addEventListener('scroll',()=>requestAnimationFrame(f),{passive:true});addEventListener('resize',f);f()}
}
