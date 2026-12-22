# Mum Yapımı — Sıfırdan Sanata

**Cage Art Studio** tarafından hazırlanan *Sıfırdan Mum Yapımı ve Satış Rehberi* e-kitabı. Türkçe, İngilizce ve Arapça, aynı bağlantıda.

- **Canlı sürüm** (GitHub Pages, `main` dalından yayınlanır):

  | Dil | Bağlantı |
  |---|---|
  | Türkçe | https://mohanadbasrak.github.io/E-kitap-1/ |
  | İngilizce | https://mohanadbasrak.github.io/E-kitap-1/?lang=en |
  | Arapça | https://mohanadbasrak.github.io/E-kitap-1/?lang=ar |

- **Güncel sürüm:** 2.0.0 (Türkçe Kasım 2026, İngilizce ve Arapça Aralık 2026)
- **Biçim:** Tek dosya `index.html`. Üç dilin metni ve fotoğraflar dosyanın içindedir, ek dosya gerekmez.

> `main` dalına yapılan her push canlı kitabı değiştirir. Değişiklikleri önce ayrı bir dalda hazırlayın.
> `index.html` dosyasını elle değiştirmeyin; `kaynak/` klasöründeki metinlerden kurulur (aşağıda "Kitabı düzenleme").

---

## Kitabı kullanma

| Ortam | Nasıl? |
|---|---|
| Dil değiştirme | Üst çubuktaki dil düğmesi (TR / EN / AR). Okuduğunuz yer, hesaplayıcılara yazdığınız sayılar ve işaretlediğiniz listeler korunur. Seçiminiz hatırlanır. Dil bağlantıları kapakta ve İçindekiler menüsünde de vardır. |
| Telefon / tablet | Bağlantıyı açın. Üstteki **İçindekiler** düğmesi tüm bölümlere götürür. **Aa** yazı boyutunu değiştirir. Kitap, kaldığınız bölümü hatırlar. |
| Bilgisayar | Aynı bağlantı. Hesaplayıcılar sayfanın içinde çalışır. |
| A4 baskı / PDF | İçindekiler menüsündeki **A4 yazdır / PDF** düğmesi ya da tarayıcının Yazdır komutu. Açık olan dilde basılır. Chrome ile Türkçe 112, İngilizce 115, Arapça 112 sayfa çıkar. İçindekiler sayfa numaralıdır; her sayfada üst bilgi ve sayfa numarası bulunur. Hesaplayıcılar baskıda formül kutusuna dönüşür. |

---

## Kitabı düzenleme

Kitabın metni, tasarımı ve fotoğrafları `kaynak/` klasöründedir. Bir cümleyi değiştirmek için ilgili dosyayı düzenleyip kitabı yeniden kurun:

```
kaynak/metin/tr|en|ar/*.txt   üç dilin metni; bölüm bölüm, her paragraf ayrı girdi
kaynak/gorsel/                fotoğraflar
kaynak/iskelet.html           sayfa düzeni ve şemalar (üç dilde ortak)
kaynak/stil.css, kitap.js     tasarım, dil seçimi ve hesaplayıcılar
kaynak/SOZLUK.md, CEVIRI.md   terimler ve çeviri kuralları
```

1. Metni değiştirin. Aynı girdiyi (örneğin `b03-222`) üç dilde de güncelleyin.
2. Çeviriyi denetleyin: `python3 kaynak/denetle.py en` ve `python3 kaynak/denetle.py ar`.
3. Kitabı kurun: `python3 kaynak/derle.py`.
4. Baskı sayfalarını ölçüp yeniden kurun: `python3 kaynak/pdf.py tr --olc` (sonra `en` ve `ar`), ardından yine `python3 kaynak/derle.py`.
5. PDF almak için: `python3 kaynak/pdf.py en --cikti kitap-en.pdf`.

Ölçüm ve PDF için Node.js, Playwright ve Python'da `pypdf` ile `Pillow` gerekir.

---

## Sürüm geçmişi

### [2.0.0 · İngilizce ve Arapça] — 2026-12-22

Kitabın tamamı İngilizceye ve Arapçaya çevrildi. Çeviri sırasında Türkçe metin de satır satır okundu; bulunan hatalar üç dilde birlikte düzeltildi (aşağıda).

