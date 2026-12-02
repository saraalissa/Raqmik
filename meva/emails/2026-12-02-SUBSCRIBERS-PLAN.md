# Subscribers: what we do until 24 Dec (2 Dec 2026)

**List:** 56 people (all tagged `waitlist`, all subscribed to email). Nobody gets anything without Sara's OK.
**Tool:** Shopify Email (Marketing → Campaigns / Automations). Muse sends; Sara gets a test email first.
**Links:** offer page with UTMs so each email's sales show in Shopify: `https://trymeva.co/pages/christmas-3-for-2?utm_source=email&utm_medium=waitlist&utm_campaign=xmas_<n>`
(The offer page needs theme v13 published. Until then, use the product page link in `2026-12-02-MUSE-xmas-waitlist-email.md`.)

## 0. Fix now: the welcome automation is out of date
The automatic welcome email that every new subscriber gets still says: Founding 500, 20% off, "Black Friday 27–30 Nov", "Nothing to pay today", "ripe red berry". All of it has ended or changed. **Replace it with this:**

**Subject:** You're in. Welcome to the No Drama Club.
**Preview:** What Mëva is, in one breath, and this month's offer.

Hi {{ customer.first_name | default: "there" }},

You're in. Welcome to the No Drama Club.

What Mëva is, in one breath: two berry gummies a day, 180mg magnesium, printed on the front of the jar. Magnesium contributes to the reduction of tiredness and fatigue.

This month: until Wednesday 24 December, buy 2 jars and get the 3rd free, with free UK delivery.

And whenever you try us: finish your first jar. Not for you? We'll refund it. (Claim within 45 days of delivery. First order, one per household. Full terms: trymeva.co/pages/refunds)

Hit reply any time. A real person reads every one.

All dose. No drama.
Mëva

**Button:** Have a look → offer page link (utm_campaign=welcome_1)
*(After 24 Dec: delete the "This month" line.)*

## 1. Christmas sequence: 3 emails, to people who haven't ordered
| # | When | Subject | Job |
|---|---|---|---|
| 1 | Thu 3 Dec, 7:30pm | a little Christmas thank-you | The offer, from Sara. **Already written:** `2026-12-02-MUSE-xmas-waitlist-email.md` |
| 2 | Wed 10 Dec, 7:30pm | here's what's actually in the jar | Show the real gummies + the facts (incl. sugar). Offer reminder. |
| 3 | Mon 22 Dec, 7:30pm | the offer ends Wednesday | A true reminder: the offer really ends 24 Dec. Honest about delivery. |

Send 2 and 3 only to people who **haven't bought** (in Shopify Email: exclude customers with 1+ orders).

### Email 2. Wed 10 Dec
**Subject:** here's what's actually in the jar
**Preview:** Three numbers. One of them is the sugar.

Hi {{ customer.first_name | default: "there" }},

We finally have photos of the real thing, so here it is: soft, matte, raspberry-pink berry gummies. Two a day, chewed with your morning tea.

Three numbers, all printed on the jar:
- **180mg** magnesium in your two a day (48% of your daily reference intake)
- **2.56g** sugar a day. It's a gummy, and we'd rather tell you than hide it.
- **60** gummies a jar: one jar is 30 days.

Magnesium contributes to the reduction of tiredness and fatigue, and to normal muscle function. That's what UK law lets us say, and it's all we'll say.

The Christmas offer is still on: buy 2 jars, get the 3rd free, with free UK delivery, until Wednesday 24 December.

Sara
Founder, Mëva

**Button:** See the jar → offer page (utm_campaign=xmas_2)
**Image:** the close-up of the real gummies (m9-macro) or the jar on the stone plinth (m9-jar).

### Email 3. Mon 22 Dec
**Subject:** the offer ends Wednesday
**Preview:** Buy 2, get 1 free, until 24 December. Then it's gone.

Hi {{ customer.first_name | default: "there" }},

Quick one. Our Christmas offer ends this Wednesday, 24 December: buy 2 jars, get the 3rd free (3 jars for £49.98, about 56p a day), with free UK delivery.

Honest note: it won't arrive before Christmas. Think of it as a treat for you in January, when everyone else has gone back to normal.

Your first jar is covered by our first-jar guarantee.

Sara

**Button:** Get 3 for 2 → offer page (utm_campaign=xmas_3)

## 2. Automations to switch on (written 24 Nov, in `email/flows/`)
- Abandoned checkout (1) and abandoned cart (2): **switch on now**. These are the cheapest sales we can get, and the new pages go straight to checkout.
- Post-purchase thanks (4a) + review request on day 21 (4b): switch on after the first sale.
- Before switching anything on, check each one for: Founding 500 / 20% / Black Friday / "ripe red berry" / glossy. Fix any you find.

## Rules (unchanged)
- No "high demand", no fake countdowns, no "only X left".
- Don't promise arrival before Christmas.
- Authorised claims only. Don't push refunds: one line about the guarantee is enough.
