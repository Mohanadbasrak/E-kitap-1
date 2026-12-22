// Şema yazılarının çizime sığıp sığmadığını ölçer.
//   node kaynak/sema.js index.html en              bütün şemalar
//   node kaynak/sema.js index.html ar b03 klasor    b03'ü ölçer, şema ve tabloların resmini klasore kaydeder
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
(async () => {
  const [dosya, dil, bolum, klasor] = process.argv.slice(2);
  if (!dil) { console.log('Kullanım: node kaynak/sema.js <html> <tr|en|ar> [bölüm] [klasör]'); process.exit(1); }
  const br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1000, height: 900 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + path.resolve(dosya) + '?lang=' + dil, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const olc = () => p.evaluate((bolum) => {
    const kutu = r => ({ l: r.left, r: r.right, t: r.top, b: r.bottom, w: r.width, h: r.height }), cikan = [];
    document.querySelectorAll((bolum ? '#' + bolum + ' ' : '') + 'figure svg').forEach(svg => {
      const f = svg.closest('figure'), ad = (f.querySelector('figcaption b') || {}).textContent || svg.getAttribute('aria-label') || '?';
      const S = kutu(svg.getBoundingClientRect()), T = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim());
      const sekil = [...svg.querySelectorAll('rect,circle,ellipse')].map(e => ({ e, k: kutu(e.getBoundingClientRect()) }));
      const K = T.map(t => kutu(t.getBoundingClientRect()));
      T.forEach((t, i) => {
        const k = K[i], yazi = t.textContent.trim().replace(/\s+/g, ' ');
        if (k.l < S.l - 1 || k.r > S.r + 1) cikan.push([ad, 'çizimin dışına taşıyor', yazi, Math.round(Math.max(S.l - k.l, k.r - S.r))]);
        const mx = (k.l + k.r) / 2, my = (k.t + k.b) / 2;
        const ic = sekil.filter(s => s.k.l <= mx && s.k.r >= mx && s.k.t <= my && s.k.b >= my && s.k.w < S.w * .95 && s.k.h >= k.h * .8).sort((a, b) => a.k.w * a.k.h - b.k.w * b.k.h)[0];
        if (ic && ic.k.w > k.h && (k.l < ic.k.l - 1 || k.r > ic.k.r + 1)) cikan.push([ad, 'kutusundan taşıyor', yazi, Math.round(Math.max(ic.k.l - k.l, k.r - ic.k.r))]);
        for (let j = i + 1; j < T.length; j++) {
          const m = K[j], gx = Math.min(k.r, m.r) - Math.max(k.l, m.l), gy = Math.min(k.b, m.b) - Math.max(k.t, m.t);
          if (gx > 2 && gy > Math.min(k.h, m.h) * .35) cikan.push([ad, 'iki yazı üst üste', yazi + ' ⟷ ' + T[j].textContent.trim(), Math.round(gx)]);
        }
      });
    });
    return cikan;
  }, bolum);
  const c = await olc();
  c.forEach(x => console.log(x[0].padEnd(12), '·', x[1], '·', x[2], '· ' + x[3] + ' px'));
  console.log(c.length ? c.length + ' sorun' : 'Bütün şema yazıları sığıyor');
  if (klasor && bolum) {
    fs.mkdirSync(klasor, { recursive: true });
    const el = await p.$$('#' + bolum + ' figure, #' + bolum + ' .tbl');
    for (let i = 0; i < el.length; i++) { try { await el[i].screenshot({ path: path.join(klasor, bolum + '-' + String(i + 1).padStart(2, '0') + '.png') }); } catch (e) {} }
    console.log(el.length + ' resim → ' + klasor);
  }
  await br.close();
})();
