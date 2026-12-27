import re,pathlib,json,datetime,hashlib,os
from articles import A,DATES,VIDEO
from rules import R,VIDS,PROMPTS,SAY
from faq import FAQ,MORE,FITS,LET
HERE=pathlib.Path(__file__).parent
ver=lambda sl:'/img/'+sl+'.webp?v='+hashlib.md5((HERE.parent/'img'/(sl+'.webp')).read_bytes()).hexdigest()[:8]
day=lambda sl:DATES.get(sl,'2026-12-22')
long=lambda d:(lambda x:f'{x:%B} {x.day}, {x.year}')(datetime.date.fromisoformat(d))
A=sorted(A,key=lambda a:day(a[1]),reverse=True)
css=(HERE/'style.css').read_text()
jsv=hashlib.md5((HERE.parent/'app.js').read_bytes()).hexdigest()[:8]
esc=lambda t:t.replace('&','&amp;').replace('"','&quot;')
CHECKED='2026-12-24'
MOD='2026-12-26'  # last site-wide content update
LETCHK='2026-12-26'
# The story series, one case per channel. False keeps every mention of it off the site. EPS: channel -> [(day, title, seconds, video file)]. Add an episode the day it is posted.
SERIES=os.environ.get('SERIES','1')=='1'
EPS={'work':[(1,'Someone is sending reports',42,'work-1')],'money':[(1,'He paid $143. It moved $50',40,'money-1')],'ai':[(1,'Buddy does exactly what you say',38,'ai-1')]}
crew=lambda n,w,h,alt,extra='':f'<img src="/img/crew/{n}.webp?v='+hashlib.md5((HERE.parent/f'img/crew/{n}.webp').read_bytes()).hexdigest()[:8]+f'" width="{w}" height="{h}" alt="{alt}" {extra}>'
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
def faq(sl): return '<h2>More questions</h2><div class="faq">'+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ[sl])+'</div>' if sl in FAQ else ''
def letcta(sl):
    if sl not in FITS: return ''
    l=next(l for l in LET if l[0]==FITS[sl])
    return f'<a class="letcta" href="/money/letters/#{l[0]}"><b>Put it in writing</b><span>{l[3]} Fill in the blanks and print it, free.</span></a>'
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
    return f'''<main class="{k}"><article class="doc"><a class="k" href="/{k}/">{CH[k]["n"]}</a><h1>{q}</h1><p class="ans">{a}</p><p class="chk">Checked against the source on {long(CHECKED)}.</p>{sy}{b}{ar}{letcta(sl)}{promo()}{vv}{faq(sl)}<h2>Sources</h2><ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for t,u in src+MORE.get(sl,[]))}</ul>{nfa}</article>
<section class="sec wrap"><div class="h"><h2>More {CH[k]["n"][7:]} rules</h2><a href="/rules/">See every rule</a></div>{rlist(more)}</section>{mail(k)}</main>'''
def tokens(t):
    return re.sub(r'\{([^}]+)\}',lambda m:f'<input type="text" placeholder="{m[1]}" aria-label="{m[1]}" autocomplete="off">',t)
