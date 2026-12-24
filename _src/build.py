import re,pathlib,json,datetime,hashlib
from articles import A,DATES,VIDEO
from rules import R,VIDS,PROMPTS,SAY
HERE=pathlib.Path(__file__).parent
ver=lambda sl:'/img/'+sl+'.webp?v='+hashlib.md5((HERE.parent/'img'/(sl+'.webp')).read_bytes()).hexdigest()[:8]
day=lambda sl:DATES.get(sl,'2026-12-22')
long=lambda d:(lambda x:f'{x:%B} {x.day}, {x.year}')(datetime.date.fromisoformat(d))
A=sorted(A,key=lambda a:day(a[1]),reverse=True)
css=(HERE/'style.css').read_text()
jsv=hashlib.md5((HERE.parent/'app.js').read_bytes()).hexdigest()[:8]
esc=lambda t:t.replace('&','&amp;').replace('"','&quot;')
CHECKED='2026-12-24'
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
# TikTok and Instagram are left out until the owner confirms which accounts are live (Dec 24, 2026).
LINKS={(k,p):'' for k in ('ai','money','work') for p in ('TikTok','Instagram','YouTube')}
LINKS.update({('ai','YouTube'):'https://www.youtube.com/@virudoai',('money','YouTube'):'https://www.youtube.com/channel/UC1TlR6ihn19bBcd2L4Up66A',('work','YouTube'):'https://www.youtube.com/channel/UCye-uBAoTr_MQTis7RFL0Kw'})
PLAY='<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 3l12 7-12 7z"/></svg>'
def vid(v,h='h3',txt=True):
    s_,k,t,n=v
    return f'<div class="vid {k}"><div class="fr"><img src="/video/{s_}.webp" width="540" height="960" loading="lazy" alt=""><button type="button" data-v="/video/{s_}.mp4" aria-label="Play video: {esc(t)}"><i>{PLAY}</i></button></div>'+(f'<{h}>{t}</{h}><small>{CH[k]["n"]}, {n} seconds</small>' if txt else '')+'</div>'
def rlist(L): return '<ul class="rules">'+''.join(f'<li class="{r[0]}"><a href="/rules/{r[1]}/"><h3>{r[2]}</h3><p>{r[4]}</p></a></li>' for r in L)+'</ul>'
def rule(r):
    k,sl,q,sh,a,b,say,v,art,src=r
    nfa='<p class="nfa"><b>General information, not legal or financial advice.</b> Rules can differ by state and situation.</p>'
    sy=f'<div class="say"><h2>Say this</h2><q>{say}</q><button class="btn" type="button" data-copy>Copy</button></div>' if say else ''
    vv=''
    if v:
        x=next(z for z in VIDS if z[0]==v); vv=f'<div class="withv">{vid(x,txt=False)}<div><h2>Watch it happen</h2><p>{x[2]} A {x[3]}-second story about this rule. The people in it are made up. The rule is real.</p></div></div>'
    ar=''
    if art:
        z=next(z for z in A if f'{z[0]}/{z[1]}'==art); ar=f'<p>More detail: <a href="/{art}/">{z[2]}</a>.</p>'
    more=[z for z in R if z[0]==k and z[1]!=sl][:4]
    return f'''<main class="{k}"><article class="doc"><a class="k" href="/{k}/">{CH[k]["n"]}</a><h1>{q}</h1><p class="ans">{a}</p><p class="chk">Checked against the source on {long(CHECKED)}.</p>{sy}{b}{ar}{vv}<h2>Source</h2><ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for t,u in src)}</ul>{nfa}</article>
<section class="sec wrap" style="padding-top:0"><div class="h"><h2>More {CH[k]["n"][7:]} rules</h2><a href="/rules/">See every rule</a></div>{rlist(more)}</section>{mail(k)}</main>'''
def tokens(t):
    return re.sub(r'\{([^}]+)\}',lambda m:f'<input type="text" placeholder="{m[1]}" aria-label="{m[1]}" autocomplete="off">',t)
