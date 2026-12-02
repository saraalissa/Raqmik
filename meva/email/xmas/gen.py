C='https://cdn.shopify.com/s/files/1/0707/4244/2043/files/'
OP='https://trymeva.co/pages/christmas-3-for-2?utm_source=email&utm_medium={m}&utm_campaign={c}'
CSS="""body{margin:0;background:#F8EFE6;font-family:'Inter Tight',Arial,sans-serif;color:#3d0f27}
.w{width:600px;max-width:100%;margin:0 auto;background:#fff}
.top{background:#3d0f27;color:#F8EFE6;text-align:center;padding:22px 0;font-size:30px;font-weight:800;letter-spacing:.5px}
.ribbon{background:#8e2a5a;color:#fff;text-align:center;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:9px 12px}
.ribbon b{color:#ffd84d}
.hero{background:#f4c9b4;padding:30px 40px 0;text-align:center}
.hero h1{font-size:38px;line-height:1.06;margin:0 0 10px;font-weight:800}
.hero p{font-size:17px;margin:0 0 20px}
.hero img{width:100%;display:block;border-radius:14px 14px 0 0}
.b{padding:30px 40px;font-size:16.5px;line-height:1.6}
.b p{margin:0 0 14px}
.offer{background:#3d0f27;color:#F8EFE6;border-radius:14px;padding:18px 20px;margin:20px 0;text-align:center}
.offer b{display:block;color:#ffd84d;font-size:24px;line-height:1.15;margin-bottom:4px}
.offer span{font-size:14px}
.stat{display:flex;gap:10px;margin:18px 0}
.stat div{flex:1;background:#F8EFE6;border-radius:12px;padding:14px 8px;text-align:center}
.stat b{display:block;font-size:28px;color:#8e2a5a}
.stat span{font-size:12.5px}
.g{border-left:4px solid #8e2a5a;padding:8px 14px;margin:18px 0;font-weight:700}
.cta{display:block;width:fit-content;margin:24px auto 6px;background:#8e2a5a;color:#fff!important;text-decoration:none;font-weight:800;padding:16px 34px;border-radius:999px;font-size:17px}
.sig{font-weight:800;font-size:18px;margin-top:22px}
.sig small{display:block;font-weight:600;font-size:14px;color:#8e2a5a}
.f{background:#F8EFE6;color:#8e2a5a;font-size:12px;text-align:center;padding:18px 40px;line-height:1.5}"""
FOOT='<div class="f">Mëva · info@trymeva.co<br>Food supplements should not replace a varied, balanced diet and healthy lifestyle.<br>[Shopify unsubscribe link]</div>'
def page(subj,prev,body):
    return f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{subj}</title><style>{CSS}</style></head><body><!-- Subject: {subj} | Preview: {prev} --><div class="w"><div class="top">mëva</div>{body}{FOOT}</div></body></html>'
HI='<p>Hi {{ customer.first_name | default: "there" }},</p>'
OFFER='<div class="offer"><b>Buy 2 jars, get the 3rd free</b><span>3 jars £49.98 · about 56p a day · free UK delivery · until Wed 24 Dec</span></div>'
E={}
E['0-welcome']=('You\'re in. Welcome to the No Drama Club.','What Mëva is, in one breath, and this month\'s offer.',
 f'<div class="hero"><h1>You\'re in.</h1><p>Welcome to the No Drama Club.</p><img src="{C}m9-hero.jpg?width=1040" alt="A jar of Mëva by a cup of tea"></div><div class="b">{HI}'
 '<p>What Mëva is, in one breath: <b>two berry gummies a day, 180mg magnesium, printed on the front of the jar.</b> Magnesium contributes to the reduction of tiredness and fatigue.</p>'
 f'{OFFER}'
 '<p class="g">Finish your first jar. Not for you? We\'ll refund it.</p><p style="font-size:13px;color:#8e2a5a">Claim within 45 days of delivery. First order, one per household. Full terms: trymeva.co/pages/refunds</p>'
 '<p>Hit reply any time. A real person reads every one.</p>'
 f'<a class="cta" href="{OP.format(m="welcome",c="welcome_1")}">Have a look</a><p class="sig">All dose. No drama.<small>Mëva</small></p></div>')