def tcards(L,btn): return '<div class="cards">'+''.join(f'<div class="card"><h2>{x[0]}</h2><p class="t">{tokens(x[1])}</p>'+(f'<p class="why">{x[2]}</p>' if len(x)>2 else '')+f'<button class="btn dark" type="button" data-copy>{btn}</button></div>' for x in L)+'</div>'
BARS='<div class="bars"><div id="r1"><b></b><i><u></u><s></s></i><span></span></div><div id="r2"><b></b><i><u></u><s></s></i><span></span></div></div><p class="key"><span>What you borrowed</span><span>Interest</span></p>'
def tooltop(k,h,p): return f'<div class="h"><h1 class="big" style="color:var(--c)">{h}</h1><p>{p}</p></div>'
def t_debt(): return f'''<main class="money"><section class="sec wrap">{tooltop('money','Debt race','Put in your card balance and see what the minimum payment really costs next to a payment you choose.')}<div class="calc"><form id="debt"><label>Card balance<span class="fld">$<input name="balance" id="balance" inputmode="decimal" value="5,000"></span></label><label>Interest rate (APR)<span class="fld"><input name="apr" id="apr" inputmode="decimal" value="22.36">%</span></label><label>What you could pay each month<span class="fld">$<input name="pay" id="pay" inputmode="decimal" value="200"></span></label></form><div class="out"><h2 id="res" aria-live="polite"></h2>{BARS}<small>The starting rate, 22.36%, is the average for cards that charge interest, from the <a href="https://www.federalreserve.gov/releases/g19/current/">Federal Reserve (Q3 2026)</a>. We assume a minimum of 1% of the balance plus interest, at least $35, no new purchases and no fees. Your card can work differently. This is an estimate, not financial advice.</small></div></div></section>
<section class="sec wrap doc2"><h2>Why the minimum takes so long</h2><p>Most of a minimum payment goes to interest, so the balance barely moves. As the balance drops, the minimum drops too, and that stretches the debt out even more. A fixed payment does the opposite: every month a bigger piece of it goes to what you actually borrowed.</p><h2>How to pick your number</h2><ul><li>Find the payment on your last statement. Type it in as your fixed amount, even if next month’s minimum is lower.</li><li>Add whatever you can keep up every month. A steady $20 more beats one big payment you can’t repeat.</li><li>If the tool says “never paid off,” that payment doesn’t cover the interest. Go higher, or call the card company and ask about a hardship plan.</li></ul><p>Something on the bill looks wrong? <a href="/money/letters/#card-charge">Dispute it in writing</a>.</p></section>
<section class="sec wrap"><div class="h"><h2>See it as a race</h2></div><div class="reel grid">{vid(VIDS[4])}</div></section></main>'''
def t_prompts(): return f'''<main class="ai"><section class="sec wrap">{tooltop('ai','7 prompts for your bills','Fill in the blanks, copy, and paste into any AI chatbot. Before you paste a bill, <a href="/rules/what-not-to-paste/">cover these details</a>.')}{tcards(PROMPTS,'Copy prompt')}</section></main>'''
def t_say(): return f'''<main class="work"><section class="sec wrap">{tooltop('work','What to say at work','Twelve awkward moments and a calm answer for each one. Change the blanks to fit you.')}{tcards(SAY,'Copy answer')}</section></main>'''
def t_letters():
    data=json.dumps([dict(id=l[0],t=l[2],f=[list(x) for x in l[4]],b=l[5],n=l[6],s=l[7]) for l in LET],ensure_ascii=False).replace('<','\\u003c')
    pick=''.join(f'<a href="#{l[0]}" data-l="{l[0]}"><b>{l[2]}</b><span>{l[3]}</span></a>' for l in LET)
    return f'''<main class="money"><section class="sec wrap">{tooltop('money','Ready-to-send letters','Pick what happened, fill in the blanks, then print it or copy it. Nothing you type leaves this page.')}<div class="lets" id="lets"><nav class="lpick" aria-label="Choose a letter">{pick}</nav><div class="lwork"><form id="lform"></form><div><div class="paper" id="paper" aria-live="off"></div><div class="act"><button class="btn" type="button" id="lprint">Print or save as PDF</button><button class="btn line" type="button" id="lcopy">Copy the letter</button></div><div class="lnote" id="lnote"></div></div></div></div><noscript><p>This tool needs JavaScript to fill in the letters.</p></noscript><script type="application/json" id="letters-data">{data}</script></section>
<section class="sec wrap doc2"><h2>Before you send anything</h2><ul><li><b>Keep a copy.</b> Take a photo of the signed letter and the envelope.</li><li><b>Get proof it arrived.</b> The FTC suggests certified mail with a return receipt for debt and billing letters.</li><li><b>Watch the dates.</b> A debt dispute has a 30-day window. A card dispute has 60 days from the first bill with the mistake.</li></ul><p class="nfa"><b>General information, not legal advice.</b> These are plain letters based on federal rules we link to. State rules can add more protection. If you’re being sued, talk with a lawyer.</p></section>{mail('money')}</main>'''
def p_rules():
    data=json.dumps([dict(c=r[0],u=f'/rules/{r[1]}/',q=r[2],x=re.sub('<[^>]+>',' ',r[3]+' '+r[4]+' '+r[5])) for r in R],ensure_ascii=False).replace('<','\\u003c')
    return '<main><section class="sec wrap"><div class="h"><h1 class="big">The rules</h1><p>'+str(len(R))+f' plain answers for the moments when something feels off. Each one links to its source.</p></div><form class="find" role="search"><label for="q">What happened to you?</label><input id="q" type="search" autocomplete="off" placeholder="Try “debt collector” or “flight”"><ul class="hits" id="hits" aria-live="polite"></ul></form><script type="application/json" id="rules-data">{data}</script>'+''.join(f'<div class="{k}"><h2 class="grp">{CH[k]["n"][7:]}</h2>{rlist([r for r in R if r[0]==k])}</div>' for k in CH)+'</section></main>'
def p_videos(): return '<main><section class="sec wrap"><div class="h"><h1 class="big">Videos</h1><p>Short stories with a real rule inside. The people are made up. The rules aren’t.</p></div><div class="reel grid">'+''.join(vid(v,'h2') for v in VIDS)+'</div></section></main>'
TOOLS=[('money','letters','Ready-to-send letters','Seven letters for debt collectors, card charges, canceled flights and lost cards. Fill in the blanks and print.','Write my letter'),('money','debt-race','Debt race','Your card balance, two ways to pay it. See the years and the interest side by side.','Run your numbers'),('ai','bill-prompts','7 prompts for your bills','Find fees, forgotten subscriptions and the fine print.','Get the prompts'),('work','what-to-say','What to say at work','Calm answers for twelve awkward moments, from salary questions to a coworker who reports you.','Get the answers')]
tcard=lambda t:f'<a class="tool {t[0]}" href="/{t[0]}/{t[1]}/"><h3>{t[2]}</h3><p>{t[3]}</p><span>{t[4]}</span></a>'
# Pages merged into another one: (old path, new path).
MOVED=[('money/free-credit-reports','rules/free-credit-reports')]
BIG={'gemini-live-camera':('Free','camera and screen sharing'),'miss-klarna-payment':('$7','Klarna’s top late fee'),'unused-vacation-days':('3 states','ban “use it or lose it”'),'nano-banana-3':('1 thing','changed, the rest kept'),'free-google-ai-tools':('3 free','Google AI tools'),'christmas-week-prompts':('3','prompts to copy'),'401k-limit-2027':('$25,500','the 2027 limit'),'gift-card-rules':('5 years','before the money can expire'),'fake-job-offers':('5 signs','the job is fake'),'free-certifications':('4 free','certifications'),'resume-words':('Delete','these 5 phrases')}
def tile(sl): return f'<div class="tile" aria-hidden="true">{BIG[sl][0]}<span>{BIG[sl][1]}</span></div>'
def acard(a,eager=False):
    k,sl,t,d,alt,_=a
    return f'<a class="art {k}" href="/{k}/{sl}/">{tile(sl)}<div><h3>{t}</h3><p>{d}</p></div></a>'