def tcards(L,btn): return '<div class="cards">'+''.join(f'<div class="card"><h2>{x[0]}</h2><p class="t">{tokens(x[1])}</p>'+(f'<p class="why">{x[2]}</p>' if len(x)>2 else '')+f'<button class="btn dark" type="button" data-copy>{btn}</button></div>' for x in L)+'</div>'
BARS='<div class="bars"><div id="r1"><b></b><i><u></u><s></s></i><span></span></div><div id="r2"><b></b><i><u></u><s></s></i><span></span></div></div><p class="key"><span>What you borrowed</span><span>Interest</span></p>'
def tooltop(k,h,p): return f'<div class="h"><h1 style="font-size:clamp(38px,5.6vw,72px);color:var(--c)">{h}</h1><p>{p}</p></div>'
def t_debt(): return f'''<main class="money"><section class="sec wrap">{tooltop('money','Debt race','Put in your card balance and see what the minimum payment really costs next to a payment you choose.')}<div class="calc"><form id="debt"><label>Card balance<span class="fld">$<input name="balance" id="balance" inputmode="decimal" value="5,000"></span></label><label>Interest rate (APR)<span class="fld"><input name="apr" id="apr" inputmode="decimal" value="22.36">%</span></label><label>What you could pay each month<span class="fld">$<input name="pay" id="pay" inputmode="decimal" value="200"></span></label></form><div class="out"><h2 id="res" aria-live="polite"></h2>{BARS}<small>The starting rate, 22.36%, is the average for cards that charge interest, from the <a href="https://www.federalreserve.gov/releases/g19/current/">Federal Reserve (Q3 2026)</a>. We assume a minimum of 1% of the balance plus interest, at least $35, no new purchases and no fees. Your card can work differently. This is an estimate, not financial advice.</small></div></div></section>
<section class="sec wrap" style="padding-top:0"><div class="h"><h2>See it as a race</h2></div><div class="reel grid">{vid(VIDS[4])}</div></section></main>'''
def t_prompts(): return f'''<main class="ai"><section class="sec wrap">{tooltop('ai','7 prompts for your bills','Fill in the blanks, copy, and paste into any AI chatbot. Before you paste a bill, <a href="/rules/what-not-to-paste/">cover these details</a>.')}{tcards(PROMPTS,'Copy prompt')}</section></main>'''
def t_say(): return f'''<main class="work"><section class="sec wrap">{tooltop('work','What to say at work','Six awkward moments and a calm answer for each one. Change the blanks to fit you.')}{tcards(SAY,'Copy answer')}</section></main>'''
def p_rules():
    return '<main><section class="sec wrap"><div class="h"><h1 style="font-size:clamp(42px,6vw,80px)">The rule book</h1><p>'+str(len(R))+' plain answers for the moments when something feels off. Each one links to the official source.</p></div>'+''.join(f'<div class="{k}"><h2 class="grp">{CH[k]["n"][7:]}</h2>{rlist([r for r in R if r[0]==k])}</div>' for k in CH)+'</section></main>'
def p_videos(): return '<main><section class="sec wrap"><div class="h"><h1 style="font-size:clamp(42px,6vw,80px)">Videos</h1><p>Short stories with a real rule inside. The people are made up. The rules aren’t.</p></div><div class="reel grid">'+''.join(vid(v,'h2') for v in VIDS)+'</div></section></main>'
TOOLS=[('money','debt-race','Debt race','Your card balance, two ways to pay it. See the years and the interest side by side.','Run your numbers'),('ai','bill-prompts','7 prompts for your bills','Find fees, forgotten subscriptions and the fine print.','Get the prompts'),('work','what-to-say','What to say at work','Calm answers for six awkward moments, from salary questions to asking for a raise.','Get the answers')]
def toolgrid():
    def one(i,t):
        ex=''
        if i==0: ex='<div class="bars"><div><b>Minimum only: 16 years, 6 months</b><i><u style="width:39%"></u><s style="width:61%"></s></i></div><div><b>$200 a month: 2 years, 10 months</b><i><u style="width:39%"></u><s style="width:14%"></s></i></div></div><div class="key"><span>$5,000 borrowed</span><span>Interest at 22.36% APR</span></div>'
        return f'<a class="tool {t[0]}" href="/tools/{t[1]}/"><h3>{t[2]}</h3><p>{t[3]}</p>{ex}<span>{t[4]}</span></a>'
    return '<div class="tools">'+''.join(one(i,t) for i,t in enumerate(TOOLS))+'</div>'