- **Aynı bağlantıda üç dil.** Üst çubuğa dil düğmesi eklendi. Dil değişince okunan yer korunur; hesaplayıcılara girilen sayılar, işaretlenen listeler ve açık kartlar taşınır. Her dilin kendi bağlantısı da var (`?lang=en`, `?lang=ar`).
- **Eksiksiz çeviri.** Metin, 34 fotoğrafın açıklaması, 22 şemanın yazıları, tablolar, hesaplayıcılar, sorun arama kutusu, formlar ve sözlük üç dilde. Sözlük her dilde kendi alfabesine göre sıralı.
- **Arapça sağdan sola.** Sayfa düzeni, menü ve şemaların okuma yönü Arapçaya göre çevrildi.
- **Yazı tipleri cagearts.com ile aynı:** Türkçe ve İngilizcede Manrope ve Inter Tight; Arapçada sitenin Arapça sayfalarındaki El Messiri ve IBM Plex Sans Arabic.
- **Türkiye'ye özgü bilgiler** (etiket mevzuatı, vergi, TL fiyatları, özel günler) çeviride Türkiye'ye ait olduğu belirtilerek verildi.
- **Baskı:** Her dil A4 olarak basılabilir; içindekiler numaraları her dil için ayrı ölçüldü. PDF'in sayfa düzeni üç dilde de elden geçirildi: kısım başlığı ile üstündeki çizgi, liste ile onu tanıtan cümle artık ayrılmıyor; kısa tablolar bölünmüyor, uzun tablolar en az üç satırla bölünüyor; sayfa başında tek satır, sayfa sonunda boş çerçeve kalmıyor; reçeteler sayfa başına iki tane ve fotoğrafları aynı boyda.
- **Kaynak dosyalar:** Kitap artık `kaynak/` klasöründeki metin dosyalarından kuruluyor.
- **Küçük düzeltmeler (üç dilde):** Sayfa kenarında beliren ince gri çizgi giderildi. Bölüm bağlantıları doğru başlığa iniyor. Dik fotoğraflar yüklenirken sayfa kaymıyor. Önsözdeki alt başlığın sözcük aralığı ve etiket şemasındaki boş çubuk düzeltildi. Proje A ve B kartlarında başlık kartın ortasından değil başından başlıyor. İki ve üç sütunlu tablolar artık telefon ekranına sığıyor; daha geniş olanların altında "yana kaydırın" ipucu var. Sayı ile birimi ("0,1 g", "55–65 °C"), aralıklar ("%6–8", "M1–M11"), "Bölüm 3.3" gibi göndermeler ve marka adı satır sonunda ayrılmıyor. Sorun aramada kesme işaretinin biçimi fark etmiyor. "Kaldığınız yerden devam edin" kutusu telefonda dağılmıyor, arama kutusundaki ipucu ekrana sığıyor. Bölüm 10'un açılışında reçete numaraları yazıyor (1–7 kap, 8–16 kalıp).

#### Türkçe metindeki düzeltmeler

**Etiket ve mevzuat (Bölüm 09)**

- **Telefon numarası:** Etiketteki üretici bilgilerine eklendi; yönetmelik ad ve adresle birlikte telefonu da istiyor. Örnek etiket (Şekil 9.4) de güncellendi.
- **SEA Yönetmeliği'nin künyesi:** Yönetmelik 11.12.2013 tarihli ve 28848 mükerrer sayılı Resmî Gazete'de. Kitapta yazan 10.12.2020 / 31330 mükerrer ise onu değiştiren yönetmelik. İkisi de yazıldı.
- **H317 cümlesi** resmî metindeki gibi: "Alerjik cilt reaksiyonlarına yol açabilir." Türkiye'de satılan mumda bu ifadelerin Türkçe yazılacağı eklendi.

**Güvenlik**

