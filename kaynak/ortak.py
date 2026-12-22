# -*- coding: utf-8 -*-
"""derle.py ve denetle.py'nin ortak işlevleri: metin dosyalarını okuma ve iskelete yerleştirme."""
import os, re, html

KOK = os.path.dirname(os.path.abspath(__file__))
DILLER = ('tr', 'en', 'ar')
DIL_AD = {'tr': 'Türkçe', 'en': 'English', 'ar': 'العربية'}
DIL_KOD = {'tr': 'TR', 'en': 'EN', 'ar': 'AR'}
BOLUMLER = ('arayuz', 'program', 'on', 'b00', 'b01', 'b02', 'b03', 'b04', 'b05', 'b06', 'b07', 'b08', 'b09', 'b10', 'ekler', 'kapanis')
BASLIK = re.compile(r'^=== ([a-z0-9]+-[a-z0-9-]+)(.*)$')
YER = re.compile(r'⟦([^⟧|]+)(\|duz)?⟧')


def oku(yol):
    """Bir metin dosyasını {id: (tür, metin, satır)} olarak okur; yinelenen id'leri de döndürür."""
    kayit, yinelenen, kimlik, tur, satir, ilk = {}, [], None, '', [], 0

    def kapat():
        if kimlik is None:
            return
        if kimlik in kayit:
            yinelenen.append(kimlik)
        kayit[kimlik] = (tur, re.sub(r'\s+', ' ', ' '.join(satir)).strip(), ilk)

    with open(yol, encoding='utf-8') as f:
        for no, s in enumerate(f, 1):
            m = BASLIK.match(s.rstrip('\n'))
            if m:
                kapat()
                kimlik, tur, satir, ilk = m.group(1), m.group(2).strip(' ·'), [], no
            elif kimlik is not None:
                satir.append(s.strip())
    kapat()
    return kayit, yinelenen


def dil_oku(dil):
    """Bir dilin bütün metinleri: {id: metin}. Dosya eksikse atlanır."""
    hepsi = {}
    for b in BOLUMLER:
        yol = os.path.join(KOK, 'metin', dil, b + '.txt')
        if os.path.exists(yol):
            for k, (_, m, _) in oku(yol)[0].items():
                hepsi[k] = m
    return hepsi


def kacis(m):
    """Metindeki yalın & işaretini HTML'e uygun yazar; hazır varlıklara dokunmaz."""
    return re.sub(r'&(?!(?:[a-zA-Z]+|#\d+|#x[0-9a-fA-F]+);)', '&amp;', m)


def duz(m):
    """Etiketsiz düz metin."""
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m)).strip()


def tirnak(m, dil):
    """Düz tırnakları dile göre dizer: İngilizce “ ” ‘ ’, Arapça « ». Türkçe metne dokunmaz."""
    if dil == 'tr' or ('"' not in m and "'" not in m):
        return m
    ac, kapa = ('«', '»') if dil == 'ar' else ('“', '”')
    parca = re.split(r'(<[^>]*>)', m)
    metin = ''.join(p for i, p in enumerate(parca) if i % 2 == 0)
    yeni, acik = [], False
    for i, c in enumerate(metin):
        once = metin[i - 1] if i else ' '
        sonra = metin[i + 1] if i + 1 < len(metin) else ' '
        if c == '"':
            acilabilir = not sonra.isspace() and sonra not in '.,;:!?،؛؟)'
            kapanabilir = not once.isspace() and once not in '(['
            acik = not kapanabilir if acik else acilabilir
            yeni.append(ac if acik else kapa)
        elif c == "'":
            tek = (once.isspace() or once in '("“«') and sonra.isalpha() and "'" in metin[i + 1:]
            yeni.append('‘' if tek else '’')
        else:
            yeni.append(c)
    yeni, sonuc, k = ''.join(yeni), [], 0
    for i, p in enumerate(parca):
        if i % 2:
            sonuc.append(p)
        else:
            sonuc.append(yeni[k:k + len(p)])
            k += len(p)
    return ''.join(sonuc)


