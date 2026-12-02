// Removes the white background from mahsa-product.webp -> mahsa-product.png (flood fill from edges, soft edge).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const src = 'data:image/webp;base64,' + fs.readFileSync(path.join(__dirname, 'mahsa-product.webp')).toString('base64');
  const out = await p.evaluate(async (src) => {
    const img = new Image(); img.src = src; await img.decode();
    const w = img.naturalWidth, h = img.naturalHeight, c = document.createElement('canvas'); c.width = w; c.height = h;
    const x = c.getContext('2d'); x.drawImage(img, 0, 0); const d = x.getImageData(0, 0, w, h), a = d.data;
    const minc = i => Math.min(a[i], a[i+1], a[i+2]); const bg = new Uint8Array(w*h); const T = 236;
    const st = []; for (let i = 0; i < w; i++) { st.push(i, (h-1)*w+i); } for (let j = 0; j < h; j++) { st.push(j*w, j*w+w-1); }
    while (st.length) { const k = st.pop(); if (bg[k]) continue; if (minc(k*4) < T) continue; bg[k] = 1;
      const px = k % w, py = (k / w) | 0; if (px>0) st.push(k-1); if (px<w-1) st.push(k+1); if (py>0) st.push(k-w); if (py<h-1) st.push(k+w); }
    for (let k = 0; k < w*h; k++) { if (bg[k]) a[k*4+3] = 0; else { // soften pixels touching background
      const m = minc(k*4); if (m > 225) { let nb = 0; const px=k%w; if (px>0&&bg[k-1]) nb++; if (px<w-1&&bg[k+1]) nb++; if (k>=w&&bg[k-w]) nb++; if (k<w*h-w&&bg[k+w]) nb++;
        if (nb) a[k*4+3] = Math.round(255 * (255 - m) / 30); } } }
    x.putImageData(d, 0, 0); return c.toDataURL('image/png');
  }, src);
  fs.writeFileSync(path.join(__dirname, 'mahsa-product.png'), Buffer.from(out.split(',')[1], 'base64'));
  await b.close(); console.log('wrote mahsa-product.png');
})();
