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
$('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{const c=b.closest('.card,.say'),t=c.querySelector('.t,q').cloneNode(true),src=$('input',c);$('input',t).forEach((i,n)=>i.replaceWith(src[n].value.trim()||'['+src[n].placeholder+']'));const old=b.textContent;try{await navigator.clipboard.writeText(t.textContent.replace(/[“”]/g,'').trim());b.textContent='Copied'}catch{const r=document.createRange();r.selectNodeContents(c.querySelector('.t,q'));getSelection().removeAllRanges();getSelection().addRange(r);b.textContent='Selected. Press copy.'}setTimeout(()=>b.textContent=old,1800)}));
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
// scroll film: 120 pre-rendered frames, drawn as you scroll
{
const film=document.querySelector('.film');
if(film){const cv=film.querySelector('canvas'),g=cv.getContext('2d'),B=[...film.querySelectorAll('.beat')].map(e=>({e,a:+e.dataset.a,b:+e.dataset.b})),cue=film.querySelector('.cue'),N=120,im=[];let kind='',cur=0,last=-1,raf=0;
 const base=film.dataset.src,still=matchMedia('(prefers-reduced-motion:reduce)').matches;if(still)film.classList.add('still');
 const near=i=>{for(let d=0;d<N;d++){if(im[i-d]?.ok)return im[i-d];if(im[i+d]?.ok)return im[i+d]}};
 const draw=i=>{const m=near(i);if(!m)return;const W=cv.width,H=cv.height,s=Math.max(W/m.naturalWidth,H/m.naturalHeight),w=m.naturalWidth*s,h=m.naturalHeight*s;g.drawImage(m,(W-w)*(kind=='l'?.62:.5),(H-h)*(kind=='l'?.7:1),w,h)};
 const load=()=>{const k=innerWidth>innerHeight?'l':'p';if(k==kind)return;kind=k;im.length=0;last=-1;const q=[];for(const st of[8,4,2,1])for(let i=0;i<N;i+=st)if(!q.includes(i))q.push(i);if(still)q.splice(0,q.length,N-1);let live=0;const next=()=>{while(live<6&&q.length&&kind==k){const i=q.shift(),m=new Image();live++;m.onload=()=>{live--;m.ok=true;im[i]=m;last=-1;tick();next()};m.onerror=()=>{live--;next()};m.src=`${base}${k}/${String(i+1).padStart(3,'0')}.webp`}};next()};
 const size=()=>{const d=Math.min(devicePixelRatio||1,2),r=cv.getBoundingClientRect();if(!r.width)return;cv.width=Math.min(r.width*d,1800);cv.height=cv.width*r.height/r.width;load();last=-1;tick()};
 const target=()=>{const r=film.getBoundingClientRect(),n=r.height-innerHeight;return Math.min(1,Math.max(0,(64-r.top)/(n+64)))};
 const step=()=>{raf=0;const t=still?1:target();cur+=(t-cur)*.16;if(Math.abs(t-cur)<.0006)cur=t;const i=Math.round(cur*(N-1));if(i!=last){last=i;draw(i)}
  if(!still)for(const{e,a,b}of B){const o=Math.min(1,a<=0?1:(cur-a)/.025,b>=1?1:(b-cur)/.025),v=Math.max(0,o);e.style.opacity=v;e.classList.toggle('on',v>.02)}
  if(cue)cue.style.opacity=cur<.05?1:0;if(cur!=t)tick()};
 const tick=()=>{if(!raf)raf=requestAnimationFrame(step)};
 addEventListener('scroll',tick,{passive:true});addEventListener('resize',size);new ResizeObserver(size).observe(cv);size()}
}
