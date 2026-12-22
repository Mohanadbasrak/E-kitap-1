# -*- coding: utf-8 -*-
"""derle.py ve denetle.py'nin ortak işlevleri: metin dosyalarını okuma ve iskelete yerleştirme."""
import os, re, html

KOK = os.path.dirname(os.path.abspath(__file__))
DILLER = ('tr', 'en', 'ar')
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


def yerlestir(iskelet, metin, sayfa=None, eksik=None, dil='tr'):
    """İskeletteki ⟦id⟧ yerlerini doldurur. Öznitelik içindeki yerlerde etiketler atılır, tırnaklar kaçırılır."""
    def koy(m):
        k = m.group(1)
        if k.startswith('sayfa:'):
            return str((sayfa or {}).get(k[6:], ''))
        t = metin.get(k)
        if t is None:
            if eksik is not None:
                eksik.append(k)
            return ''
        t = tirnak(t, dil)
        once = iskelet[max(0, m.start() - 400):m.start()]
        ac, kapa = once.rfind('<'), once.rfind('>')
        if ac > kapa:  # etiketin içindeyiz: öznitelik değeri
            return kacis(duz(t)).replace('"', '&quot;')
        return kacis(duz(t) if m.group(2) else t)
    return YER.sub(koy, iskelet)
