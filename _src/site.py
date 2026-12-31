"""Home, the two libraries and every free guide. Run from the repo root: python3 _src/site.py
Add a guide: put one file in _src/guides/, its images in /<section>/<slug>/, its PDF in /pdf/, then run this.
Home, library pages, "more guides", short links and the sitemap update themselves."""
import json,glob,os,re
from PIL import Image
U='https://virudo.com'
SEC={'inside':dict(name='Inside',css='--bg:#0E3A43;--ac:#FF8A33;--bt:#1d0e00;--ink:#0E2F36;--so:#e4f1f2;--fo:#0077c8;--cd:#dfeef0',v='#7FC3CC',o='#FF7A1A',h1='See what’s inside',lead='Everyday things, cut in half. Learn what each part does, and what to check when it stops working.',one='guide',title='How Things Work Inside: Free 3D Guides (PDF) | Virudo',desc='Free 3D guides to the things in your home, cut in half. See every part, how it works and what to check when it breaks. Free PDF downloads.',yt='https://www.youtube.com/@virudoinside',ig='https://www.instagram.com/virudoinside/'),
'build':dict(name='Build',css='--bg:#1a47c8;--ac:#FFC21A;--bt:#14163a;--ink:#111a3d;--so:#FFF3CF;--fo:#ff7a1a;--cd:#cfe6f8',v='#fff',o='#FFC21A',h1='Build it yourself',lead='Free plans with every step in 3D, every cut on a list, and sizes that match a US lumber store.',one='plan',title='Free DIY Build Plans in 3D (PDF) | Virudo',desc='Free DIY build plans with 3D steps, full cut lists and shopping lists in US sizes. Free PDF downloads.',yt='',ig='https://www.instagram.com/virudobuild/')}
TOOLS={'build':[('/build/quote-calculator/','For contractors: what does quoting cost you?','A quick calculator for the hours you spend on unpaid quotes.')],'inside':[]}
G=[]
for f in glob.glob('_src/guides/*.html'):
    a,b=open(f).read().split('\n=====HERO\n');h,m=b.split('\n=====BODY\n');g=json.loads(a);g.update(hero=h,main=m,path=f'/{g["section"]}/{g["slug"]}/');G.append(g);w=Image.open('.'+g['path']+'door.webp').size;g['wh']=f'width="{w[0]}" height="{w[1]}"'
G.sort(key=lambda g:(g['date'],g['slug']),reverse=True)
CSS=open('_src/guides.css').read()
mark=lambda v,o,s=34:f'<svg width="{s}" height="{s}" viewBox="280 280 520 520" aria-hidden="true"><g fill="none" stroke-linecap="round" stroke-width="92"><path d="M735 332 540 747" stroke="{v}"/><path d="M345 332 540 747" stroke="var(--v2,#fff)"/><path d="M540 449V700" stroke="{o}"/></g></svg>'
def top(cur,v,o):
    n=lambda p,t:f'<a href="{p}"{" aria-current=page" if p==cur else ""}>{t}</a>'
    return f'<div class="top"><a class="lg" href="/">{mark(v,o)}virudo</a><nav aria-label="Main">{n("/inside/","Inside")}{n("/build/","Build")}{n("/#about","About")}</nav></div>'
FOOT=f'''<footer><div class="w"><nav aria-label="More"><a href="/inside/">Inside</a><a href="/build/">Build</a><a href="/#about">About</a><a href="/articles/">Older articles: AI, money, work</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="mailto:hello@virudo.com">hello@virudo.com</a></nav>© 2026 Virudo Digital Media.</div></footer></body></html>'''
ORG={'@type':'Organization','@id':U+'/#org','name':'Virudo','legalName':'Virudo Digital Media','url':U+'/','logo':U+'/logo.png','email':'hello@virudo.com','founder':{'@type':'Person','name':'Abdelilah Ajhir'},'sameAs':[x for s in SEC.values() for x in(s['yt'],s['ig']) if x]}
def head(path,title,desc,css,ld,img='/og-home.jpg',kind='website'):
    ld=[x for x in ld if x];u=U+path
    return f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8"><title>{title}</title><meta name="description" content="{desc}"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="canonical" href="{u}"><meta property="og:type" content="{kind}"><meta property="og:site_name" content="Virudo"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{u}"><meta property="og:image" content="{U}{img}"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':ld},ensure_ascii=False)}</script><style>:root{{{css}}}{CSS}</style></head><body>'''
