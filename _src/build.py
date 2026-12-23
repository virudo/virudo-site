import re,pathlib,json,datetime,hashlib
from articles import A,DATES,VIDEO
HERE=pathlib.Path(__file__).parent
ver=lambda sl:'/img/'+sl+'.webp?v='+hashlib.md5((HERE.parent/'img'/(sl+'.webp')).read_bytes()).hexdigest()[:8]
day=lambda sl:DATES.get(sl,'2026-12-22')
long=lambda d:(lambda x:f'{x:%B} {x.day}, {x.year}')(datetime.date.fromisoformat(d))
A=sorted(A,key=lambda a:day(a[1]),reverse=True)
css=(HERE/'style.css').read_text()
cssv=hashlib.md5(css.encode()).hexdigest()[:8]
V='<svg viewBox="0 0 100 100" aria-hidden="true"><g fill="none" stroke="#fff" stroke-width="8.5" stroke-linecap="round"><path d="M68 30.5 50 69M50 41.5V69" opacity=".65"/><path d="M32 30.5 50 69"/></g></svg>'
BR=f'<a class="brand" href="/" aria-label="Virudo home"><span class="mark">{V}</span>Virudo</a>'
CH={
'ai':dict(n='Virudo AI',tile='Tools that save you time, and what they cost.',what='AI tools that save you time, shown working: what each one does, how to start, and what it costs.',ig='@virudoai',
 g='<path pathLength="1" d="M4 5h24v17H14l-6 5v-5H4z"/><path pathLength="1" d="M10 11h12"/><path pathLength="1" d="M10 16h7"/>'),
'money':dict(n='Virudo Money',tile='Rules explained. Not financial advice.',what='Rules, numbers and news about your money, explained plainly, with the sources linked.',ig='@virudomoney',
 g='<circle pathLength="1" cx="16" cy="16" r="12"/><path pathLength="1" d="M20 11.5c-1-1.300-2.300-1.700-4-1.700-2.300 0-4 1.100-4 3s1.700 2.700 4 3.200 4 1.300 4 3.200-1.700 3-4 3c-1.700 0-3-.4-4-1.700"/><path pathLength="1" d="M16 7v18"/>'),
'work':dict(n='Virudo Work',tile='Job search, skills and remote work.',what='Job search, skills and remote work, in short steps you can use the same day.',ig='@virudowork',
 g='<path pathLength="1" d="M4 9l3 3 5-6"/><path pathLength="1" d="M4 22l3 3 5-6"/><path pathLength="1" d="M17 10h11"/><path pathLength="1" d="M17 23h11"/>')}
ARR='<svg class="arr" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
glyph=lambda k:f'<svg class="gl" viewBox="0 0 32 32" aria-hidden="true">{CH[k]["g"]}</svg>'
# Paste real profile URLs here. Empty = shown in the preview only, left out of the live site.
LINKS={('ai','TikTok'):'https://www.tiktok.com/@virudo.ai',('ai','Instagram'):'https://www.instagram.com/virudoai/',('ai','YouTube'):'https://www.youtube.com/@virudoai',
('money','TikTok'):'https://www.tiktok.com/@virudo.money0',('money','Instagram'):'https://www.instagram.com/virudomoney/',('money','YouTube'):'https://www.youtube.com/channel/UC1TlR6ihn19bBcd2L4Up66A',
('work','TikTok'):'https://www.tiktok.com/@virudo.work',('work','Instagram'):'https://www.instagram.com/virudowork/',('work','YouTube'):'https://www.youtube.com/channel/UCye-uBAoTr_MQTis7RFL0Kw'}
def acard(a,eager=False):
    k,sl,t,d,alt,_=a
    return f'<a class="art {k}" href="/{k}/{sl}/"><div class="im" style="view-transition-name:im-{sl}"><img src="{ver(sl)}" width="960" height="640"{"" if eager else " loading=lazy"} alt="{alt}"></div><div><span class="k">{CH[k]["n"]}</span><h3>{t}</h3><p>{d}</p></div></a>'