def arts(L,cls='',top=0): return f'<div class="arts {cls}">'+''.join(acard(a,i<top) for i,a in enumerate(L))+'</div>'
def article(a):
    k,sl,t,d,alt,b=a; c=CH[k]; more=[x for x in A if x[0]==k and x[1]!=sl][:2]
    mins=max(1,round(len(re.sub('<[^>]+>',' ',b).split())/220))
    nfa='<p class="nfa"><b>Not financial advice.</b> This is general information for education only.</p>' if k=='money' else ''
    vid=f'<p><a class="btn ghost" href="{VIDEO[sl]}">Watch the video on {"YouTube" if "youtube.com" in VIDEO[sl] else "TikTok"}</a></p>' if sl in VIDEO else ''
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
tart=lambda k,alt:f'<img src="/img/tools/{k}.webp?v={hashlib.md5((HERE.parent/f"img/tools/{k}.webp").read_bytes()).hexdigest()[:8]}" width="1200" height="760" alt="{alt}">'
def p_pick():
    def card(k,n,think,does,ex,free,catch,btn,im,alt): return f'<section class="vs {k}" id="{k}">{tart(im,alt)}<div><h2>{n}</h2><p class="think">{think}</p><p>{does}</p><dl><div><dt>Example</dt><dd>{ex}</dd></div><div><dt>Free plan</dt><dd>{free}</dd></div><div><dt>The catch</dt><dd>{catch}</dd></div></dl>{go("systeme" if k=="sio" else "kit",btn)}</div></section>'
    return f'''<main class="work vsp"><header class="vsh"><div class="wrap"><h1>Kit or systeme.io?</h1><p>One sends your emails. The other sells your course. Here’s each one in plain words, so you can pick in two minutes.</p><div class="pickq" role="group" aria-label="What do you want to do?"><b>What do you want to do?</b><button type="button" data-pk="kit" aria-pressed="false">Send a newsletter</button><button type="button" data-pk="sio" aria-pressed="false">Sell a course or a guide</button><button type="button" data-pk="no" aria-pressed="false">I don’t know yet</button></div><p id="pkr" class="pkr" aria-live="polite"></p></div></header>
<div class="wrap vsw">{card('kit','Kit','Kit is a mailing list.','People leave their email on your page. You write one message, and Kit sends it to all of them.','Sam writes one tip a week for truck drivers. 300 drivers get it every Friday.','Up to 10,000 people. Send as many emails as you want. No card needed.','You press send yourself. Emails that go out on their own, like a 5-day welcome series, need the paid plan.','Start free with Kit','kit','Cartoon: Sam sends one letter, and Kyle, Dana and Leo each get a copy')}
{card('sio','systeme.io','systeme.io is a small online shop.','You build the sales page, take the payment, and your customer gets the course. It sends emails too.','Dana sells a $15 baking course. The page, the payment and the videos are all in one place.','Up to 2,000 people, 3 sales pages with their checkout steps, and 1 course. No card needed.','There’s more to learn at the start. The free plan includes one automatic rule and one email series.','Start free with systeme.io','shop','Cartoon: Dana sells her $15 course from a stand, and Sam pays')}<div class="vsd">{DIS}</div></div>
<section class="sec wrap"><div class="h"><h2>The numbers</h2><p>Checked on both pricing pages, December 25, 2026.</p></div><table class="vst"><thead><tr><th></th><th>Kit</th><th>systeme.io</th></tr></thead><tbody><tr><th>Best for</th><td>A newsletter</td><td>A course or a digital product</td></tr><tr><th>People on the free plan</th><td>10,000</td><td>2,000</td></tr><tr><th>Emails</th><td>No limit</td><td>No limit</td></tr><tr><th>If you sell something for $15</th><td>Kit keeps about 83¢</td><td>systeme.io keeps $0. Stripe or PayPal still takes a fee.</td></tr><tr><th>First paid plan</th><td>From $33 a month, for 1,000 people</td><td>$17 a month, for 5,000 people</td></tr></tbody></table></section>
<section class="how"><div class="wrap"><h2>Your first 30 minutes</h2><div><div><h3>With Kit</h3><ol><li>Open a free account.</li><li>Make one page: “Leave your email, get one tip a week.”</li><li>Put the link in your bio.</li><li>Write your first email and send it.</li></ol>{go('kit','Start free with Kit')}</div><div><h3>With systeme.io</h3><ol><li>Open a free account.</li><li>Pick one small thing to sell or give away.</li><li>Choose a ready-made page and change the words.</li><li>Buy it yourself once, to see what a customer sees.</li></ol>{go('systeme','Start free with systeme.io')}</div></div></div></section>
<section class="sec wrap doc2"><h2>Quick questions</h2><h3>Do I need a website?</h3><p>No. Both give you a page with its own link.</p><h3>Will Kit charge me after the trial?</h3><p>No. New accounts try the paid plan for 14 days, without a card. After that you’re on the free plan, unless you choose to pay.</p><h3>Can I change my mind later?</h3><p>Yes. Both let you download your list and take it with you. You’d build your pages again.</p><h3>Can I get paid in my country?</h3><p>Check before you build. Look for your country in the payment settings of the one you pick.</p><h3>Do you use them?</h3><p>We run our own newsletters on Kit. We haven’t run a business on systeme.io, so that side comes from its own pricing page. Neither one can promise you customers.</p><p class="chk">Sources: <a href="https://kit.com/pricing">Kit pricing</a>, <a href="https://systeme.io/pricing">systeme.io pricing</a></p></section></main>'''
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
# All three accounts were approved by Kit on Dec 25, 2026.
# Kit's rule for the Money list: education only. No loan, refinance or insurance offers in those emails.
import os as _o
KIT={'ai':'https://app.kit.com/forms/10372291/subscriptions','money':'https://app.kit.com/forms/10372339/subscriptions','work':'https://app.kit.com/forms/10380357/subscriptions'}
MAIL={'ai':('One AI tip a week','A free tool to try or a scam to spot, with the source. It takes two minutes to read.'),
'money':('One money rule a week','The rule, what to say, and the source. It takes two minutes to read. Not financial advice.'),
'work':('One work tip a week','A step for your job search or an offer to avoid, with the source. It takes two minutes to read.')}
OPT='Free. We’ll email you a link to confirm. Unsubscribe anytime. <a href="/privacy/">Privacy policy</a>'
open_=lambda k:PREVIEW or SHOW or bool(KIT[k])
def mail(k,up=False):
    '''Sign-up band. Shown only once the channel's Kit form URL is set: no "coming soon" on the site.'''
    if not open_(k): return ''
    to='data-preview' if PREVIEW or not KIT[k] else f'action="{KIT[k]}" method="post"'
    h,d=MAIL[k]
    return f'<section class="mail {"up" if up else k}" id="newsletter"><div class="wrap"><div><h2>{h}</h2><p>{d}</p></div><form {to}><input name="email_address" type="email" autocomplete="email" placeholder="you@example.com" aria-label="Your email" required><button class="btn" type="submit">Send it to me</button><small role="status">{OPT}</small></form></div></section>'