- Yanan iki mumun arası her yerde "en az 8 cm"; bazı yerlerde "yaklaşık" deniyordu.
- Küçük kalıp mumlarına ayrı bir söndürme sınırı kondu (Bölüm 06 ve 08): yeniyken 10 cm'den kısa olanlar kenarlı, ısıya dayanıklı bir tabakta yakılıyor ve 1,3 cm kalınca söndürülüyor. Daha uzunlarda sınır yine 5 cm. Eskiden tek sınır buydu; 6 cm'lik Büyük Bubble yalnızca 1 cm yanabiliyordu.
- Gönderim kontrolünde yanıcı süsler hem paketin dışında olmalı hem de yakmadan önce çıkarılacağı yazmalı. Eskiden biri yetiyordu.
- Mika, sedef ve simin yalnızca dekoratif mumun dışında kullanılacağı açıkça yazıldı.
- Benmaride de termometreyle izleme, dökerken eldiven ve hediye paketlerini yanan mumdan uzak tutma uyarıları eklendi (Bölüm 00, Şekil 0.2 ve 9.9).

**Hesap ve ölçüler**

- **Stearik hesabı (Bölüm 04, baskıdaki formül):** "Wax × 0,10" yerine "Wax ÷ 11 (parafinin %10'u)". Ekrandaki hesaplayıcı zaten doğruydu.
- **"Elimdeki wax" formülü (Bölüm 04):** Kullanılan wax'ın nasıl bulunduğu yazıldı; not, ikinci döküm payını da anıyor.
- **Form 4 (Ekler):** Wax satırı "gram ÷ 1.000 × kg fiyatı". Döküm sayısına yalnızca kalıbın fiyatı bölünüyor.
- **Mini Bubble'ın malzeme maliyeti (Bölüm 09):** Yaklaşık 34 TL yerine 37 TL; kalıpta kullanılan Pillar Soy Wax ve ince fitille hesaplandı.
- **Mini Bubble'ın ölçüsü (Tablo 3.2):** Kitaptan çıkarıldı. Kenarı 3,5 cm olan bir mum 47 g gelemez; kalıp ölçülünce doğru değer yazılacak.
- **Örnek etikette yanma süresi (Şekil 9.4):** 150 g mum için ~30 yerine ~20 saat.
- **Reçeteler (Bölüm 10):** Zencefil 4,6 g, üçlü yılbaşı seti yaklaşık 200 g.
- **Su yöntemi (Şekil 3.4):** 451 g'ın wax ile esansın toplamı olduğu yazıldı.

**Yapım bilgisi**

- **Esans karıştırma süresi** her yerde 2 dakika; bazı yerlerde "1–2 dakika" yazıyordu.
- **Esans harmanları (Bölüm 05):** Jel mumda ve parafin sütunda sınırın daha düşük olduğu hatırlatıldı.
- **Soğutma ve ılıtma:** Oda her yerde 20–24 °C, cam kap yaklaşık 38 °C. Bölüm 04'teki not, ılık camın yararını söyleyecek biçimde düzeltildi.
- **Kesim (Bölüm 03, Şekil 3.2 ve soru tablosu):** "İlk dökümden önce" yerine "dökümden önce, kalıp boşken". Sonradan kesilen kalıplar için de geçerli olduğu artık açık.
- **Fitil takma (Bölüm 02 ve Şekil 3.3):** Şema yazısı adımlarla aynı: kancalı iğne dipteki delikten girer, fitili takıp geri çeker.
- **Döküm sıcaklığı:** Bölüm 02'nin özet kutusunda 55–60 °C'nin Golden Soya Wax için, Bölüm 07'de 55–65 °C'nin Pillar Soy Wax için olduğu yazıldı. "Eridiği anda dökmeyin" uyarısındaki 45–50 °C kaldırıldı; asıl hata, wax'ı ısıtmadan dökmek.
- **Dinlendirme (Bölüm 02):** Kapağın 24 saat dolunca kapatılacağı yazıldı.
- **Fitil boyu (Bölüm 07 ve 08):** 0,5 cm pamuk fitil, 3–5 mm ahşap fitil için.
- **Yanma testi (Bölüm 08):** En az 4 döngü. 2,5 cm'yi geçen alev uygun sayılmıyor; havuz kenara ulaşmalı ya da en çok 6 mm uzağında kalmalı.
- **Ombre reçetesi (Bölüm 10):** Esans, kitabın kuralına uygun olarak boyadan sonra ekleniyor.

**Fotoğraf ve şemalar**

