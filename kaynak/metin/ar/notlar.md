# Arapça çeviri notları

16 dosya, 2.806 girdi çevrildi. Üç bağımsız okuma yapıldı (Türkçeyle karşılaştırma, yalnız Arapça okuyan editör, terim tutarlılığı); haklı bulgular işlendi.

**Esas alınan Türkçe:** `claude/amazing-pascal-390kwj` dalındaki son metin. O dalda 12 girdi sonradan düzeltilmişti (1cb6a36); Arapçaları da ona göre güncellendi: b02-007, b02-050, b02-072, b02-135, b03-051, b03-070, b03-090, b03-091, b04-144, b04-180, b04-181, b04-236.

- Son Türkçeyle `denetle.py ar`: 0 hata, 0 uyarı.
- Bu dalda Türkçenin eski hâli durduğu için aynı komut burada 6 uyarı verir. Altısı da yukarıdaki girdilerdendir; dallar birleşince kaybolur.

## 1 · Türkçe metinde olası hatalar

### Önce bakılması gerekenler

1. **Mini Bubble'ın ölçüsüyle ağırlığı birbirini tutmuyor (b03-141, b03-142).** Kenarı 3,5 cm olan bir küp, boğumsuz ve dolu olsa bile 42,9 cm³ eder, yani en çok 39 g kadar mum alır. Kitap da ürün sayfası da 47 g yazıyor. Kalıbı su yöntemiyle ölçmek gerekir. 47 g şu yerlere yayılmış: Tablo 3.2, Tablo 4.3, Bölüm 4'teki adet örnekleri, b06-068, b09-046 (34 TL hesabı) ve Tarif 12.
2. **"5 cm kalınca bırakın" kuralı küçük kalıplara uymuyor (b08-008, b08-101, b08-181).** Proje A'daki Büyük Bubble 6 cm, Tarif 12'deki Mini Bubble 3,5 cm boyunda; ikisi de yakılacak mum olarak anlatılıyor. Kurala göre biri 1 cm yanabilir, öbürü hiç yakılamaz. Küçük kalıp mumları için ayrı bir sınır yazılmalı.
3. **SEA Yönetmeliği'nin künyesi (b09-164 ve `SOZLUK.md`).** 10.12.2020 tarihli, 31330 sayılı Resmî Gazete'de yönetmeliğin değişikliği var. Yönetmeliğin kendisi 11.12.2013 tarihli, 28848 (Mükerrer) sayıda yayımlandı. Arapçada Türkçedeki künye korundu; Türkçesi düzeltilirse Arapçası da düzeltilmeli.
4. **Üçlü set 204 g etmiyor (b10-198).** Kitaptaki Kozalak M2 ve sitedeki Kızak ağırlığıyla 59 + 106 + 33 = 198 g olur. 204 g, sitedeki başka bir Kozalak kalıbıyla (~112 g) çıkıyor.

### Küçük tutarsızlıklar

| Yer | Durum |
|---|---|
| b04-167 | "1 adet eksik planlamak güvenlidir" diyor; b04-180 artık "%5–10, en az 1 adet" diyor. |
| b04-143, b07-042 | Kabı "38 °C'nin altında" ılıtın; b07-048 ve b07-182 "yaklaşık 38 °C" diyor. |
| b02-044, b02-078, b06-096, b06-114 | Esansı "1–2 dakika" karıştırın; b02-108, b05-005 ve b05-017 "tam 2 dakika" diyor. |
| b02-110 | "İlk 24 saat üstünü örtmeyin"; b02-136 "dinlendirme boyunca kapakları kapalı" diyor. Kapağın ne zaman kapanacağı açık değil. |
| b06-094 | Parafinle stearik asidi "birlikte tartıp" eritin; b01-137 "ayrı tartın" diyor. |
| b10-145 | Esans boyadan önce ekleniyor; b05-012 "esans her zaman boyadan sonra gelir" diyor. Wax üçe bölündüğü için bilinçliyse bir cümleyle söylenebilir. |
| b10-192 | Zencefil 5 g, %10 payla 5,1 g görünüyor. Yuvarlanmamış değer 4,65 g; 4,7 g yazılırsa tutarlı olur. |
| b09-149 | Örnek etikette 150 g mum için ~30 saat yazıyor; b04-246'daki 6 g/saat ile 25 saat eder. |
| b00-086, b00-088 | Setteki 50 ml esans 1 kg wax'ın yaklaşık %5'i; kitap kalıp mumunda %6–8 öneriyor. |
| b09-170 | H317, Türkçe güvenlik bilgi formlarında çoğul geçiyor: "Alerjik cilt reaksiyonlarına yol açabilir". |
| b06-104, b07-119 | "Soya isi beyazımsı" ifadesinden emin olamadım; is karbondur, siyah olması beklenir. |
| on-059 | Mum "en eski aydınlatma aracı" değil; meşale ve kandil daha eski. Arapçada "en eskilerinden" dendi. |
| b01-121, ekler-136 | "Starin" yazılmış. Ürün adı değilse doğrusu "stearin". |
| b10-008, 009, 010 | Bölüm başındaki küçük etiketler aynı düzende değil: "B", "K", "Kalıp". |

