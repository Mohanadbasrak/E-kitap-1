# -*- coding: utf-8 -*-
"""Çeviri denetimi.

Kullanım:
    python3 kaynak/denetle.py en            bütün İngilizce dosyalar
    python3 kaynak/denetle.py ar b03 b04    yalnız bu bölümler
    python3 kaynak/denetle.py en --kisa     yalnız özet

HATA   : düzeltilmeden kitaba girmez.
UYARI  : bakılmalı; bilinçli bir tercihse metin/<dil>/onay.txt dosyasına
         "id · kısa sebep" satırı yazılır, uyarı susar.
Çıkış kodu: hata ya da onaysız uyarı varsa 1.
"""
import json
import os
import re
import sys
from collections import Counter

import ortak

ETIKET = re.compile(r'</?[a-zA-Z][^>]*>')
YERTUTAN = re.compile(r'\{[a-z]+\}')
TURKCE = re.compile(r'[çğışöüÇĞİŞÖÜ]')
# Türkçe harfli kalabilecek özel adlar (İngilizce ve Arapçada)
TURKCE_IZIN = re.compile(r'Türkiye|Resmî Gazete|Gelir İdaresi Başkanlığı|Çıt Çıt|çıt çıt|Şamdan M\d+|ombré|Ombré|Jalapeño|mevlüt|kına|söz\b')

# Üç dilde de aynı yazılan adlar
OZEL = re.compile(r'\S+@\S+|cagearts\.com|WhatsApp|Golden Soya Wax|Pillar Soy Wax|Cage Art Studio|Mini Bubble|Lover|[Ff]rosting|[Bb]ergamot|Mango|Citronella|Amber|Yuma')

YASAK = {
    'ortak': [
        (r'\bCage Arts?\b(?! Studio)', 'marka adı her zaman "Cage Art Studio"'),
        (r'(?i)\betsy\b', 'Etsy anılmaz'),
        (r'(?i)jesmonit', 'Jesmonite anılmaz'),
        (r'(?i)\btoptan\b', 'toptan sözcüğü kullanılmaz'),
    ],
    'en': [
        (r'(?i)\bwholesal', 'wholesale kullanılmaz; "larger orders", "corporate orders" yazın'),
        (r'(?i)\bplatinum|\bplatin\b', 'silikon "platin" değil: "first-grade, soft, clear silicone"'),
        (r'(?i)vacuum', 'vakumlu döküm vurgusu yapılmaz'),
        (r'(?i)\bmould', 'Amerikan yazımı: mold'),
        (r'(?i)\bcolour|\bflavour|\bcentre\b|\bfibre\b|\bgrey\b|\bjewell', 'Amerikan yazımı kullanın'),
        (r'(?i)\blitre|\bmetre\b', 'Amerikan yazımı: liter, meter'),
    ],
    'ar': [
        (r'بالجمل[ةه](?!\s*التالية)', '"بالجملة" (toptan) kullanılmaz; "الطلبات الكبيرة / طلبات الشركات" yazın'),
        (r'بلاتين', 'silikon "platin" değil: "سيليكون عالي الجودة، ناعم وشفاف"'),
        (r'فاكيوم|تفريغ الهواء|شفط الهواء', 'vakumlu döküm vurgusu yapılmaz'),
        (r'[٠-٩۰-۹]', 'rakamlar Batı rakamı olmalı: 0–9'),
        (r'[کیگچپژڤ]', 'Farsça/Arapça dışı harf (ك ve ي yazın)'),
        (r'ـ', 'uzatma çizgisi (tatweel) kullanılmaz'),
        (r'→', 'sağdan sola yazıda ok yönü ← olmalı'),
        (r'[\u0600-\u06FF]\s*\?', 'Arapça soru işareti ؟ kullanın'),
        (r'[\u0600-\u06FF]\s*;(?!\w)', 'Arapça noktalı virgül ؛ kullanın'),
        (r'[\u0600-\u06FF]\s*,', 'Arapça virgül ، kullanın'),
        (r'°\s?C\b', 'Arapçada °م yazılır'),
        (r'\d\s?(?:kg|gr|g|cm|mm|ml|cc|L|lt)\b', 'birim Arapça olmalı: غ · كغ · سم · مم · مل · لتر'),
        (r'[\u200e\u200f\u202a-\u202e\u2066-\u2069]', 'gizli yön işareti koymayın; kitap bunu kendisi düzenler'),
    ],
}
BICIM = [
    (r'%\s?\d', 'yüzde işareti sayıdan sonra gelir: 8%'),
    (r'(?<![\d,.])\d{1,3},\d{1,2}(?!\d)', 'ondalık ayırıcı nokta olmalı: 0.5'),
    (r'(?<![\d.])\d{1,3}\.\d{3}(?![\d.])', 'binlik ayırıcı virgül olmalı: 1,000'),
    (r'(?<![\w-])\d+(?:[.,]\d+)?-\d+(?:[.,]\d+)?(?![\w-])', 'aralıkta kısa çizgi değil – kullanın: 55–65'),
    (r'\s{2,}', 'çift boşluk'),
    (r'[“”‘’„]', 'düz tırnak yazın ("…" ve \'); kitap bunları kendisi düzenler'),
    (r'\.\.\.', 'üç nokta için … kullanın'),
]