- Fotoğraf açıklamaları fotoğrafta görünenle eşleştirildi (Şekil 1.4, 1.6, 1.8, 2.3–2.5, 5.1, 5.4, 8.2, 8.4, 9.7). Bubble mumun biçimi "kürelerden oluşan küp" diye tarif edildi.
- Şekil 9.1'de iki çubuk aynı ölçekte çizildi. Şekil 8.5'te ince fitilli mumun havuzu artık kenara ulaşmıyor. Şekil 5.2 ve 8.3'te yazılar çizimin kenarına değmiyor.

**Yazım:** "Stearin", "%100 doğal", "mumun çapı / kabın iç çapı" gibi birkaç küçük düzeltme.

### [2.0.0] — 2026-11-19

Kitap baştan sona yeniden yazıldı ve yeniden tasarlandı. İçerik; cagearts.com blogundaki mum yazıları, Akademi, Sıkça Sorulan Sorular, Silikon Kalıp Kullanım Talimatı ve Kalıp Nasıl Kesilir sayfalarıyla uyumlu hâle getirildi.

#### Tasarım

- **cagearts.com'un tasarımı birebir uygulandı.**
  - Yazı tipleri sitedekiyle aynı: başlıklarda **Manrope** (700), metinde **Inter Tight**. Vurgu kelimesi italik değil, sitedeki gibi düz ve turuncu.
  - Renkler: sıcak siyah `#1F1A16`, beyaz, marka turuncusu `#E34E05`; sitedeki gri paneller (`#F3F2F0`) ve ince çizgiler (`#E5E2DE`).
  - Bileşenler sitenin rehber sayfalarından alındı: numara rozetli kısım başlıkları, "Kısaca" özet kutusu, ince çerçeveli tablolar, turuncu numaralı adımlar, gri sayı kartları, açılır sorun kartları.
- **Cage Art Studio logosu** üst çubukta, kapakta, kapanışta ve baskıda her sayfanın üst bilgisinde kullanılıyor.
- **Düzenli bölüm yapısı:**
  - Her bölüm aynı sırayla açılıyor: üst etiket, başlık, kısa giriş, **Kısaca** kutusu (bölümün ana noktaları) ve **Bu bölümde** listesi.
  - Bölümün kısımları ince çizgilerle ayrılıyor; her kısım numara rozetiyle başlıyor.
- **Kapak:** Beyaz zemin, logo, başlık ve fotoğraf; sitedeki "öne çıkan rehber" kartı düzeninde.
- **Kapanış:** Sitedeki koyu iletişim kutusu düzeninde.
- **Telefona uyumlu akışkan düzen.** v1'in sabit 210 mm genişlikteki sayfaları telefonda küçülüyordu; artık metin her ekranda kendi boyutunda akıyor. Tablolar telefonda yana kaydırılabiliyor.
- **Ayrı A4 baskı düzeni:**
  - Üst bilgide logo, altta sayfa numarası.
  - Her bölüm yeni sayfada başlıyor.
  - Tablo, kart ve reçeteler sayfa arasında bölünmüyor.
  - Açılır sorun kartları baskıda otomatik açılıyor.
  - Kapak ve kapanış tam sayfa.
  - Boş ya da tek satırlık sayfa kalmayacak şekilde düzenlendi: uzun tablolar sayfalar arasında bölünüyor (başlık satırı her sayfada tekrar ediyor), reçeteler sayfa başına iki ya da üç tane, fotoğraflar sayfaya sığacak boyutta basılıyor ve bölüm sonları ölçülerek gerektiğinde sıkıştırılıyor.
- 15 fotoğrafın tamamı korundu ve **netleştirildi**: yüksek kaliteli büyütme ve hafif keskinleştirmeyle 1000–1100 pikselden 1600–1760 piksele çıkarıldı, WebP olarak gömüldü. Baskıda fotoğraflar 400 ppi'nin üzerinde çıkıyor; yüksek çözünürlüklü telefon ve bilgisayar ekranlarında bulanıklaşmıyor.
- Bütün şemalar yeni paletle yeniden çizildi; bunlara **16 yeni vektörel şema** eklendi: wax formları, çapa göre fitil, kap ölçüleri, kapasite çubuğu, kalıba fitil takma, su yöntemi, ikinci döküm, kalıptan çıkarma, koku piramidi, renk karışımı, ilk yakış, güvenli mesafe, yanma testi, fiyat yapısı, etiket örneği ve sezon takvimi. Telefonda şemalar okunur boyutta gösterilir ve yana kaydırılabilir.
- **19 yeni fotoğraf** eklendi (Pexels, ücretsiz lisans): termometreyle ölçüm, fitil yerleştirme, dinlendirme, çoklu döküm, esans, bubble mum, süsleme, fitil kesme, söndürücü, is, parti kaydı, etiket, ürün fotoğrafı, marka, hediye ve koleksiyon. Kitapta toplam 34 fotoğraf, 51 şekil ve 30 tablo var.