E['1-xmas-thank-you']=('a little Christmas thank-you','Buy 2 jars, get the 3rd free, until Wednesday 24 December',
 f'<div class="ribbon">Christmas offer · <b>ends Wed 24 Dec</b></div><div class="hero"><h1>A little Christmas thank-you.</h1><p>For being here before anyone else.</p><img src="{C}meva-xmas-jar.png?width=1040" alt="A jar of Mëva tied with a red bow"></div><div class="b">{HI}'
 '<p>It\'s Sara from Mëva. You were one of the first women to put your name down before we launched, so I wanted you to hear this from me first.</p>'
 f'{OFFER}'
 '<p>In case you\'ve forgotten what Mëva is: two berry gummies a day, 180mg of magnesium, the dose printed right on the front of the jar. Magnesium contributes to the reduction of tiredness and fatigue. No subscription, nothing renews.</p>'
 f'<a class="cta" href="{OP.format(m="waitlist",c="xmas_1")}">Get 3 for the price of 2</a>'
 '<p style="margin-top:22px">One honest note: this is our first batch, so processing takes 2–3 business days and tracked delivery takes up to 12 business days. Most orders won\'t arrive before Christmas. Think of it as a treat for you in the new year.</p>'
 '<p>Your first jar is covered by our first-jar guarantee. If you have any questions, just reply. It comes straight to me.</p>'
 '<p class="sig">Sara<small>Founder, Mëva</small></p></div>')
E['2-whats-in-the-jar']=('here\'s what\'s actually in the jar','Three numbers. One of them is the sugar.',
 f'<div class="ribbon">Christmas offer · <b>ends Wed 24 Dec</b></div><div class="hero"><h1>Here\'s what\'s actually in the jar.</h1><p>Real photos. Real numbers.</p><img src="{C}m9-macro.jpg?width=1040" alt="Soft matte raspberry-pink Mëva gummies"></div><div class="b">{HI}'
 '<p>We finally have photos of the real thing, so here it is: <b>soft, matte, raspberry-pink berry gummies.</b> Two a day, chewed with your morning tea.</p>'
 '<p>Three numbers, all printed on the jar:</p>'
 '<div class="stat"><div><b>180mg</b><span>magnesium in your two a day (48% NRV)</span></div><div><b>2.56g</b><span>sugar a day. We\'d rather tell you than hide it.</span></div><div><b>60</b><span>gummies a jar: 30 days</span></div></div>'
 '<p>Magnesium contributes to the reduction of tiredness and fatigue, and to normal muscle function. That\'s what UK law lets us say, and it\'s all we\'ll say.</p>'
 f'{OFFER}<a class="cta" href="{OP.format(m="waitlist",c="xmas_2")}">See the jar</a><p class="sig">Sara<small>Founder, Mëva</small></p></div>')
E['3-ends-wednesday']=('the offer ends Wednesday','Buy 2, get 1 free, until 24 December. Then it\'s gone.',
 f'<div class="ribbon">Last few days · <b>ends Wed 24 Dec</b></div><div class="hero"><h1>The offer ends Wednesday.</h1><p>Buy 2 jars, get the 3rd free.</p><img src="{C}m9-jar.jpg?width=1040" alt="A jar of Mëva on a stone plinth"></div><div class="b">{HI}'
 '<p>Quick one. Our Christmas offer ends this <b>Wednesday, 24 December</b>.</p>'
 f'{OFFER}'
 '<p>Honest note: it won\'t arrive before Christmas. Think of it as a treat for you in January, when everyone else has gone back to normal.</p>'
 '<p>Your first jar is covered by our first-jar guarantee.</p>'
 f'<a class="cta" href="{OP.format(m="waitlist",c="xmas_3")}">Get 3 for 2</a><p class="sig">Sara<small>Founder, Mëva</small></p></div>')
for k,(s,p,b) in E.items(): open(k+'.html','w').write(page(s,p,b))
print(list(E))