def mail_home():
    '''Home sign-up: the reader picks one list. Only lists whose Kit form is on are offered.'''
    L=[k for k in CH if open_(k)]
    if not L: return ''
    say={'ai':'AI','money':'Money','work':'Work'}
    hh,hd=MAIL[L[0]] if len(L)<2 else ('One email a week','Pick your topic. You get one useful rule or tip, with the source. It takes two minutes to read.')
    to=f'action="{KIT[L[0]]}" method="post"' if KIT[L[0]] else 'data-preview'
    pick='' if len(L)<2 else '<fieldset><legend>Which one do you want?</legend>'+''.join(f'<label class="{k}"><input type="radio" name="list" data-to="{KIT[k]}" value="{k}"{" checked" if i==0 else ""}><span>{say[k]}</span></label>' for i,k in enumerate(L))+'</fieldset>'
    return f'<section class="mail home" id="newsletter"><div class="wrap"><div><h2>{hh}</h2><p>{hd}</p></div><form {to}>{pick}<input name="email_address" type="email" autocomplete="email" placeholder="you@example.com" aria-label="Your email" required><button class="btn" type="submit">Send it to me</button><small role="status">{OPT}</small></form></div></section>'
def links(k):
    o=[]
    for p in('TikTok','Instagram','YouTube'):
        u=LINKS[k,p]
        if u or PREVIEW: o.append(f'<a href="{u or "#todo"}">{p}</a>')
    return f'<div class="links">{"".join(o)}</div>' if o else ''
def nav(cur):
    top=cur.split('/')[0];ck=top if top in CH else cur.split('/')[1] if top=='evidence' else {c['slug']:k for k,c in CASES.items()}.get(cur.split('/')[-1],'') if top=='case' else ''
    L=[('ai','AI'),('money','Money'),('work','Work'),('tools/kit-or-systeme','Tools')]+([('book','Book')] if book_on() else [])
    return f'<nav aria-label="Main"><div class="wrap">{BR.replace('class="brand"',f'class="brand {ck}"') if ck else BR}<ul>'+''.join(f'<li class="{"bk" if k=="book" else k if k in CH else ""}"><a href="/{k}/"{" aria-current=page" if k.split("/")[0]==top else ""}>{t}</a></li>' for k,t in L)+'</ul></div></nav>'
FOOT='''<footer><div class="wrap"><div class="f"><a href="/ai/">AI</a><a href="/money/">Money</a><a href="/work/">Work</a><a href="/tools/kit-or-systeme/">Kit or systeme.io?</a><a href="/rules/">Rules</a><a href="/videos/">Videos</a><a href="/articles/">Articles</a><a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="mailto:hello@virudo.com">hello@virudo.com</a></div>FOOTAFF<small>General information for people in the United States. Not legal, financial or career advice. © 2026 Virudo Digital Media, founded by Abdelilah Ajhir.</small></div></footer>'''
def foot(k):
    a=''
    f=FOOT.replace('FOOTAFF',a)
    return f.replace('<a href="/videos/">Videos</a>','<a href="/videos/">Videos</a><a href="/cases/">The Bay 9 cases</a>') if SERIES else f