#### Yeni ekran özellikleri

- **Üst çubuk:** Okunan bölümün adını ve okuma ilerleme çubuğunu gösteriyor.
- **Okuma araçları:**
  - Bütün alt başlıkları listeleyen içindekiler çekmecesi.
  - Üç kademeli yazı boyutu.
  - "Kaldığınız yerden devam edin" bildirimi.
  - Başa dön düğmesi.
- **Dört hesaplayıcı:**
  - Kalıbım için kaç gram?
  - Elimdeki wax ile kaç mum çıkar?
  - Ne kadar malzeme lazım? (beş ürün türü)
  - Maliyet ve fiyat.
- **Kaydedilen kontrol listeleri:** Döküm öncesi hazırlık, kap kontrolü ve gönderim öncesi kontrol.
- **Sorun arama kutusu:** Sorun Giderme Atlası'nda belirti yazınca ilgili kartlar süzülüp açılıyor. Kartlar sitedeki gibi açılır; içinde "Neden olur?", "Nasıl düzelir?" ve "Önlemek için" kutuları var.
- **Tıklanabilir içindekiler:** Ekranda bağlantı olarak çalışıyor, baskıda sayfa numarası gösteriyor.

#### Eklenen içerik

- **Cep Kartı · Ölçüler tek bakışta:** Atölyede en çok gereken 12 sayı tek sayfada, Akademi'deki cep tablosuyla aynı değerlerle.
- **Bölüm 03 · Silikon Kalıp Ustalığı (yeni bölüm):**
  - Kalıbı tanıma ve ters döküm mantığı.
  - İlk kullanım hazırlığı.
  - Kesik ve kesiksiz kalıplar; adım adım kesim ve sarma.
  - Kalıba fitil takma.
  - "Kalıp kaç gram alır?" (su × 0,82; 25 modelin kapasite tablosu).
  - Döküm ve ikinci döküm.
  - Kalıptan çıkarma ve "üç işaret".
  - Temizlik, saklama, kalıp ömrü ve Özel Silikon Kalıp Hizmeti.
- **Bölüm 08 · Kullanım, Bakım ve Yanma Testi (yeni bölüm):**
  - Çapa göre ilk yakış tablosu ve her yakışta yedi kural.
  - Üç söndürme yöntemi ve tüneli kurtarma.
  - Mumun ne zaman bittiği.
  - Leke temizliği.
  - Profesyonel yanma testi protokolü.
  - Müşteriye verilecek bakım kartı.
- **Bölüm 05 · Koku ve Renk Atölyesi (genişletildi):**
  - Esans ekleme, soğuk ve sıcak koku.
  - Cage Art Studio esanslarının nota haritası ve 14 harman.
  - "Mumum neden kokmuyor?" teşhis tablosu.
  - Renk verme, beyaz tabak testi ve renk karışım tablosu.
  - Sararma.
  - Mum cilası, İnci Tozu Mum, mika ve sedef.
- **Bölüm 06 · Teknikler:** Bubble mum, şamdan mumları, parafin sütun mumu, wax melt, jel mum ve eski mumları yeniden değerlendirme eklendi.
- **Bölüm 01 · Malzemeler:**
  - Cage Art Studio wax'ları: Pillar Soy Wax, Golden Soya Wax, Doğal Soya Wax, Amerikan Soya Wax, Boncuk Parafin, Yerli Parafin ve Jel Mum.
  - Stearik asit hesabı.
  - Fitil türleri ve sabitleme ürünleri, çapa göre fitil seçimi.
  - 22 esans ve gramla tartma kuralı.
  - Boya türleri.
  - Cage Art Studio kapları ve ilk dolum kontrolü.
  - Ekipman ve eritme yöntemleri.