def p_tools(): return f'<main><section class="sec wrap"><div class="h"><h1 style="font-size:clamp(42px,6vw,80px)">Tools</h1><p>Free, no sign-up. What you type stays in your browser.</p></div>{toolgrid()}</section></main>'
def acard(a,eager=False):
    k,sl,t,d,alt,_=a
    return f'<a class="art {k}" href="/{k}/{sl}/"><div class="im"><img src="{ver(sl)}" width="960" height="640"{"" if eager else " loading=lazy"} alt="{alt}"></div><div><span class="k">{CH[k]["n"]}</span><h3>{t}</h3><p>{d}</p></div></a>'
def arts(L,cls='',top=0): return f'<div class="arts {cls}">'+''.join(acard(a,i<top) for i,a in enumerate(L))+'</div>'
def article(a):
    k,sl,t,d,alt,b=a; c=CH[k]; more=[x for x in A if x[0]==k and x[1]!=sl][:2]
    mins=max(1,round(len(re.sub('<[^>]+>',' ',b).split())/220))
    nfa='<p class="nfa"><b>Not financial advice.</b> This is general information for education only.</p>' if k=='money' else ''
    vid=f'<p><a class="btn ghost" href="{VIDEO[sl]}">Watch the video on TikTok</a></p>' if sl in VIDEO else ''
    return f'''<main class="{k}"><article class="doc"><a class="k" href="/{k}/">{c["n"]}</a><h1>{t}</h1><p class="dek">{d}</p><p class="meta">{long(day(sl))} · {mins} min read</p>{nfa}
<figure><div><img src="{ver(sl)}" fetchpriority="high" width="960" height="640" alt="{alt}"></div><figcaption>Photo: Pexels</figcaption></figure>
{vid}{b}<div class="follow"><b>Watch {c["n"]}</b>{links(k)}</div></article>
<section class="sec wrap" style="padding-top:0"><div class="h"><h2>More from {c["n"]}</h2><a href="/articles/">All articles</a></div>{arts(more)}</section>{mail(k)}</main>'''
PREVIEW=False
# One Kit account and one form per channel. Paste each form's action URL from its HTML embed code:
# https://app.kit.com/forms/<ID>/subscriptions. A channel stays "Opens soon" until its URL is set.
# Waiting for Kit to approve the accounts. Then set: ai .../forms/10372291/subscriptions, money .../forms/10372339/subscriptions
KIT={'ai':'','money':'','work':''}
open_=lambda k:PREVIEW or bool(KIT[k])
def mail(k):
    '''Sign-up band. Shown only once the channel's Kit form URL is set: no "coming soon" on the site.'''
    if not open_(k): return ''
    to='data-preview' if PREVIEW else f'action="{KIT[k]}" method="post"'
    return f'<section class="mail {k}" id="newsletter"><div class="wrap"><b>One {CH[k]["n"][7:]} rule a week, by email</b><form {to}><input name="email_address" type="email" autocomplete="email" placeholder="you@example.com" aria-label="Your email" required><button class="btn" type="submit">Subscribe free</button><small role="status">Unsubscribe in one click. <a href="/privacy/">Privacy policy</a></small></form></div></section>'
def links(k):
    o=[]
    for p in('TikTok','Instagram','YouTube'):
        u=LINKS[k,p]
        if u or PREVIEW: o.append(f'<a href="{u or "#todo"}">{p}</a>')
    return f'<div class="links">{"".join(o)}</div>' if o else ''
def nav(cur):
    top=cur.split('/')[0]
    return f'<nav aria-label="Main"><div class="wrap">{BR}<ul>'+''.join(f'<li><a href="/{k}/"{" aria-current=page" if k==top else ""}>{t}</a></li>' for k,t in(('rules','Rules'),('tools','Tools'),('videos','Videos'),('articles','Articles')))+'</ul></div></nav>'
