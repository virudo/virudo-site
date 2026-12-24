import re,pathlib,json,datetime,hashlib,os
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
    return f'''<main class="{k}"><article class="doc"><a class="k" href="/{k}/">{CH[k]["n"]}</a><h1>{q}</h1><p class="ans">{a}</p><p class="chk">Checked against the source on {long(CHECKED)}.</p>{sy}{b}{ar}{promo()}{vv}<h2>Source</h2><ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for t,u in src)}</ul>{nfa}</article>
<section class="sec wrap"><div class="h"><h2>More {CH[k]["n"][7:]} rules</h2><a href="/rules/">See every rule</a></div>{rlist(more)}</section>{mail(k)}</main>'''
def tokens(t):
    return re.sub(r'\{([^}]+)\}',lambda m:f'<input type="text" placeholder="{m[1]}" aria-label="{m[1]}" autocomplete="off">',t)
def tcards(L,btn): return '<div class="cards">'+''.join(f'<div class="card"><h2>{x[0]}</h2><p class="t">{tokens(x[1])}</p>'+(f'<p class="why">{x[2]}</p>' if len(x)>2 else '')+f'<button class="btn dark" type="button" data-copy>{btn}</button></div>' for x in L)+'</div>'
BARS='<div class="bars"><div id="r1"><b></b><i><u></u><s></s></i><span></span></div><div id="r2"><b></b><i><u></u><s></s></i><span></span></div></div><p class="key"><span>What you borrowed</span><span>Interest</span></p>'
def tooltop(k,h,p): return f'<div class="h"><h1 class="big" style="color:var(--c)">{h}</h1><p>{p}</p></div>'
def t_debt(): return f'''<main class="money"><section class="sec wrap">{tooltop('money','Debt race','Put in your card balance and see what the minimum payment really costs next to a payment you choose.')}<div class="calc"><form id="debt"><label>Card balance<span class="fld">$<input name="balance" id="balance" inputmode="decimal" value="5,000"></span></label><label>Interest rate (APR)<span class="fld"><input name="apr" id="apr" inputmode="decimal" value="22.36">%</span></label><label>What you could pay each month<span class="fld">$<input name="pay" id="pay" inputmode="decimal" value="200"></span></label></form><div class="out"><h2 id="res" aria-live="polite"></h2>{BARS}<small>The starting rate, 22.36%, is the average for cards that charge interest, from the <a href="https://www.federalreserve.gov/releases/g19/current/">Federal Reserve (Q3 2026)</a>. We assume a minimum of 1% of the balance plus interest, at least $35, no new purchases and no fees. Your card can work differently. This is an estimate, not financial advice.</small></div></div></section>
<section class="sec wrap"><div class="h"><h2>See it as a race</h2></div><div class="reel grid">{vid(VIDS[4])}</div></section></main>'''
def t_prompts(): return f'''<main class="ai"><section class="sec wrap">{tooltop('ai','7 prompts for your bills','Fill in the blanks, copy, and paste into any AI chatbot. Before you paste a bill, <a href="/rules/what-not-to-paste/">cover these details</a>.')}{tcards(PROMPTS,'Copy prompt')}</section></main>'''
def t_say(): return f'''<main class="work"><section class="sec wrap">{tooltop('work','What to say at work','Six awkward moments and a calm answer for each one. Change the blanks to fit you.')}{tcards(SAY,'Copy answer')}</section></main>'''
def p_rules():
    data=json.dumps([dict(c=r[0],u=f'/rules/{r[1]}/',q=r[2],x=re.sub('<[^>]+>',' ',r[3]+' '+r[4]+' '+r[5])) for r in R],ensure_ascii=False).replace('<','\\u003c')
    return '<main><section class="sec wrap"><div class="h"><h1 class="big">The rules</h1><p>'+str(len(R))+f' plain answers for the moments when something feels off. Each one links to its source.</p></div><form class="find" role="search"><label for="q">What happened to you?</label><input id="q" type="search" autocomplete="off" placeholder="Try “debt collector” or “flight”"><ul class="hits" id="hits" aria-live="polite"></ul></form><script type="application/json" id="rules-data">{data}</script>'+''.join(f'<div class="{k}"><h2 class="grp">{CH[k]["n"][7:]}</h2>{rlist([r for r in R if r[0]==k])}</div>' for k in CH)+'</section></main>'