def arts(L,cls='',top=0): return f'<div class="arts {cls}">'+''.join(acard(a,i<top) for i,a in enumerate(L))+'</div>'
def article(a):
    k,sl,t,d,alt,b=a; c=CH[k]; more=[x for x in A if x[0]==k and x[1]!=sl][:2]
    mins=max(1,round(len(re.sub('<[^>]+>',' ',b).split())/220))
    nfa='<p class="nfa"><b>Not financial advice.</b> This is general information for education only.</p>' if k=='money' else ''
    vid=f'<p><a class="btn ghost" href="{VIDEO[sl]}">Watch the video on TikTok</a></p>' if sl in VIDEO else ''
    return f'''<main class="{k}"><div class="bar" aria-hidden="true"></div><article class="doc"><a class="k" href="/{k}/">{c["n"]}</a><h1>{t}</h1><p class="dek">{d}</p><p class="meta">{long(day(sl))} · {mins} min read</p>{nfa}
<figure><div style="view-transition-name:im-{sl}"><img src="{ver(sl)}" fetchpriority="high" width="960" height="640" alt="{alt}"></div><figcaption>Photo: Pexels</figcaption></figure>
{vid}{b}<div class="follow"><b>Follow {c["n"]}</b>{links(k)}</div></article>
<section class="sec last wrap"><h2>More from {c["n"]}</h2>{arts(more,"two")}{mail(k)}</section></main>'''
PREVIEW=False
# One Kit account and one form per channel. Paste each form's action URL from its HTML embed code:
# https://app.kit.com/forms/<ID>/subscriptions. A channel stays "Opens soon" until its URL is set.
# Waiting for Kit to approve the accounts. Then set: ai .../forms/10372291/subscriptions, money .../forms/10372339/subscriptions
KIT={'ai':'','money':'','work':''}
open_=lambda k:PREVIEW or bool(KIT[k])
def mail(k=None):
    '''The newsletter strip: small, always last on the page.'''
    if k and open_(k):
        to='data-preview' if PREVIEW else f'action="{KIT[k]}" method="post"'
        return f'''<div class="mail line {k}" id="newsletter" style="margin-top:36px"><b>{CH[k]["n"]} Weekly</b><form {to}><input name="email_address" type="email" autocomplete="email" placeholder="you@example.com" aria-label="Your email" required><button class="btn" type="submit">Subscribe free</button><small role="status">One email a week. Unsubscribe in one click. <a href="/privacy/">Privacy policy</a></small></form></div>'''
    ks=[k] if k else list(CH)
    if not any(map(open_,ks)): return f'<div class="mail{" line" if k else ""}"{" id=newsletter style=margin-top:36px" if k else ""}><b>Weekly emails</b>'+''.join(f'<span class="{x}"><i></i>{CH[x]["n"][7:]}</span>' for x in ks)+'<span>Soon</span></div>'
    return '<div class="mail"><b>Weekly emails</b>'+''.join(f'<a class="{x}" href="/{x}/#newsletter"><i></i>{CH[x]["n"][7:]}</a>' if open_(x) else f'<span class="{x}"><i></i>{CH[x]["n"][7:]}, soon</span>' for x in ks)+'</div>'
def links(k):
    o=[]
    for p in('TikTok','Instagram','YouTube'):
        u=LINKS[k,p]
        if u or PREVIEW: o.append(f'<a href="{u or "#todo"}">{p}</a>')
    return f'<div class="links">{"".join(o)}</div>' if o else ''
def nav(cur):
    return f'<nav aria-label="Main"><div class="wrap">{BR}<ul>'+''.join(f'<li><a href="/{k}/"{" aria-current=page" if k==cur else ""}>{t}</a></li>' for k,t in(('ai','AI'),('money','Money'),('work','Work'),('articles','Articles')))+'</ul></div></nav>'
