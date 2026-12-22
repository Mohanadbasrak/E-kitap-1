#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kitabın PDF'ini üretir ve baskı sayfalarını ölçer. Playwright (node) ve pypdf gerekir.

  python3 kaynak/pdf.py en --cikti kitap-en.pdf   index.html'den İngilizce PDF
  python3 kaynak/pdf.py ar --olc                  neredeyse boş kalan sayfaları giderir, sayfa numaralarını yazar
  python3 kaynak/pdf.py tr --denetle              sayfa numaralarını ve boş kalan sayfaları denetler

İçindekiler sayfasındaki numaralar sayfalar.json'dan, sıkı dizilen bölümler baski.json'dan gelir.
Metin değişince: derle.py → pdf.py --olc → derle.py → pdf.py --denetle.
"""
import argparse, base64, io, json, os, re, subprocess, sys, tempfile

from pypdf import PdfReader, PdfWriter
from pypdf.generic import DictionaryObject, NameObject, TextStringObject

from ortak import KOK, DILLER, GIZLI, dil_oku, duz

DEPO = os.path.dirname(KOK)
ON = {'tr': ('Kapak', 'Künye', 'İçindekiler'), 'en': ('Cover', 'Imprint', 'Contents'), 'ar': ('الغلاف', 'بيانات الكتاب', 'المحتويات')}
ANAHTAR = {
    'tr': 'mum yapımı, soya wax, silikon kalıp, mum esansı, Cage Art Studio, e-kitap',
    'en': 'candle making, soy wax, silicone molds, fragrance oil, Cage Art Studio, e-book',
    'ar': 'صناعة الشموع، شمع الصويا، قوالب سيليكون، زيوت عطرية، Cage Art Studio، كتاب إلكتروني',
}


def ayar(ad):
    with open(os.path.join(KOK, ad), encoding='utf-8') as f:
        return json.load(f)


def ayar_yaz(ad, dil, deger):
    """Yalnız bir dilin ayarını değiştirir; diller aynı anda ölçülebilir."""
    a = ayar(ad)
    a[dil] = deger
    with open(os.path.join(KOK, ad), 'w', encoding='utf-8') as f:
        f.write(json.dumps({d: a[d] for d in DILLER if d in a}, ensure_ascii=False, indent=1) + '\n')


def jpeg_yap(kitap, kalite=86):
    """PDF küçük kalsın diye gömülü WebP fotoğrafları aynı çözünürlükte JPEG'e çevirir."""
    from PIL import Image

    def cevir(m):
        im = Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert('RGB')
        b = io.BytesIO()
        im.save(b, 'JPEG', quality=kalite, optimize=True, subsampling=0)
        return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    return re.sub(r'data:image/webp;base64,([A-Za-z0-9+/=]+)', cevir, kitap)


def bas(kitap, dil, klasor, sik=None):
    """Tarayıcıda PDF'e basar; (PdfReader, başlık listesi, ham yol) döndürür."""
    html, ham, js = (os.path.join(klasor, ad) for ad in ('kitap.html', 'ham.pdf', 'basliklar.json'))
    with open(html, 'w', encoding='utf-8') as f:
        f.write(kitap)
    subprocess.run(['node', os.path.join(KOK, 'pdf.js'), html, dil, ham, js] + ([json.dumps(sik)] if sik is not None else []), check=True)
    with open(js, encoding='utf-8') as f:
        veri = json.load(f)
    if veri['hatalar']:
        raise SystemExit('sayfada betik hatası: ' + ' | '.join(veri['hatalar']))
    r = PdfReader(ham)
    imler = []

    def dolas(liste):
        for x in liste:
            if isinstance(x, list):
                dolas(x)
            else:
                imler.append((GIZLI.sub('', x.title or ''), r.get_destination_page_number(x)))
    dolas(r.outline)
    b = veri['basliklar']
    sade = lambda t: set(re.sub(r'\W+', '', GIZLI.sub('', t)))         # Chromium, Arapça başlıkta sözcüklerin sırasını değiştirir
    if len(imler) != len(b):
        raise SystemExit('PDF yer imi sayısı (%d) sayfadaki başlık sayısından (%d) farklı' % (len(imler), len(b)))
    for (t, s), h in zip(imler, b):
        if sade(t) != sade(h['ham']):
            raise SystemExit('PDF yer imi başlıkla eşleşmiyor: %r ≠ %r' % (t, h['ham']))
        h['sayfa'] = s
    return r, b, ham


