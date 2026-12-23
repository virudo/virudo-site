import re,pathlib,json,datetime,hashlib
from articles import A,DATES,VIDEO
HERE=pathlib.Path(__file__).parent
ver=lambda sl:'/img/'+sl+'.webp?v='+hashlib.md5((HERE.parent/'img'/(sl+'.webp')).read_bytes()).hexdigest()[:8]
day=lambda sl:DATES.get(sl,'2026-12-22')
long=lambda d:(lambda x:f'{x:%B} {x.day}, {x.year}')(datetime.date.fromisoformat(d))
A=sorted(A,key=lambda a:day(a[1]),reverse=True)
draft=(HERE/'home_hero.html').read_text()
css=re.search(r'<style>\n(.*?)</style>',draft,re.S)[1]
css='''@font-face{font-family:"Space Grotesk";src:url(/fonts/space-grotesk.woff2) format("woff2");font-weight:300 700;font-display:swap}
@font-face{font-family:Inter;src:url(/fonts/inter.woff2) format("woff2");font-weight:100 900;font-display:swap}
'''+css+'''
/* additions to the draft */

.arts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px 20px;margin-top:28px}.arts:has(>:nth-child(2):last-child){grid-template-columns:repeat(2,minmax(0,1fr))}
.art{text-decoration:none;display:block}.art img,.doc img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:16px;background:var(--navy2)}
.k{display:inline-block;font-size:13px;font-weight:600;color:#fff;border-radius:999px;padding:4px 12px;margin:14px 0 10px;text-decoration:none}.art h3{font-size:22px;line-height:1.15}.art p{margin:8px 0 0;color:var(--soft)}.art:hover h3{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}
.doc h1{font-size:clamp(34px,5vw,52px)!important}.doc .dek{font-size:20px;color:var(--soft);margin:16px 0 8px}.doc figure{margin:24px 0 28px}.doc figcaption{margin-top:8px}.doc .nfa{border:1px solid var(--money);border-radius:12px;padding:12px 16px;font-size:16px}
.doc blockquote{margin:12px 0;background:var(--navy2);border-radius:14px;padding:18px 20px;font:500 18px/1.45 "Space Grotesk",sans-serif}
.end{border-radius:20px;padding:26px;margin-top:44px}.doc .end h2{margin:0;font-size:26px}.doc .end p{color:#fff;margin:8px 0 18px}.end .links{margin-top:18px}.end .links a{background:rgba(0,0,0,.25);color:#fff}
@media(max-width:760px){.arts,.arts:has(>:nth-child(2):last-child){grid-template-columns:minmax(0,1fr)}}
nav ul{align-items:center}nav ul a{display:inline-flex;align-items:center;min-height:44px}
nav ul a[aria-current]{color:var(--ink);text-decoration:underline;text-decoration-color:var(--gold);text-decoration-thickness:3px;text-underline-offset:8px}
.mark svg{width:32px;height:32px}
.tag{font-size:12px}.chip{text-decoration:none}
.card .go{margin-top:auto;background:var(--navy);color:#fff}
.picks{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.picks a{display:flex;flex-direction:column;gap:8px;background:var(--navy);border-radius:20px;padding:24px;text-decoration:none}
.picks b{font:700 22px/1.15 "Space Grotesk",sans-serif}.picks span{color:var(--soft)}
.picks em{font-style:normal;font-weight:600;color:var(--gold);margin-top:auto;padding-top:8px}
.weekly .small{color:#fff;margin:20px 0 0}
.top{color:#fff}.top .wrap{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:40px;align-items:center}
.top h1,.doc h1{font-size:clamp(38px,5.4vw,60px)}.top p{font-size:18px;max-width:34em}
.soon{background:var(--navy);border-radius:20px;padding:26px}.top .soon h2{font-size:24px}.top .soon p{margin:10px 0 0;font-size:16px;color:var(--soft)}.top form h2{font-size:24px}.top form p{margin:0;font-size:16px;color:var(--soft)}
.top .links{margin-top:22px}.top .links a{background:rgba(0,0,0,.25)}
.series2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:28px}
.series2 div{background:var(--navy2);border-radius:20px;padding:26px}.series2 h3{font-size:22px;margin-bottom:8px}.series2 p{margin:0;color:var(--soft)}
.band h2{font-size:clamp(30px,3.6vw,44px)}.top form h2{font-size:24px}
.doc .wrap{max-width:760px}.doc h2{font-size:24px;margin:36px 0 10px}.doc p,.doc li{color:#D6DBF0;font-size:17px;max-width:68ch}.doc li{margin:6px 0}
footer .fs{max-width:1240px;margin:0 auto 20px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px 24px}footer .fs div{display:flex;flex-wrap:wrap;align-items:center;gap:0 16px}footer .fs b{flex-basis:100%;font-family:"Space Grotesk",sans-serif;font-size:18px}footer .fs a{display:inline-flex;align-items:center;min-height:44px;font-size:16px;color:var(--soft)}@media(max-width:760px){footer .fs{grid-template-columns:minmax(0,1fr)}}
footer .fl{display:flex;flex-wrap:wrap;gap:0 18px}footer .fl a{display:inline-flex;align-items:center;min-height:44px;text-decoration:none;font-size:15px}
@media(max-width:900px){.top .wrap,.picks{grid-template-columns:minmax(0,1fr)}}
@media(max-width:640px){.series2{grid-template-columns:minmax(0,1fr)}.phone:nth-child(2){transform:translateY(-14px)}}
@media(max-width:460px){nav ul .nl{display:none}nav ul{gap:16px}}
'''
V='<svg viewBox="0 0 100 100" aria-hidden="true"><g fill="none" stroke="#fff" stroke-width="8.5" stroke-linecap="round"><path d="M68 30.5 50 69M50 41.5V69" opacity=".65"/><path d="M32 30.5 50 69"/></g></svg>'
BR=f'<a class="brand" href="/" aria-label="Virudo home"><span class="mark">{V}</span>Virudo</a>'
CH={
'ai':dict(n='Virudo AI',bg='var(--ai)',what='AI tools that save you time, shown working: the result first, then the tool, three steps, and what it costs.',
 s=[('AI tools, explained','What each tool does, what’s free, and the catch.'),('Prompts you can copy','Short prompts for everyday tasks, ready to paste into the AI tool you use.')],ig='@virudoai'),
'money':dict(n='Virudo Money',bg='#047857',what='Rules, numbers and news about your money, explained plainly, with the source on screen for every figure.',
 s=[('What changed','New limits, dates and rules, and who they affect.'),('Facts, not tips','We explain how things work. We don’t tell you what to buy or sell. Not financial advice.')],ig='@virudomoney'),
'work':dict(n='Virudo Work',bg='#0E7490',what='Job search, skills and remote work, in short step-by-steps you can use the same day.',
 s=[('Work news you can use','Pay, hiring and job market changes, with the source.'),('Job search basics','Resumes, free certificates and tools for finding and applying to jobs.')],ig='@virudowork')}
