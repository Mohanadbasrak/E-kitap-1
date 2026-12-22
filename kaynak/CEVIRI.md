# Çevirmen kılavuzu

Bu klasör, Cage Art Studio'nun **Mum Yapımı — Sıfırdan Sanata** kitabının metin kaynağıdır. Kitap tek bir web sayfasıdır; aynı bağlantıda Türkçe, İngilizce ve Arapça okunur. Tasarım, şemalar ve hesaplayıcılar üç dilde ortaktır. Çevirmen yalnızca metni yazar.

**Hedef:** Okur, kitabın çeviri olduğunu fark etmemeli. İngilizcesi İngilizce, Arapçası Arapça yazılmış gibi okunmalı; bilgi ise Türkçesiyle birebir aynı kalmalı.

## 1. Dosyalar

```
kaynak/metin/tr/*.txt     Türkçe asıl metin (değiştirilmez)
kaynak/metin/en/*.txt     İngilizce çeviri (aynı dosya adları)
kaynak/metin/ar/*.txt     Arapça çeviri (aynı dosya adları)
kaynak/SOZLUK.md          ürün adları ve terimler (uyulması zorunlu)
kaynak/denetle.py         denetim aracı
kaynak/derle.py           metinlerden kitabı (index.html) kurar
kaynak/sema.js            şema yazılarının çizime sığıp sığmadığını ölçer
```

Dosyalar kitap sırasıyla: `on` (kapak, künye, önsöz, cep kartı), `b00`–`b10` (bölümler), `ekler`, `kapanis`, `arayuz` (düğmeler ve ortak yazılar), `program` (hesaplayıcı ve arama motoru metinleri).

Her girdi bir başlık satırı ve altındaki metindir:

```
=== b03-222 · şema yazısı · Şekil 3.5 · en çok ~89 karakter
~3 °C sıcak

=== b03-234 · paragraf
Ayırdığınız wax'ı … <strong>yalnızca ilk döküm seviyesine kadar</strong> doldurun.
```

- Başlık satırını olduğu gibi kopyalayın. Altına çeviriyi yazın. **Hiçbir girdi atlanmaz, birleştirilmez, eklenmez.**
- `<strong>`, `<em>`, `<b>`, `<small>`, `<br>`, `<a href="#…">` etiketleri çeviride de aynen bulunur; sayıları ve `href` değerleri değişmez. Etiket, aynı anlamı taşıyan sözcükleri sarar; yeri cümleye göre değişebilir.
- Başlıklardaki `<em>` renkli yazılan vurgudur. Tek bir vurgu olarak, başlığın doğal olarak vurgulanan sözcüğünde kalsın.
- `{n}`, `{bolum}`, `{par}`, `{st}` yer tutucuları aynen kalır.

Başlık satırındaki bilgiler çeviriye yardım içindir:

| Bilgi | Anlamı |
|---|---|
| `şema yazısı · en çok ~N karakter` | Çizimin içindeki yazı. N'yi aşarsa çizimden taşar; daha kısa bir karşılık bulun. Art arda gelen şema yazıları çoğu kez tek cümlenin satırlarıdır: cümleyi bütün çevirip aynı sayıda satıra bölün. |
| `N yerde` | Aynı metin kitapta N yerde geçer; hepsine uymalı. |
| `sütun: …` | Tablo hücresinin sütunu. Hücreler kısa yazılır. |
| `fotoğraf açıklaması`, `ekran okuyucu etiketi` | Görme engelli okura okunur. Fotoğrafta görüneni sade bir cümleyle anlatın. |
| `arama sözcükleri` | Sorun arama kutusunda aranır. Çevirmeyin; o dilde birinin bu sorun için yazacağı sözcükleri küçük harfle, boşlukla ayırarak yazın (eş anlamlılar ve yaygın yanlış yazımlar dahil). |
| `üst çubukta kısa bölüm adı` | Telefonda dar yere sığmalı: en çok 2–3 kısa sözcük. |
| `rozet`, `numara` (tek harf) | Yanındaki adın baş harfi; çevrilen adın baş harfini yazın. |