sky=lambda k:''
HERO=[('The boss wants me to stay late',SAY[1][1],'/work/what-to-say/','More lines for work'),('A debt collector called my job','debt-collector-boss'),('The airline canceled my flight','airline-canceled-flight'),('That charge isn’t mine','stolen-credit-card'),('It sounds like my son','voice-clone-call'),('My new job sent me a check','job-sent-me-a-check'),('They want my salary number',SAY[0][1],'/work/what-to-say/','More lines for work')]
def hero():
    H='h2' if SERIES else 'h1'
    by={r[1]:r for r in R};L=[]
    for h in HERO:
        L.append((h[0],h[1],h[2],h[3]) if len(h)>2 else (h[0],by[h[1]][6],f'/rules/{h[1]}/','See the rule and the source'))
    chips=''.join(f'<button type="button" data-say="{esc(a)}" data-to="{u}" data-more="{m}" aria-pressed="{"true" if i==0 else "false"}">{q}</button>' for i,(q,a,u,m) in enumerate(L))
    f=L[0]
    return f'''<header class="hero"><div class="wrap"><div class="txt"><{H}>Know what to say.</{H}><p class="lead">What just happened? Tap it and get the line.</p><div class="chips" id="chips">{chips}</div></div>
<div class="scene"><div class="bub say" aria-live="polite"><q id="line">{f[1]}</q><div><button class="btn" type="button" data-copy>Copy</button><a id="more" href="{f[2]}">{f[3]}</a></div></div>{crew('talk',1000,789,'Cartoon: Sam, a warehouse worker, calmly answers an angry boss who is holding a report','fetchpriority="high"')}</div></div></header>'''
# Evidence files, one case per channel. The visitor signs up once and gets the whole PDF. Set each Kit form's "after confirming" address to /case/<slug>/.
CASES={
'work':dict(slug='bay-9',name='Who’s the rat?',q='Someone at Bay 9 is reporting everyone. One of them will lose his job.',h='Sam didn’t sleep on the job. We have the camera.',p='The video shows you the report. The case file shows you what’s wrong with it.',L=['21 exhibits: camera stills, door logs, texts and receipts','A hint on every page, so you can name the rat yourself','A work log and the words to use if someone reports you'],pdf='bay-9-complete-case-file',ans='bay-9-the-answer',n=26,alt='Cover of the case file “Who’s the rat?”, with Leo, Sam, the boss and Kyle'),
'money':dict(slug='leo',name='Where’s Leo’s money?',q='He paid $1,879 on his card. The debt went down $656. Somebody got the rest.',h='Leo paid $143. The debt moved $50.',p='The video shows you who came to the door. The money file shows you where every dollar went.',L=['21 exhibits: statements, receipts and one hidden envelope','Real math, at the average US card rate','A payoff table, a subscription sheet and two phone scripts'],pdf='leos-money-complete-file',ans='leos-money-the-answer',n=27,alt='Cover of the money file “Where’s Leo’s money?”, with Dana, Leo and The Bank holding roses'),
'ai':dict(slug='buddy',name='What did Buddy see?',q='The robot knows who asked for the reports. Nobody has asked him the right question.',h='Buddy does what you say. Not what you meant.',p='The video shows you what he heard. The robot file shows you everything he wrote down.',L=['21 exhibits: his chats, his logs and two secret orders','One habit on every page that works with most chatbots','Five prompts to copy and a list of what never to paste'],pdf='buddy-complete-file',ans='buddy-the-answer',n=27,alt='Cover of the robot file “What did Buddy see?”, with Kyle, Buddy the robot and the boss')}
CK=('work','money','ai')
cover=lambda k,extra='':f'<img src="/img/case/{k}.webp?v={hashlib.md5((HERE.parent/f"img/case/{k}.webp").read_bytes()).hexdigest()[:8]}" width="715" height="1105" alt="{CASES[k]["alt"]}" {extra}>'
def cform(k): return f'<form class="ratf" action="{KIT[k]}" method="post"><label for="ce-{k}">Where should we send it?</label><input id="ce-{k}" name="email_address" type="email" autocomplete="email" placeholder="you@example.com" required><button class="btn" type="submit">Send me the evidence</button><small>Free, {CASES[k]["n"]} pages. Open our email and tap the button to get the file. You’ll also get one {CH[k]["n"][7:] if k=="ai" else CH[k]["n"][7:].lower()} tip a week. Unsubscribe anytime. <a href="/privacy/">Privacy policy</a></small></form>'
def caseband(): return '' if not SERIES else f'<section class="cases" id="evidence"><div class="wrap"><div class="h"><h2>The evidence is free.</h2><p>Saw the video? Pick your case. You get every exhibit, and you try to solve it before Day 21.</p></div><div class="cg">'+''.join(f'<a class="{k}" href="/evidence/{k}/">{cover(k,chr(108)+"oading=lazy")}<b>{CASES[k]["name"]}</b><span>{CASES[k]["q"]}</span><i class="btn">Get the {dict(work="case",money="money",ai="robot")[k]} file</i></a>' for k in CK)+'</div></div></section>'
def casetop(k): return mail(k,True) if not SERIES else f'<section class="clue {k}"><div class="wrap"><div><h2>{CASES[k]["name"]}</h2><p>{CASES[k]["q"]} Get the whole file and solve it before Day 21.</p>{cform(k)}</div><a href="/evidence/{k}/">{cover(k)}</a></div></section>'
def ep(k,d,t,n,v): return f'<div class="ep"><div class="vid {k}"><div class="fr"><img src="/video/{v}.webp" width="540" height="960" alt="" loading="lazy"><button type="button" data-v="/video/{v}.mp4" aria-label="Play {CASES[k]["name"]} Day {d}: {t}"><i>{PLAY}</i></button></div></div><h3>Day {d}</h3><p>{t}. {n} seconds.</p></div>'
def p_cases(): return f'''<main><header class="cases"><div class="wrap"><div class="h"><h1>One warehouse. Three cases.</h1><p>Someone is sending reports at 3 a.m. Follow it from work, from Leo’s wallet or from the robot’s memory. 21 days, one episode a day.</p></div></div></header>'''+''.join(f'<section class="sec wrap cs {k}"><div class="csl">{cover(k,chr(108)+"oading=lazy")}</div><div><h2>{CASES[k]["name"]}</h2><p>{CASES[k]["q"]}</p><p class="act"><a class="btn" href="/evidence/{k}/">Get the evidence, free</a></p></div><div class="eps">{"".join(ep(k,*e) for e in EPS[k])}</div></section>' for k in CK)+'''<section class="sec wrap doc2"><h2>What’s real and what isn’t</h2><p>Sam, Kyle, Leo, Dana, Buddy, the boss and The Bank are made up, and so is Bay 9. The rules and the math aren’t. Not legal or financial advice.</p></section></main>'''
def p_clue(k):
    c=CASES[k]
    return f'''<main class="{k}"><section class="clue {k}"><div class="wrap"><div><h1>{c["h"]}</h1><p>{c["p"]}</p>{cform(k)}<ul>{"".join(f"<li>{x}</li>" for x in c["L"])}</ul></div>{cover(k,'fetchpriority="high"')}</div></section></main>'''
def p_case(k):
    c=CASES[k];o=[x for x in CK if x!=k]
    return f'''<main class="{k}"><section class="clue {k}"><div class="wrap"><div><h1>You’re in. Here’s your file.</h1><p>Go in order, one exhibit a day. The answer is locked until we say the 8 numbers in the Day 21 video.</p><div class="files"><a class="btn" href="/case/{c["slug"]}/{c["pdf"]}.pdf" download>Download the evidence (PDF, {c["n"]} pages)</a><a class="btn ghost" href="/case/{c["slug"]}/{c["ans"]}.pdf" download>Download the locked answer</a></div><p>The same story has two more sides: <a href="/evidence/{o[0]}/">{CASES[o[0]]["name"]}</a> and <a href="/evidence/{o[1]}/">{CASES[o[1]]["name"]}</a></p></div>{cover(k)}</div></section></main>'''