def sayilar(metin, dil):
    """Metindeki sayıları dilden bağımsız biçimde döndürür (Counter)."""
    m = ortak.duz(metin)
    m = re.sub(r'\+90 850', '0850', m)
    bul = []
    if dil == 'tr':
        kal = r'\d+(?:\.\d+){2,}|\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+,\d+|\d+\.\d+|\d+'
        for x in re.findall(kal, m):
            if re.fullmatch(r'\d{1,3}(?:\.\d{3})+(?:,\d+)?', x):
                x = x.replace('.', '').replace(',', '.')
            else:
                x = x.replace(',', '.')
            bul.append(x)
    else:
        kal = r'\d+(?:\.\d+){2,}|\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+\.\d+|\d+'
        for x in re.findall(kal, m):
            bul.append(x.replace(',', ''))
    return Counter(re.sub(r'^0+(?=\d)', '', x) if '.' not in x else x for x in bul)


def denge(metin):
    """Satır içi etiketler doğru açılıp kapanıyor mu?"""
    yigin = []
    for t in ETIKET.findall(metin):
        ad = re.match(r'</?([a-zA-Z0-9]+)', t).group(1).lower()
        if ad == 'br' or t.endswith('/>'):
            continue
        if t.startswith('</'):
            if not yigin or yigin.pop() != ad:
                return False
        else:
            yigin.append(ad)
    return not yigin


def onay_oku(dil):
    yol = os.path.join(ortak.KOK, 'metin', dil, 'onay.txt')
    onay = {}
    if os.path.exists(yol):
        for s in open(yol, encoding='utf-8'):
            m = re.match(r'\s*([a-z0-9]+-[a-z0-9-]+)\s*[·:|-]?\s*(.*)', s)
            if m and not s.lstrip().startswith('#'):
                onay[m.group(1)] = m.group(2).strip()
    return onay


