#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kitabı kurar: iskelet + üç dilin metni + biçim + program + fotoğraflar → index.html

  python3 kaynak/derle.py                      index.html'i yeniden üretir
  python3 kaynak/derle.py --cikti deneme.html  başka bir dosyaya yazar
  python3 kaynak/derle.py --diller tr,en       yalnız bu dillerle kurar
  python3 kaynak/derle.py --eksik-tr           çevrilmemiş girdileri Türkçesiyle doldurur (yalnız deneme)

Türkçe metin sayfanın içinde hazır durur; öbür diller <template> içindedir ve dil düğmesiyle açılır.
Fotoğraflar en sonda, bir kez yer alır; bütün diller aynı fotoğrafları kullanır.
"""
import argparse, base64, glob, json, os, re, sys

from ortak import KOK, DILLER, GIZLI, aynala, bitisik, dil_oku, duz, sozluk_sirala, tirnak, yerlestir, yon

DEPO = os.path.dirname(KOK)
YON = {'tr': 'ltr', 'en': 'ltr', 'ar': 'rtl'}
SAYI = {'tr': 'tr-TR', 'en': 'en-US', 'ar': 'en-US'}      # Arapça da Batı rakamı ve 1,000.5 biçimi kullanır


def al(ad):
    with open(os.path.join(KOK, ad), encoding='utf-8') as f:
        return f.read()


def program(metin, dil):
    """kitap.js'in kullandığı yazılar."""
    def t(ad, isaretsiz=False):
        m = tirnak(metin['program-' + ad], dil)
        return m if dil != 'ar' or isaretsiz else yon(m)
    adet = {}
    for p in t('adet', True).split('|'):
        tur, _, yazi = p.partition(':')
        adet[tur.strip()] = yazi.strip()
    if 'other' not in adet:
        raise ValueError(dil + ': program-adet içinde "other:" biçimi yok')
    return {
        'yon': YON[dil], 'sayi': SAYI[dil],
        'baslik': duz(t('baslik', True)), 'aciklama': duz(t('aciklama', True)), 'kosu': duz(t('kosu', True)),
        'son': t('son'), 'kaldiginiz': t('kaldiginiz', True), 'sifirla': t('sifirla'),
        'adet': adet, 'cokaz': t('cok-az'), 'gram': t('gram', True), 'lira': t('lira', True),
        'dok': {k: t('dok-' + k) for k in ('kalip', 'kap', 'parafin', 'jel')},
        'not': {k: bitisik(t('not-' + k), dil) for k in ('kalip', 'kap', 'parafin', 'melt', 'jel')},
    }


def govde_kur(iskelet, metin, dil, sayfa, sik, diller, eksik):
    """Bir dilin sayfa gövdesi. sik: baskıda sıkı dizilen bölümler (son sayfası neredeyse boş kalmasın diye)."""
    g = yerlestir(iskelet, metin, sayfa, eksik, dil)
    for bolum, sinif in sik.items():
        g, n = re.subn(r'<article class="chapter" id="%s"' % bolum, '<article class="chapter %s" id="%s"' % (sinif, bolum), g)
        if n != 1:
            raise SystemExit('baski.json: %s bölümü iskelette yok' % bolum)
    g = sozluk_sirala(g, dil)
    if dil == 'ar':
        g = aynala(g)
    g = re.sub(r'(<g) data-duz="[\d.]+"', r'\1', g)
    # dil bağlantıları: yalnız kitapta bulunan diller; açık olan dil işaretlenir
    for d in DILLER:
        if d not in diller:
            g = re.sub(r'<a [^>]*data-dil="%s">[^<]*</a>' % d, '', g)
    g = g.replace('data-dil="%s">' % dil, 'data-dil="%s" aria-current="true">' % dil)

    # fotoğraf gelene kadar yerini tutan boş çizim
    def yer(m):
        w, h = re.search(r'width="(\d+)"', m.group(0)).group(1), re.search(r'height="(\d+)"', m.group(0)).group(1)
        return m.group(0).replace('<img ', '<img src="data:image/svg+xml,%%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'%s\' height=\'%s\'/%%3E" ' % (w, h), 1)
    g = re.sub(r'<img data-i="\d+"[^>]*>', yer, g)
    ipucu = duz(tirnak(metin['program-sema'], dil)).replace('\\', '').replace("'", '').replace('"', '')
    return '<div class="kok" id="kok" lang="%s" dir="%s" style="--sema:\'%s\'">\n%s\n</div>' % (dil, YON[dil], ipucu, g.strip())


