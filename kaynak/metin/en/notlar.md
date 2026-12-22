# İngilizce çeviri notları

Kitabın sahibi ve kitabı birleştirecek kişi için. `b09-164` gibi numaralar `kaynak/metin/` dosyalarındaki girdi numaralarıdır.

**Son durum:** 2.806 girdinin tamamı çevrildi. `denetle.py en`: 0 hata, 0 uyarı, 14 bilinçli tercih (`onay.txt`). `sema.js`: bütün şema yazıları sığıyor. Üç bağımsız okuma yapıldı (Türkçesiyle satır satır karşılaştırma, ana dil editörü, terim birliği). Haklı bulgular işlendi, sonra kitap baştan sona bir kez daha okundu.

Türkçe metne, iskelete ve araçlara dokunulmadı. Türkçesi için önerilen düzeltmeler aşağıdadır; "İngilizcede" satırı, Türkçesi değişirse İngilizcede ne yapılacağını söyler.

---

## 1. Türkçe metinde önce bakılacak yerler

### Yasal bilgiler (Bölüm 9.5)

**1. SEA Yönetmeliği'nin tarihi ve sayısı** · `b09-164`, ayrıca `SOZLUK.md` bölüm 8 ve Arapça çeviri
Kitaptaki 10.12.2020 / 31330, yönetmeliğin kendisi değil, onu değiştiren yönetmelik. Asıl yönetmelik 11.12.2013 tarihli ve 28848 mükerrer sayılı Resmî Gazete'de. İkisine de Resmî Gazete'nin sitesinden bakıldı.
- Öneri: "(Resmî Gazete, 11.12.2013, sayı 28848 mükerrer; 10.12.2020 tarihli ve 31330 mükerrer sayılı değişiklikle)"
- İngilizcede: şimdilik "as amended in the Official Gazette, December 10, 2020, No. 31330" yazıyor; bu doğru. Türkçesi değişirse: "(Official Gazette, December 11, 2013, No. 28848, as amended December 10, 2020, No. 31330)".

**2. Etikette telefon numarası eksik** · `b09-135`, `b09-150` (Şekil 9.4)
Yönetmeliğin 19. maddesinin 1. fıkrası (a) ile 27. maddesinin 5. fıkrası, alerjen uyarısı taşıyan etikette tedarikçinin adını, adresini **ve telefon numarasını** istiyor. Yalnızca EUH208 yazan etiket de buna dâhil. (2013 metni ve 2020 değişikliği okundu; daha sonraki değişikliklere bakılmadı.)
- Öneri: "Üretici adı, adresi ve telefon numarası". Şemada: "Üretici: Atölye adı, adres, tel."
- İngilizcede aynı eksik duruyor. Hazır karşılık: "Maker's name, address, and phone number". Şemada: "Made by: Workshop name, address, phone".

**3. H317 cümlesi** · `b09-170`
Yönetmeliğin Ek-3'ündeki resmî cümle çoğul: "Alerjik cilt **reaksiyonlarına** yol açabilir." Kitapta "reaksiyonuna" yazıyor. Etikete resmî cümle harfi harfine yazılır. EUH208 cümlesi doğru.
- İngilizcede değişiklik gerekmez; resmî İngilizce cümle kullanıldı.

**4. Etiketin dili** · `b09-168`, `b09-170`
Yönetmeliğin 19. maddesinin 2. fıkrasına göre Türkiye'de satılan ve zararlı sınıfına giren ürünün etiketi Türkçe hazırlanır; Türkçenin yanında başka dil de olabilir. Kitabı İngilizce okuyan biri, İngilizce cümleyi etikete olduğu gibi yazabilir. Kitapta olmayan bilgi eklenmediği için yalnızca "in English:" diye belirtildi.
- Eklenirse: "Türkiye'de satılan mumda bu ifadeler Türkçe yazılır." / "On candles sold in Türkiye, these statements must be in Turkish."

### Güvenlik