def p_videos(): return '<main><section class="sec wrap"><div class="h"><h1 class="big">Videos</h1><p>Short stories with a real rule inside. The people are made up. The rules aren’t.</p></div><div class="reel grid">'+''.join(vid(v,'h2') for v in VIDS)+'</div></section></main>'
TOOLS=[('money','debt-race','Debt race','Your card balance, two ways to pay it. See the years and the interest side by side.','Run your numbers'),('ai','bill-prompts','7 prompts for your bills','Find fees, forgotten subscriptions and the fine print.','Get the prompts'),('work','what-to-say','What to say at work','Calm answers for six awkward moments, from salary questions to asking for a raise.','Get the answers')]
def toolgrid():
    return '<div class="tools">'+''.join(f'<a class="tool {t[0]}" href="/tools/{t[1]}/"><h3>{t[2]}</h3><p>{t[3]}</p><span>{t[4]}</span></a>' for t in TOOLS)+'</div>'
def p_tools(): return f'<main><section class="sec wrap"><div class="h"><h1 class="big">Tools</h1><p>Free, no sign-up. What you type stays in your browser.</p></div>{toolgrid()}</section>{picks()}</main>'
BIG={'nano-banana-3':('1 thing','changed, the rest kept'),'free-google-ai-tools':('3 free','Google AI tools'),'christmas-week-prompts':('3','prompts to copy'),'401k-limit-2027':('$25,500','the 2027 limit'),'gift-card-rules':('5 years','before the money can expire'),'free-credit-reports':('$0','every week'),'fake-job-offers':('5 signs','the job is fake'),'free-certifications':('4 free','certifications'),'resume-words':('Delete','these 5 phrases')}
def tile(sl): return f'<div class="tile" aria-hidden="true">{BIG[sl][0]}<span>{BIG[sl][1]}</span></div>'
def acard(a,eager=False):
    k,sl,t,d,alt,_=a
    return f'<a class="art {k}" href="/{k}/{sl}/">{tile(sl)}<div><h3>{t}</h3><p>{d}</p></div></a>'
def arts(L,cls='',top=0): return f'<div class="arts {cls}">'+''.join(acard(a,i<top) for i,a in enumerate(L))+'</div>'
def article(a):
    k,sl,t,d,alt,b=a; c=CH[k]; more=[x for x in A if x[0]==k and x[1]!=sl][:2]
    mins=max(1,round(len(re.sub('<[^>]+>',' ',b).split())/220))
    nfa='<p class="nfa"><b>Not financial advice.</b> This is general information for education only.</p>' if k=='money' else ''
    vid=f'<p><a class="btn ghost" href="{VIDEO[sl]}">Watch the video on TikTok</a></p>' if sl in VIDEO else ''
    return f'''<main class="{k}"><article class="doc"><a class="k" href="/{k}/">{c["n"]}</a><h1>{t}</h1><p class="dek">{d}</p><p class="meta">{long(day(sl))}, {mins} min read</p>{nfa}
{tile(sl)}
{vid}{b}{promo()}<div class="follow"><b>Watch {c["n"]}</b>{links(k)}</div></article>
<section class="sec wrap"><div class="h"><h2>More from {c["n"]}</h2><a href="/articles/">All articles</a></div>{arts(more)}</section>{mail(k)}</main>'''
PREVIEW=False
# Partner links (the owner's affiliate links) and the book's checkout link. Empty = the block stays out of the live site.
AFF={'kit':'https://partners.kit.com/ox2fv2odeedj-uw04r','systeme':'https://systeme.io/?sa=sa02894665022ce4016759a45d09aa5be465597d20'}
BUY=''
SHOW=bool(os.environ.get('SHOW_MAIL'))  # preview only: shows everything that is waiting for a link
aff_on=lambda:SHOW or all(AFF.values())
book_on=lambda:SHOW or bool(BUY)
def go(k,txt):
    u=AFF[k] or {'kit':'https://kit.com/','systeme':'https://systeme.io/'}[k]
    return f'<a class="btn" href="{u}" rel="sponsored nofollow noopener" target="_blank">{txt}</a>'