def sade(g):
    """<template> içindeki gövdeden açıklama satırlarını ve satır başı boşluklarını atar."""
    return re.sub(r'\n\s+', '\n', re.sub(r'<!--.*?-->', '', g, flags=re.S))


def kur(diller=DILLER, eksik_tr=False, uyar=lambda s: print(s, file=sys.stderr)):
    tr = dil_oku('tr')
    metinler, eksikler = {}, {}
    for d in diller:
        m = dil_oku(d)
        yok = [k for k in tr if not m.get(k)]
        if yok and not eksik_tr:
            raise SystemExit('%s: %d girdi çevrilmemiş (ilk: %s). Deneme için --eksik-tr kullanın.' % (d, len(yok), ', '.join(yok[:5])))
        if yok:
            uyar('%s: %d girdi eksik, Türkçesi kondu' % (d, len(yok)))
            m = dict(m, **{k: tr[k] for k in yok})
        metinler[d], eksikler[d] = m, []

    iskelet, sayfalar, sik = al('iskelet.html'), json.loads(al('sayfalar.json')), json.loads(al('baski.json'))
    ikon = re.search(r'<!-- ===== İKON SETİ ===== -->.*?</svg>\s*', iskelet, re.S)
    govde = iskelet.replace(ikon.group(0), '')
    kok = {}
    for d in diller:
        if d not in sayfalar:
            uyar('%s: sayfalar.json içinde baskı sayfa numaraları yok' % d)
        kok[d] = govde_kur(govde, metinler[d], d, sayfalar.get(d), sik.get(d, {}), diller, eksikler[d])
        if eksikler[d]:
            raise SystemExit('%s: iskeletin istediği girdi yok: %s' % (d, ', '.join(eksikler[d][:8])))

    js = al('kitap.js').replace('/*⟦METIN⟧*/{}', json.dumps({d: program(metinler[d], d) for d in diller}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
    baski = al('baski.css').replace('⟦kosu⟧', duz(tr['program-kosu']))
    fotograf = []
    for i, yol in enumerate(sorted(glob.glob(os.path.join(KOK, 'gorsel', '[0-9][0-9].*')))):
        ad, uzanti = os.path.splitext(os.path.basename(yol))
        if int(ad) != i:
            raise SystemExit('gorsel/ klasöründe %02d numaralı fotoğraf yok' % i)
        with open(yol, 'rb') as f:
            veri = base64.b64encode(f.read()).decode()
        fotograf.append('<script>GORSEL(%d,"data:image/%s;base64,%s")</script>' % (i, uzanti[1:].replace('jpg', 'jpeg'), veri))
    istenen = sorted({int(n) for n in re.findall(r'data-i="(\d+)"', iskelet)})
    if istenen != list(range(len(fotograf))):
        raise SystemExit('iskeletteki fotoğraf numaraları gorsel/ klasörüyle uyuşmuyor')

    parca = [yerlestir(al('bas.html'), metinler['tr']).rstrip(),
             '<style id="baski">\n' + baski.strip() + '\n</style>',      # kapak ve kapanış kuralları stil.css'te; o yüzden önce gelir
             '<style>\n' + al('stil.css').strip() + '\n</style>',
             '<noscript><style>img[data-i],.dil,.dil-satir{display:none!important}</style></noscript>',
             '</head>\n<body>', ikon.group(0).strip(), kok['tr']]
    parca += ['<template id="dil-%s">%s</template>' % (d, sade(kok[d])) for d in diller if d != 'tr']
    parca += ['<script>\n' + js.strip() + '\n</script>'] + fotograf + ['</body>\n</html>\n']
    sonuc = '\n'.join(parca)
    if '⟦' in sonuc:
        i = sonuc.index('⟦')
        raise SystemExit('doldurulmamış yer kaldı: ' + sonuc[i:i + 60])
    return sonuc


if __name__ == '__main__':
    a = argparse.ArgumentParser(description='Kitabı kurar.')
    a.add_argument('--cikti', default=os.path.join(DEPO, 'index.html'))
    a.add_argument('--diller', default=','.join(DILLER))
    a.add_argument('--eksik-tr', action='store_true')
    s = a.parse_args()
    dl = [d for d in DILLER if d in s.diller.split(',')]
    if 'tr' not in dl:
        raise SystemExit('Türkçe her zaman kitapta bulunur.')
    h = kur(dl, s.eksik_tr)
    with open(s.cikti, 'w', encoding='utf-8') as f:
        f.write(h)
    print('%s · %s · %.2f MB' % (s.cikti, ' '.join(dl), len(h.encode()) / 1e6))
