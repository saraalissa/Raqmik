# Mëva project rules (always apply)

## Product visuals — NON-NEGOTIABLE (UPDATED 2 Dec: Sara sent photos of the REAL gummies)
- The real gummies are SOFT MATTE (satin, not glossy, not wet-look), smooth, rounded BELL/DOME shape (soft rounded cone with a flat base, no sharp point), colour raspberry-pink / mauve-rose (not deep purple, not red). Slightly translucent at the edges.
- They are NOT sugar-coated: no sugar crystals, no sandy or dusted texture — a smooth even matte skin.
- Every image prompt with gummies must say: "soft matte satin surface, smooth, rounded bell/dome shape with flat base, raspberry-pink mauve colour, NOT glossy, NOT wet-look, NO sugar coating, no sugar crystals".
- Reference photos from Sara (2 Dec): the real gummies (3 on white) and the real jar render. Use them as references; reject outputs whose gummies look glossy, sharp-pointed or deep purple.
- Jar: the real 250ml round clear PET bottle (taller than wide, rounded shoulders, height about 1.6× the width), brushed SILVER lid. Label: pink-coral with thin gold borders: "mëva / MAGNESIUM / BERRY GUMMIES / 180mg magnesium · 2 a day / FOOD SUPPLEMENT · 60 GUMMIES".
- Old images with glossy deep-purple pyramid gummies (all images made before 2 Dec, incl. the Christmas ads A/B/C v2) no longer match the product and must not be used in new ads; replace them on the site.

## Product master image
- OLD master (18 Nov) `meva/assets/product-photos/PRODUCT-MASTER-jar-with-berries.png` / Higgsfield 46327c51-a76d-4514-8f9e-5758422e4649: label and lid are right, but its gummies are glossy pyramids — use it ONLY for the label/lid, and always add the real-gummy reference + the matte wording above.

## Women in imagery — NON-NEGOTIABLE
- Target is women 45–65, so models must look 45–55 mostly: vibrant, stylish, modern. Mix ages from mid-40s upward.
- Do NOT default to elderly / fully silver-haired / grandmother-looking women. Grey streaks are fine; "old lady" is not.
- In every prompt: state an age of 45–52 unless a specific older age is asked for, and describe energetic, fashionable styling.

## Image generation tool — Sara's instruction (updated 2 Dec)
- 2 Dec: Soul (`soul_2`) is ALLOWED again, for images whose people look too AI — regenerate them with Soul so the models look like real women (then put the real jar in with a gpt_image_2_6 edit).
- 2 Dec: when updating existing site photos to the real product, replace ONLY the jar and the gummies; keep everything else in the photo (person, scene, light, framing) identical. Method: gpt_image_2_6 edit with the original photo as image 1 + real-jar ref + real-gummy ref, prompt "keep image 1 exactly, change only the jar".
- (Old, 24 Nov, superseded: "Do NOT use Soul".)
- Generate images in Higgsfield with `gpt_image_2_6`. Whenever the jar appears, pass the label master 46327c51 AND Sara's real-gummy and real-jar photos as references; describe the MATTE bell-shaped raspberry-pink gummies in the prompt.
- Still check label text, jar shape and the matte gummy finish at full size before showing Sara.

## Shopify themes workflow (18 Nov)
- LIVE: "Mëva - LIVE" id 146111430715 (published 19 Nov: product page = 16 Nov version, meva-pdp). Writes to live are blocked.
- DRAFT for edits: "Mëva - DRAFT (for edits)" id 146150785083 — exact copy of live. Long PDP archive theme: 146111332411 "ARCHIVE – Long page 18 Nov – DO NOT TOUCH"; long PDP also at ?view=m.
- Theme deletion is blocked for Claude; Sara removes old themes in admin.

## Media buying — Sara's rules (22 Nov)
- Always follow `meva/ads/MEDIA-BUYING-RULES.md` for every test / scale / kill decision: wait for 2–3× AOV spend and 2–3 days; no sale → off and analyse; sale → +30% (not double); 10 profitable sales → duplicate creative into a CBO scaling campaign (1 broad ad set, winners only) and keep it running in testing too.

- 3 Dec: Sara's daily cap: total Meta spend must NOT exceed $25/day (about £19/day) across all ad sets combined, until she says otherwise.

## Marketing council — Sara's instruction (2 Dec)
- Use the `marketing-council` skill (.claude/skills/marketing-council) for every major marketing decision (offer, pricing, positioning, launch, ad strategy, site changes).
- When Sara asks to "evaluate everything" (تقيم كلشي), run the FULL council (all 12 advisors) on the whole business, label it as simulation, and save it to `meva/strategy/<date>-FULL-COUNCIL.md`. Latest: meva/strategy/2026-12-02-FULL-COUNCIL.md.