## 2. Değişmez içerik kuralları

Bunlar marka sahibinin kurallarıdır; çeviride de aynen geçerlidir.

1. Marka adı her zaman **Cage Art Studio**. Asla "Cage Art" tek başına yazılmaz. Arapçada da Latin harfleriyle yazılır.
2. Pillar Soy Wax dökümü: **genellikle 55–65 °C; oda soğuksa 70 °C'ye kadar.** Kalıptan çıkarma: **genellikle 3–5 saat (kalıbın boyutuna göre).** Yakmadan önce **en az 24 saat.**
3. Kesik gelen kalıplar yalnızca **Şamdan M1–M11 ve Hayalet Şamdan**; diğerleri kesiksiz gelir. Kesim dökümden önce, arkadan ya da yandan, maket bıçağıyla yapılır; sonra kalıp para lastiği veya koli bandıyla sarılır.
4. Silikon "platin" değildir: **birinci kalite, yumuşak ve şeffaf silikon.**
5. Jesmonite, Etsy, vakumlu döküm anılmaz. Taş tozu ve beton karışım oranı verilmez. Fitil ya da silikon kalıp yapımı öğretilmez.
6. "Toptan" ve karşılıkları (wholesale, بالجملة) kullanılmaz; kurumsal ya da çok adetli sipariş denir.
7. Kaynakça, dış bağlantı ya da Türkçesinde olmayan bilgi eklenmez.

## 3. Ses

Sıcak, samimi, cesaret veren; bilgili bir ustanın yanınızda anlatması gibi. Abartılı vaat, reklam dili ve kurumsal soğukluk yoktur. Cümleler kısadır; her kuralın sebebi söylenir.

- Cümleyi değil anlamı çevirin. Türkçe cümle kalıbını, sözcük sırasını, edilgen yapıyı taşımayın.
- Atasözü, benzetme ve başlık oyunlarını o dilde aynı etkiyi veren doğal bir karşılıkla yazın.
- Güvenlik uyarıları (ateş, sıcaklık, su, dondurucu, bebek ve evcil hayvan) yumuşatılmaz, kısaltılmaz.
- Aynı terim kitap boyunca aynı karşılıkla yazılır (`SOZLUK.md`).

**İngilizce.** Amerikan İngilizcesi (mold, color, center). Okura "you" diye, doğal kısaltmalarla (don't, you'll) seslenilir. Başlıklarda cümle düzeni: ilk sözcük ve özel adlar büyük harfle başlar ("Pouring and the second pour"). Seri virgülü kullanılır.

**Arapça.** Çağdaş, sade ve akıcı Fusha; lehçe yok. Okura tekil "أنت" ve emir kipiyle seslenilir (اسكب، اترك، قِس), sitenin Arapça sayfalarındaki gibi. "يتم + مصدر" ve "قم بـ" gibi çeviri kokan kalıplardan kaçının; doğrudan fiili kullanın. "شمع" malzeme, "شمعة / شموع" üründür. Hareke yalnızca yanlış okunabilecek sözcüklerde (صُبّ، قِس، مُذاب). Hemze, tâ-i merbûta, sayı–isim uyumu (3–10 çoğul, 11 ve üstü tekil) eksiksiz olmalı.

## 4. Biçim

| | Türkçe | English | العربية |
|---|---|---|---|
| yüzde | %8 | 8% | 8% |
| ondalık | 0,5 | 0.5 | 0.5 |
| binlik | 1.000 | 1,000 | 1,000 |
| aralık (kısa çizgi değil, –) | 55–65 °C | 55–65 °C | 55–65 °م |
| rakam | 0–9 | 0–9 | 0–9 (Batı rakamı) |
| birim | g, kg, ml, cc, cm, dk, saat | g, kg, ml, cc, cm, min, hours | غ، كغ، مل، سم، دقيقة، ساعة |
| para | 2.500 TL | 2,500 TL | 2,500 TL |
| tarih | 24 Kasım | November 24 | 24 نوفمبر |
| ok | → | → | ← |
| telefon | 0850 309 45 24 | +90 850 309 45 24 | +90 850 309 45 24 |

