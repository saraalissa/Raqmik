# Muse prompt: 4 Mëva emails in Shopify Email (3 Dec 2026)

Store: trymeva.co. Work in Shopify admin only (Marketing). Do NOT send anything to customers until Sara approves a test of each. Do NOT change products, prices, discounts or themes. No discount codes. No mention of Founding 500, 20% or the waitlist.

**Design:** all 4 emails share one design. Build each to match its HTML file in this folder (or paste the HTML into a Custom HTML/Liquid section). Full spec: BUILD-SPEC.md. Colours: header/footer #F6E3DD, gold line #C9A24A, offer block #FBE6E1 (border #F0C9BE), button #3D0F27 with white text, body Helvetica 17px #2B1B20, signature Georgia italic.
**Sender:** Sara at Mëva <info@trymeva.co>. **Personalisation:** replace {first name} with Shopify's First name (fallback "there").
**Images** (store Files): m9-hero.jpg (welcome), m9-jar.jpg (emails 1 and 3), m9-macro.jpg (email 2).

| File | What | Audience | When |
|---|---|---|---|
| 0-welcome.html | Replace the text of the existing **Welcome** automation (the current one still mentions Founding 500 / 20% / Black Friday) | New subscribers, automatic | Now |
| 1-christmas-thank-you.html | Campaign. Subject "a little Christmas thank-you" | Customers tagged `waitlist`, exclude anyone with 1+ orders | Thu 3 Dec, 7:30pm UK |
| 2-whats-in-the-jar.html | Campaign. Subject "here's what's actually in the jar", preview "Three numbers. One of them is the sugar." | Same, exclude buyers | Wed 10 Dec, 7:30pm UK |
| 3-ends-wednesday.html | Campaign. Subject "the offer ends Wednesday", preview "Buy 2, get 1 free, until 24 December. Then it's gone." | Same, exclude buyers | Mon 22 Dec, 7:30pm UK |

Button links are in each HTML file with UTM tracking. Use them exactly.
Rules: no "high demand" or "only X left", no countdown timers, don't promise delivery before Christmas, no sleep/stress/hormone/menopause claims.