def crumbs(*p):return{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':n,'item':U+q} for i,(n,q) in enumerate((('Virudo','/'),)+p,1)]}
def card(g,lazy=True,h='h2'):
    s=SEC[g['section']];return f'''<li class="card" style="--cd:{re.search('--cd:(#[0-9a-f]+)',s['css'])[1]}" data-t="{(g['name']+' '+g['line']).lower()}"><img src="{g['path']}door.webp" {g['wh']} alt="{g['alt']}"{' loading="lazy"' if lazy else ''}><div><{h}><a href="{g['path']}">{g['name']}</a></{h}><p>{g['line']}</p><a class="pdf" href="/pdf/{g['pdf']}" download aria-label="Download the {g['name']} PDF">Free PDF, {g['pages']} pages</a></div></li>'''
def write(p,h):
    os.makedirs('.'+p,exist_ok=True);open('.'+p+'index.html','w').write(h)
cnt=lambda k:(lambda n:f'{n} free {SEC[k]["one"]}{"" if n==1 else "s"}')(sum(g['section']==k for g in G))
# guides
for g in G:
    s=SEC[g['section']];more=[x for x in G if x is not g and x['section']==g['section']][:3];more=(more+[x for x in G if x['section']!=g['section']])[:3]
    vid=f'<section><h2>Watch it</h2><div class="yt"><iframe src="https://www.youtube-nocookie.com/embed/{g["video"]}" title="{g["name"]} video" loading="lazy" allowfullscreen></iframe></div></section>' if g['video'] else ''
    ld=[{'@type':'Article','headline':g['title'].split(' | ')[0],'description':g['desc'],'url':U+g['path'],'image':U+g['path']+'og.jpg','datePublished':g['date'],'dateModified':g['updated'],'inLanguage':'en-US','author':{'@id':U+'/#org'},'publisher':{'@id':U+'/#org'}},ORG,crumbs((s['name'],f'/{g["section"]}/'),(g['name'],g['path']))]
    write(g['path'],head(g['path'],g['title'],g['desc'],s['css'],ld,g['path']+'og.jpg','article')+f'<header class="hero"><div class="w">{top(f"/{g["section"]}/",s["v"],s["o"])}{g["hero"]}</div></header><main class="w">{vid}{g["main"]}<section><h2>More free guides</h2><ul class="grid">{"".join(card(x,h="h3") for x in more)}</ul></section></main>'+FOOT)
# libraries
for k,s in SEC.items():
    L=[g for g in G if g['section']==k];find=f'<label class="find"><span>Search</span><input type="search" id="q" placeholder="{"toilet, lock, heater" if k=="inside" else "coop, shed, bench"}"></label><p id="no" hidden>Nothing yet. Tell us what you need: <a href="mailto:hello@virudo.com">hello@virudo.com</a></p><script>q.oninput=()=>{{let n=0;document.querySelectorAll(".card").forEach(c=>{{c.hidden=!q.value.toLowerCase().trim().split(" ").every(w=>c.dataset.t.includes(w));n+=!c.hidden}});no.hidden=n>0}}</script>' if len(L)>7 else ''
    tl=''.join(f'<section class="note"><h2>{t}</h2><p>{d}</p><a class="go" href="{u}">Open the calculator</a></section>' for u,t,d in TOOLS[k])
    ld=[{'@type':'CollectionPage','name':s['title'].split(' | ')[0],'url':f'{U}/{k}/','description':s['desc'],'hasPart':[{'@type':'Article','name':g['name'],'url':U+g['path']} for g in L]},crumbs((s['name'],f'/{k}/'))]
    write(f'/{k}/',head(f'/{k}/',s['title'],s['desc'],s['css'],ld,L[0]['path']+'og.jpg')+f'<header class="hero lib"><div class="w">{top(f"/{k}/",s["v"],s["o"])}<h1>{s["h1"]}</h1><p>{s["lead"]}</p></div></header><main class="w"><section>{find}<ul class="grid{" solo" if len(L)<3 else ""}">{"".join(card(g,i>2) for i,g in enumerate(L))}</ul></section><section class="ask"><h2>What should we {"open" if k=="inside" else "plan"} next?</h2><p>Tell us the thing {"you always wondered about" if k=="inside" else "you want to build"}. Your idea could be next.</p><a class="go" href="mailto:hello@virudo.com?subject={s["name"]}%20idea">Email your idea</a></section>{tl}</main>'+FOOT)
# home
door=lambda k:(lambda s,g:f'<a class="door" href="/{k}/" style="{s["css"]}"><span class="dt"><b>{s["name"]}</b><span>{s["lead"]}</span><i>{cnt(k)}</i></span><img src="{g["path"]}door.webp" alt="{g["alt"]}" width="{DW[k][0]}" height="{DW[k][1]}"></a>')(SEC[k],next(g for g in G if g['section']==k))
DW={k:Image.open('.'+next(g for g in G if g['section']==k)['path']+'door.webp').size for k in SEC}
t,d='Virudo: See How It Works. Then Build It.','Free 3D guides for the things around your home. See inside them, fix them, or build your own. Free PDFs, made by Virudo.'
write('/',head('/',t,d,'--bg:#0d1b2a;--ac:#FFC21A;--bt:#14163a;--ink:#0d1b2a;--so:#eef2f6;--fo:#0077c8;--v2:#0d1b2a',[ORG,{'@type':'WebSite','@id':U+'/#site','name':'Virudo','url':U+'/','inLanguage':'en-US','publisher':{'@id':U+'/#org'}}])+f'''<header class="home"><div class="w">{top('/','#2f8f9d','#FF7A1A')}<h1>See how it works. Then build it.</h1><p class="lead">Virudo makes free 3D guides for the things around your home. Watch the video, take the PDF, use it.</p><div class="doors">{door('inside')}{door('build')}</div></div></header>
<main class="w"><section id="about" class="two"><div><h2>Who we are</h2><p>I’m Abdelilah Ajhir, and I run Virudo from Morocco.</p><p>The goal is simple: help people. Most of us use things every day without knowing what is inside them, and then we pay, guess or give up when they break. A clear picture changes that.</p><p>So we open things up. One side of Virudo shows you how something works. The other gives you a plan to make something yourself.</p></div><div><h2>How we make a guide</h2><ol class="how"><li><b>We build it in 3D first.</b> Every part is there, so you can see where it goes.</li><li><b>We check the facts.</b> The sources are at the bottom of each page.</li><li><b>We tell you what we haven’t tested.</b> If nobody has built a plan yet, the page says so.</li><li><b>You take it for free.</b> The PDF downloads right away. No email needed.</li></ol></div></section>
<section><h2>New guides</h2><ul class="grid">{''.join(card(g,h='h3') for g in G[:6])}</ul></section>
<section class="note"><h2>Good to know</h2><p>We are not your plumber, contractor or engineer. Follow the safety notes, check your local rules, and call a pro when a job is beyond you.</p><p>Some pages have partner links. If you buy through one, we may earn a commission, at no extra cost to you. Those links are marked.</p><p>Found a mistake? Email <a href="mailto:hello@virudo.com">hello@virudo.com</a> and we’ll fix it.</p></section></main>'''+FOOT)
# short links and sitemap
r=[l for l in open('_redirects').read().split('\n') if l and not re.match(r'/(toilet|coop|inside|about)/? ',l) and '#g' not in l]
r+=['/about / 301','/about/ / 301']+[f'/{g["short"]}{e} {g["path"]} 301' for g in G for e in('','/')];open('_redirects','w').write('\n'.join(dict.fromkeys(r))+'\n')
s=open('sitemap.xml').read();mine={'/':G[0]['updated'],'/build/quote-calculator/':'2026-12-31'}|{f'/{k}/':max(g['updated'] for g in G if g['section']==k) for k in SEC}|{g['path']:g['updated'] for g in G}
old=[m for m in re.findall(r'<url>.*?</url>',s) if (p:=re.search(r'<loc>https://virudo.com(.*?)</loc>',m)[1]) not in mine and p!='/about/' and os.path.exists('.'+p+'index.html')]
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{U}{p}</loc><lastmod>{d}</lastmod></url>' for p,d in mine.items())+''.join(old)+'</urlset>\n')
print(len(G),'guides,',len(old)+len(mine),'pages in the sitemap')