FOOT='''<footer><div class="wrap"><a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="mailto:hello@virudo.com">hello@virudo.com</a><span class="cr">© 2026 Virudo Digital Media</span></div></footer>'''
sky=lambda k:'<div class="sky" aria-hidden="true">'+''.join(f'<i class="{x}"></i>' for x in ([k.split('/')[0]]*2 if k.split('/')[0] in CH else CH))+'</div>'
def home():
    tiles=''.join(f'<a class="tile {k}" href="/{k}/" style="view-transition-name:ch-{k}">{glyph(k)}<span><h2>{c["n"]}</h2><p>{c["tile"]}</p></span>{ARR}</a>' for k,c in CH.items())
    return f'''<main class="home wrap"><div class="hi"><h1>Get smarter with AI, money and work.</h1><p>Virudo makes short videos and plain-English articles, checked at the source. Pick what you want to see.</p></div>
<div class="tiles">{tiles}</div>
<div class="minis"><a class="mini" href="/articles/"><span><b>Articles</b><span>{len(A)} short reads</span></span>{ARR}</a><button class="mini" type="button" popovertarget="who"><span><b>Who we are</b><span>About Virudo</span></span>{ARR}</button></div>
{mail()}
<div class="who" id="who" popover role="dialog" aria-labelledby="who-t"><button class="x" type="button" popovertarget="who" popovertargetaction="hide" aria-label="Close"><svg viewBox="0 0 18 18"><path d="M3 3l12 12M15 3L3 15"/></svg></button>
<h2 id="who-t">Who we are</h2><p>Virudo Digital Media covers three things that shape everyday life: AI, money and work. We write for people in the United States who want the useful part without the hype.</p>
<dl><div><dt>What we make</dt><dd>Short videos on TikTok, Instagram and YouTube, plus articles with more detail.</dd></div><div><dt>How we check</dt><dd>We verify tools, prices, rules and news before we post, and link the sources.</dd></div><div><dt>What we don’t do</dt><dd>No invented people or results. No income promises. No financial advice.</dd></div></dl>
<p class="by">Founded and run by <b>Abdelilah Ajhir</b>. <a href="/about/">More about Virudo</a></p></div></main>'''
def chan(k):
    c=CH[k]; nf='<p class="nf"><b>Not financial advice.</b> We explain how things work. We don’t tell you what to buy or sell.</p>' if k=='money' else ''
    others=''.join(f'<a class="mini tint {x}" href="/{x}/"><span><b>{o["n"]}</b></span>{ARR}</a>' for x,o in CH.items() if x!=k)
    return f'''<main class="{k}"><div class="wrap"><header class="top" style="view-transition-name:ch-{k}">{glyph(k)}<h1>{c["n"]}</h1><p>{c["what"]}</p>{links(k)}{nf}</header></div>
<section class="sec wrap"><h2>Latest articles</h2>{arts([a for a in A if a[0]==k],"lead",1)}</section>
<section class="sec last wrap"><h2>See another topic</h2><div class="minis">{others}</div>{mail(k)}</section></main>'''
ABOUT='''<h1>About Virudo</h1>
<p>Virudo Digital Media makes short videos and free weekly newsletters about three things that shape everyday life: AI, money and work. We write in plain English for people in the United States who want the useful part without the hype.</p>
<h2>What we publish</h2><ul><li><a href="/ai/">Virudo AI</a> covers AI tools, how to use them and what they cost.</li><li><a href="/money/">Virudo Money</a> explains money rules, numbers and news. Not financial advice.</li><li><a href="/work/">Virudo Work</a> covers job search, skills and remote work.</li></ul>
<h2>How we work</h2><p>We check tools, prices, jobs and news before we post, and we show where our numbers come from. We don’t invent people, results or testimonials, and we don’t promise income.</p>
<h2>Who runs it</h2><p>Virudo Digital Media was founded and is run by Abdelilah Ajhir.</p>
<h2>Found a mistake?</h2><p>Email <a href="mailto:hello@virudo.com">hello@virudo.com</a> with a link to the video or page.</p>'''
PRIV='''<h1>Privacy Policy</h1><p>Last updated December 23, 2026</p>
<p>This policy explains what information Virudo Digital Media (“Virudo,” “we”) collects when you use virudo.com or subscribe to our newsletters.</p>
<h2>What we collect</h2><ul><li><b>Your email address</b>, when you sign up for a newsletter.</li><li><b>Newsletter activity</b>, such as whether an email was opened or a link was clicked.</li><li><b>Messages</b> you send to our email address.</li><li><b>Basic technical data</b>, such as your IP address and browser type, which our hosting provider processes to deliver and protect the site.</li></ul>
<p>We don’t run ads on this site, and we don’t add our own analytics or advertising cookies.</p>
<h2>How we use it</h2><p>We use your email address to send the newsletters you chose, and activity data to improve them. We use messages to reply to you. We don’t sell your personal information.</p>
<h2>Services we use</h2><ul><li><b>Kit</b> stores our subscriber lists and sends our newsletters. See <a href="https://kit.com/privacy">Kit’s privacy policy</a>.</li><li><b>Cloudflare</b> hosts this site. See <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare’s privacy policy</a>.</li></ul>
<p>These companies may process your information in the United States and other countries. We may also disclose information if the law requires it.</p>
<h2>Your choices</h2><p>Every email has an unsubscribe link. You can also email <a href="mailto:hello@virudo.com">hello@virudo.com</a> to ask for a copy of your information, correct it or delete it. We keep your email address while you’re subscribed, and may keep a record that you unsubscribed so we don’t email you again.</p>
<h2>Children</h2><p>This site isn’t meant for children under 13, and we don’t knowingly collect their information.</p>
<h2>Links and changes</h2><p>We link to other sites, which have their own policies. If we change this policy, we’ll update the date at the top of this page.</p>'''
TERMS='''<h1>Terms of Use</h1><p>Last updated December 22, 2026</p>
<p>By using virudo.com or our newsletters, you agree to these terms. If you don’t agree, please don’t use them.</p>
<h2>For education only</h2><p>Our content is general information. It isn’t financial, investment, tax, legal or career advice, and it doesn’t take your situation into account. Virudo Money content is not financial advice. Talk with a qualified professional before you make important decisions.</p>
<h2>No promised results</h2><p>We don’t promise income, savings, a job or any other result.</p>
<h2>Accuracy</h2><p>We check facts before publishing, but prices, rules, tools and job listings change. Confirm details with the original source before you rely on them.</p>
<h2>Our content</h2><p>The Virudo name, logo, videos, text and design belong to Virudo Digital Media unless we say otherwise. You’re welcome to share links to our work. Please don’t repost or sell it without permission.</p>
<h2>Other sites and products</h2><p>We mention and link to sites, products and companies we don’t control. Their names and trademarks belong to their owners. A mention doesn’t mean they sponsor or endorse Virudo.</p>
<h2>Liability</h2><p>The site and newsletters are provided “as is,” without warranties. To the extent the law allows, Virudo isn’t liable for losses that come from using our content.</p>
<h2>Changes and contact</h2><p>We may update these terms and will change the date above when we do. Questions? Email <a href="mailto:hello@virudo.com">hello@virudo.com</a>.</p>'''
doc=lambda h:f'<main><div class="doc last">{h}</div></main>'
T={'':('Virudo: Get smarter with AI, money and work','Virudo makes short videos and plain-English articles about AI tools, money rules and job search, with the sources linked. Pick a topic and start reading.'),
'ai':('Virudo AI: AI tools, shown working','AI tools explained in plain English: what each one does, how to start, what’s free and what it costs. Short videos and articles from Virudo AI.'),
'money':('Virudo Money: money rules, explained plainly','Money rules, limits and dates explained in plain English, with the sources linked. Short videos and articles. Not financial advice.'),
'work':('Virudo Work: job search, skills and remote work','Job search, resumes, free certifications and remote work, in short steps you can use the same day. Videos and articles from Virudo Work.'),
'articles':('Articles | Virudo','Short, plain-English articles on AI tools, money rules and job search, with the sources linked.'),
**{f'{a[0]}/{a[1]}':(a[2].replace('&','&amp;')+' | Virudo',a[3]) for a in A},
'about':('About Virudo','Who runs Virudo Digital Media, what we publish about AI, money and work, and how we check facts before we post.'),
'privacy':('Privacy Policy | Virudo','What information Virudo collects and how we use it.'),
'terms':('Terms of Use | Virudo','The terms for using virudo.com and Virudo newsletters.')}
def bodies(): return {'':home(),**{k:chan(k) for k in CH},'articles':'<main><section class="sec last wrap"><h1>Articles</h1><p class="intro">Short reads on AI, money and work, with the sources linked.</p>'+arts(A,'',3)+'</section></main>',**{f'{a[0]}/{a[1]}':article(a) for a in A},'about':doc(ABOUT),'privacy':doc(PRIV),'terms':doc(TERMS)}
PUB='2026-12-22'
def ld(k):
    B='https://virudo.com/'
    org={'@type':'Organization','@id':B+'#org','name':'Virudo Digital Media','alternateName':'Virudo','url':B,'logo':{'@type':'ImageObject','url':B+'logo.png','width':512,'height':512},'founder':{'@type':'Person','name':'Abdelilah Ajhir'}}
    crumb=lambda L:{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':u} for i,(n,u) in enumerate([('Virudo',B)]+L)]}
    lst=lambda L:{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'url':f'{B}{a[0]}/{a[1]}/','name':a[2]} for i,a in enumerate(L)]}
    u=f'{B}{k}/'
    if k=='': g=[{**org,'email':'hello@virudo.com','description':T[''][1],'sameAs':[x for x in LINKS.values() if x]},{'@type':'WebSite','@id':B+'#site','name':'Virudo','url':B,'inLanguage':'en-US','publisher':{'@id':B+'#org'}}]
    elif k in CH or k=='articles':
        n=CH[k]['n'] if k in CH else 'Articles'
        g=[{'@type':'CollectionPage','@id':u,'url':u,'name':n,'description':T[k][1],'inLanguage':'en-US','isPartOf':{'@id':B+'#site'},'publisher':org,'mainEntity':lst([a for a in A if k in (a[0],'articles')])},crumb([(n,u)])]
    elif k=='about': g=[{'@type':'AboutPage','@id':u,'url':u,'name':'About Virudo','inLanguage':'en-US','mainEntity':org},crumb([('About',u)])]
    else:
        a=next((a for a in A if f'{a[0]}/{a[1]}'==k),None)
        if not a: return ''
        g=[{'@type':'Article','headline':a[2],'description':a[3],'image':['https://virudo.com'+ver(a[1])],'datePublished':day(a[1]),'dateModified':day(a[1]),'inLanguage':'en-US','articleSection':CH[a[0]]['n'],'mainEntityOfPage':u,'author':{'@type':'Organization','name':'Virudo Digital Media','url':B+'about/'},'publisher':org},
           crumb([(CH[a[0]]['n'],f'{B}{a[0]}/'),(a[2],u)])]
    return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False).replace('<','\\u003c')+'</script>'
