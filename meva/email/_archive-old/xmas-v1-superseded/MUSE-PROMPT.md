# Muse prompt: 4 Mëva emails in Shopify Email (2 Dec 2026)

Store: trymeva.co. Work in Shopify admin only (Marketing). Do NOT send anything to customers. Send Sara a test email of each one first and wait for her OK. Do NOT change products, prices, discounts or themes.

**Design:** build each email to match the attached HTML file (open it in a browser). Header "mëva" on burgundy #3d0f27, a plum #8e2a5a ribbon, peach #f4c9b4 hero band with the photo, the offer in a dark box with gold text, plum #8e2a5a buttons, cream #F8EFE6 footer. Copy the text exactly, word for word. Use the photos from the HTML (they're on the store's Files: m9-hero.jpg, meva-xmas-jar.png, m9-macro.jpg, m9-jar.jpg).
**Sender:** Mëva <info@trymeva.co>. **Footer:** "Food supplements should not replace a varied, balanced diet and healthy lifestyle." + Shopify's unsubscribe link.
**Buttons:** use the exact links in the HTML (they carry UTM tracking). They go to the new offer page `trymeva.co/pages/christmas-3-for-2`, which works once Sara has published theme v13.

| File | What | Audience | When |
|---|---|---|---|
| 0-welcome.html | **Replace** the text of the existing "Welcome new subscribers" automation (the current one still says Founding 500 / 20% / Black Friday, all ended) | New subscribers (automatic) | Replace now, keep the automation on |
| 1-xmas-thank-you.html | Campaign. Subject "a little Christmas thank-you", preview "Buy 2 jars, get the 3rd free, until Wednesday 24 December" | Tag `waitlist`, exclude customers with 1+ orders | Schedule Thu 3 Dec, 7:30pm UK |
| 2-whats-in-the-jar.html | Campaign. Subject "here's what's actually in the jar", preview "Three numbers. One of them is the sugar." | Same, exclude buyers | Schedule Wed 10 Dec, 7:30pm UK |
| 3-ends-wednesday.html | Campaign. Subject "the offer ends Wednesday", preview "Buy 2, get 1 free, until 24 December. Then it's gone." | Same, exclude buyers | Schedule Mon 22 Dec, 7:30pm UK |

After building: screenshot each email (desktop + mobile preview) and the Campaigns list showing the 3 scheduled dates. Leave the campaigns scheduled only once Sara has approved the test emails; until then save them as drafts.

Rules: no "high demand" or "only X left", no countdown timers, don't promise delivery before Christmas, no discount codes.