# --- Arapça satırda Latin harfli adlar ve rakamlar ---------------------------------------------
# Tarayıcı, sağdan sola satırda "Golden Soya Wax 1 كغ" yazısındaki 1'i Latin adın parçası sanıp yerini değiştirir.
# Görünmeyen yön işaretleri her adı ve sayıyı kendi yerinde tutar. Çevirmen bunları yazmaz; derleme ekler.
ALM, LRI, PDI = '\u061c', '\u2066', '\u2069'
GIZLI = re.compile('[\u061c\u200e\u200f\u2060\u2066-\u2069]')
_LTR_TUT = re.compile(r'\+\d[\d ]{6,}\d|(?<![\w-])\d+-\d+(?![\w-])')     # telefon, parti numarası
_H = r"A-Za-z\u00c0-\u00d6\u00d8-\u00f6\u00f8-\u024f"          # Türkçe harfler de Latin harfidir
_LATIN = re.compile(rf"\d*[{_H}][{_H}0-9]*(?:(?: & |[ .@/&'’–-])\d*[{_H}][{_H}0-9]*)*")


def yon(m):
    """Arapça metne gizli yön işaretlerini koyar. Etiketlere ve &lt; gibi HTML varlıklarına dokunmaz."""
    varlik = []

    def sakla(x):                              # varlık tek bir karakter sayılsın ("lt" Latin sözcük sanılmasın)
        varlik.append(x.group(0))
        return '\ue000'
    m = re.sub(r'&(?:[a-zA-Z]+|#\d+|#x[0-9a-fA-F]+);', sakla, m)
    return re.sub('\ue000', lambda x: varlik.pop(0), _yon(m))


def _yon(m):
    parca = re.split(r'(<[^>]*>)', m)
    metin = ''.join(p for i, p in enumerate(parca) if i % 2 == 0)
    if not re.search(r'[0-9A-Za-z]', metin):
        return m
    once, sonra = {}, {}                       # konum -> eklenecek işaret
    for x in _LTR_TUT.finditer(metin):
        once[x.start()] = once.get(x.start(), '') + LRI
        sonra[x.end()] = PDI + sonra.get(x.end(), '')
    for x in _LATIN.finditer(metin):
        kalan = metin[x.end():].lstrip()
        if kalan and not re.match(r'[\u0621-\u064a]', kalan):
            sonra[x.end()] = sonra.get(x.end(), '') + ALM
    if re.match(r'\W*\d', metin) and not re.match(r'\W*\d+[A-Za-z]', metin):
        once[0] = ALM + once.get(0, '')
    if not once and not sonra:
        return m
    sonuc, k = [], 0
    for i, p in enumerate(parca):
        if i % 2:
            sonuc.append(p)
            continue
        for c in p:
            sonuc.append(once.pop(k, '') + c + sonra.pop(k + 1, ''))
            k += 1
    return ''.join(sonuc)


# --- Sayı ile birimi, "Bölüm 3.3" gibi göndermeler ve marka adı satır sonunda ayrılmasın --------
_BIRIM = {'tr': re.compile(r'(?<=\d) (?=(?:°C|kg|g|ml|cc|cm|mm|m|L|W|TL)(?![A-Za-zçğıöşüÇĞİÖŞÜ]))'),
          'en': re.compile(r'(?<=\d) (?=(?:°C|kg|g|ml|cc|cm|mm|m|L|W|TL)(?![A-Za-z]))'),
          'ar': re.compile(r'(?<=\d) (?=(?:°م|كغ|غ|مل|سم|مم|م|TL)(?![A-Za-z\u0621-\u064a]))')}


_GONDERME = {'tr': re.compile(r'\b(Bölüm|Tablo|Şekil|Ek|Form|Proje) (?=\d|[AB]\b)'),
             'en': re.compile(r'\b(Sections?|Chapters?|Tables?|Figures?|Appendix|Form|Project) (?=\d|[AB]\b)'),
             'ar': re.compile(r'(القسم|الفصل|الجدول|الشكل|الملحق|النموذج|المشروع) (?=[\u061c\u2066]?(?:\d|[أب](?![\u0621-\u064a])))')}


def bitisik(m, dil):
    """"65 °C", "60–100 g" gibi ölçüler, "Tablo 4.2", telefon numarası ve marka adı satır sonunda bölünmez."""
    parca = re.split(r'(<[^>]*>)', m)
    for i in range(0, len(parca), 2):
        p = _BIRIM[dil].sub('\u00a0', parca[i])
        p = re.sub(r'(?<=\d)–(?=\d|M\d)', '–\u2060', p)       # 6–8, M1–M11
        p = _GONDERME[dil].sub('\\1\u00a0', p).replace('Cage Art Studio', 'Cage\u00a0Art\u00a0Studio')
        parca[i] = re.sub(r'\+\d[\d ]{6,}\d|\b0\d{3} \d{3} \d\d \d\d\b', lambda t: t.group(0).replace(' ', '\u00a0'), p)
    return ''.join(parca)