## 2 · Önemli çeviri tercihleri

| Türkçe | Arapça | Neden |
|---|---|---|
| mantarlaşma | كرة الكربون | "تفطّر" harekesiz yazılınca "çatlama" diye okunuyor. Sitenin Arapça yazıları da bu adı kullanıyor. `SOZLUK.md` içindeki karşılık değişmeli. |
| wax · mum | شمع · شمعة | Türkçede ağırlık için "47 g mum" deniyor. Arapçada "شمع" yalnız wax anlaşılır; bu yerlerde "السعة" ya da "وزن الشمعة" yazıldı. |
| pot · kazan | إبريق الإذابة · قدر إذابة الشمع | İki ayrı gereç, iki ayrı ad. |
| kesik · kesik kalıp | الشقّ · قالب مشقوق | "مقطوع" denseydi kalıp hasarlı sanılabilirdi. |
| kalıbı sıyırmak | اقلب القالب عن الشمعة | Kitaptaki "çorap gibi" hareketini anlatır. |
| soğuk · sıcak koku | الرائحة قبل الإشعال · عند الإشعال | Birebir çevirisi Arapçada anlam taşımıyor. |
| solma | بهوت اللون | "البهتان" iftira demektir. |
| ≤ 4 · < 38 | حتى 4 · أقل من 38 | Karşılaştırma işareti sağdan sola yazıda ters okunabiliyor. |
| cc | مل | Arapça ambalajda alışılmış birim budur; b01-271 ikisinin aynı olduğunu söylüyor. |
| TL | ليرة تركية | Uzun metinde böyle; tabloda, formülde ve hesaplayıcıda TL kaldı. |

- **Ses:** okura tek kişi olarak, etken ve kısa cümlelerle seslenildi. Kontrol listelerinde okur kendi ağzından onaylıyor ("وزنتُ…").
- **Ürün adları:** Golden Soya Wax, Pillar Soy Wax ve Cage Art Studio Latin harfli. Kalıp adları Arapça; yalnız düz metinde tırnak içinde.
- **Rozet harfleri** Arapça başlıktan alındı: on-010 م, on-012 ب, on-014 ملحق, b01-026 ط, b01-030 أ, b10-008 ق, b10-009 ب, b10-010 قالب.
- **Sorun arama sözcükleri** (Bölüm 7, sayfada görünmez): halk ağzı ve İngilizce karşılıklar da kondu ki arama kutusu bulsun.

## 3 · Türkçesinden bilerek ayrılan yerler

- b09-284: Anneler Günü'nün Arap ülkelerindeki tarihi eklendi (`SOZLUK.md` böyle istiyor).
- b09-269, b09-305, b10-172: Öğretmenler Günü'ne "Türkiye'de" eklendi; başka ülkelerde tarih farklı.
- b03-025, b03-098: "ürün sayfası" yerine sitenin adı da yazıldı.
- b01-095: Türkçedeki "soya balmumu" uyarısının Arapçada karşılığı yok; "soya wax'ı balmumuyla karıştırmayın" biçiminde yazıldı.
- b06-040 "Mermer ve ebru": "تأثير الرخام (الإبرو)". b06-052 "Süsleme ve gömme objeler": "الزينة داخل الشمعة وخارجها".
- kapanis-002 "Işığınız bol olsun": "دام نورك". Arapçada yerleşik, sıcak bir dilek.

## 4 · Tasarım için iki küçük not

- "Kaldığınız yerden devam edin" kutusu telefonda dar kalıyor; yazı Türkçede de Arapçada da birkaç satıra bölünüyor.
- Sorun arama kutusunun ipucu telefonda üç dilde de sondan kesiliyor.
