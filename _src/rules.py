"""The rule book. (channel, slug, question, short title, answer, details HTML, what to say or None, video or None, related article or None, sources)
Every rule was checked against the linked source on 2026-12-24."""
CFPB1=('CFPB: Can debt collectors tell my employer about my debt?','https://www.consumerfinance.gov/ask-cfpb/can-debt-collectors-tell-other-people-like-family-friends-or-my-employer-about-my-debt-en-332')
CFPB2=('CFPB: When and how often can a debt collector call me?','https://www.consumerfinance.gov/ask-cfpb/how-often-can-a-debt-collector-call-me-en-2110/')
CARDS=('FTC: Lost or stolen credit, ATM, and debit cards','https://consumer.ftc.gov/articles/lost-or-stolen-credit-atm-and-debit-cards')
DOT=('US Department of Transportation: Refunds','https://www.transportation.gov/individuals/aviation-consumer-protection/refunds')
NL1=('NLRB: Your right to discuss wages','https://www.nlrb.gov/about-nlrb/rights-we-protect/your-rights/your-rights-to-discuss-wages')
NL2=('NLRB: Employee rights and who is covered','https://www.nlrb.gov/about-nlrb/rights-we-protect/your-rights/employee-rights')
JOB=('FTC: Job scams','https://consumer.ftc.gov/articles/job-scams')
R=[
('ai','voice-clone-call','Is that really my son on the phone?','A scary call from family','Don’t trust the voice alone. Hang up and call them back on a number you already know.',
'<p>A scammer can copy a voice with a short clip and a voice-cloning program. The clip can come from something your family member posted online.</p><h2>What to do</h2><ol><li>Hang up, even if the voice begs you not to.</li><li>Call the person on a number you know is theirs.</li><li>If they don’t pick up, try another family member or a friend.</li></ol><h2>Signs it’s a scam</h2><p>They want money by wire, crypto or gift cards, and they want it to stay secret.</p>',
'I’m hanging up and calling you back on your own number.','it-wasnt-him',None,[('FTC: Scammers use AI to enhance their family emergency schemes','https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes')]),
('ai','what-not-to-paste','What should I never paste into a chatbot?','What not to tell a chatbot','Passwords, card numbers and your Social Security number. The chatbot doesn’t need them to help you.',
'<p>New York’s consumer protection office warns against sharing these with AI chatbots:</p><ul><li>Social Security, driver’s license and passport numbers</li><li>Passwords and PINs</li><li>Credit card details</li><li>Health information</li></ul><h2>Before you paste a bill or letter</h2><p>Delete or cover the account number, your address and any ID number. The question still works without them.</p>',
None,'never-feed-this','ai/free-google-ai-tools',[('New York Department of State: Consumer alert on AI chatbots','https://dos.ny.gov/news/consumer-alert-nys-department-states-division-consumer-protection-cautions-against-sharing')]),
('money','debt-collector-boss','Can a debt collector tell my boss?','A collector called your job','Generally, no. A debt collector may not tell your employer that you owe a debt.',
'<p>A collector can contact your employer to ask how to reach you, such as your address or phone number. They can’t say they’re trying to collect a debt.</p><h2>Stop the calls at work</h2><p>If a collector knows you’re not allowed to take their calls at work, they can’t call you there. So tell them, and write down the date and time.</p><h2>If they already told someone</h2><p>Ask the person who took the call what was said. You can file a complaint with the CFPB at consumerfinance.gov or (855) 411-2372.</p>',
'I can’t take personal calls at work. Don’t call me here.','he-called-my-boss',None,[CFPB1,CFPB2]),
('money','debt-collector-hours','How late can a debt collector call?','Calls early or late','Generally not before 8 a.m. or after 9 p.m., and not at a time they know is inconvenient for you.',
'<p>Collectors also can’t call over and over to harass you. The rules point to two limits for each debt: more than seven calls in seven days, or a call within seven days after you already talked about it.</p><h2>What helps</h2><ul><li>Tell them which times and places don’t work for you.</li><li>Keep a list of calls with dates and times.</li><li>You can also ask a collector to stop contacting you. That stops the calls, not the debt.</li></ul>',
'Don’t call me before 8 a.m. or after 9 p.m. I’m writing down this call.','he-called-my-boss',None,[CFPB2]),
('money','free-credit-reports','Is my credit report really free?','Free credit reports','Yes. You can check all three every week, free, at AnnualCreditReport.com.',
'<p>Equifax, Experian and TransUnion made free weekly reports permanent. AnnualCreditReport.com is the only site authorized to fill orders for the free reports the law gives you.</p><h2>What to look for</h2><ul><li>Accounts you never opened</li><li>Wrong balances or late payments</li><li>Names or addresses that aren’t yours</li></ul>',
None,None,'money/free-credit-reports',[('FTC: Free credit reports','https://consumer.ftc.gov/articles/free-credit-reports')]),
('money','stolen-credit-card','Someone used my credit card. What do I owe?','Charges you didn’t make','Under federal law, $50 at most for unauthorized charges on a lost or stolen credit card.',
'<p>If you report the card missing before anyone uses it, you owe nothing for charges you didn’t authorize.</p><h2>What to do now</h2><ol><li>Call the number on your statement or in the bank’s app.</li><li>Say which charges aren’t yours.</li><li>Check your next statements for new ones.</li></ol>',
'I didn’t make this charge. I’m reporting unauthorized use.',None,None,[CARDS]),
('money','lost-debit-card','I lost my debit card. How fast do I need to act?','A lost debit card','Report it within 2 business days and the most you can lose is $50. Wait longer and it can be $500 or more.',
'<h2>The clock for a lost or stolen debit card</h2><ul><li><b>Before anyone uses it:</b> $0</li><li><b>Within 2 business days</b> after you learn it’s gone: up to $50</li><li><b>Later than that, but within 60 days</b> after your statement is sent: up to $500</li><li><b>After 60 days:</b> you can lose all the money taken from the account</li></ul><p>If only the card number was stolen and you still have the card, you aren’t responsible for those charges if you report them within 60 days after your statement is sent.</p>',
'My debit card is lost. Block it now and give me a case number.',None,None,[CARDS]),
('money','airline-canceled-flight','The airline canceled my flight. Do I get my money back?','A canceled flight','Yes, if you decide not to travel and don’t take the new flight, a credit or a voucher.',
'<p>It doesn’t matter why the airline canceled. The same goes for a big change, such as arriving 3 or more hours later on a domestic trip, or 6 or more on an international one.</p><h2>How fast</h2><p>If you paid by credit card, the refund is due within 7 business days.</p><h2>When you don’t get one</h2><p>If you take the new flight, or accept the credit, you’ve accepted the change.</p>',
'I’m not accepting the new flight. Refund my original payment.',None,None,[DOT]),
('money','cancel-flight-24-hours','I just booked the wrong flight. Can I cancel?','A booking mistake','Usually, yes. If you book with the airline at least 7 days before departure, it must give you 24 hours to cancel for a full refund or hold the price.',
'<p>Airlines can choose either one: a free cancellation within 24 hours of booking, or a 24-hour hold before you pay. Check which one yours offers.</p><h2>Watch out</h2><p>This rule doesn’t cover tickets bought through travel agents or online travel sites. Those have their own policies.</p>',
'I booked less than 24 hours ago. Cancel it and refund my card.',None,None,[DOT]),
('money','gift-card-expired','Did my old gift card expire?','An old gift card','Maybe not. The money must last at least five years from the day the card was bought or last loaded.',
'<p>The plastic can show an earlier date than the money. If it does, ask for a replacement card at no cost. Cards you got free as a promotion can follow different rules.</p>',
'The card is past its date, but the money isn’t. Please send me a replacement.',None,'money/gift-card-rules',[('CFPB: Giving or receiving gift cards','https://www.consumerfinance.gov/about-us/blog/giving-or-receiving-gift-cards-know-the-terms-and-avoid-surprises/')]),
('work','talk-about-pay','Can I be fired for talking about my pay?','Talking about pay','For most private-sector employees, no. It’s unlawful to punish you for discussing your pay with a coworker.',
'<p>The right comes from the National Labor Relations Act, and you have it with or without a union.</p><h2>Who isn’t covered</h2><p>Government workers, farm workers, independent contractors and most supervisors.</p><h2>If it happens to you</h2><p>Contact the National Labor Relations Board. A charge generally has to be filed within six months.</p>',
None,'i-told-her-my-pay',None,[NL1,NL2]),
('work','pay-secrecy-handbook','The handbook says pay is confidential. Is that legal?','A pay secrecy rule','A policy that specifically bans employees from discussing their wages is unlawful, even if you signed it.',
'<p>In one case the NLRB describes, a worker was fired over a handbook rule like this one. The rule was found unlawful, and the company agreed to change its handbook.</p><h2>What your employer can limit</h2><p>There can be rules on using company equipment, such as work email or chat. If you talk about pay, use your own phone and your own time.</p>',
'Can you show me which policy says that? I’d like a copy.','i-told-her-my-pay',None,[NL1,('NLRB: A St. Louis wage discussion case','https://nlrb.gov/rights-we-protect/protected-concerted-activity/st-louis-missouri')]),
('work','job-sent-me-a-check','My new job sent me a check. Is it real?','A check before day one','If they ask you to send part of it back, it’s a scam. The check is fake.',
'<p>The money can show up in your account within days, because banks have to make funds available quickly. When the check bounces, the bank takes the money back, and what you sent is gone.</p><h2>What to do</h2><ol><li>Don’t deposit it. If you did, call your bank and say you think it’s fake.</li><li>Don’t send anything to anyone.</li><li>Report it at ReportFraud.ftc.gov.</li></ol>',
'I don’t send money to an employer. Please stop contacting me.','real-jobs-only','work/fake-job-offers',[('FTC: Fake recruiter texts','https://consumer.ftc.gov/node/331470'),JOB]),
('work','paid-to-like-videos','Can I really get paid to like videos?','Easy money for likes','No. The FTC says no honest company will pay you to like or rate things online.',
'<p>It’s called a task scam. An app shows your “earnings” growing. Then you have to deposit your own money to keep going or to cash out. The earnings were never real.</p><h2>How it starts</h2><p>Usually with a surprise text or WhatsApp message about easy online work.</p>',
None,'real-jobs-only','work/fake-job-offers',[('FTC: Task scams','https://consumer.ftc.gov/node/86820')]),
('work','pay-to-get-hired','Should I pay for training before I start?','Paying to get hired','No. Honest employers don’t charge you to get a job.',
'<p>It can look like a fee for training, equipment, a background check or a certificate. A real employer pays you, not the other way around.</p><h2>Check the job first</h2><ul><li>Find the opening on the company’s own website.</li><li>Search the company name with the word “scam.”</li><li>Talk it over with someone you trust.</li></ul>',
'I don’t pay to start a job. I’ll check this with the company directly.','real-jobs-only','work/fake-job-offers',[JOB]),
]
VIDS=[('it-wasnt-him','ai','Her son called. It wasn’t him.',18),('he-called-my-boss','money','He called my boss about my debt.',23),('real-jobs-only','work','Real jobs only.',28),('never-feed-this','ai','Never feed this to AI.',24),('same-debt','money','Same $5,000 debt. Two ways to pay.',29),('i-told-her-my-pay','work','I told her my pay. He fired me.',23)]
PROMPTS=[('Find the fees','Here is my {phone or internet} bill. List every fee, explain each one in plain English, and tell me which ones I can ask to remove.'),
('Hunt for subscriptions','Here are my charges from the last 3 months. Find every repeating charge, add up the yearly cost, and flag the ones I should question.'),
('Read the fine print','Read this contract. Show me anything that auto-renews, every fee for leaving early, and the exact deadline to cancel.'),
('Ask for a lower bill','Write a short, friendly message asking {company} to lower my bill. I have been a customer for {number} years. Under 80 words.'),
('Slow down a purchase','I want to buy {item} for {price}. Ask me 5 questions, then argue against it.'),
('Plan cheap dinners','I have {ingredients} at home and ${amount} to spend. Plan 5 dinners with one shopping list.'),
('Check the answer','What did you assume? What could be wrong? What should I verify myself?')]
SAY=[('They ask for your salary number first','I’d like to learn more about the role first. What range have you budgeted?','They name a number before you do.'),
('Your boss asks you to stay late again','I can’t tonight. I’ll start on it first thing tomorrow. Does that work?','A clear no, plus a real plan.'),
('You get one more project','Happy to. Here’s what’s on my plate. Which one should I move down?','Now your boss picks the priority.'),
('You don’t know the answer','Good question. Let me check and get back to you by {time}.','Then do it.'),
('Someone takes credit for your idea','Glad it landed. When I put it together, I also planned {the next step}.','Calm, polite, and everyone heard it.'),
('You want a raise','My role has grown. This year I did {result 1}, {result 2} and {result 3}. Can we talk about my pay?','Bring three results with numbers.')]