# Paste real profile URLs here. Empty = shown in the preview only, left out of the live site.
LINKS={('ai','TikTok'):'https://www.tiktok.com/@virudo.ai',('ai','Instagram'):'https://www.instagram.com/virudoai/',('ai','YouTube'):'https://www.youtube.com/@virudoai',
('money','TikTok'):'https://www.tiktok.com/@virudo.money0',('money','Instagram'):'https://www.instagram.com/virudomoney/',('money','YouTube'):'https://www.youtube.com/channel/UC1TlR6ihn19bBcd2L4Up66A',
('work','TikTok'):'https://www.tiktok.com/@virudo.work',('work','Instagram'):'https://www.instagram.com/virudowork/',('work','YouTube'):'https://www.youtube.com/channel/UCye-uBAoTr_MQTis7RFL0Kw'}
def acard(a,h='h3',eager=False):
    k,sl,t,d,alt,_=a
    return f'<a class="art" href="/{k}/{sl}/"><img src="{ver(sl)}" width="960" height="640"{"" if eager else " loading=lazy"} alt="{alt}"><span class="k" style="background:{CH[k]["bg"]}">{CH[k]["n"]}</span><{h}>{t}</{h}><p>{d}</p></a>'
def arts(L,top=0): return '<div class="arts">'+''.join(acard(a,eager=i<top) for i,a in enumerate(L))+'</div>'
def article(a):
    k,sl,t,d,alt,b=a; c=CH[k]; more=[x for x in A if x[0]==k and x[1]!=sl][:3]
    nfa='<p class="nfa"><b>Not financial advice.</b> This is general information for education only.</p>' if k=='money' else ''
    return f'''<main><article class="band doc"><div class="wrap"><a class="k" style="background:{c["bg"]}" href="/{k}/">{c["n"]}</a><h1>{t}</h1><p class="dek">{d}</p><p class="note">Published {long(day(sl))}</p>{nfa}
<figure><img src="{ver(sl)}" fetchpriority="high" width="960" height="640" alt="{alt}"><figcaption class="note">Photo: Pexels</figcaption></figure>
{f'<p><a class="btn ghost" href="{VIDEO[sl]}">Watch the video on TikTok</a></p>' if sl in VIDEO else ''}{b}<div class="end" style="background:{c["bg"]}"><h2>{"Get " if open_(k) else ""}{c["n"]} Weekly</h2>{"<p>One free email a week. Unsubscribe in one click.</p>" if open_(k) else "<p>The newsletter opens soon. Follow along until then.</p>"}{"<a class=btn href=/"+k+"/#newsletter>Sign up free</a>" if open_(k) else ""}{links(k)}</div></div></article>
<section class="band" style="padding-top:0"><div class="wrap"><h2>More from {c["n"]}</h2>{arts(more)}</div></section></main>'''
PREVIEW=False
# One Kit account and one form per channel. Paste each form's action URL from its HTML embed code:
# https://app.kit.com/forms/<ID>/subscriptions. A channel stays "Opens soon" until its URL is set.
# Waiting for Kit to approve the accounts. Then set: ai .../forms/10372291/subscriptions, money .../forms/10372339/subscriptions
KIT={'ai':'','money':'','work':''}
open_=lambda k:PREVIEW or bool(KIT[k])
TOPIC={'ai':'AI tools, what’s free, and the catch.','money':'Rules, dates and numbers that changed. Not financial advice.','work':'Pay, hiring and job news you can use.'}
def signup(k):
    to='data-preview' if PREVIEW else f'action="{KIT[k]}" method="post"'
    return f'''<form id="newsletter" {to}><h2>{CH[k]["n"]} Weekly</h2>
<p>One free email a week. {TOPIC[k]} Plus quick notes on our other two topics.</p>
<label for="em-{k}">Your email</label><input id="em-{k}" name="email_address" type="email" autocomplete="email" placeholder="you@example.com" required>
<button class="btn" type="submit">Subscribe free</button><p role="status" class="note">Unsubscribe in one click. See our <a href="/privacy/">privacy policy</a>.</p></form>'''
def links(k):
    o=[]
    for p in('TikTok','Instagram','YouTube'):
        u=LINKS[k,p]
        if u or PREVIEW: o.append(f'<a href="{u or "#todo"}">{p}{" "+CH[k]["ig"] if p=="Instagram" else ""}</a>')
    return f'<div class="links">{"".join(o)}</div>' if o else ''
