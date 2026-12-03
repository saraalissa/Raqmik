# Christmas waitlist email: build spec for Shopify Email (3 Dec 2026)

Copy is final and used word for word. Ready-to-paste HTML: `1-christmas-thank-you.html` (the welcome and emails 2 and 3 use the same design: `0-welcome.html`, `2-whats-in-the-jar.html`, `3-ends-wednesday.html`) (paste into a **Custom HTML/Liquid** section, or rebuild with the sections below). Preview of all 4: `PREVIEW-ALL-4.jpg` (desktop + phone).

**Subject:** a little Christmas thank-you
**Sender:** Sara at Mëva <info@trymeva.co>

## Global styles
| Item | Value |
|---|---|
| Email background | #F7F1EC (warm cream) |
| Content background | #FFFFFF, width 600px, corner radius 18px |
| Body font | Helvetica / Arial, 17px, line height 1.6, colour #2B1B20 |
| Signature font | Georgia italic 20px, #3D0F27 |
| Accent (festive line) | #C9A24A (soft gold), 3px |
| Blush (header/footer/offer) | #F6E3DD header & footer · #FBE6E1 offer block · border #F0C9BE |
| Button | background #3D0F27 (deep plum), text #FFFFFF, Helvetica bold 17px, padding 16px × 38px, fully rounded (999px) |
| Side padding | 32px text sections (24px offer block) |

## Sections, in order
1. **Header** (background #F6E3DD, padding 26/24/18): "mëva" wordmark, Helvetica 34px extra-bold #1E1014, centred. Under it, Georgia italic 13px #9C6B5E: `✦  Christmas 2026  ✦`. Then a **3px gold line #C9A24A** full width. This is the only Christmas touch.
2. **Image**, full width, no padding: the real jar on the stone plinth. URL: `https://cdn.shopify.com/s/files/1/0707/4244/2043/files/m9-jar.jpg` (store Files: **m9-jar.jpg**). Alt text: "A jar of Mëva magnesium berry gummies".
3. **Text** (padding 30/32/6): "Hi {first name}," → paragraph break → "It's Sara from Mëva. You were one of the first women … hear from me first." In Shopify Email, insert the **First name** personalisation where {first name} is (fallback: "there").
4. **Offer block**: a text section with background #FBE6E1, 1px border #F0C9BE, radius 14px, inner padding 20/22. Text: "Until Wednesday 24 December … if you'd like to stock up." Bold only **£49.98** and **£74.97**. No icons, no badges.
5. **Text** (padding 20/32/4): "In case you've forgotten what Mëva is: … No subscription, nothing to renew."
6. **Button**, centred, padding 26 above: label **Get yours here**, link (exact, unchanged):
   `https://trymeva.co/products/meva-magnesium-gummies?variant=44895609290811&utm_source=email&utm_medium=email&utm_campaign=christmas_waitlist&utm_content=waitlist`
7. **Divider**: 1px #EADBD5, 32px side margins.
8. **Text** (padding 22/32/30): "One honest note: …" / "Your first jar is covered by our first-jar guarantee." / "If you have any questions, just reply … straight to me." Then "Sara" in Georgia italic 20px #3D0F27, and "Founder, Mëva" in 15px #8E5A4E.
9. **Footer** (background #F6E3DD): "Mëva · info@trymeva.co", 12px #8E5A4E. Shopify adds the address and unsubscribe link here.

## Checks before sending
- Delivery line (3 Dec, Sara): no "first batch". Now: "December is Royal Mail's busiest time of year, so processing takes 2–3 business days and tracked delivery takes up to 12 business days." No "high demand" wording (we cannot back it up).
- Audience: all customers tagged `waitlist`; exclude anyone who has already ordered.
- Send a test to Sara on a phone first.