- **Bölüm 02 · İlk Mumunuz:**
  - İki proje: Büyük Bubble kalıp mumu ve 150 g bardak mumu.
  - "Erime, ısıtma ve döküm üç ayrı aşamadır" açıklaması ve benmari adımları.
- **Bölüm 04 · Ölçü ve Hesap Merkezi:**
  - Altı temel formül.
  - Kap ve kalıba göre hazır wax + esans tablosu.
  - Ürün bazında sıcaklık cetveli.
  - "1 kg wax kaç mum çıkar?"
  - 12, 25 ve 50 adetlik çoklu sipariş tabloları.
  - Tartarak yanma süresi hesabı.
- **Bölüm 07 · Sorun Giderme Atlası:** 24 sorun kartı (belirti, sebep, çözüm, önlem) ve hızlı teşhis tablosu. Kalıba özgü sorunlar eklendi: yapışma, kırılma, dikiş izi, sızıntı ve yırtık.
- **Bölüm 09 · Hobiden Satışa:**
  - Gerçek rakamlarla maliyet örneği.
  - Marj formülü ve komisyonlu fiyat.
  - Kurumsal ve çoklu sipariş fiyatlaması.
  - Kalite kontrol ve parti kaydı.
  - Ön ve alt etiket.
  - SEA Yönetmeliği / CLP alerjen eşikleri, IFRA Kategori 12, MSDS.
  - Vergi ve e-ticaret adımları.
  - Hediye ve sezon takvimi, hazır kart metinleri.
- **Bölüm 10 · Reçete Koleksiyonu:** 12 reçeteden 16 reçeteye çıktı. Yeni reçeteler: Öğretmene Teşekkür, Kozalak ve Palamut, Yılbaşı Ağacı, Akşam Yemeği Şamdanları ve Lavanta Wax Melt.
- **Ekler:**
  - Yazdırılabilir dört form: kendi tarifim, parti kaydı, yanma testi günlüğü, birim maliyet.
  - 37 terimlik sözlük.

#### Değişen ve düzeltilen içerik