**5. Yanıcı süs kontrolü** · `b09-126`
"Paketin dışında **ya da** çıkarılması gerektiği yazılı" denince, içinde kuru çiçek olan paket de kontrolden geçiyor. `b06-057` ve `b09-211` ikisini birden istiyor.
- Öneri: "Yanıcı süsler paketin dışında ve yakmadan önce çıkarılması gerektiği yazılı."
- İngilizcede düzeltildi.

**6. Mika, sedef, sim** · `b01-244`
"Yalnızca dış yüzeyde" sözü, dışını simleyip mumu yakmaya izin veriyor gibi okunuyor. `b05-224` ve `b05-226` bunu yalnızca yakılmayacak, dekoratif mumlar için söylüyor.
- Öneri: "Yalnızca dekoratif mumun dış yüzeyinde".
- İngilizcede aynı duruyor. Hazır karşılık: "Outside of decorative candles only".

**7. 5 cm kuralı ile bubble mumlar** · `b08-101` ile `b02-052`, `b06-068`, `b08-025`
Kalıp mumu tabanda 5 cm kalınca bırakılır, deniyor. Büyük Bubble 6 cm, Mini Bubble 3,5 cm. Kurala uyulursa Büyük Bubble'ın 1 cm'si yanabilir, Mini Bubble hiç yakılamaz. Oysa Proje A ve Tablo 8.1 bunları yakılacak mum sayıyor. Küçük kalıp mumları için ayrı bir sınır gerekiyor; bu karar kitabın sahibine ait. İngilizcede aynı bilgi duruyor.

**8. Harman oranı** · `b05-007`, `b05-046`
"%6–10" her mum için geçerli gibi yazılmış. Tablo 4.2'de jel %3–5, parafin sütun %4–6. Jel mum için harman yapan okur sınırı aşabilir.
- Öneri: cümlenin sonuna "(jel ve parafin sütunda Tablo 4.2'deki sınırlar)".
- İngilizcede aynı duruyor. Hazır karşılık: "(for gel candles and paraffin pillars, use the limits in Table 4.2)".

**9. Benmari güvencesi** · `b00-053`, `b01-322`
"Su 100 °C'yi geçmediği için wax kontrolsüz ısınmaz" sözü biraz fazla rahatlatıcı: 100 °C'ye yakın su, parafini kitabın kendi sınırı olan 93 °C'nin üstüne çıkarabilir.
- Öneri: "Yine de termometreyle izleyin." / "Even so, keep an eye on the thermometer."

### Hesaplar

**10. Form 4, wax satırı** · `ekler-058`
"Kullanılan gram × kg fiyatı" sonucu 1.000 kat büyük verir (139 × 399 = 55.461).
- Öneri: "Kullanılan gram ÷ 1.000 × kg fiyatı". İngilizcede düzeltildi.

**11. Form 4, kap satırı** · `ekler-064`
"Kavanoz ya da kalıp fiyatı ÷ döküm sayısı": döküm sayısına yalnızca kalıbın fiyatı bölünür.
- Öneri: "Kavanoz fiyatı; kalıpta kalıp fiyatı ÷ döküm sayısı". İngilizcede netleştirildi.

**12. Baskıdaki parafin formülü** · `b04-236`
"Parafinde stearik = Wax × 0,10": buradaki "wax" karışımın tamamı. Doğrusu "Parafin × 0,10" (karışımdan gidilirse Wax ÷ 11). Hesaplayıcı doğru hesaplıyor. İngilizcede düzeltildi.

**13. Mini Bubble maliyeti** · `b09-045`, `b09-046`
34 TL, Golden Soya Wax ve çıtçıtlı fitille çıkıyor. Kitap kalıpta Pillar Soy Wax ve ince fitil kullandırıyor. Mağazadaki bugünkü fiyatlarla (Pillar 1 kg 509 TL, ince fitil 10 m 49 TL) doğrusu yaklaşık **37 TL**: 22,14 + 14,32 + 0,34.
- İngilizcede aynı sayı duruyor; Türkçesi değişirse ikisi de "~37 TL" ve "about 37 TL" olmalı.