def nav(cur):
    return f'<nav aria-label="Main"><div class="wrap">{BR}<ul>'+''.join(f'<li><a href="/{k}/"{" aria-current=page" if k==cur else ""}>{t}</a></li>' for k,t in(('ai','AI'),('money','Money'),('work','Work')))+'<li class="nl"><a href="/articles/">Articles</a></li><li class="nl"><a href="/#weekly">Newsletters</a></li></ul></div></nav>'
FOOT=f'''<footer class="band" style="padding-block:28px"><div class="fs">{"".join(f'<div><b>{CH[k]["n"]}</b>'+''.join(f'<a href="{LINKS[k,p]}" aria-label="{CH[k]["n"]} on {p}">{p}</a>' for p in ('TikTok','Instagram','YouTube'))+'</div>' for k in CH)}</div><div class="wrap">{BR}
<div class="fl"><a href="/ai/">AI</a><a href="/money/">Money</a><a href="/work/">Work</a><a href="/articles/">Articles</a><a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a></div>
<p><a href="mailto:hello@virudo.com">hello@virudo.com</a></p><p>Money content explains facts and rules. Not financial advice.</p><p>© 2026 Virudo Digital Media</p></div></footer>'''
def home():
    hero=draft[draft.index('<header class="band hero"'):draft.index('</header>')+9]
    def r(a,b):
        nonlocal hero
        assert a in hero,a; hero=hero.replace(a,b)
    r('videos every day on','videos on'); r('plus one weekly email that sums up what matters.','plus a free weekly email for each topic.')
    r('Get Virudo Weekly','Choose your newsletter'); r('href="#ai"','href="#channels"')
    r('that get you hired','to start this week')
    for k in CH: r(f'<span class="chip" style="background:var(--{k})">Virudo {k.upper() if k=="ai" else k.title()}</span>',f'<a class="chip" href="/{k}/" style="background:{CH[k]["bg"]}">{CH[k]["n"]}</a>')
    r('The phone frames show sample hooks in the Virudo style, not real posts.','Sample hooks, shown in the Virudo style.')
    cards=''.join(f'<article class="card {k}"><h3>{c["n"]}</h3><p class="what" style="margin:0">{c["what"]}</p>'+''.join(f'<div class="series"><b>{a}</b>{b}</div>' for a,b in c['s'])+links(k)+f'<a class="btn go" href="/{k}/">See {c["n"]}</a></article>' for k,c in CH.items())
    rules=re.findall(r'\["([^"]+)","([^"]+)"\]',draft[draft.index('const rules'):draft.index("getElementById('rules')")])
    assert len(rules)==4
    return hero+f'''<main><section class="band sections" id="channels"><div class="wrap"><h2>Three channels, one idea at a time</h2>
<p class="intro">Most videos run 25 to 45 seconds, narrated, with the proof on screen: the source, the screenshot, the step.</p><div class="grid3">{cards}</div></div></section>
<section class="band" style="padding-top:0"><div class="wrap"><h2>From the videos, in more detail</h2>{arts([next(a for a in A if a[0]==k) for k in CH])}<p style="margin:28px 0 0"><a class="btn ghost" href="/articles/">See all articles</a></p></div></section>
<section class="band rules"><div class="wrap"><h2>How we make every video</h2><p class="intro">The same checks run before anything goes out.</p><div class="grid4">{''.join(f'<div class="rule"><h3>{h}</h3><p>{p}</p></div>' for h,p in rules)}</div></div></section>
<section class="band weekly" id="weekly"><div style="max-width:1240px;margin:auto"><h2>Pick your weekly email</h2><p class="intro">Three free newsletters. Take one or all three. Every number is checked at the source.</p>
<div class="picks">{''.join(f'<a href="/{k}/#newsletter"><b>{c["n"]} Weekly</b><span>{TOPIC[k]}</span><em>{"Sign up free" if open_(k) else "Opens soon"}</em></a>' for k,c in CH.items())}</div>
<p class="small">Each newsletter goes out once a week. Unsubscribe in one click.</p></div></section></main>'''
def chan(k):
    c=CH[k]; nfa=' Not financial advice.' if k=='money' else ''
    form=signup(k) if open_(k) else f'<div class="soon" id="newsletter"><h2>{c["n"]} Weekly</h2><p>The newsletter opens soon. Until then, follow {c["n"]} for new videos.{nfa}</p></div>'
    return f'''<main><section class="band top" style="background:{c["bg"]}"><div class="wrap"><div><h1>{c["n"]}</h1><p>{c["what"]}</p>{'<p><b>Not financial advice.</b></p>' if k=='money' else ''}{links(k)}</div>{form}</div></section>
<section class="band"><div class="wrap"><h2>Read more</h2>{arts([a for a in A if a[0]==k])}</div></section>
<section class="band" style="padding-top:0"><div class="wrap"><h2>What you’ll see</h2><div class="series2">{''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in c['s'])}</div></div></section></main>'''
ABOUT='''<h1>About Virudo</h1>
<p>Virudo Digital Media makes short videos and free weekly newsletters about three things that shape everyday life: AI, money and work. We write in plain English for people in the United States who want the useful part without the hype.</p>
<h2>What we publish</h2><ul><li><a href="/ai/">Virudo AI</a> covers AI tools, how to use them and what they cost.</li><li><a href="/money/">Virudo Money</a> explains money rules, numbers and news. Not financial advice.</li><li><a href="/work/">Virudo Work</a> covers job search, skills and remote work.</li></ul>
<h2>How we work</h2><p>We check tools, prices, jobs and news before we post, and we show where our numbers come from. We don’t invent people, results or testimonials, and we don’t promise income.</p>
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
doc=lambda h:f'<main class="band doc"><div class="wrap">{h}</div></main>'
T={'':('Virudo: Get smarter with AI, money and work','Short videos and free weekly newsletters about AI tools, money and work, in plain English.'),
'ai':('Virudo AI: AI tools, shown working','Short videos and a free weekly newsletter about AI tools, how to use them and what they cost.'),
'money':('Virudo Money: money rules, explained plainly','Money rules, numbers and news explained plainly, with sources. Not financial advice.'),
'work':('Virudo Work: job search, skills and remote work','Short step-by-steps and a free weekly newsletter about job search, skills and remote work.'),
'articles':('Articles | Virudo','Plain-English articles on AI, money and work, with sources.'),
**{f'{a[0]}/{a[1]}':(a[2].replace('&','&amp;')+' | Virudo',a[3]) for a in A},
'about':('About Virudo','What Virudo Digital Media publishes and how we check it.'),
'privacy':('Privacy Policy | Virudo','What information Virudo collects and how we use it.'),
'terms':('Terms of Use | Virudo','The terms for using virudo.com and Virudo newsletters.')}
def bodies(): return {'':home(),**{k:chan(k) for k in CH},'articles':'<main><section class="band"><div class="wrap"><h1 style="font-size:clamp(38px,5.4vw,60px)">Articles</h1><p class="intro" style="margin-bottom:0">The topics from our videos, with more detail and links to the sources.</p>'+arts(A,3)+'</div></section></main>',**{f'{a[0]}/{a[1]}':article(a) for a in A},'about':doc(ABOUT),'privacy':doc(PRIV),'terms':doc(TERMS)}
PUB='2026-12-22'
def ld(k):
    org={'@type':'Organization','@id':'https://virudo.com/#org','name':'Virudo Digital Media','url':'https://virudo.com/','logo':{'@type':'ImageObject','url':'https://virudo.com/logo.png','width':512,'height':512}}
    if k=='': g=[{**org,'email':'hello@virudo.com','sameAs':[u for u in LINKS.values() if u]},{'@type':'WebSite','@id':'https://virudo.com/#site','name':'Virudo','url':'https://virudo.com/','inLanguage':'en-US','publisher':{'@id':'https://virudo.com/#org'}}]
    else:
        a=next((a for a in A if f'{a[0]}/{a[1]}'==k),None)
        if not a: return ''
        u=f'https://virudo.com/{k}/'
        g=[{'@type':'Article','headline':a[2],'description':a[3],'image':['https://virudo.com'+ver(a[1])],'datePublished':day(a[1]),'dateModified':day(a[1]),'inLanguage':'en-US','articleSection':CH[a[0]]['n'],'mainEntityOfPage':u,'author':{'@type':'Organization','name':'Virudo Digital Media','url':'https://virudo.com/about/'},'publisher':org},
           {'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Virudo','item':'https://virudo.com/'},{'@type':'ListItem','position':2,'name':CH[a[0]]['n'],'item':f'https://virudo.com/{a[0]}/'},{'@type':'ListItem','position':3,'name':a[2],'item':u}]}]
    return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False).replace('<','\\u003c')+'</script>'
def page(k,b,t,d,extra=''):
    url=f'https://virudo.com/{k+"/" if k else ""}'
    return f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title><meta name="description" content="{d}">{extra or f'<link rel="canonical" href="{url}"><meta property="og:type" content="website"><meta property="og:site_name" content="Virudo"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://virudo.com{ver(k.split("/")[1]) if "/" in k else "/og.png"}"><meta name="twitter:card" content="summary_large_image">'}
<meta name="theme-color" content="#090C18"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="/fonts/space-grotesk.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/style.css">{ld(k)}</head>
<body>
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
(O/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://virudo.com/{k+"/" if k else ""}</loc><lastmod>{day(k.split('/')[1]) if '/' in k else (max(map(day,[a[1] for a in A])) if k in ('','articles','ai','money','work') else PUB)}</lastmod></url>' for k in T)+'</urlset>\n')
(O/'7c1e4f0b9a2d4863b5f7e0c8d1a96324.txt').write_text('7c1e4f0b9a2d4863b5f7e0c8d1a96324')
(O/'_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: strict-origin-when-cross-origin\n\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n')
# one-file preview with every page
PREVIEW=True
h=''
for k,b in bodies().items():
    b=b.replace('id="newsletter"',f'id="{k}-newsletter"')
    h+=f'<div class="page" id="p-{(k or "home").replace("/","-")}"{"" if k=="" else " hidden"}>{b}</div>'
h=nav('')+h+FOOT
h=re.sub(r'href="?/(\w+)/#newsletter"?',r'href="#\1-newsletter"',h);h=re.sub(r'href="/([\w/-]+)/"',lambda m:'href="#p-'+m[1].replace('/','-')+'"',h).replace('src="/img','src="img');h=h.replace('href="/#weekly"','href="#weekly"').replace('href="/"','href="#p-home"')
js='''<script>{const go=()=>{const t=document.getElementById(location.hash.slice(1))||document.getElementById('p-home'),p=t.closest('.page');if(!p)return;document.querySelectorAll('.page').forEach(e=>e.hidden=e!==p);t===p?scrollTo({top:0,behavior:'instant'}):t.scrollIntoView();document.querySelectorAll('nav ul a').forEach(a=>a.getAttribute('href')==='#'+p.id?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'))};addEventListener('hashchange',go);document.querySelectorAll('[href="#todo"]').forEach(a=>a.addEventListener('click',e=>e.preventDefault()));document.querySelectorAll('[data-preview]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();f.querySelector('[role=status]').textContent='Preview only: nothing was sent. The Kit form connects here.'}));go()}</script>'''
pv=f'''<!DOCTYPE html><html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Virudo website preview</title><meta name="claude:search" content="Full website preview for Virudo Digital Media with a homepage, AI, Money and Work pages with newsletter sign-up forms, nine articles, and About, Privacy and Terms pages. Dark navy with purple, green and teal sections."><link rel="stylesheet" href="style.css"><style>.page[hidden]{{display:none}}</style></head><body>{h}{js}</body></html>'''
P=HERE.parent/'_preview';P.mkdir(exist_ok=True);(P/'index.html').write_text(pv);(P/'style.css').write_text(css.replace('url(/fonts','url(fonts'))
