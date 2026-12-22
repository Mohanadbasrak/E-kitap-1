# -*- coding: utf-8 -*-
"""Çeviriyi kitabın tasarımında gösterir (yalnızca çevirmen için; kitaba girmez).

    python3 kaynak/onizle.py en              → /tmp/kitap-en.html
    python3 kaynak/onizle.py ar cikti.html   → cikti.html

Henüz çevrilmemiş girdiler Türkçesiyle görünür.
"""
import json
import os
import re
import sys

import ortak

AR_BICIM = '''
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=El+Messiri:wght@400..700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap">
<style>
:root{--head:'El Messiri','IBM Plex Sans Arabic',sans-serif;--sans:'IBM Plex Sans Arabic',sans-serif}
*{letter-spacing:0!important}
th,td{text-align:start}
svg text{direction:rtl}
svg text[text-anchor="start"],svg text:not([text-anchor]){text-anchor:end}
svg text[text-anchor="end"]{text-anchor:start}
</style>'''


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ortak.DILLER:
        raise SystemExit(__doc__)
    dil = sys.argv[1]
    cikti = sys.argv[2] if len(sys.argv) > 2 else '/tmp/kitap-%s.html' % dil
    kitap = open(os.path.join(ortak.KOK, '..', 'index.html'), encoding='utf-8').read()
    kitap = kitap.split('<template', 1)[0] + kitap[kitap.rfind('</template>') + 11:] if '<template' in kitap else kitap
    if dil == 'tr':
        print('Türkçe kitabın kendisi: index.html')
        return
    bas = kitap[:kitap.index('<body')]
    betik = kitap[kitap.rindex('<script>'):]
    resim = re.findall(r'data:image/webp;base64,[A-Za-z0-9+/=]+', kitap)
    iskelet = open(os.path.join(ortak.KOK, 'iskelet.html'), encoding='utf-8').read()
    tr, metin = ortak.dil_oku('tr'), ortak.dil_oku(dil)
    eksik = [k for k in tr if not metin.get(k)]
    for k in eksik:
        metin[k] = tr[k]
    sayfa = json.load(open(os.path.join(ortak.KOK, 'sayfalar.json'), encoding='utf-8'))
    govde = ortak.yerlestir(iskelet, metin, sayfa.get(dil, {}), None, dil)
    govde = re.sub(r'data-i="(\d+)"', lambda m: 'src="%s"' % resim[int(m.group(1))], govde)
    bas = re.sub(r'<html[^>]*>', '<html lang="%s"%s>' % (dil, ' dir="rtl"' if dil == 'ar' else ''), bas, count=1)
    bas = bas.replace('</head>', (AR_BICIM if dil == 'ar' else '') + '\n</head>')
    with open(cikti, 'w', encoding='utf-8') as f:
        f.write(bas + '<body>' + govde + betik)
    print('%s yazıldı · %d/%d girdi çevrildi' % (cikti, len(tr) - len(eksik), len(tr)))


if __name__ == '__main__':
    main()