- **Sıcaklıklar Cage Art Studio değerlerine göre düzeltildi:**
  - Soya wax ısıtma: 80–85 °C (v1'de 70–75 °C).
  - Esans ekleme: 80–85 °C'de, pot ocaktan alınınca (v1'de 60–65 °C).
  - Pillar Soy Wax: "genellikle 55–65 °C'de dökülür; oda soğuksa 70 °C'ye kadar çıkabilirsiniz."
  - Kavanoz dökümü: 55–60 °C.
  - Parafin dökümü: boncuk parafinde yaklaşık 70 °C, sütun mumunda 77–82 °C (v1'de 60–70 °C). Parafin en fazla 93 °C'ye ısıtılır.
- **Süreler düzeltildi:**
  - Kalıptan çıkarma "genellikle 3–5 saat (kalıbın boyutuna göre)". v1'deki "kalın olanlar bir geceyi bulabilir" ifadesi kaldırıldı.
  - Takılan mum için buzdolabında yaklaşık 5 dakika (v1'de 15–20 dakika). Dondurucu asla.
  - Yakmadan önce en az 24 saat.
- **Hesaplar düzeltildi:**
  - Kap hacmi × 0,8 yerine su ağırlığı × 0,82 (cagearts.com Hesap Makinesi ile aynı).
  - Esans hesabında "wax = toplam ÷ (1 + oran)".
  - İkinci döküm için %10 pay.
  - Tahmini yanma süresi tablosunun yerine tartarak ölçme yöntemi geldi.
- **Kesik kalıp bilgisi eklendi:** Yalnızca Şamdan M1–M11 ve Hayalet Şamdan kesik gelir, diğer kalıplar kesiksizdir. Kesim dökümden önce, arka ya da yan yüzden, maket bıçağıyla yapılır; ardından kalıp para lastiği ya da koli bandıyla sarılır.
- **Silikon tanımı** "birinci kalite, yumuşak ve şeffaf silikon" olarak sabitlendi.
- **Fitil tablosu** Cage Art Studio fitillerine göre yeniden yazıldı: 8 ve 12 cm çıtçıtlı, 10 m mumlanmış ince fitil, ahşap fitil.
- **Balmumu ve hindistan cevizi wax'ı** karşılaştırma tablosundan çıkarılıp "Diğer wax'lar" bilgi notuna taşındı.
- **Reçeteler:**
  - Gramajlar Cage Art Studio kaplarına (100 cc, 150 g, 250 cc) ve kalıplarına göre yeniden hesaplandı.
  - "Yasemin Zarafeti" yerine "Akşam Yemeği Şamdanları" geldi.
  - "Yeşil Orman" ve "Kış Masalı" koku formülleri yenilendi.
- **Satış bölümünde** "toptan" ifadeleri "kurumsal ve çoklu sipariş" olarak değiştirildi.
- **Hitap dili** sitenin diliyle uyumlu olsun diye "sen"den "siz"e geçti.

#### Yayın öncesi son kontrolde düzeltilenler

- **Doğal Soya Wax:** Cep Kartı ve sıcaklık cetvelinde 55–60 °C döküm değeri kaldırıldı; wax 65–70 °C'de eridiği için "ürün talimatı + deneme dökümü" yazıldı.
- **Yanıcı süsler (Bölüm 6.4):** Yakılacak mumda kuru çiçek, tarçın, kurdele gibi süsler artık paketin dışında tutuluyor. Süs gömülen mum yalnızca "Dekoratif ürün, yakmayın" notuyla sunuluyor. Koku teşhis tablosu da buna uyduruldu.
- **Güvenlik:**
  - Alev çok büyüdüğünde önce mum söndürülüyor, fitil soğuyunca kesiliyor.
  - Cereyanda yanan mum taşınmıyor; önce söndürülüyor.
  - Folyo yöntemine cam uyarısı eklendi.
  - Bakım kartına kalıp mumu için 5 cm sınırı eklendi.
  - Buhurdanlıkta açık alev uyarısı eklendi.
  - Jelde esans uyumluluğu uyarısı eklendi.
  - Cila için maske ve göz koruması için gözlük eklendi.
- **Hesaplar:**
  - Şekil 9.1'deki kâr %15 komisyon ve %40 marjla yeniden hesaplandı: ~278 TL yerine ~222 TL.
  - Yanma süresi "teorik süre" olarak açıklandı; dipte kalan wax'ın yanmadığı belirtildi.
  - Wax melt formülü "toplam ÷ 1,10" olarak düzeltildi.
  - Harman örneği 60/40 orana getirildi (24 + 16 g).
  - Reçete 14'e esans payı eklendi.
- **Alerjen eşikleri (Tablo 9.3):** Eşikler tek bileşen için veriliyor (%0,1 ve %1; güçlü bileşenlerde %0,01 ve %0,1). EUH208 metni "yol açabilir" olarak düzeltildi. Örnek hesap %0,09'a düzeltildi.
- **Kurumsal fiyatlama:** "Birim fiyat düşer" ifadesi kaldırıldı. İki katmanlı fiyat yapısı ve mağazanın raf fiyatı açıkça anlatıldı.
- **Ürün bilgileri:**
  - Şamdan M3 (21,2 × 2,6 cm) ve M9–M11 (22 × 1,9 cm) ölçüleri eklendi.
  - "Swirl Küre" adı sitedeki gibi "Swiral Küre" oldu.
  - Fitil boyu kuralı ve fitil çapı aralıkları düzeltildi.
  - 150 g bardak için "kapağını kapatmayın" yerine "üstünü örtmeyin" yazıldı.
- **Tutarlılık ve dil:**
  - Kapakta "10 bölüm" yerine "11 bölüm" yazıldı (00–10).
  - Önsözdeki ters anlamlı cümle düzeltildi.
  - Şekil 7.2 ve 9.3 altyazıları fotoğraflara uyduruldu.
  - Küçük yazım düzeltmeleri yapıldı.

#### Kaldırılanlar

- Kaynaklar: künyedeki "Kaynaklar" satırı ve "Ek 3 · Cage Art Studio kaynakları" bölümü; okuru başka sayfalara yönlendiren cümleler kitabın kendi içinde çözüldü. "Tedarikte üç altın kural" kutusu Bölüm 1.9'a taşındı.

- Sayfalarda gizli duran "Fotoğraf Alanı" yer tutucuları ve görsel üretim istemleri.
- Playfair Display ve Poppins yazı tipleri (yerine sitedeki Manrope ve Inter Tight geldi).

### [1.0.0]

İlk yayın.

- **Bölümler:** Başlamadan, Malzemeler ve Ekipman, İlk Mumun, Ölçü ve Reçete Merkezi, Kalıp ve Dekoratif Mumlar, Sorun Giderme Atlası, Hobiden İlk Satışa, Reçete Koleksiyonu (12 reçete), Terimler Sözlüğü, Tedarik ve Kaynaklar.
- **Biçim:** Yaklaşık 70 A4 sayfa, 15 gömülü fotoğraf.

---

## İçerik kuralları (editörler için)

Kitapta değişiklik yaparken şu kurallara uyun:

**Marka ve dil**
- Marka adı her zaman **"Cage Art Studio"** yazılır, asla tek başına "Cage Art" yazılmaz.

**Sıcaklık ve süreler**
- Pillar Soy Wax: "genellikle 55–65 °C'de dökülür; oda soğuksa 70 °C'ye kadar çıkabilirsiniz."
- Kalıptan çıkarma: "genellikle 3–5 saat (kalıbın boyutuna göre)".
- Yakmadan önce: "en az 24 saat".
- Söndürme sınırı: kap mumu ve yeniyken 10 cm'den kısa kalıp mumu 1,3 cm, daha uzun kalıp mumu 5 cm. Kalıp mumu kenarlı, ısıya dayanıklı bir tabakta yakılır.

**Kalıplar**
- Yalnızca Şamdan M1–M11 ve Hayalet Şamdan kesik gelir; diğer kalıplar kesiksizdir.
- Kesim dökümden önce, arkadan ya da yandan, maket bıçağıyla yapılır.
- Kesimden sonra kalıp para lastiği ya da koli bandıyla sarılır.
- Silikon "platin" olarak anılmaz; "birinci kalite, yumuşak ve şeffaf silikon" denir.

**Kitapta yer almayacaklar**
- Jesmonite ve "vakumlu döküm" vurgusu.
- Fitil yapımı ve silikon kalıp yapımı (öğretilmez).
- Etsy ve "toptan" kelimesi (çevirilerde "wholesale" ve "بالجملة").
- Taş tozu, beton ve alçı karışım oranları.

**Kaynaklar**
- cagearts.com/blog mum yazıları.
- Sıkça Sorulan Sorular, Akademi, Kalıp Kullanım Talimatı ve /pages/kalip-nasil-kesilir sayfaları.

## Fotoğraflar

- 15 fotoğraf 1.0.0 sürümünden geliyor.
- 19 fotoğraf [Pexels](https://www.pexels.com/license/) üzerinden alındı. Pexels lisansı ticari kullanıma izin veriyor ve kaynak gösterme zorunluluğu yok. Kitapta kaynak bölümü bulunmadığı için fotoğraf kimlikleri burada kayıtlı: 6755628, 5760780, 6755744, 8272376, 7615878, 6044963, 7233956, 7033937, 6755809, 6752300, 8271829, 6311870, 7309930, 6755793, 6333008, 6755760, 7233971, 6634662, 7004668.

## Notlar

- Bazı blog yazıları e-kitabı "12 reçete" ile tanıtıyor. 2.0.0 sürümünde 16 reçete var; ilgili yazılar güncellenebilir.
- "Evde mum yapıp satmak" yazısındaki alerjen tablosu "hassaslaştırıcıların toplamı %1" diyor. Kitapta eşikler tek bileşen için verildi; blogdaki satır da buna göre güncellenebilir.
- Maliyet örneğindeki fiyatlar Ekim 2026 tarihlidir. Fiyatlar değiştikçe Tablo 9.1'in güncellenmesi gerekir.
- Mini Bubble'ın ürün sayfasında 3,5 × 3,5 cm ve ~47 g yazıyor; ikisi birlikte doğru olamaz. Bitmiş bir mum ölçülüp tartılınca ölçü Tablo 3.2'ye (`b03-141`) yazılmalı, ağırlık farklı çıkarsa 47 g geçen yerler de güncellenmeli (`kaynak/metin/en/notlar.md`).
- Baskıdaki içindekiler sayfa numaraları Chrome'un A4 çıktısına göre ölçülmüştür. İçerik değişirse `pdf.py --olc` ile yeniden ölçün.