- Ölçü sistemi metriktir; °F, ons ya da inç eklenmez.
- Tırnaklar düz yazılır (`"…"`, `'`); kitap bunları İngilizcede “ ”, Arapçada « » olarak kendisi dizer.
- Arapçada ، ؛ ؟ kullanılır; uzatma çizgisi (ـ) ve gizli yön işareti konmaz. Dik harf, eğik harf ayrımı yoktur.
- Hesaplamalar aynı sırayla yazılır: `500 × 0.08 = 40`.

## 5. Yerelleştirme

- İç göndermelerde numara değişmez: Bölüm 3.4 → Section 3.4 → القسم 3.4.
- Bölüm 9'daki yasal ve mali bilgiler Türkiye içindir. Çeviride bunun Türkiye'ye ait olduğu açıkça yazılır; başka ülkenin kuralı eklenmez. TL fiyatları ve tarihleri değişmez.
- Türkiye'ye özgü günler `SOZLUK.md` bölüm 8'deki gibi kısaca anlaşılır kılınır.
- Künye: "2.0.0 · Kasım 2026" → "2.0.0 · December 2026" / "2.0.0 · ديسمبر 2026". "Önceki sürüm: 1.0.0" satırı → "Original edition: Turkish, November 2026" / "الطبعة الأصلية: التركية، نوفمبر 2026".
- Dil üzerine kurulu notları (örneğin "soya balmumu" ifadesinin yanlışlığı) o dilin okuruna anlamlı gelecek biçimde yazın.
- `program-adet` çoğul biçimleri: İngilizce `one: {n} candle | other: {n} candles`; Arapça `one: … | two: … | few: … | many: … | other: …`.

## 6. Denetim

```
python3 kaynak/denetle.py en b03      bir bölüm
python3 kaynak/denetle.py en          bütün kitap
python3 kaynak/derle.py --cikti /tmp/deneme.html     kitap tasarımında önizleme; dili sayfanın üstünden seçin
node kaynak/sema.js /tmp/deneme.html en               şema yazıları sığıyor mu?
```

`denetle.py`; eksik girdiyi, bozuk etiketi, farklı sayıyı, yasak sözcüğü, kalan Türkçe harfi, uzun şema yazısını ve sözlük dışı terimi bulur.

- **HATA** sıfırlanmadan bölüm bitmiş sayılmaz.
- **UYARI** gerçekten bilinçli bir tercihse `metin/<dil>/onay.txt` dosyasına `id · kısa sebep` satırı eklenir. Yanlış alarm için metni bozmayın.
- Araç yalnızca biçimi görür. Anlam, akıcılık ve doğallık ancak okuyarak denetlenir.

## 7. Çalışma sırası

1. Kılavuzu, sözlüğü ve Türkçe metnin tamamını okuyun. Kitabı tasarımıyla görün.
2. Baştan sona **tek bir kalemden** çıkmış gibi, bölüm bölüm çevirin. Her bölümde denetleyiciyi çalıştırıp kaydedin.
3. Çeviri bitince bağımsız gözle üç okuma yapılır: Türkçesiyle satır satır karşılaştırma (anlam, sayı, eksik), yalnız çeviriyi okuyan ana dil editörü (akıcılık, doğallık, dil bilgisi), terim ve üslup birliği.
4. Bulgular düzeltilir, denetleyici bütün kitapta 0 hata ve 0 uyarı verir.
5. `metin/<dil>/notlar.md` dosyasına önemli tercihler ve Türkçe metinde fark edilen olası hatalar yazılır. Türkçe metin değiştirilmez.