# The opening scene. Two pictures of the same moment, lit and dark; app.js moves a flashlight over the dark one and the cord turns the light on.
SUS=[('sam','Sam','The first report is about him. It says he slept for three hours.','“What? I was unloading trucks!”'),('leo','Leo','Sam’s best friend. He knew who did it before anyone asked.','“It was Kyle. It’s always Kyle.”'),('boss','The boss','He reads every report. He never asks who wrote it.','“One of you gets fired.”'),('kyle','Kyle','He films everyone. His badge opened the door at 2:47 a.m.','“I haven’t even sent mine yet!”')]
def night():
    im=lambda n,x='':f'<picture class="{n}"><source media="(max-width:820px)" srcset="{ver("scene/bay9-m-"+n)}" width="860" height="1513"><img src="{ver("scene/bay9-d-"+n)}" width="1920" height="1080" alt="" {x}></picture>'
    return f'''<header class="bay" id="bay"><div class="set" aria-hidden="true">{im('dark','fetchpriority="high"')}{im('lit')}</div>
<button class="cord" type="button" id="cord" aria-label="Pull the cord to turn on the light" tabindex="-1"><i></i></button>
<div class="wrap"><div class="tell"><h1>Who sent the report?</h1><p>It’s 3 a.m. at Bay 9. The printer starts by itself. Follow our 21‑day cartoon about AI, money and work, and solve it with free evidence.</p></div>
<div class="desk"><button class="btn" type="button" id="light">Turn on the light</button><div class="ask" id="ask" hidden><p>Who do you suspect?</p><div class="who">{"".join(f'<button type="button" data-w="{a}" data-t="{esc(c)}" data-q="{esc(q)}" aria-pressed="false">{n}</button>' for a,n,c,q in SUS)}</div><div class="alibi" id="alibi" aria-live="polite" hidden><q></q><p></p><a class="btn" href="/evidence/work/">Get the evidence, free</a></div></div></div></div>
<noscript><style>.bay .lit{{-webkit-mask:none!important;mask:none!important}}.bay #light,.bay .cord{{display:none}}</style></noscript></header>'''
def home():
    by={r[1]:r for r in R};art={a[1]:a for a in A}
    def col(k,line,L): return f'<section class="col {k}"><h2><a href="/{k}/">{CH[k]["n"][7:]}</a></h2><p>{line}</p><div class="ct">{"".join(tcard(t) for t in TOOLS if t[0]==k)}</div><ul>'+''.join(f'<li><a href="{u}">{x}</a></li>' for u,x in L)+f'</ul><a class="btn" href="/{k}/">Everything on {CH[k]["n"][7:]}</a></section>'
    q=lambda s:(f'/rules/{s}/',by[s][2]); z=lambda s:(f'/{art[s][0]}/{s}/',art[s][2])
    return f'''<main>{night()+caseband()+hero() if SERIES else hero()}
<div class="trio">{col('ai','Free tools that work, and tricks to watch for.',[z('free-google-ai-tools'),q('voice-clone-call'),q('what-not-to-paste')])}{col('money','Debt, cards, refunds and what companies owe you.',[q('stolen-credit-card'),q('debt-collector-boss'),q('airline-canceled-flight')])}{col('work','Your pay, your next job and the offers to avoid.',[z('free-certifications'),q('talk-about-pay'),z('fake-job-offers')])}</div>
{'' if SERIES else mail_home()}<section class="show"><div class="wrap"><div class="h"><h2>Watch it happen</h2><a href="/videos/">All videos</a></div><div class="reel" tabindex="0" aria-label="Videos">{"".join(vid(v) for v in VIDS)}</div></div></section>
<section class="sec trust"><div class="wrap"><div><h2>Who’s behind this</h2><p>Virudo is founded and run by Abdelilah Ajhir. We make short videos, free tools and plain answers for people in the United States.</p><p><a href="/about/">More about Virudo</a></p></div><ul><li><b>We link the source.</b>The agency or company page, on every rule.</li><li><b>We tell you how we earn.</b>Partner links are marked, and we list the downsides too.</li><li><b>We don’t make things up.</b>The people in our video stories are fictional. The rules are real. We don’t promise income.</li></ul></div></section></main>'''
def chan(k):
    c=CH[k]; nf='<p class="nf">Not financial advice. We explain how things work. We don’t tell you what to buy or sell.</p>' if k=='money' else ''
    tl=[t for t in TOOLS if t[0]==k]
    return f'''<main class="{k}"><header class="top"><div class="wrap"><h1>{c["n"][7:]}</h1><p>{c["what"]}</p>{links(k)}{nf}</div></header>{casetop(k)}
<section class="sec wrap"><div class="h"><h2>Free tools</h2><p>No sign-up. What you type stays in your browser.</p></div><div class="tools n{len(tl)}">{"".join(tcard(t) for t in tl)}</div></section>
<section class="sec wrap"><div class="h"><h2>{c["n"][7:]} rules</h2><a href="/rules/">See every rule</a></div>{rlist([r for r in R if r[0]==k])}</section>
<section class="sec wrap"><div class="h"><h2>Videos</h2></div><div class="reel grid">{"".join(vid(v) for v in VIDS if v[1]==k)}</div></section>
<section class="sec wrap"><div class="h"><h2>Articles</h2></div>{arts([a for a in A if a[0]==k])}</section></main>'''
ABOUT='''<h1>About Virudo</h1>
<p>Virudo Digital Media makes short videos, plain answers and free tools about three things that shape everyday life: AI, money and work. We write in plain English for people in the United States who want the useful part without the hype.</p>
<h2>What we publish</h2><ul><li><a href="/ai/">Virudo AI</a> covers AI tools, how to use them and how to spot AI scams.</li><li><a href="/money/">Virudo Money</a> explains money rules, numbers and news. Not financial advice.</li><li><a href="/work/">Virudo Work</a> covers job search, skills and remote work.</li></ul>
<h2>How we work</h2><p>We check tools, prices, jobs and news before we post, and we show where our numbers come from. We don’t invent people, results or testimonials, and we don’t promise income.</p>
<h2>Who runs it</h2><p>Virudo Digital Media was founded and is run by Abdelilah Ajhir.</p>
<h2>How we make money</h2><p>We earn a commission when you sign up for some tools through our links. Those links are marked, and it costs you nothing extra. We list what we don’t like about a tool too, and no company gets to approve what we write.</p>
<h2>Found a mistake?</h2><p>Email <a href="mailto:hello@virudo.com">hello@virudo.com</a> with a link to the video or page.</p>'''
PRIV='''<h1>Privacy Policy</h1><p>Last updated December 26, 2026</p>
<p>This policy explains what information Virudo Digital Media (“Virudo,” “we”) collects when you use virudo.com or subscribe to our newsletters.</p>
<h2>What we collect</h2><ul><li><b>Your email address</b>, when you sign up for a newsletter.</li><li><b>Newsletter activity</b>, such as whether an email was opened or a link was clicked.</li><li><b>Messages</b> you send to our email address.</li><li><b>Nothing from our tools.</b> What you type into the letters, the debt race and the prompts stays in your browser and isn’t sent to us.</li><li><b>Basic technical data</b>, such as your IP address and browser type, which our hosting provider processes to deliver and protect the site.</li></ul>
<p>We don’t run ads on this site, and we don’t add our own analytics or advertising cookies.</p>
<h2>How we use it</h2><p>We use your email address to send the newsletters you chose, and activity data to improve them. We use messages to reply to you. We don’t sell your personal information.</p>
<h2>Services we use</h2><ul><li><b>Kit</b> stores our subscriber lists and sends our newsletters. See <a href="https://kit.com/privacy">Kit’s privacy policy</a>.</li><li><b>Cloudflare</b> hosts this site. See <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare’s privacy policy</a>.</li></ul>
<p>When you follow a partner link, you leave virudo.com. That company’s own privacy policy applies, and it may use cookies to record that you came from us.</p>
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
'money/letters':('Free letters: debt collectors, card charges, refunds | Virudo','Fill in the blanks and print a letter to dispute a debt, stop collector calls, challenge a card charge or get a flight refund. Free, no sign-up.'),
**({'cases':('The Bay 9 cases: three stories, 21 days | Virudo','Someone sends reports at 3 a.m. Follow the story from work, from Leo’s wallet or from the robot’s memory. The evidence is free.')} if SERIES else {}),
'money/debt-race':('Debt race: credit card payoff calculator | Virudo','Compare the minimum payment with a monthly amount you choose. See the time and interest side by side.'),
'ai/bill-prompts':('7 AI prompts for your bills | Virudo','Copy-and-paste prompts that find fees, forgotten subscriptions and the fine print.'),
'work/what-to-say':('What to say at work: 12 calm answers | Virudo','Word-for-word answers for salary questions, extra work, a coworker who reports you, asking for a raise and quitting.'),
**({'book':('Say This: 40 scripts for bills, bosses, banks and scammers','Word-for-word lines for 40 awkward moments, with what they’ll say back and your answer. PDF, $15. Read 7 scripts free.')} if book_on() else {}),**({'tools/kit-or-systeme':('Kit or systeme.io? Both explained in plain words | Virudo','Kit is a mailing list. systeme.io is a small online shop. What each one does, what’s free, the catch, and which one to pick.')} if aff_on() else {}),
'about':('About Virudo','Who runs Virudo Digital Media, what we publish about AI, money and work, and how we check facts before we post.'),
'privacy':('Privacy Policy | Virudo','What information Virudo collects and how we use it.'),
'terms':('Terms of Use | Virudo','The terms for using virudo.com and Virudo newsletters.')}
def bodies(): return {'':home(),**{k:chan(k) for k in CH},'articles':'<main><section class="sec wrap"><div class="h"><h1 class="big">Articles</h1><p>Short reads on AI, money and work, with the sources linked.</p></div>'+arts(A,'',3)+'</section></main>','rules':p_rules(),'videos':p_videos(),'money/debt-race':t_debt(),'money/letters':t_letters(),**({'cases':p_cases()} if SERIES else {}),'ai/bill-prompts':t_prompts(),'work/what-to-say':t_say(),**{f'rules/{r[1]}':rule(r) for r in R},**{f'{a[0]}/{a[1]}':article(a) for a in A},**({'book':p_book()} if book_on() else {}),**({'tools/kit-or-systeme':p_pick()} if aff_on() else {}),'about':doc(ABOUT),'privacy':doc(PRIV),'terms':doc(TERMS)}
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
        r=next(r for r in R if r[1]==k[6:]); g=[{'@type':'WebPage','@id':u,'url':u,'name':r[2],'description':r[4],'inLanguage':'en-US','lastReviewed':CHECKED,'dateModified':MOD,'isPartOf':{'@id':B+'#site'},'publisher':org,'citation':[x[1] for x in r[9]]},crumb([('The rule book',B+'rules/'),(r[2],u)])]
    elif k=='rules': g=[{'@type':'CollectionPage','@id':u,'url':u,'name':'The rule book','inLanguage':'en-US','mainEntity':{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'url':f'{B}rules/{r[1]}/','name':r[2]} for i,r in enumerate(R)]}},crumb([('The rule book',u)])]
    elif k.split('/')[-1] in [t[1] for t in TOOLS]:
        g=[{'@type':'WebApplication','@id':u,'url':u,'name':T[k][0].split(' | ')[0],'description':T[k][1],'applicationCategory':'UtilitiesApplication','operatingSystem':'Any','browserRequirements':'Requires JavaScript','isAccessibleForFree':True,'offers':{'@type':'Offer','price':'0','priceCurrency':'USD'},'inLanguage':'en-US','publisher':org},crumb([(CH[k.split('/')[0]]['n'],B+k.split('/')[0]+'/'),(T[k][0].split(' | ')[0],u)])]
    elif k=='tools/kit-or-systeme': g=[{'@type':'Article','headline':'Kit or systeme.io? Both explained in plain words','description':T[k][1],'image':[B+'og.png'],'datePublished':'2026-12-24','dateModified':MOD,'inLanguage':'en-US','mainEntityOfPage':u,'author':{'@type':'Organization','name':'Virudo Digital Media','url':B+'about/'},'publisher':org},crumb([('Kit or systeme.io',u)])]
    elif k=='cases': g=[{'@type':'VideoObject','name':f'{CASES[c]["name"]} Day {d}: {t}','description':CASES[c]["q"],'thumbnailUrl':[f'{B}video/{v}.webp'],'contentUrl':f'{B}video/{v}.mp4','uploadDate':MOD+'T00:00:00+00:00','duration':f'PT{n}S','publisher':org} for c in CK for d,t,n,v in EPS[c]]+[crumb([('The Bay 9 cases',u)])]
    elif k=='videos': g=[{'@type':'VideoObject','name':v[2],'description':v[2]+' A short story about a real rule. The people in it are made up.','thumbnailUrl':[f'{B}video/{v[0]}.webp'],'contentUrl':f'{B}video/{v[0]}.mp4','uploadDate':'2026-12-24T00:00:00+00:00','duration':f'PT{v[3]}S','publisher':org} for v in VIDS]+[crumb([('Videos',u)])]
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
<title>{t}</title><meta name="description" content="{d}">{extra or f'<link rel="canonical" href="{url}"><meta property="og:type" content="{"article" if k in ART else "website"}"><meta property="og:site_name" content="Virudo"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://virudo.com{ver(k.split("/")[1]) if k in ART else "/og.png?v=3"}"><meta property="og:locale" content="en_US"><meta name="robots" content="max-image-preview:large"><meta name="twitter:card" content="summary_large_image">'}
<meta name="theme-color" content="#ffffff"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/style.css?v={cssv}">{ld(k)}</head>
<body>
{sky(k)}
{nav(k)}
{b}
{foot(k)}
<script src="/app.js?v={jsv}" defer></script>
</body></html>
'''
O=HERE.parent
import shutil
for x in ('book','tools/kit-or-systeme','cases'):
    if x not in T: shutil.rmtree(O/x,ignore_errors=True)