def yerlestir(iskelet, metin, sayfa=None, eksik=None, dil='tr'):
    """İskeletteki ⟦id⟧ yerlerini doldurur. Öznitelik içindeki yerlerde etiketler atılır, tırnaklar kaçırılır."""
    def koy(m):
        k = m.group(1)
        if k.startswith('sayfa:'):
            return str((sayfa or {}).get(k[6:], ''))
        if k.startswith('dil:'):
            return {'ad': DIL_AD, 'kod': DIL_KOD}[k[4:]][dil]
        t = metin.get(k)
        if t is None:
            if eksik is not None:
                eksik.append(k)
            return ''
        t = tirnak(t, dil)
        if dil == 'ar':
            t = yon(t)
        t = bitisik(t, dil)
        once = iskelet[max(0, m.start() - 400):m.start()]
        ac, kapa = once.rfind('<'), once.rfind('>')
        if ac > kapa:  # etiketin içindeyiz: öznitelik değeri
            return GIZLI.sub('', kacis(duz(t)).replace('"', '&quot;'))
        return kacis(duz(t) if m.group(2) else t)
    return YER.sub(koy, iskelet)


# --- Sağdan sola düzende şemalar ---------------------------------------------------------------
def aynala(govde):
    """Şemaları sağdan sola okunacak biçimde aynalar; yazılar ve data-duz işaretli çizimler düz kalır.
    Böylece akış okları, çubuklar ve açıklama çizgileri Arapça okuma yönünü izler."""
    def ters(x):
        return 'matrix(-1 0 0 1 %g 0)' % (2 * float(x))

    def sema(m):
        bas, ic = m.group(1), m.group(2)
        en = float(re.search(r'viewBox="0 0 ([\d.]+) ', bas).group(1))
        if re.search(r'<text[^>]* transform=', ic):
            raise ValueError('şema yazısında transform var; aynalama bunu desteklemiyor: ' + bas)
        ic = re.sub(r'<text ([^>]*?)x="([\d.]+)"', lambda t: '<text transform="%s" %sx="%s"' % (ters(t.group(2)), t.group(1), t.group(2)), ic)
        ic = re.sub(r'<g data-duz="([\d.]+)">', lambda t: '<g transform="%s">' % ters(t.group(1)), ic)
        return '%s<g transform="translate(%g 0) scale(-1 1)">%s</g></svg>' % (bas, en, ic)
    return re.sub(r'(?<=<figure class="diag">)(\s*<svg [^>]*>)(.*?)</svg>', sema, govde, flags=re.S)


# --- Sözlük sırası -----------------------------------------------------------------------------
def sozluk_sirala(govde, dil):
    """Ekler'deki terim sözlüğünü o dilin alfabesine göre sıralar. Türkçe sıra iskeletteki gibidir."""
    if dil == 'tr':
        return govde

    def anahtar(b):
        t = GIZLI.sub('', html.unescape(duz(re.search(r'<dt>(.*?)</dt>', b, re.S).group(1)))).casefold()
        if dil == 'ar':
            t = re.sub('[\u064b-\u0652\u0640«»]', '', t)
            t = re.sub('[أإآٱ]', 'ا', t).replace('ة', 'ه').replace('ى', 'ي').replace('ؤ', 'و').replace('ئ', 'ي')
            t = re.sub(r'^ال', '', t)
        latin = bool(re.match(r'[a-z0-9]', t))
        return (latin if dil == 'ar' else False, t)

    def dizi(m):
        parca = re.findall(r'<div>.*?</div>', m.group(2), re.S)
        if re.sub(r'\s+', '', ''.join(parca)) != re.sub(r'\s+', '', m.group(2)):
            raise ValueError('sözlükte beklenmeyen içerik')
        return m.group(1) + '\n'.join(sorted(parca, key=anahtar)) + m.group(3)
    yeni, n = re.subn(r'(<dl class="gloss">)(.*?)(</dl>)', dizi, govde, flags=re.S)
    if n != 1:
        raise ValueError('terim sözlüğü bulunamadı')
    return yeni