**14. Mini Bubble ölçüsü** · `b03-141`, `b03-142`
3,5 × 3,5 cm'lik dolu bir küp bile kitabın kendi katsayısıyla (0,82) en çok 35 g mum alır. Büyük Bubble'ın oranına göre (6 cm, 135 g) 47 g için kenarın yaklaşık 4,2 cm olması gerekir. Mağaza sayfasında da aynı iki sayı var. Kalıbı ölçmek gerekiyor. 47 g ayrıca `b04-076`, `b04-158`, `b04-160`, `b04-202`, `b06-068`, `b06-106`, `b09-046`, `b10-165` ve `b10-170`'te geçiyor.

**15. Üçlü yılbaşı seti** · `b10-198`
204 g toplamı, mağazadaki 7 × 7 cm'lik Kozalak kalıbıyla (~112 g) tutuyor: 59 + 112 + 33. Kitapta geçen tek kozalak ise M2 (~106 g); onunla 198 g eder. Hangisi olduğu yazılırsa karışıklık biter: "Kozalak (~112 g)" / "Pinecone (~112 g)".

**16. Zencefil gramı** · `b10-192`
"Zencefil 5 g (+%10 payla 5,1 g)" tutmuyor. Yuvarlanmamış değerler 7,0 ve 4,6 g.
- Öneri: "Mandalina 7,0 g · Zencefil 4,6 g (+%10 payla 7,7 + 5,1 g)" / "Mandarin 7.0 g · Ginger 4.6 g (with 10% extra: 7.7 + 5.1 g)".

**17. Örnek etiketteki yanma süresi** · `b09-149`
150 g için "~30 saat". Kitabın kendi örneğinde mum saatte 6 g yakıyor (`b04-246`): 150 g en çok 25 saat eder, dipte kalan wax düşülünce yaklaşık 20 saat. Öneri: "~20 saat" / "~20 hours".

### Yapım bilgisi

**18. Ombré tarifinde sıra** · `b10-145`
Burada esans boyadan önce ekleniyor. Kitabın kuralı tersi: "Esans her zaman boyadan sonra gelir" (`b05-012`, `b10-017`).
- Öneri: "Wax'ı (+%10) eritip üç pota bölün; birini sarı, birini turuncu, birini kırmızı boyayın, sonra her pota aynı oranda esans ekleyin."
- İngilizcede aynı duruyor. Hazır karşılık: "Melt the wax (+10%) and divide it among three pots. Color one yellow, one orange, and one red, then add fragrance oil to each pot at the same load."

**19. Kavanoz döküm sıcaklığı** · `b02-007`
"Kavanoz mumu 55–60 °C'de dökülür" yalnızca Golden Soya Wax için doğru. Doğal Soya Wax da kavanoz wax'ıdır ama 65–70 °C'de erir; 55–60 °C'de katıdır.
- Öneri: "Golden Soya Wax kavanoza 55–60 °C'de dökülür; …" / "Golden Soya Wax is poured into jars at 55–60 °C. …"

**20. Kalıp ne zaman kesilir?** · `b03-051`, `b03-070` ile `b03-273`, `b07-084`
İlk ikisi "**ilk** dökümden önce" diyor, son ikisi kullanılmış kalıbı "bir sonraki dökümden önce" kestiriyor. "İlk" sözcüğü kalkarsa çelişki biter.
- İngilizcede: `b03-051` "before its first pour" → "before you pour"; `b03-070` "before the first pour" → "before you pour".

**21. Parafinin sıcaklığı** · `b07-084`
Cümle "Pillar Soy Wax ya da parafin kullanın … 55–65 °C'de dökün" diye okunuyor. Bu sıcaklık yalnızca Pillar için; parafin ~70 °C ya da 77–82 °C'de dökülür. İngilizcede düzeltildi.

---

## 2. Kitabın içinde birbirini tutmayan bilgiler

Aksi yazılmadıkça İngilizcede de Türkçesi gibi duruyor.