DIS='<p class="dis"><b>Ad disclosure:</b> we earn a commission if you buy through the Kit and systeme.io links.</p>'
def pick(k,n,for_,L,btn): return f'<div class="pick"><h3>{n}</h3><p class="for">{for_}</p><dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in L)+f'</dl>{go(k,btn)}</div>'
def picks(h='Start something on the side'):
    if not aff_on(): return ''
    return f'''<section class="sec wrap" id="picks"><div class="h"><h2>{h}</h2><a href="/tools/kit-or-systeme/">Compare them in full</a><p>Two tools with a real free plan. You can build an email list or sell your first digital product before you pay for software.</p></div>{DIS}<div class="picks">{pick('kit','Kit','For a newsletter',[('Free','Up to 10,000 subscribers, with unlimited emails and landing pages'),('Paid','From $33 a month for 1,000 subscribers'),('Watch out','The free plan has no automated email series, and Kit’s logo stays on')],'Try Kit free')}{pick('systeme','systeme.io','For a course or a sales page',[('Free','2,000 contacts, 3 sales funnels, 1 course and 1 blog'),('Paid','From $17 a month for 5,000 contacts'),('Watch out','The free plan gives you one automation rule and one custom domain')],'Try systeme.io free')}</div></section>'''
def p_pick(): return f'''<main class="work"><article class="doc"><a class="k" href="/work/">Virudo Work</a><h1>Kit or systeme.io: which free plan fits you?</h1><p class="ans">Pick Kit if you’re starting a newsletter. Pick systeme.io if you’re selling a course or need sales pages.</p><p class="chk">Prices and limits checked on both pricing pages on {long(CHECKED)}.</p>{DIS}
<h2>Side by side</h2><table><thead><tr><th></th><th>Kit</th><th>systeme.io</th></tr></thead><tbody><tr><th>Free plan holds</th><td>10,000 subscribers</td><td>2,000 contacts</td></tr><tr><th>Emails</th><td>Unlimited</td><td>Unlimited</td></tr><tr><th>Pages</th><td>Unlimited landing pages and forms</td><td>3 funnels and 1 blog</td></tr><tr><th>Courses</th><td>Sells digital products</td><td>1 course on the free plan</td></tr><tr><th>Automation, free</th><td>No email series</td><td>1 rule and 1 email campaign</td></tr><tr><th>First paid plan</th><td>$33 a month, 1,000 subscribers</td><td>$17 a month, 5,000 contacts</td></tr></tbody></table>
<h2>Choose Kit if</h2><ul><li>Email is the main thing you’re building.</li><li>You want room to grow before you pay. The free plan goes to 10,000 subscribers.</li><li>You can live without an automated welcome series for now.</li></ul><p>{go('kit','Try Kit free')}</p>
<h2>Choose systeme.io if</h2><ul><li>You want the page, the checkout, the course and the emails in one place.</li><li>You expect to pay at some point and want the lower starting price.</li><li>A small list is enough. The free plan stops at 2,000 contacts.</li></ul><p>{go('systeme','Try systeme.io free')}</p>
<h2>What it costs to sell</h2><p>Kit’s free plan takes 3.5% plus 30 cents of each sale. On a $15 product that’s about 83 cents. With either tool, check that it can pay out in your country before you build anything.</p>
<h2>How we know</h2><p>Virudo is building its own newsletters on Kit. We haven’t run a business on systeme.io, so that side comes from its pricing page. Neither tool can promise you customers.</p><h2>Sources</h2><ul><li><a href="https://kit.com/pricing">Kit pricing</a></li><li><a href="https://systeme.io/pricing">systeme.io pricing</a></li></ul></article></main>'''
COV='/img/say-this.webp?v='+hashlib.md5((HERE.parent/'img/say-this.webp').read_bytes()).hexdigest()[:8]
def promo():
    if not book_on(): return ''
    return f'<a class="promo" href="/book/"><img src="{COV}" width="760" height="1140" loading="lazy" alt="Cover of the book Say This"><div><b>Know what to say next time</b><span>40 scripts for bills, bosses, banks and scammers. Read 7 of them free.</span></div></a>'