(O/'style.css').write_text(css)
for k,b in bodies().items():
    p=O/k/'index.html'; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(page(k,b,*T[k]))
(O/'404.html').write_text(page('404',doc('<h1>Page not found</h1><p>That link doesn’t go anywhere. <a href="/">Go to the Virudo homepage</a>.</p>'),'Page not found | Virudo','Page not found','<meta name="robots" content="noindex">'))
(O/'thanks').mkdir(exist_ok=True)
(O/'thanks'/'index.html').write_text(page('thanks',doc('<h1>Check your inbox</h1><p>We just sent you an email. Open it and confirm your address to start getting the newsletter. If you don’t see it in a few minutes, look in your spam or promotions folder.</p><p class="act"><a class="btn ghost" href="/work/what-to-say/">See what to say at work while you wait</a></p>'),'Check your inbox | Virudo','Confirm your email to get the newsletter.','<meta name="robots" content="noindex">'))
for x in ('evidence','case'):
    if not SERIES: shutil.rmtree(O/x,ignore_errors=True)
for k,c in CASES.items() if SERIES else ():
    for u,b,t in ((f'evidence/{k}',p_clue(k),f'{c["name"]} Get the evidence | Virudo'),(f'case/{c["slug"]}',p_case(k),'Your file | Virudo')):
        (O/u).mkdir(parents=True,exist_ok=True);(O/u/'index.html').write_text(page(u,b,t,c['p'],'<meta name="robots" content="noindex">'))