| Konu | Yerler | Öneri |
|---|---|---|
| Esansı karıştırma süresi | "2 dakika / tam 2 dakika": `b02-108`, `b05-005`, `b05-017`, `b05-106`, `b05-137`, `b07-149`, `b10-015` · "1–2 dakika": `b02-024`, `b02-044`, `b02-078`, `b03-207`, `b06-096`, `b06-114`, `b10-223` | Tek süre seçilmeli |
| Başlangıç oranı | `b05-100` "%8 ile başlayın" · `b04-026` Golden'da "%6–7 ile başlayıp %8'e çıkın" | `b05-100`: "Golden'da %6–7, diğerlerinde %8" |
| "Bir boy" kalın ya da ince fitil | `b01-117`, `b01-140`, `b01-203`, `b01-204`, `b01-206`, `b05-144`, `b06-126`, `b07-113`, `b07-119`, `b07-124`, `b07-129`, `b07-135`, `b08-140` · `b01-191` fitillerin numarayla satılmadığını söylüyor | Okurun bir boy değişikliği nasıl yapacağını anlatan bir cümle eksik |
| Kabı ılıtma | "38 °C'nin altında": `b04-143`, `b07-042` · "yaklaşık 38 °C": `b07-048`, `b07-182` | Tek ifade |
| Soğutma odası | 20–24 °C (`b02-029`, `b02-110`, `b04-137`, `b07-030`, `b10-015`) · 21–24 (`b07-042`) · 20–22 (`b07-054`) · 20'nin üstü (`b07-048`) | 20–24 °C |
| Yakarken iki mum arası | "yaklaşık 8 cm": `b08-053`, `b08-065`, `b08-069` · "en az 8 cm": `b08-144` | Güvenli olan "en az 8 cm" |
| Havuz kenara ulaşmalı mı? | `b01-208` ulaşmalı · `b08-158` kenara 6 mm yakınsa geçer | Aynı ölçü |
| Yanma testinin sonu | Şekil 8.5 "4 döngü" (`b08-137`) · `b08-148` 6 mm kalana kadar, 4. döngüden önce karar yok | "en az 4 döngü" / "at least 4 cycles" |
| Test tablosunda boşluk | `b08-155`, `b08-156`: 2,5–5 cm alev ne geçer ne kalır | Sınırları birleştirmek |
| Sonraki katman ne zaman dökülür? | "tutunca" `b06-005` · "parmak izi bırakmayacak ama yumuşak" `b06-014` · "jel kıvamında" `b06-031` · "parmak izi bırakmayacak kadar" `b10-147`. Aynı parmak izi ölçüsü `b05-208`'de "tamamen sert" demek | Tek tarif |
| Yerli Parafin A Kalite | `b01-038`'de tanıtılıyor, Tablo 1.1'de ve 4.4'te yok | Döküm sıcaklığı eklenmeli |
| Setlerin içeriği | `b00-085` "gereken her şeyi içeren" · `b00-089` terazi ve benmari kabı yok | İngilizcede yumuşatıldı: "everything that goes into your first candle" |
| Zorunlu malzeme | `b01-314` fitil tutucu, yapıştırıcı ve iğneye "olsa iyi olur" diyor · `b02-066`, `b02-099` bunları "gerekenler" arasında sayıyor | İlk listeye almak |
| Fitil iğnesinin yönü | `b03-081` iğne dipten girip fitili geri çekiyor · `b03-090/091`, `b02-072` fitili kalıbın içine çekiyor | Tek yön |
| Kapağı ne zaman kapatmalı? | `b02-110` ilk 24 saat örtmeyin · `b02-112` donunca kapatın | "24 saat sonra". İngilizcede düzeltildi |
| Bubble'ın biçimi | `b06-068`, `b06-073` "küpler" · fotoğrafta küreler | "kürelerden oluşan küp". İngilizcede düzeltildi |
| 1 adet eksik planlama | `b04-167`: Mini Bubble'da %10 payla 22 yerine 20 mum çıkar | "1–2 adet eksik" |
| Eritilecek toplam | `b03-114` ~451 g (wax + esans) · hesaplayıcı 418 g (yalnızca wax) | "toplam (wax + esans)" |
| Ters hesap formülü | `b04-181`: "kullanılan wax"ın nasıl bulunduğu yazmıyor | Adet × Kapasite ÷ (1 + oran) |
| Jel mumun boyası | `b05-143` tek granül · hesaplayıcı notu "tercihen sıvı" | Aynı öneri |

