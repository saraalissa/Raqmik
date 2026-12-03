# Generates the 4 Mëva Christmas-period emails in the one approved design (3 Dec 2026).
IMG='https://cdn.shopify.com/s/files/1/0707/4244/2043/files/'
URL='https://trymeva.co/products/meva-magnesium-gummies?variant=44895609290811&amp;utm_source=email&amp;utm_medium=email&amp;utm_campaign={c}&amp;utm_content={k}'
F="font-family:Helvetica,Arial,sans-serif;font-size:17px;line-height:1.6;color:#2B1B20;"
def P(t,last=False): return f'<p style="margin:0 0 {0 if last else 16}px;">{t}</p>'
def text(ps,pad="20px 32px 4px"): return f'<tr><td style="padding:{pad};{F}">'+''.join(P(p,i==len(ps)-1) for i,p in enumerate(ps))+'</td></tr>'
def offer(t): return f'<tr><td style="padding:20px 24px 6px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#FBE6E1;border:1px solid #F0C9BE;border-radius:14px;"><tr><td style="padding:20px 22px;{F}">{t}</td></tr></table></td></tr>'
def button(label,c,k): return f'<tr><td align="center" style="padding:26px 24px 8px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" style="background:#3D0F27;border-radius:999px;"><a href="{URL.format(c=c,k=k)}" style="display:inline-block;padding:16px 38px;font-family:Helvetica,Arial,sans-serif;font-size:17px;font-weight:700;color:#FFFFFF;text-decoration:none;border-radius:999px;">{label}</a></td></tr></table></td></tr>'
DIV='<tr><td style="padding:22px 32px 0;"><div style="height:1px;line-height:1px;font-size:0;background:#EADBD5;">&nbsp;</div></td></tr>'
def sign(ps,name='Sara',role='Founder, Mëva'):
    body=''.join(P(p) for p in ps)
    return f'<tr><td style="padding:22px 32px 30px;{F}">{body}<p style="margin:0;font-family:Georgia,\'Times New Roman\',serif;font-size:20px;font-style:italic;color:#3D0F27;">{name}</p><p style="margin:2px 0 0;font-size:15px;color:#8E5A4E;">{role}</p></td></tr>'
def stats(): 
    cell=lambda b,s: f'<td width="33%" align="center" style="background:#F7F1EC;border-radius:12px;padding:14px 6px;font-family:Helvetica,Arial,sans-serif;"><div style="font-size:26px;font-weight:800;color:#8E2A5A;line-height:1.1;">{b}</div><div style="font-size:13px;color:#2B1B20;line-height:1.35;padding-top:4px;">{s}</div></td>'
    return '<tr><td style="padding:4px 24px 6px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="6" border="0"><tr>'+cell('180mg','magnesium in your two a day (48% NRV)')+cell('2.56g','sugar a day')+cell('60','gummies a jar: 30 days')+'</tr></table></td></tr>'
def page(subject,preview,img,alt,rows,tag='Christmas 2026'):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{subject}</title></head>
<body style="margin:0;padding:0;background:#F7F1EC;"><!-- Subject: {subject} | Preview: {preview} -->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F7F1EC;"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background:#FFFFFF;border-radius:18px;overflow:hidden;">
<tr><td align="center" style="background:#F6E3DD;padding:26px 24px 18px;"><div style="font-family:Helvetica,Arial,sans-serif;font-size:34px;font-weight:800;letter-spacing:-1px;color:#1E1014;line-height:1;">mëva</div><div style="font-family:Georgia,'Times New Roman',serif;font-size:13px;font-style:italic;color:#9C6B5E;letter-spacing:.5px;padding-top:8px;">&#10022;&nbsp; {tag} &nbsp;&#10022;</div></td></tr>
<tr><td style="height:3px;line-height:3px;font-size:0;background:#C9A24A;">&nbsp;</td></tr>
<tr><td style="padding:0;"><img src="{IMG}{img}?width=1200" width="600" alt="{alt}" style="display:block;width:100%;height:auto;border:0;"></td></tr>
{''.join(rows)}
<tr><td align="center" style="background:#F6E3DD;padding:18px 24px;font-family:Helvetica,Arial,sans-serif;font-size:12px;line-height:1.5;color:#8E5A4E;">Mëva · info@trymeva.co</td></tr>
</table></td></tr></table></body></html>'''
HI='Hi {first name},'
DELIV="December is Royal Mail&#39;s busiest time of year, so processing takes 2–3 business days and tracked delivery takes up to 12 business days."
OFFER="Until Wednesday 24 December, when you buy 2 jars, the 3rd one is free. That&#39;s 3 jars for <strong>£49.98</strong>, about 56p a day, with free UK delivery. Or 5 jars for <strong>£74.97</strong> if you&#39;d like to stock up."
E={}
E['0-welcome']=('You&#39;re in. Welcome to the No Drama Club.','What Mëva is, in one breath, and this month&#39;s offer.','m9-hero.jpg','A woman reading with tea next to a jar of Mëva',[
 text([HI,"You&#39;re in. Welcome to the No Drama Club.","What Mëva is, in one breath: two berry gummies a day, 180mg magnesium, printed on the front of the jar. Magnesium contributes to the reduction of tiredness and fatigue."],"30px 32px 6px"),
 offer(OFFER),
 text(["Finish your first jar. Not for you? We&#39;ll refund it. (Claim within 45 days of delivery. First order, one per household.)"]),
 button('Have a look','welcome','welcome_1'), DIV,
 sign(["Hit reply any time. A real person reads every one."],'All dose. No drama.','Mëva')])
E['2-whats-in-the-jar']=('here&#39;s what&#39;s actually in the jar','Three numbers. One of them is the sugar.','m9-macro.jpg','Soft matte raspberry-pink Mëva gummies',[
 text([HI,"We finally have photos of the real thing, so here it is: soft, matte, raspberry-pink berry gummies. Two a day, chewed with your morning tea.","Three numbers, all printed on the jar:"],"30px 32px 6px"),
 stats(),
 text(["Magnesium contributes to the reduction of tiredness and fatigue, and to normal muscle function. That&#39;s what UK law lets us say, and it&#39;s all we&#39;ll say."]),
 offer(OFFER),
 button('See the jar','christmas_email_2','xmas_2'), DIV,
 sign(["One honest note: "+DELIV+" Most orders won&#39;t arrive before Christmas. Think of it as a treat for yourself in the New Year.","Your first jar is covered by our first-jar guarantee."])])
E['3-ends-wednesday']=('the offer ends Wednesday','Buy 2, get 1 free, until 24 December. Then it&#39;s gone.','m9-jar.jpg','A jar of Mëva on a stone plinth',[
 text([HI,"Quick one. Our Christmas offer ends this Wednesday, 24 December."],"30px 32px 6px"),
 offer(OFFER),
 button('Get 3 for 2','christmas_email_3','xmas_3'), DIV,
 sign(["One honest note: "+DELIV+" It won&#39;t arrive before Christmas. Think of it as a treat for yourself in January, when everyone else has gone back to normal.","Your first jar is covered by our first-jar guarantee."])])
for k,(s,p,img,alt,rows) in E.items(): open(k+'.html','w').write(page(s,p,img,alt,rows))
print(list(E))
