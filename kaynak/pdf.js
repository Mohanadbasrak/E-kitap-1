/* pdf.py'nin tarayıcı adımı: kitabı bir dilde açar, A4 PDF'e basar ve başlık listesini JSON olarak yazar.
   node pdf.js <kitap.html> <dil> <ham.pdf> <basliklar.json> ['{"b03":"tight"}'] */
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');

(async () => {
  const [, , dosya, dil, hamPdf, json, sik] = process.argv;
  const tarayici = await chromium.launch();
  const sayfa = await tarayici.newPage();
  const hatalar = [];
  sayfa.on('pageerror', e => hatalar.push(String(e)));
  await sayfa.goto('file://' + path.resolve(dosya) + '?lang=' + dil, { waitUntil: 'networkidle' });
  await sayfa.emulateMedia({ media: 'print' });
  await sayfa.evaluate(async () => {
    document.querySelectorAll('details').forEach(d => { d.open = true; });
    await document.fonts.ready;
    await Promise.all([...document.images].map(g => g.decode().catch(() => {})));
  });
  if (sik) await sayfa.evaluate(s => document.querySelectorAll('article.chapter').forEach(b => { b.className = ('chapter ' + (s[b.id] || '')).trim(); }), JSON.parse(sik));
  await sayfa.waitForTimeout(400);

  // Baskıda görünen bütün başlıklar, sayfadaki sırasıyla. Chromium'un PDF yer imleri de aynı sıradadır.
  const basliklar = await sayfa.evaluate(() => {
    const temiz = t => t.replace(/[\u061c\u200e\u200f\u2060\u2066-\u2069]/g, '').replace(/\s+/g, ' ').trim();
    return [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(h => h.getClientRects().length).map(h => {
      const yer = h.closest('article[id],section[id],header[id]') || {};
      const ust = h.closest('article[id],section.front,main > section[id],.kok > section[id],header[id]') || {};
      const no = h.querySelector(':scope > .num'), recete = h.closest('.recipe'), rno = recete && recete.querySelector('.rno');
      const k = h.cloneNode(true); k.querySelectorAll('.num').forEach(n => n.remove());
      k.querySelectorAll('br').forEach(b => b.replaceWith(' '));
      const etiket = h.previousElementSibling && /kicker|eyebrow/.test(h.previousElementSibling.className) ? temiz(h.previousElementSibling.textContent) : '';
      return { duzey: +h.tagName[1], metin: temiz(k.textContent), ham: temiz(h.textContent), no: no ? temiz(no.textContent) : '', id: yer.id || '', ust: ust.id || '', recete: rno ? temiz(rno.textContent) : '', etiket };
    });
  });
  await sayfa.pdf({ path: hamPdf, preferCSSPageSize: true, printBackground: true, outline: true, tagged: true });
  fs.writeFileSync(json, JSON.stringify({ basliklar, hatalar, baslik: await sayfa.title() }, null, 1));
  await tarayici.close();
})().catch(e => { console.error(e); process.exit(1); });