buybtn=lambda:f'<a class="btn" href="{BUY or "#buy"}">Get the book, $15</a>'
def sample_form():
    on=bool(BOOKFORM);to=f'action="{BOOKFORM}" method="post"' if on else 'data-preview'
    return '' if not(on or SHOW) else f'<section class="mail home" id="free"><div class="wrap"><div><h2>Read 7 free</h2><p>We’ll email you a PDF with seven full scripts, plus one short email a week.</p></div><form {to}><input name="email_address" type="email" autocomplete="email" placeholder="you@example.com" aria-label="Your email" required><button class="btn" type="submit">Send me the 7 scripts</button><small role="status">Unsubscribe in one click. <a href="/privacy/">Privacy policy</a></small></form></div></section>'
BOOKFORM=''  # Kit form that delivers the free 7 scripts
def p_book():
    import sys;sys.path.insert(0,str(HERE));from book_toc import TOC
    return f'''<main><header class="buy"><div class="wrap"><img class="bookimg" src="{COV}" width="760" height="1140" fetchpriority="high" alt="Cover of the book Say This, with three speech bubbles"><div><h1>Say this.</h1><p>40 scripts for bills, bosses, banks and scammers. Each one gives you the line, what they’ll say back, and your answer.</p><p class="price">$15</p><div class="act">{buybtn()}<a class="btn line" href="#free">Read 7 scripts free</a></div><p style="font-size:17px">PDF, 50 pages, sized for your phone.</p></div></div></header>
<section class="sec wrap"><div class="h"><h2>Look inside</h2></div><div class="pages">{"".join(f'<img src="/img/book-{i}.webp" width="600" height="900" loading="lazy" alt="{a}">' for i,a in ((1,'A page on a phone bill that went up'),(2,'A page on debt collectors who call you at work'),(3,'A page on getting one more project'),(4,'A page on a scam call from family')))}</div></section>
<section class="sec wrap"><div class="h"><h2>All 40 moments</h2></div><div class="toc">{"".join(f'<div class="{k}"><h3>{n}</h3><ul>'+"".join(f"<li>{s}</li>" for s in L)+"</ul></div>" for k,n,L in TOC)}</div></section>
<section class="sec wrap trust"><div class="wrap" style="padding:0"><div><h2>Before you buy</h2></div><ul><li><b>The rules have sources.</b>Fifteen pages explain an actual rule and name the agency behind it, such as the CFPB or the FTC.</li><li><b>The rest is wording.</b>Those lines are our suggestions. They can’t guarantee a refund, a raise or a job.</li><li><b>It’s for the United States.</b>General information, not legal, financial or career advice.</li></ul></div></section>{sample_form()}</main>'''
# One Kit account and one form per channel. Paste each form's action URL from its HTML embed code:
# https://app.kit.com/forms/<ID>/subscriptions. A channel stays "Opens soon" until its URL is set.
# Waiting for Kit to approve the accounts. Then set: ai .../forms/10372291/subscriptions, money .../forms/10372339/subscriptions
KIT={'ai':'','money':'','work':''}
open_=lambda k:PREVIEW or SHOW or bool(KIT[k])
def mail(k):
    '''Sign-up band. Shown only once the channel's Kit form URL is set: no "coming soon" on the site.'''
    if not open_(k): return ''
    to='data-preview' if PREVIEW or not KIT[k] else f'action="{KIT[k]}" method="post"'
    return f'<section class="mail {k}" id="newsletter"><div class="wrap"><b>One {CH[k]["n"][7:]} rule a week, by email</b><form {to}><input name="email_address" type="email" autocomplete="email" placeholder="you@example.com" aria-label="Your email" required><button class="btn" type="submit">Subscribe free</button><small role="status">Unsubscribe in one click. <a href="/privacy/">Privacy policy</a></small></form></div></section>'
def mail_home():
    '''Home sign-up: the reader picks one list. Only lists whose Kit form is on are offered.'''
    L=[k for k in CH if open_(k)]
    if not L: return ''
    say={'ai':'AI','money':'Money','work':'Work'}
    to=f'action="{KIT[L[0]]}" method="post"' if KIT[L[0]] else 'data-preview'
    pick='' if len(L)<2 else '<fieldset><legend>Which one do you want?</legend>'+''.join(f'<label class="{k}"><input type="radio" name="list" data-to="{KIT[k]}" value="{k}"{" checked" if i==0 else ""}><span>{say[k]}</span></label>' for i,k in enumerate(L))+'</fieldset>'
    return f'<section class="mail home" id="newsletter"><div class="wrap"><div><h2>One rule a week</h2><p>The rule, what to say, and the source. A two-minute read.</p></div><form {to}>{pick}<input name="email_address" type="email" autocomplete="email" placeholder="you@example.com" aria-label="Your email" required><button class="btn" type="submit">Subscribe free</button><small role="status">Unsubscribe in one click. <a href="/privacy/">Privacy policy</a></small></form></div></section>'