def main():
    arg = [a for a in sys.argv[1:] if not a.startswith('--')]
    kisa = '--kisa' in sys.argv
    if not arg or arg[0] not in ('en', 'ar'):
        raise SystemExit(__doc__)
    dil, secili = arg[0], arg[1:] or list(ortak.BOLUMLER)
    terimler = json.load(open(os.path.join(ortak.KOK, 'terimler.json'), encoding='utf-8'))
    onay = onay_oku(dil)
    hata, uyari, onayli, tamam, toplam = [], [], [], 0, 0

    for b in secili:
        kaynak, _ = ortak.oku(os.path.join(ortak.KOK, 'metin', 'tr', b + '.txt'))
        toplam += len(kaynak)
        yol = os.path.join(ortak.KOK, 'metin', dil, b + '.txt')
        if not os.path.exists(yol):
            hata.append((b, 'DOSYA YOK: metin/%s/%s.txt (%d girdi)' % (dil, b, len(kaynak))))
            continue
        ceviri, yinelenen = ortak.oku(yol)
        for k in yinelenen:
            hata.append((k, 'id iki kez yazılmış'))
        for k in ceviri:
            if k not in kaynak:
                hata.append((k, 'kaynakta olmayan id'))
        for k, (tur, tr, _) in kaynak.items():
            if k not in ceviri:
                hata.append((k, 'çeviri eksik: ' + tr[:70]))
                continue
            c = ceviri[k][1]
            if not c:
                hata.append((k, 'çeviri boş: ' + tr[:70]))
                continue
            tamam += 1
            H = lambda x: hata.append((k, x))

            def U(x):
                (onayli if k in onay else uyari).append((k, x))
            # etiketler, bağlantılar, yer tutucular
            a, z = Counter(ETIKET.findall(tr)), Counter(ETIKET.findall(c))
            if a != z:
                H('etiketler farklı · eksik %s · fazla %s' % (list((a - z).elements()), list((z - a).elements())))
            elif not denge(c):
                H('etiketler yanlış sırada kapanıyor: ' + c[:90])
            if k != 'program-adet' and Counter(YERTUTAN.findall(tr)) != Counter(YERTUTAN.findall(c)):
                H('yer tutucular farklı: %s' % YERTUTAN.findall(tr))
            d = ortak.duz(c)
            if '<' in re.sub(ETIKET, '', c) or '>' in re.sub(ETIKET, '', c):
                H('açıkta < ya da > işareti var')
            # yasaklar ve biçim
            for kal, ne in YASAK['ortak'] + YASAK[dil]:
                m = re.search(kal, d)
                if m:
                    H('%s → "%s"' % (ne, d[max(0, m.start() - 15):m.end() + 15]))
            for kal, ne in BICIM:
                m = re.search(kal, d)
                if m and not (kal.startswith(r'(?<![\w-])\d+') and re.search(r'\d{4}-\d{2}', m.group(0))):
                    H('%s → "%s"' % (ne, d[max(0, m.start() - 12):m.end() + 12]))
            m = TURKCE.search(TURKCE_IZIN.sub('', d))
            if m:
                H('Türkçe harf kalmış: "%s"' % d[:80])
            # sayılar
            s1, s2 = sayilar(tr, 'tr'), sayilar(c, dil)
            eksik, fazla = s1 - s2, s2 - s1
            if dil == 'ar':  # Arapçada tekil ve ikil çoğu kez rakamsız yazılır: ساعة واحدة، ساعتان
                for n in ('1', '2'):
                    if eksik.get(n) and re.search(r'واحد|ان\b|ين\b|تا\b|تي\b|الأول|الثان|مر[ّ]?ة', d):
                        del eksik[n]
            if eksik or fazla:
                U('sayılar farklı · eksik %s · fazla %s · TR: %s' % (dict(eksik), dict(fazla), ortak.duz(tr)[:80]))
            # şema yazısı uzunluğu
            m = re.search(r'en çok ~(\d+) karakter', tur)
            if m:
                if len(d) > int(m.group(1)):
                    U('uzun: %d karakter, en çok %s · "%s"' % (len(d), m.group(1), d))
            # uzunluk oranı
            p = ortak.duz(tr)
            if len(p) > 60:
                o = len(d) / len(p)
                if o < (0.6 if dil == 'en' else 0.45) or o > (1.75 if dil == 'en' else 1.6):
                    U('uzunluk oranı olağan dışı (%.2f): eksik ya da eklenmiş bilgi olabilir' % o)
            # çevrilmemiş
            q = OZEL.sub('', p)
            if d == p and re.search(r'[a-zçğıöşü]{4}', q):
                U('Türkçesiyle aynı: "%s"' % d[:60])
            if dil == 'ar' and re.search(r'[a-zçğıöşü]{4}', q) and not re.search(r'[\u0600-\u06FF]', d) and d != p:
                U('Arapça harf yok: "%s"' % d[:60])
            # terimler
            if '@' not in tur and 'arama sözcükleri' not in tur:
                for t in terimler:
                    if re.search(t['tr'], p) and not re.search(t[dil], d):
                        U('terim: "%s" için beklenen /%s/ yok · "%s"' % (re.search(t['tr'], p).group(0), t[dil], d[:70]))

    kullanilmayan = [k for k in onay if k not in {x[0] for x in onayli}]
    if not kisa:
        for ad, liste in (('HATA', hata), ('UYARI', uyari)):
            for k, x in liste:
                print('%-5s %-10s %s' % (ad, k, x))
        for k in kullanilmayan:
            print('BİLGİ %-10s onay.txt içinde ama artık uyarı vermiyor' % k)
    print('\n%s · %d/%d girdi çevrildi · %d hata · %d uyarı · %d onaylı uyarı' % (
        {'en': 'İngilizce', 'ar': 'Arapça'}[dil], tamam, toplam, len(hata), len(uyari), len(onayli)))
    sys.exit(1 if hata or uyari else 0)


if __name__ == '__main__':
    main()