# welcome page (Kit sends people here after they confirm)
(O/'welcome').mkdir(exist_ok=True)
cards=''.join(f'<a class="btn dark {k}" href="/case/{CASES[k]["slug"]}/">Open {dict(work="the Bay 9 case file",money="Leo’s money file",ai="Buddy’s robot file")[k]}</a>' for k in CK)
(O/'welcome'/'index.html').write_text(page('welcome',doc(f'<h1>You’re in</h1><p>Your address is confirmed. Pick the file you came for.</p><div class="files">{cards}</div><p>To keep our emails out of spam, add the address our confirmation email came from to your contacts.</p>'),'You’re in | Virudo','Your Virudo newsletter sign-up is confirmed.','<meta name="robots" content="noindex">'))
# old tool addresses keep working
for t in TOOLS: shutil.rmtree(O/'tools'/t[1],ignore_errors=True)
(O/'tools/index.html').unlink(missing_ok=True)
(O/'_redirects').write_text('/tools /tools/kit-or-systeme/ 302\n/tools/ /tools/kit-or-systeme/ 302\n'+''.join(f'/tools/{t[1]} /{t[0]}/{t[1]}/ 301\n/tools/{t[1]}/ /{t[0]}/{t[1]}/ 301\n' for t in TOOLS)+''.join(f'/{a} /{b}/ 301\n/{a}/ /{b}/ 301\n' for a,b in MOVED))
(O/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://virudo.com/sitemap.xml\n')
(O/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://virudo.com/{k+"/" if k else ""}</loc><lastmod>{PUB if k=='terms' else day(k.split('/')[1]) if k in ART else MOD}</lastmod></url>' for k in T)+'</urlset>\n')
(O/'7c1e4f0b9a2d4863b5f7e0c8d1a96324.txt').write_text('7c1e4f0b9a2d4863b5f7e0c8d1a96324')
(O/'_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: strict-origin-when-cross-origin\n\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n\n/video/*\n  Cache-Control: public, max-age=604800\n')