FOOT='''<footer><div class="wrap"><div class="f"><a href="/ai/">AI</a><a href="/money/">Money</a><a href="/work/">Work</a><a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="mailto:hello@virudo.com">hello@virudo.com</a></div><small>General information for people in the United States. Not legal, financial or career advice. © 2026 Virudo Digital Media, founded by Abdelilah Ajhir.</small></div></footer>'''
sky=lambda k:''
PICK=['debt-collector-boss','voice-clone-call','talk-about-pay','airline-canceled-flight']
def home():
    by={r[1]:r for r in R}
    data=json.dumps([dict(c=r[0],u=f'/rules/{r[1]}/',q=r[2],x=re.sub('<[^>]+>',' ',r[3]+' '+r[4]+' '+r[5])) for r in R],ensure_ascii=False).replace('<','\\u003c')
    beat=lambda a,b,h:f'<div class="beat" data-a="{a}" data-b="{b}">{h}</div>'
    def world(k,line,pick): return f'<section class="world {k}"><div class="wrap"><div class="t"><h2>{CH[k]["n"][7:]}</h2><p>{line}</p><ul>'+''.join(f'<li><a href="/rules/{x}/">{by[x][2]}</a></li>' for x in pick)+f'</ul><a class="btn white" href="/{k}/">Open {CH[k]["n"][7:]}</a></div><img src="/img/scene/p-{k}.webp" width="1080" height="1270" loading="lazy" alt=""></div></section>'
    return f'''<main><section class="film" data-src="/film/" aria-label="A short story, told as you scroll"><div class="stage"><picture><source media="(max-aspect-ratio:1/1)" srcset="/film/p/001.webp"><img src="/film/l/001.webp" alt="" fetchpriority="high" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></picture><canvas aria-hidden="true"></canvas>
{beat(-1,.08,'<h1>There’s a rule for that.</h1><p>Plain answers for the moments when something feels off.</p><a class="btn" href="#ask">Look up a rule</a>')}
{beat(.18,.33,'<p class="big">Her son calls. He’s crying.</p>')}
{beat(.37,.51,'<p class="big">He needs $2,000. Now.</p><p>And please, don’t tell Dad.</p>')}
{beat(.54,.66,'<p class="big">It isn’t her son.</p><p>It’s a copy of his voice, made with AI.</p>')}
{beat(.70,.84,'<p class="big">But there’s a rule for that.</p>')}
{beat(.885,2,'<p class="big">Hang up. Call him back.</p><p>Use the number you already know. That’s the advice from the <a href="https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes">FTC</a>. <a href="/rules/voice-clone-call/">Read the full rule</a></p>')}
<div class="cue">Scroll to open the book<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v16M5 13l7 7 7-7"/></svg></div></div></section>
<section class="ask" id="ask"><div class="wrap"><h2>What happened to you?</h2><form class="find" role="search"><label for="q">Type a few words</label><input id="q" type="search" autocomplete="off" placeholder="Try “debt collector” or “flight”"><ul class="hits" id="hits" aria-live="polite">{"".join(f'<li><a class="{by[x][0]}" href="/rules/{x}/">{by[x][2]}</a></li>' for x in PICK)}</ul></form><script type="application/json" id="rules-data">{data}</script></div></section>
<div>{world('ai','Use it well, and spot it when it’s used on you.',['voice-clone-call','what-not-to-paste'])}{world('money','Debt, cards, refunds and what companies owe you.',['lost-debit-card','debt-collector-hours'])}{world('work','Your pay, your rights and job offers that aren’t.',['pay-secrecy-handbook','job-sent-me-a-check'])}</div>
<section class="slide money"><div class="wrap"><h2>Same $5,000 debt. You pick the payment.</h2><form id="debt"><p class="res" id="res" aria-live="polite"></p><input type="hidden" name="balance" value="5000"><input type="hidden" name="apr" value="22.36"><label for="pay">Drag to change your monthly payment</label><input type="range" id="pay" name="pay" min="110" max="600" step="10" value="200"></form>{BARS}<small>Example: 22.36% APR, the average for cards that charge interest (Federal Reserve G.19, Q3 2026). Minimum is 1% of the balance plus interest, at least $35. No new purchases or fees. Not financial advice.</small><a class="btn dark" href="/tools/debt-race/">Use your own numbers</a></div></section>
<section class="show"><div class="wrap"><div class="h"><h2>Watch the rules at work</h2><p>Short stories. The people are made up. The rules aren’t.</p></div><div class="reel" tabindex="0" aria-label="Videos">{"".join(vid(v) for v in VIDS)}</div></div></section>
<section class="sec wrap"><div class="h"><h2>Copy, paste, done</h2><p>Free, no sign-up. What you type stays in your browser.</p></div><div class="tools" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));grid-template-rows:none">{"".join(f'<a class="tool {t[0]}" style="grid-row:auto" href="/tools/{t[1]}/"><h3>{t[2]}</h3><p>{t[3]}</p><span>{t[4]}</span></a>' for t in TOOLS[1:])}</div></section>
<section class="sec trust"><div class="wrap"><div><h2>How we check</h2><p>Virudo is founded and run by Abdelilah Ajhir. We make short videos and plain answers about AI, money and work for people in the United States.</p><p><a href="/about/">More about Virudo</a></p></div><ul><li><b>We start at the source.</b>Agencies such as the FTC, CFPB and NLRB, or the company’s own page. We link it every time.</li><li><b>We date every rule.</b>You can see when we last checked it.</li><li><b>We don’t make things up.</b>The people in our video stories are fictional. The rules are real. We don’t invent results or reviews, and we don’t promise income.</li><li><b>We fix mistakes.</b>Email hello@virudo.com and we’ll look at it.</li></ul></div></section></main>'''
def chan(k):
    c=CH[k]; nf='<p class="nf">Not financial advice. We explain how things work. We don’t tell you what to buy or sell.</p>' if k=='money' else ''
    tl=next(t for t in TOOLS if t[0]==k)
    return f'''<main class="{k}"><header class="top"><div class="wrap"><div class="txt"><h1>{c["n"]}</h1><p>{c["what"]}</p>{links(k)}{nf}</div><div class="pic"><img src="/img/scene/{k}.webp" width="1080" height="1230" fetchpriority="high" alt=""></div></div></header>
<section class="sec wrap"><div class="h"><h2>{c["n"][7:]} rules</h2><a href="/rules/">See every rule</a></div>{rlist([r for r in R if r[0]==k])}</section>
<section class="sec wrap" style="padding-top:0"><div class="h"><h2>Videos</h2></div><div class="reel grid">{"".join(vid(v) for v in VIDS if v[1]==k)}</div></section>
<section class="sec wrap" style="padding-top:0"><a class="tool {k}" href="/tools/{tl[1]}/"><h3>{tl[2]}</h3><p>{tl[3]}</p><span>{tl[4]}</span></a></section>
<section class="sec wrap" style="padding-top:0"><div class="h"><h2>Articles</h2></div>{arts([a for a in A if a[0]==k])}</section>{mail(k)}</main>'''
ABOUT='''<h1>About Virudo</h1>
<p>Virudo Digital Media makes short videos, plain answers and free tools about three things that shape everyday life: AI, money and work. We write in plain English for people in the United States who want the useful part without the hype.</p>
<h2>What we publish</h2><ul><li><a href="/ai/">Virudo AI</a> covers AI tools, how to use them and how to spot AI scams.</li><li><a href="/money/">Virudo Money</a> explains money rules, numbers and news. Not financial advice.</li><li><a href="/work/">Virudo Work</a> covers job search, skills and remote work.</li></ul>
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
T={'':('Virudo: There’s a rule for that','Something feels off? Look up the rule. Plain answers on AI, money and work, with what to say and a link to the official source.'),
'ai':('Virudo AI: AI tools, shown working','AI tools explained in plain English: what each one does, how to start, what’s free and what it costs. Short videos and articles from Virudo AI.'),
'money':('Virudo Money: money rules, explained plainly','Money rules, limits and dates explained in plain English, with the sources linked. Short videos and articles. Not financial advice.'),
'work':('Virudo Work: job search, skills and remote work','Job search, resumes, free certifications and remote work, in short steps you can use the same day. Videos and articles from Virudo Work.'),
'articles':('Articles | Virudo','Short, plain-English articles on AI tools, money rules and job search, with the sources linked.'),
**{f'{a[0]}/{a[1]}':(a[2].replace('&','&amp;')+' | Virudo',a[3]) for a in A},
**{f'rules/{r[1]}':(r[2]+' | Virudo',r[4]) for r in R},
'rules':('The rule book | Virudo','Plain answers on debt collectors, refunds, lost cards, pay talk, job scams and AI calls. Each one links to the official source.'),
'videos':('Videos | Virudo','Short stories with a real rule inside, about AI, money and work.'),
'tools':('Free tools | Virudo','A credit card payoff comparison, copy-and-paste AI prompts for your bills, and what to say in awkward work moments.'),
'tools/debt-race':('Debt race: credit card payoff calculator | Virudo','Compare the minimum payment with a monthly amount you choose. See the time and interest side by side.'),
'tools/bill-prompts':('7 AI prompts for your bills | Virudo','Copy-and-paste prompts that find fees, forgotten subscriptions and the fine print.'),
'tools/what-to-say':('What to say at work: 6 calm answers | Virudo','Word-for-word answers for salary questions, extra work, credit for your ideas and asking for a raise.'),
'about':('About Virudo','Who runs Virudo Digital Media, what we publish about AI, money and work, and how we check facts before we post.'),
'privacy':('Privacy Policy | Virudo','What information Virudo collects and how we use it.'),
'terms':('Terms of Use | Virudo','The terms for using virudo.com and Virudo newsletters.')}
def bodies(): return {'':home(),**{k:chan(k) for k in CH},'articles':'<main><section class="sec wrap"><div class="h"><h1 style="font-size:clamp(42px,6vw,80px)">Articles</h1><p>Short reads on AI, money and work, with the sources linked.</p></div>'+arts(A,'',3)+'</section></main>','rules':p_rules(),'videos':p_videos(),'tools':p_tools(),'tools/debt-race':t_debt(),'tools/bill-prompts':t_prompts(),'tools/what-to-say':t_say(),**{f'rules/{r[1]}':rule(r) for r in R},**{f'{a[0]}/{a[1]}':article(a) for a in A},'about':doc(ABOUT),'privacy':doc(PRIV),'terms':doc(TERMS)}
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
    elif k.startswith('rules/'):
        r=next(r for r in R if r[1]==k[6:]); g=[{'@type':'WebPage','@id':u,'url':u,'name':r[2],'description':r[4],'inLanguage':'en-US','lastReviewed':CHECKED,'dateModified':CHECKED,'isPartOf':{'@id':B+'#site'},'publisher':org,'citation':[x[1] for x in r[9]]},crumb([('The rule book',B+'rules/'),(r[2],u)])]
    elif k=='rules': g=[{'@type':'CollectionPage','@id':u,'url':u,'name':'The rule book','inLanguage':'en-US','mainEntity':{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'url':f'{B}rules/{r[1]}/','name':r[2]} for i,r in enumerate(R)]}},crumb([('The rule book',u)])]
    elif k=='about': g=[{'@type':'AboutPage','@id':u,'url':u,'name':'About Virudo','inLanguage':'en-US','mainEntity':org},crumb([('About',u)])]
    else:
        a=next((a for a in A if f'{a[0]}/{a[1]}'==k),None)
        if not a: return ''
        g=[{'@type':'Article','headline':a[2],'description':a[3],'image':['https://virudo.com'+ver(a[1])],'datePublished':day(a[1]),'dateModified':day(a[1]),'inLanguage':'en-US','articleSection':CH[a[0]]['n'],'mainEntityOfPage':u,'author':{'@type':'Organization','name':'Virudo Digital Media','url':B+'about/'},'publisher':org},
           crumb([(CH[a[0]]['n'],f'{B}{a[0]}/'),(a[2],u)])]
    return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False).replace('<','\\u003c')+'</script>'
ART={f'{a[0]}/{a[1]}' for a in A}
def page(k,b,t,d,extra=''):
    url=f'https://virudo.com/{k+"/" if k else ""}'
    return f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title><meta name="description" content="{d}">{extra or f'<link rel="canonical" href="{url}"><meta property="og:type" content="{"article" if k in ART else "website"}"><meta property="og:site_name" content="Virudo"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://virudo.com{ver(k.split("/")[1]) if k in ART else "/og.png"}"><meta property="og:locale" content="en_US"><meta name="robots" content="max-image-preview:large"><meta name="twitter:card" content="summary_large_image">'}
<meta name="theme-color" content="#120d1c"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="/fonts/alfa-slab.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/style.css?v={cssv}">{ld(k)}</head>
<body>
{sky(k)}
{nav(k)}
{b}
{FOOT}
<script src="/app.js?v={jsv}" defer></script>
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
(O/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://virudo.com/{k+"/" if k else ""}</loc><lastmod>{PUB if k in ('privacy','terms') else day(k.split('/')[1]) if k in ART else CHECKED}</lastmod></url>' for k in T)+'</urlset>\n')
(O/'7c1e4f0b9a2d4863b5f7e0c8d1a96324.txt').write_text('7c1e4f0b9a2d4863b5f7e0c8d1a96324')
(O/'_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: strict-origin-when-cross-origin\n\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n\n/video/*\n  Cache-Control: public, max-age=604800\n\n/film/*\n  Cache-Control: public, max-age=604800\n')