def links(k):
    o=[]
    for p in('TikTok','Instagram','YouTube'):
        u=LINKS[k,p]
        if u or PREVIEW: o.append(f'<a href="{u or "#todo"}">{p}</a>')
    return f'<div class="links">{"".join(o)}</div>' if o else ''
def nav(cur):
    top=cur.split('/')[0]
    L=[('ai','AI'),('money','Money'),('work','Work'),('tools','Tools')]+([('book','Book')] if book_on() else [])
    return f'<nav aria-label="Main"><div class="wrap">{BR}<ul>'+''.join(f'<li class="{"bk" if k=="book" else k if k in CH else ""}"><a href="/{k}/"{" aria-current=page" if k==top else ""}>{t}</a></li>' for k,t in L)+'</ul></div></nav>'
FOOT='''<footer><div class="wrap"><div class="f"><a href="/ai/">AI</a><a href="/money/">Money</a><a href="/work/">Work</a><a href="/rules/">Rules</a><a href="/videos/">Videos</a><a href="/articles/">Articles</a><a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="mailto:hello@virudo.com">hello@virudo.com</a></div><small>General information for people in the United States. Not legal, financial or career advice. © 2026 Virudo Digital Media, founded by Abdelilah Ajhir.</small></div></footer>'''
sky=lambda k:''
def home():
    by={r[1]:r for r in R};art={a[1]:a for a in A}
    def col(k,line,L): return f'<section class="col {k}"><h2><a href="/{k}/">{CH[k]["n"][7:]}</a></h2><p>{line}</p><ul>'+''.join(f'<li><a href="{u}">{x}</a></li>' for u,x in L)+f'</ul><a class="btn" href="/{k}/">Everything on {CH[k]["n"][7:]}</a></section>'
    q=lambda s:(f'/rules/{s}/',by[s][2]); z=lambda s:(f'/{art[s][0]}/{s}/',art[s][2])
    act=f'<a class="btn" href="#free">Read 7 scripts free</a><a class="btn line" href="/book/">See the book, $15</a>' if book_on() else '<a class="btn" href="/tools/what-to-say/">Read 6 scripts free</a>'
    cov=f'<div class="cov"><img src="{COV}" width="760" height="1140" fetchpriority="high" alt="The book Say This: 40 scripts for bills, bosses, banks and scammers"></div>' if book_on() else ''
    return f'''<main><header class="hero"><div class="wrap"><div class="txt"><h1>Know what to say.</h1><p class="lead">When the bill jumps, the boss asks for one more thing, or the voice on the phone sounds wrong.</p><div class="act">{act}</div></div>{cov}</div></header>
<div class="trio">{col('ai','Free tools that work, and tricks to watch for.',[z('free-google-ai-tools'),q('voice-clone-call'),q('what-not-to-paste')])}{col('money','Debt, cards, refunds and what companies owe you.',[z('free-credit-reports'),q('debt-collector-boss'),q('airline-canceled-flight')])}{col('work','Your pay, your next job and the offers to avoid.',[z('free-certifications'),q('talk-about-pay'),z('fake-job-offers')])}</div>
{picks()}<section class="show"><div class="wrap"><div class="h"><h2>Watch it happen</h2><a href="/videos/">All videos</a></div><div class="reel" tabindex="0" aria-label="Videos">{"".join(vid(v) for v in VIDS)}</div></div></section>
<section class="sec wrap"><div class="h"><h2>Use it now</h2><p>Free, no sign-up. What you type stays in your browser.</p></div>{toolgrid()}</section>
{sample_form() or mail_home()}
<section class="sec trust"><div class="wrap"><div><h2>Who’s behind this</h2><p>Virudo is founded and run by Abdelilah Ajhir. We make short videos and plain answers for people in the United States.</p><p><a href="/about/">More about Virudo</a></p></div><ul><li><b>We link the source.</b>The agency or company page, on every rule.</li><li><b>We tell you how we earn.</b>Partner links are marked, and we list the downsides too.</li><li><b>We don’t make things up.</b>The people in our video stories are fictional. The rules are real. We don’t promise income.</li></ul></div></section></main>'''
def chan(k):
    c=CH[k]; nf='<p class="nf">Not financial advice. We explain how things work. We don’t tell you what to buy or sell.</p>' if k=='money' else ''
    tl=next(t for t in TOOLS if t[0]==k)
    return f'''<main class="{k}"><header class="top"><div class="wrap"><h1>{c["n"][7:]}</h1><p>{c["what"]}</p>{links(k)}{nf}</div></header>
<section class="sec wrap"><div class="h"><h2>{c["n"][7:]} rules</h2><a href="/rules/">See every rule</a></div>{rlist([r for r in R if r[0]==k])}</section>
<section class="sec wrap"><div class="h"><h2>Videos</h2></div><div class="reel grid">{"".join(vid(v) for v in VIDS if v[1]==k)}</div></section>
<section class="sec wrap"><a class="tool {k}" href="/tools/{tl[1]}/"><h3>{tl[2]}</h3><p>{tl[3]}</p><span>{tl[4]}</span></a></section>
<section class="sec wrap"><div class="h"><h2>Articles</h2></div>{arts([a for a in A if a[0]==k])}</section>{picks() if k=='work' else ''}{mail(k)}</main>'''
ABOUT='''<h1>About Virudo</h1>
<p>Virudo Digital Media makes short videos, plain answers and free tools about three things that shape everyday life: AI, money and work. We write in plain English for people in the United States who want the useful part without the hype.</p>
<h2>What we publish</h2><ul><li><a href="/ai/">Virudo AI</a> covers AI tools, how to use them and how to spot AI scams.</li><li><a href="/money/">Virudo Money</a> explains money rules, numbers and news. Not financial advice.</li><li><a href="/work/">Virudo Work</a> covers job search, skills and remote work.</li></ul>
<h2>How we work</h2><p>We check tools, prices, jobs and news before we post, and we show where our numbers come from. We don’t invent people, results or testimonials, and we don’t promise income.</p>
<h2>Who runs it</h2><p>Virudo Digital Media was founded and is run by Abdelilah Ajhir.</p>
<h2>How we make money</h2><p>We sell our own guides, and we earn a commission when you buy some tools through our links. Those links are marked. We list what we don’t like about a tool too, and no company gets to approve what we write.</p>
<h2>Found a mistake?</h2><p>Email <a href="mailto:hello@virudo.com">hello@virudo.com</a> with a link to the video or page.</p>'''
PRIV='''<h1>Privacy Policy</h1><p>Last updated December 24, 2026</p>
<p>This policy explains what information Virudo Digital Media (“Virudo,” “we”) collects when you use virudo.com or subscribe to our newsletters.</p>
<h2>What we collect</h2><ul><li><b>Your email address</b>, when you sign up for a newsletter.</li><li><b>Newsletter activity</b>, such as whether an email was opened or a link was clicked.</li><li><b>Messages</b> you send to our email address.</li><li><b>Basic technical data</b>, such as your IP address and browser type, which our hosting provider processes to deliver and protect the site.</li></ul>
<p>We don’t run ads on this site, and we don’t add our own analytics or advertising cookies.</p>
<h2>How we use it</h2><p>We use your email address to send the newsletters you chose, and activity data to improve them. We use messages to reply to you. We don’t sell your personal information.</p>
<h2>Services we use</h2><ul><li><b>Kit</b> stores our subscriber lists and sends our newsletters. See <a href="https://kit.com/privacy">Kit’s privacy policy</a>.</li><li><b>Cloudflare</b> hosts this site. See <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare’s privacy policy</a>.</li></ul>
<p>When you follow a partner link or buy a guide, you leave virudo.com. That company’s own privacy policy applies, and it may use cookies to record that you came from us.</p>
<p>These companies may process your information in the United States and other countries. We may also disclose information if the law requires it.</p>
<h2>Your choices</h2><p>Every email has an unsubscribe link. You can also email <a href="mailto:hello@virudo.com">hello@virudo.com</a> to ask for a copy of your information, correct it or delete it. We keep your email address while you’re subscribed, and may keep a record that you unsubscribed so we don’t email you again.</p>
<h2>Children</h2><p>This site isn’t meant for children under 13, and we don’t knowingly collect their information.</p>
<h2>Links and changes</h2><p>We link to other sites, which have their own policies. If we change this policy, we’ll update the date at the top of this page.</p>'''
TERMS='''<h1>Terms of Use</h1><p>Last updated December 24, 2026</p>
<p>By using virudo.com or our newsletters, you agree to these terms. If you don’t agree, please don’t use them.</p>
<h2>For education only</h2><p>Our content is general information. It isn’t financial, investment, tax, legal or career advice, and it doesn’t take your situation into account. Virudo Money content is not financial advice. Talk with a qualified professional before you make important decisions.</p>
<h2>No promised results</h2><p>We don’t promise income, savings, a job or any other result.</p>
<h2>Accuracy</h2><p>We check facts before publishing, but prices, rules, tools and job listings change. Confirm details with the original source before you rely on them.</p>
<h2>Our content</h2><p>The Virudo name, logo, videos, text and design belong to Virudo Digital Media unless we say otherwise. You’re welcome to share links to our work. Please don’t repost or sell it without permission.</p>
<h2>Other sites and products</h2><p>We mention and link to sites, products and companies we don’t control. Their names and trademarks belong to their owners. A mention doesn’t mean they sponsor or endorse Virudo. Some links are partner links that pay us a commission. We mark those pages.</p>
<h2>Liability</h2><p>The site and newsletters are provided “as is,” without warranties. To the extent the law allows, Virudo isn’t liable for losses that come from using our content.</p>
<h2>Changes and contact</h2><p>We may update these terms and will change the date above when we do. Questions? Email <a href="mailto:hello@virudo.com">hello@virudo.com</a>.</p>'''
doc=lambda h:f'<main><div class="doc last">{h}</div></main>'
T={'':('Virudo: Know what to say','What to say when a bill jumps, a debt collector calls or your boss asks for more. Plain answers and free tools on AI, money and work.'),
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
**({'book':('Say This: 40 scripts for bills, bosses, banks and scammers','Word-for-word lines for 40 awkward moments, with what they’ll say back and your answer. PDF, $15. Read 7 scripts free.')} if book_on() else {}),**({'tools/kit-or-systeme':('Kit or systeme.io: which free plan fits you? | Virudo','Free plan limits, first paid price and the catch for each, checked on both pricing pages.')} if aff_on() else {}),
'about':('About Virudo','Who runs Virudo Digital Media, what we publish about AI, money and work, and how we check facts before we post.'),
'privacy':('Privacy Policy | Virudo','What information Virudo collects and how we use it.'),
'terms':('Terms of Use | Virudo','The terms for using virudo.com and Virudo newsletters.')}
def bodies(): return {'':home(),**{k:chan(k) for k in CH},'articles':'<main><section class="sec wrap"><div class="h"><h1 class="big">Articles</h1><p>Short reads on AI, money and work, with the sources linked.</p></div>'+arts(A,'',3)+'</section></main>','rules':p_rules(),'videos':p_videos(),'tools':p_tools(),'tools/debt-race':t_debt(),'tools/bill-prompts':t_prompts(),'tools/what-to-say':t_say(),**{f'rules/{r[1]}':rule(r) for r in R},**{f'{a[0]}/{a[1]}':article(a) for a in A},**({'book':p_book()} if book_on() else {}),**({'tools/kit-or-systeme':p_pick()} if aff_on() else {}),'about':doc(ABOUT),'privacy':doc(PRIV),'terms':doc(TERMS)}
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
<meta name="theme-color" content="#ffffff"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/style.css?v={cssv}">{ld(k)}</head>
<body>
{sky(k)}
{nav(k)}
{b}
{FOOT}
<script src="/app.js?v={jsv}" defer></script>
</body></html>
'''
O=HERE.parent
import shutil
for x in ('book','tools/kit-or-systeme'):
    if x not in T: shutil.rmtree(O/x,ignore_errors=True)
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
(O/'_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: strict-origin-when-cross-origin\n\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n\n/video/*\n  Cache-Control: public, max-age=604800\n')