def bolum_sayfalari(basliklar):
    """{bölüm id: basılı sayfa numarası} — her bölümün ilk başlığının sayfası."""
    s = {}
    for h in basliklar:
        if h['ust'] and h['ust'] not in ('kapak', 'icindekiler', 'kunye', 'kapanis'):
            s.setdefault(h['ust'], h['sayfa'] + 1)
    return s


def doluluk(ham, sayfa_sayisi):
    """Her sayfada, üst ve alt kenar yazıları dışında içeriğin indiği yer (0–1)."""
    veri = subprocess.run(['pdftoppm', '-r', '18', '-gray', ham], check=True, capture_output=True).stdout
    sonuc, k = [], 0
    while k < len(veri):
        m = re.match(rb'P5\s+(\d+)\s+(\d+)\s+255\s', veri[k:k + 40])
        en, boy = int(m.group(1)), int(m.group(2))
        ilk = k + m.end()
        satirlar = [veri[ilk + y * en:ilk + (y + 1) * en] for y in range(boy)]
        dolu = [y for y, s in enumerate(satirlar) if min(s) < 215 and .062 < y / boy < .938]
        sonuc.append((max(dolu) / boy - .06) / .88 if dolu else 0)
        k = ilk + en * boy
    if len(sonuc) != sayfa_sayisi:
        raise SystemExit('sayfa görüntüsü sayısı tutmuyor')
    return sonuc


AZ = .28            # bir sayfa bundan az doluysa boş kalmış sayılır
YALNIZ = {'b10': .45}   # son sayfasında tek reçete kalan bölüm de sıkı dizilir


def sikistir(kitap, dil, klasor, sik):
    """Son sayfası neredeyse boş kalan bölümleri sıkı dizer: önce "tight", yetmezse "tighter"."""
    for _ in range(4):
        r, basliklar, ham = bas(kitap, dil, klasor, sik)
        bolum = bolum_sayfalari(basliklar)
        d, ilk = doluluk(ham, len(r.pages)), sorted((s, k) for k, s in bolum.items())
        ilk.append((len(r.pages), ''))
        kalan = {k: d[ilk[i + 1][0] - 2] for i, (s, k) in enumerate(ilk[:-1]) if ilk[i + 1][0] - 1 > s and d[ilk[i + 1][0] - 2] < YALNIZ.get(k, AZ)}
        yeni = dict(sik)
        for k in kalan:
            if k.startswith(('b', 'ekler')) and sik.get(k) != 'tighter':
                yeni[k] = 'tighter' if sik.get(k) == 'tight' else 'tight'
        print('  %d sayfa · son sayfası az dolu: %s' % (len(r.pages), ', '.join('%s (%%%d)' % (k, v * 100) for k, v in kalan.items()) or 'yok'))
        if yeni == sik:
            break
        sik = yeni
    return sik