---

## 3. Küçük yazım ve anlatım noktaları (Türkçe)

- `b01-121`, `ekler-136`: "Starin" → "Stearin".
- `b01-032`: "%100 natural" → "%100 doğal".
- `b00-063`: esans ve boya "ayrı bir kapta" → "ayrı kaplarda" (`b02-015`'teki gibi).
- `b01-176`: "Mumun / kabın iç çapı" → "Mumun çapı / kabın iç çapı"; mumun iç çapı olmaz.
- `b04-144`: "Soğuk camda ıslak leke ve frosting azalır" tersine okunabiliyor → "Soğuk camın yol açtığı ıslak leke ve frosting azalır."
- `on-059`: "insanlığın en eski aydınlatma aracıdır" → "en eski aydınlatma araçlarından biridir"; kandil daha eski.
- `b02-050`: "eridiği anda, 45–50 °C'de": kitaptaki soya wax'lar 51–55 ve 65–70 °C'de eriyor, 45–50 °C'de hiçbiri erimiş olmaz.
- `b05-222`: 20 mini fitilin paketten çıktığı yazmıyor.
- `b07-128`: "5 mm'den kısa kesmeyin" pamuk fitil içindir; ahşap fitil 3–5 mm'ye kesilir (`b08-040`).
- `b07-142`: "siyah duman": sönen fitilin dumanı genellikle beyazımsıdır, Şekil 7.2'deki de öyle.
- `b08-059`: "Erimiş wax varken mumu taşımayın" çocuk ve evcil hayvan kartında gözden kaçar; 6. karta daha uygun.
- `b01-146`, `b01-269`: 8 cm fitil, 8 cm yüksekliğindeki bardakta tutucuya zor yetişir; gerçek bardakla denenmeli.
- `b01-179`–`b01-188`: çap aralıkları 5,5, 7 ve 10 cm'de çakışıyor; 7 cm'lik 250 cc kavanoz iki satıra birden giriyor.

---

## 4. Fotoğraf ve şemalarla uyuşmayan yazılar

Fotoğraf açıklamaları İngilizcede fotoğrafta gerçekten görünene göre yazıldı. Şekil yazıları Türkçesi gibi bırakıldı.

- **Şekil 0.2** `b00-050`: "Güvenli kurulum" fotoğrafında wax çıplak elle dökülüyor, eldivenler masada duruyor; esans şişesinin yanında mum yanıyor. Termometre 145 gösteriyor (°F). Bu şekil için başka bir fotoğraf daha uygun olur.
- **Şekil 1.4** `b01-143`, `b01-144`: "makara" değil, bağlanmış fitil demeti.
- **Şekil 1.6** `b01-211`: "sedef tozu" değil, altın renkli mika.
- **Şekil 1.8** `b01-298`: "çelik kap" değil, cam kâse.
- **Şekil 2.3** `b02-032`: pot ocakta değil, ocağın yanında.
- **Şekil 2.4 ve 2.5**: yazı "kenardan" diyor, wax fitilin yanına dökülüyor.
- **Şekil 2.7** `b02-135`: "kapaklı" deniyor; kavanozlar açık, biri devrik.
- **Şekil 5.1** `b05-028`: "yanan" deniyor, mum yanmıyor. Fitilin çevresinde küçük bir halka var; yazı ise geniş havuzu övüyor.
- **Şekil 5.4** `b05-200`: "beyaz kavanoz" değil, amber kavanozda beyaz mum.
- **Şekil 8.2** `b08-045`: yazı 0,5 cm diyor, fotoğraftaki fitil ahşap (3–5 mm).
- **Şekil 8.4** `b08-072`: "duman olmadan" yazısının üstünde yoğun duman görünüyor.
- **Şekil 8.5** `b08-129`: A mumunda havuz "kenara ulaşmıyor" deniyor, çizimde kenardan kenara.
- **Şekil 9.1**: 555,56 TL'lik çubuk, 500 TL'lik çubuktan kısa çizilmiş.
- **Şekil 9.7** `b09-203`: "kurdele" deniyor, fotoğrafta sicim var.
- **Şekil 9.9** `b09-240`: hediye paketleri yanan mumların dibinde; kitap en az 30 cm istiyor (`b08-053`).
- **Şekil 5.2**: sağ üstteki iki satır iki dilde de çizimin kenarına dayanıyor.

---

## 5. İngilizcenin Türkçeden bilerek ayrıldığı yerler

| Girdi | Fark | Sebep |
|---|---|---|
| `b09-164` | "as amended in …" | 1. nokta |
| `b09-126` | "with a note to remove them" | 5. nokta |
| `ekler-058`, `ekler-064`, `b04-236` | formüller düzeltildi | 10–12. noktalar |
| `b07-084` | 55–65 °C yalnızca Pillar için | 21. nokta |
| `b02-112` | "After that first day, put the lid on" | `b02-110` ile uyum |
| `b06-068`, `b06-073` | "cube of interlocking bubbles" | fotoğraf |
| `on-059` | "among humanity's oldest sources of light" | tarih bilgisi |
| `b09-004`, `b09-040`, `b09-090`, `b09-176`, `b09-178`, `b09-184`, `b09-185` | TL ve Türkiye açıkça yazıldı | çevirmen kılavuzu, bölüm 5 |
| `b09-269`, `b09-305`, `b10-172` | "Teachers' Day in Türkiye (November 24)" | yabancı okur günü bilmez |
| `b09-226`, `b09-261`, `b09-265` | mevlüt ve kına kısa açıklamayla | çevirmen kılavuzu, bölüm 5 |
| `b09-168`, `b09-170` | uyarı cümlelerine "in English:" eklendi | 4. nokta |
| `b01-095` | "soy beeswax" notu İngilizce okura göre | dil üzerine kurulu not |
| `b01-332` | "mum silikon" adı yerine "Hot glue sticks may look like wax" | bu ad İngilizcede yok |
| `on-042` | "Original edition: Turkish, November 2026" | çevirmen kılavuzu, bölüm 5 |

---

## 6. Önemli çeviri tercihleri

| Türkçe | İngilizce | Sebep |
|---|---|---|
| birinci kalite silikon | premium silicone | "First-grade" ABD'de "ilkokul birinci sınıf" demek. Mağazanın İngilizce ürün sayfaları da "premium" diyor. |
| yaprak, boncuk, kalıp (wax biçimi) | flakes, pellets, blocks | Mum yapanların kullandığı sözcükler. "Leaf" ve "leaf shape" bu alanda kullanılmıyor. |
| doğrudan ateşte | over direct heat | "Over a flame" yalnızca gazlı ocağı anlatır; elektrikli ocak da yasak kapsamında. |
| eritme potu / eritme kazanı | pouring pot / Wax Melting Pot | "Melting pot" iki aleti karıştırıyordu. |
| çukur / gizli boşluk | sinkhole / hollow | Biri görünür, biri içeride kalır. |
| sedef | pearl pigment | "Pearl Powder Candle" ayrı bir ürün. |
| silikon kalıp mumu | molded candle | "Silicone mold candle" silikondan mum gibi okunuyor. |
| kap mumu / kavanoz / bardak | container candle / jar / glass | Üçü ayrı tutuldu. |
| esans oranı, ortalama %8 | fragrance load, about 8% | "Maximum … on average" çelişkili olurdu. |
| dinlendirme | curing, cure | Meslek terimi. |
| soğuk koku / sıcak koku | cold throw / hot throw | Meslek terimi. |
| çoklu sipariş, kurumsal sipariş | larger orders, corporate orders | "Wholesale" marka kuralı gereği kullanılmadı. |
| Işığınız bol olsun | Wishing you plenty of light | Kapanış dileği. |

- **Başlıklar:** Renkli vurgu (`<em>`), İngilizcede vurgulanan sözcüğe taşındı ("*Color mixing* chart", "*Taper* candles").
- **Tarifler:** Koku oranları kısa tutuldu: "Scent blend: 70% Vanilla, 30% Coffee."
- **Yılbaşı:** Takvim 31 Aralık'a göre kurulu olduğu için "New Year's". Yalnızca Christmas Tree tarifinin etiketi "Holidays".
- **Uyarı cümleleri:** Aynı uyarı her yerde aynı sözcüklerle: "Never leave a burning candle unattended." · "Trim the wick to 0.5 cm. Burn 4 hours at most."
- **Rozetler:** Pocket Card "PC", Preface "P", Appendices "A". Reçete bölümünde "Read first / Jar / Mold".
- **Şemalar:** Şekil 1.3'te sığsın diye "Paraffin Pellets" ve "Jars"; tam adlar hemen üstteki Tablo 1.1'de. Şekil 5.3'te "Purple to burgundy"; "az mavi = bordo" ayrıntısı Tablo 5.3'te.
- **Arama sözcükleri:** Okurun yazabileceği yaygın biçimler eklendi ("won't come out", "wont come out", "sunken top"). `&apos;` bilerek konuldu; düz kesme işaretiyle arayan da bulsun diye.

---

## 7. Kitaba yerleştirirken

1. **Sözlük sırası:** Türkçe alfabeye göre dizili. İngilizce sıra (`ekler-` numaraları): 128, 148, 082, 134, 112, 084, 076, 098, 092, 126, 096, 108, 132, 102, 090, 088, 116, 118, 114, 120, 122, 124, 130, 086, 100, 106, 110, 136, 138, 142, 140, 144, 146, 078, 104, 094, 080.
2. **İskelette kalan Türkçe:** `data-num="EK"` (İngilizcesi "A") ve hesaplayıcının ilk değeri "7 adet" ("7 candles").
3. **Sayfa betiğindeki ve stil dosyasındaki sabit yazılar:** Hepsinin karşılığı `on-003` ve `program.txt` içinde. Üst çubuğun ilk yazısı şu an önizlemede Türkçe görünüyor.
4. **Sayı biçimi:** Hesaplayıcılar `tr-TR` ile yazıyor ("213,35 TL", "1.375 g"). İngilizcede "213.35 TL" ve "1,375 g" olmalı.
5. **Arama kutusu:** `toLocaleLowerCase('tr-TR')` büyük I harfini ı yapıyor; "Inside" yazan sonuç bulamıyor. Sayfanın dili kullanılmalı. Kıvrık ve düz kesme işareti (’ ') de eşitlenirse arama daha sağlam olur.
6. **Bölünmez boşluk:** Sayı ile birim satır sonunda ayrılıyor ("190 / g", "85–88 / °C"). Yerleştirirken araya bölünmez boşluk konması iyi olur; metin dosyalarında boşluklar sadeleştiği için oraya yazılamadı.
7. **`sema.js`:** Tuvalden taşan yazıyı buluyor, yandaki şekle değen yazıyı bulmuyor. 22 şema bu yüzden ayrıca gözle kontrol edildi.

---

## 8. Siteyle ayrışan yer

Sitenin İngilizce blog yazılarında ("candle-problems-guide", "how-to-use-silicone-molds") silikon kalıp için **Natural Soy Wax** öneriliyor ve 55–65 °C'de döküldüğü yazıyor. Kitapta ve mağazada kalıp wax'ı **Pillar Soy Wax**. Natural Soy Wax kavanoz wax'ıdır ve 65–70 °C'de erir. Kitapta doğrusu var; site yazılarının düzeltilmesi iyi olur.

---

## 9. `SOZLUK.md` için önerilen ekler

- eritme potu → pouring pot
- silikon kalıp mumu, kalıp mumu → molded candle
- çukur → sinkhole · gizli boşluk → hollow
- sedef → pearl pigment
- sabitlemek (fitil, obje) → secure
- yanma testi günlüğü → burn test log
- Noel Baba'nın Kızağı → Santa's Sleigh
- yaprak, blok (wax biçimi) → flakes, blocks
- birinci kalite → premium
