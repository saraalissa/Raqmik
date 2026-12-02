# v14: PDP thumbnail slider (2 Dec)
Sara: thumbnails in ONE row under the main image, with left/right arrows and swipe.
Change in sections/meva-pdp.liquid: removed the "2 rows of 5" desktop rule; added a <style>+<script> block before {% schema %}
that wraps #mv-thumbs in .mvth, shows 5 thumbs per row (scroll-snap, swipe), adds ‹ › buttons (hidden at the ends),
and scrolls the active thumbnail into view when the main image changes. Gallery scales to screen height: (100vh - 190px)/1.2.
Tested on copy theme 146645581883 before publishing.

Update: desktop Christmas banner (.xms) placed in gallery row 3, z-index 3, so it shows in full under the thumbnail row (it was half-covered).