def yer_imleri(r, basliklar, dil):
    """Temiz yer imleri ve belge bilgisi."""
    metin = {k: GIZLI.sub('', duz(v)) for k, v in dil_oku(dil).items()}
    w = PdfWriter(clone_from=r)
    if '/Outlines' in w._root_object:
        del w._root_object['/Outlines']
    w.add_outline_item(ON[dil][0], 0)
    bolum, alt, sayac = None, None, [0, 0, 0]
    for h in basliklar:
        if h['duzey'] == 1:
            continue
        if h['duzey'] == 2:
            if h['ust'] == 'kunye' or h['ust'] == 'icindekiler':
                ad = ON[dil][1] if h['ust'] == 'kunye' else ON[dil][2]
            elif re.match(r'b\d\d$', h['ust']):
                ad = '%s · %s' % (h['ust'][1:], h['metin'])
            else:
                ad = '%s · %s' % (h['etiket'], h['metin']) if h['etiket'] else h['metin']
            bolum, alt = w.add_outline_item(ad, h['sayfa']), None
            sayac[0] += 1
        elif h['duzey'] == 3 and bolum is not None:
            no = h['no']
            ad = h['metin'] if not re.search(r'\d', no) else ('%s %s' if re.match(r'\d+\.\d+$', no) else '%s · %s') % (no, h['metin'])
            alt = w.add_outline_item(ad, h['sayfa'], parent=bolum)
            sayac[1] += 1
        elif h['recete'] and '/' in h['recete']:
            w.add_outline_item('%s · %s' % (h['recete'].split('/')[0].strip(), h['metin']), h['sayfa'], parent=alt or bolum)
            sayac[2] += 1
    w.pdf_header = '%PDF-1.7'
    w.page_mode = '/UseOutlines'
    w.add_metadata({'/Title': metin['program-kosu'], '/Author': 'Cage Art Studio', '/Subject': metin['program-paylasim'],
                    '/Keywords': ANAHTAR[dil], '/Creator': 'Cage Art Studio'})
    w._root_object[NameObject('/Lang')] = TextStringObject(dil)
    if dil == 'ar':                              # iki sayfalı görünümde kitap sağdan açılır
        w._root_object[NameObject('/ViewerPreferences')] = DictionaryObject({NameObject('/Direction'): NameObject('/R2L')})
    return w, sayac


def main():
    a = argparse.ArgumentParser(description='Kitabın PDF\'ini üretir, sayfalarını ölçer.')
    a.add_argument('dil', choices=DILLER)
    a.add_argument('--html', default=os.path.join(DEPO, 'index.html'))
    a.add_argument('--cikti', help='PDF bu dosyaya yazılır')
    a.add_argument('--olc', action='store_true', help='boş kalan sayfaları gider, sayfa numaralarını sayfalar.json\'a yaz')
    a.add_argument('--denetle', action='store_true', help='numaraları ve boş kalan sayfaları denetle')
    s = a.parse_args()
    with open(s.html, encoding='utf-8') as f:
        kitap = f.read()
    with tempfile.TemporaryDirectory() as t:
        sik = None
        if s.olc:
            sik = sikistir(kitap, s.dil, t, ayar('baski.json').get(s.dil, {}))
            ayar_yaz('baski.json', s.dil, dict(sorted(sik.items())))
        r, basliklar, ham = bas(jpeg_yap(kitap) if s.cikti else kitap, s.dil, t, sik)
        olculen, kayitli = bolum_sayfalari(basliklar), ayar('sayfalar.json').get(s.dil, {})
        print('%s: %d sayfa · numaralar %s' % (s.dil, len(r.pages), 'güncel' if kayitli == olculen else 'DEĞİŞTİ'))
        if kayitli != olculen:
            print('  ' + ' '.join('%s:%s→%s' % (k, kayitli.get(k, '–'), v) for k, v in olculen.items() if kayitli.get(k) != v))
        if s.olc:
            ayar_yaz('sayfalar.json', s.dil, olculen)
        if s.denetle:
            bas_sayfa = {v - 1: k for k, v in olculen.items()}
            az = [(i + 1, round(d * 100)) for i, d in enumerate(doluluk(ham, len(r.pages))) if d < AZ and 0 < i < len(r.pages) - 1]
            print('  yüzde 28\'den az dolu sayfalar: ' + (', '.join('s.%d (%%%d)%s' % (n, d, ' ← sonraki: ' + bas_sayfa[n] if n in bas_sayfa else '') for n, d in az) or 'yok'))
        if s.cikti:
            w, sayac = yer_imleri(r, basliklar, s.dil)
            with open(s.cikti, 'wb') as f:
                w.write(f)
            print('  %s · %.1f MB · yer imleri: %d bölüm, %d alt başlık, %d reçete' % (s.cikti, os.path.getsize(s.cikti) / 1e6, *sayac))


if __name__ == '__main__':
    main()