def page(k,b,t,d,extra=''):
    url=f'https://virudo.com/{k+"/" if k else ""}'
    return f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title><meta name="description" content="{d}">{extra or f'<link rel="canonical" href="{url}"><meta property="og:type" content="{"article" if "/" in k else "website"}"><meta property="og:site_name" content="Virudo"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://virudo.com{ver(k.split("/")[1]) if "/" in k else "/og.png"}"><meta property="og:locale" content="en_US"><meta name="robots" content="max-image-preview:large"><meta name="twitter:card" content="summary_large_image">'}
<meta name="theme-color" content="#070A17"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="/fonts/space-grotesk.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/style.css?v={cssv}">{ld(k)}</head>
<body>
{sky(k)}
{nav(k)}
{b}
{FOOT}
</body></html>
'''
O=HERE.parent
(O/'style.css').write_text(css)
for k,b in bodies().items():
    p=O/k/'index.html'; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(page(k,b,*T[k]))
(O/'404.html').write_text(page('404',doc('<h1>Page not found</h1><p>That link doesn’t go anywhere. <a href="/">Go to the Virudo homepage</a>.</p>'),'Page not found | Virudo','Page not found','<meta name="robots" content="noindex">'))
(O/'thanks').mkdir(exist_ok=True)
(O/'thanks'/'index.html').write_text(page('thanks',doc('<h1>Check your inbox</h1><p>We just sent you an email. Open it and confirm your address to start getting the newsletter. If you don’t see it in a few minutes, look in your spam or promotions folder.</p><p><a class="btn ghost" href="/articles/">Read our articles</a></p>'),'Check your inbox | Virudo','Confirm your email to get the newsletter.','<meta name="robots" content="noindex">'))
# welcome page (Kit sends people here after they confirm)
(O/'welcome').mkdir(exist_ok=True)
(O/'welcome'/'index.html').write_text(page('welcome',doc('<h1>You’re in</h1><p>Your address is confirmed. Your first issue will arrive with the next weekly send.</p><p>To keep it out of spam, add the address our confirmation email came from to your contacts.</p><p><a class="btn ghost" href="/articles/">Read our articles</a></p>'),'You’re in | Virudo','Your Virudo newsletter sign-up is confirmed.','<meta name="robots" content="noindex">'))
(O/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://virudo.com/sitemap.xml\n')
(O/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://virudo.com/{k+"/" if k else ""}</loc><lastmod>{day(k.split('/')[1]) if '/' in k else (max(['2026-12-23']+[day(a[1]) for a in A]) if k in ('','articles','ai','money','work','about') else PUB)}</lastmod></url>' for k in T)+'</urlset>\n')
(O/'7c1e4f0b9a2d4863b5f7e0c8d1a96324.txt').write_text('7c1e4f0b9a2d4863b5f7e0c8d1a96324')
(O/'_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: strict-origin-when-cross-origin\n\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n')
# one-file preview with every page
PREVIEW=False  # the preview shows exactly what the live site would show
h=''
for k,b in bodies().items():
    b=b.replace('id="newsletter"',f'id="{k}-newsletter"')
    h+=f'<div class="page" id="p-{(k or "home").replace("/","-")}"{"" if k=="" else " hidden"}>{b}</div>'
h=sky('')+nav('')+h+FOOT
h=re.sub(r'href="?/(\w+)/#newsletter"?',r'href="#\1-newsletter"',h);h=re.sub(r'href="/([\w/-]+)/"',lambda m:'href="#p-'+m[1].replace('/','-')+'"',h).replace('src="/img','src="img');h=h.replace('href="/"','href="#p-home"')
js='''<script>{const swap=()=>{const t=document.getElementById(location.hash.slice(1))||document.getElementById('p-home'),p=t.closest('.page');if(!p)return;document.querySelectorAll('.page').forEach(e=>e.hidden=e!==p);t===p?scrollTo({top:0,behavior:'instant'}):t.scrollIntoView();document.querySelectorAll('nav ul a').forEach(a=>a.getAttribute('href')==='#'+p.id?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'))};const go=()=>document.startViewTransition?document.startViewTransition(swap):swap();addEventListener('hashchange',go);document.querySelectorAll('[href="#todo"]').forEach(a=>a.addEventListener('click',e=>e.preventDefault()));document.querySelectorAll('[data-preview]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();f.querySelector('[role=status]').textContent='Preview only: nothing was sent. The Kit form connects here.'}));swap()}</script>'''
pv=f'''<!DOCTYPE html><html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Virudo website preview</title><meta name="claude:search" content="Full website preview for Virudo Digital Media with a homepage, AI, Money and Work pages with newsletter sign-up forms, nine articles, and About, Privacy and Terms pages. Dark navy with purple, green and teal sections."><link rel="stylesheet" href="style.css"><style>.page[hidden]{{display:none}}</style></head><body>{h}{js}</body></html>'''
P=HERE.parent/'_preview';P.mkdir(exist_ok=True);(P/'index.html').write_text(pv);(P/'style.css').write_text(css.replace('url(/fonts','url(fonts'))
