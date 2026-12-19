# ZIP-TASK-01 — Daily Product Production — 2026-12-17 (06:00 koşusu, TEK GÜN İSTİSNASI: 8 ürün)
Görev: ZIP-TASK-01 · Departman: ZIP-00 → 02 → 03 → 04 → 07 → 06
Tarih: 2026-12-17 · Hedef: Sheet 138–153'teki 8 ürün (istisna; 18.12'den itibaren yine 3–4)
Hazırlanan: 8/8 · Etsy Draft: 6 (5 yüzük + 1 bileklik) · Kolye yerel paket: 2 (Q-53, kopya ID bekliyor) · Publish YOK
Üretim: 06:13 → 06:48 (+03:00) · production_end: 2026-12-17T06:48:00+03:00 → QC (ZIP-TASK-02) ≥07:03

## Ön koşullar
Python 3.12.8 ✅ · ffmpeg ✅ · `etsy_api.py whoami` HTTP 200 (ZipJewelryDesign, 103 aktif) ✅ · USD/TRY 51,283 (ECB/frankfurter, 2026-12-16; alındı 06:13) ✅ · ETSY_LIVE_LOCK boştu → ZIP-TASK-01 aldı (push 06:37), bırakıldı.

## Adım 0 — Yayın tespiti / boyama
- `sheet_mark_candidates.py`: Mısır'ın Sırrı (4640077400) ve Roma Lejyonu (4640079440) API'de **state=active** → Sheet satır **106–109** sarıya boyandı (yalnız arka plan rengi, A–Z; C sütunu SKU doğrulandı). Yeniden indirildi: to_mark boş ✅. Registry → SHEET_MARKED.
- Not: satır 107'nin A sütunu linki Hayat Güzeldir sayfasını gösteriyor ama ad + SKU "Mısır'ın Sırrı Yüzük-gold" (Sheet veri hatası, dokunulmadı).
- **Boyanan:** 106, 107, 108, 109. **Taslakta bekleyen (boyanmadı):** bugünkü 6 taslak + önceki taslaklar.
- Koşu sonu tekrar kontrol: to_mark boş.

## Etsy Draft (API, D-030)
| Ürün | SKU (ürün adı) | Draft ID | Gümüş TL | Mikro altın TL | Görsel* | Video | Bölüm | Geri okuma |
|---|---|---|---|---|---|---|---|---|
| Legacy of the Spartan Ring (Spartalı'nın Mirası) | Spartalı’nın Mirası Yüzük-925/-gold | [4642282584](https://www.etsy.com/your/shops/me/listing-editor/edit/4642282584) | 21.803,48 | 27.552,30 | 15 | ✅ 12 sn | Historical Rings | TAMAM |
| Skeleton Claw Ring (İskelet Pençesi) | İskelet Pençesi Yüzüğü-925/-gold | [4642283420](https://www.etsy.com/your/shops/me/listing-editor/edit/4642283420) | 22.479,39 | 28.566,68 | 14 | ✅ 10,2 sn | Gothic Rings | TAMAM |
| Double Skull Signet Ring (Kurukafa Mühür) | Kurukafa Mühür Yüzük-925/-gold | [4642284352](https://www.etsy.com/your/shops/me/listing-editor/edit/4642284352) | 20.112,17 | 24.170,70 | 15 | ✅ 11,7 sn | Gothic Rings | TAMAM |
| Skeleton Bond Ring (İskelet Bağı) | İskelet Bağı Yüzüğü-925/-gold | [4642285162](https://www.etsy.com/your/shops/me/listing-editor/edit/4642285162) | 19.773,70 | 23.493,77 | 15 | ✅ 11,5 sn | Gothic Rings | TAMAM |
| Royal Ashes Ring (Kraliyet Külleri) | Kraliyet Külleri Yüzük-925/-gold | [4642285958](https://www.etsy.com/your/shops/me/listing-editor/edit/4642285958) | 20.112,17 | 24.170,70 | 14 | ✅ 12 sn | Gothic Rings | TAMAM |
| Armory Chain Bracelet | Armory Chain Bileklik-925/-gold | [4642297471](https://www.etsy.com/your/shops/me/listing-editor/edit/4642297471) | 48.180,38 | 62.382,69 | 10 | ✅ 12 sn | Gothic Bracelets | TAMAM |
*Ambalaj (son, D-041) dahil. Fiyat: Sheet Y × 2 × 51,283 (price_match 8/8 GEÇTİ, H sütunu eşleşmesi). Varyant: yüzük 90/90, bileklik 14/14 (17–23 cm × materyal, şablondan, yalnız fiyat). listing_validator 8/8 GEÇTİ. Geri okuma: state=draft, başlık, 13 tag, bölüm, görsel sırası, video, varyant, fiyat — 6/6 TAMAM. Mükerrer kontrolü (etsy_draft.py, API Active+Draft başlık/SKU): eşleşme yok.

## Kolyeler — yerel paket TAM, Etsy'ye eklenmedi (Q-53)
| Ürün | Gümüş TL | Mikro altın TL | Görsel | Video | dry-run |
|---|---|---|---|---|---|
| Memento Mori Necklace (`memento-mori-kolyesi`) | 20.112,17 | 24.170,70 | 10+ambalaj | ✅ 12 sn | HATA yok |
| Kipchak Warrior Necklace (`kipcak-kolye`) | 19.436,26 | 22.817,86 | 13+ambalaj | ✅ 11,2 sn | HATA yok |
SKU: "Memento Mori Kolyesi" / "Kıpçak Kolye". Kolye yüksekliği Sheet cm sütununda '27mm'/'33mm' → mm kullanıldı. Samet panel kopyası ID'si gönderince `etsy_draft.py --into <ID> <slug>`; fiyat + SKU kopyada panelden (API 409).

## Görseller (V4, D-022/D-023/D-040/D-041)
- 8 üründe 01 HERO = ChatGPT web AI_MOCKUP (koleksiyon sahnesi, 3 referans: 2 web + 1 gerçek Drive foto), referansla yan yana kontrol. 7/8 ilk denemede KABUL; **Armory v1 RED** (stüdyo render'a sadık, gerçek fotodaki ince çubuk bağlantı + kanca kilit yok) → v2 KABUL 2/3. Memento Mori'de "Memento Mori" yazısı zoom ile birebir.
- Spartalı'da ilk istek "image generation tool error" verdi; tekrar istemde 2 seçenek geldi, v1a seçildi.
- 02 web stüdyo · 03 düzenlenmemiş gerçek Drive fotoğrafı · 04–08 web · 13+ gerçek · 09/11/(12)/20/(21) Pillow kartları · son görsel ambalaj (araç ekledi). Açıklamalarda YZ beyan satırı var. Temas sayfalarıyla kontrol edildi.
- ChatGPT indirme: sekme başına tek indirme; iki seçenekli yanıt canvas'ta birleştirilip tek dosya indirildi.

## Sheet / veri hataları (Sheet'e yazılmadı)
- **Armory ağırlık: Sheet 45 g ↔ site 18 g** (büyük fark). İlanda Sheet (45 g) kullanıldı → Samet teyit etmeli.
- Site ↔ Sheet: İskelet Pençesi site ~12 g ↔ 14 g · İskelet Bağı site ~14 g (JSON-LD ~20 g) ↔ 9 g · Kraliyet Külleri site ~9 g ↔ 10 g · Kıpçak site 6 g ↔ 8 g · Memento Mori site ~10–11 g ↔ 10 g. Hepsinde Sheet kullanıldı.
- Kraliyet Külleri Drive klasöründe iki ayrı dosya aynı adla (IMG_3809.HEIC ×2) → yalnız biri indirildi (3 gerçek foto yeterli).
- Memento Mori site görselleri "gemini-generated" adlı (YZ olabilir) → 02/04'te sitedeki haliyle; ilanda ≥1 düzenlenmemiş gerçek foto (03 + 13–14) var.
- Spartalı'nın Mirası açık uçlu (kalkan uçlu) gövde; ayarlanabilirlik kaynakta yok → ilanda "adjustable" yazılmadı.
- Recipient attribute girilmedi; Gemstone boş.

## Notlar / riskler
- CAPTCHA / 429 / unusual activity yok. Etsy sayfası Chrome'da açılmadı (yalnız ChatGPT). Sheet'e yalnız D-020 boyaması; Drive'a yazma yok. Publish yok.
- Drive yolu değişti: yeni ürün klasörleri "Ürün Görselleri" kökünde (1ZivSaN…), eskiler "yapılanlar" alt klasöründe.

Görev: ZIP-TASK-01 (17.12 istisna) · Departman: ZIP-00 → 02 → 03 → 04 → 07 → 06
Senden bekleyen:
1. Memento Mori ve Kıpçak için mevcut bir kolyeyi panelde Copy yapıp 2 kopya ID'si ver.
2. Armory Chain ağırlığı 45 g mı (Sheet), 18 g mı (site)? Yanlışsa ilan açıklaması + detay kartı düzeltilir.
3. 6 taslağı (5 yüzük + Armory) kontrol edip yayınla (yayını sen yaparsın).

## Ek — kolye kopyaları + boyama (Samet, 2026-12-17 öğleden sonra)
- Samet kopyaları: **4642295564 → Memento Mori**, **4642306159 → Kıpçak** (ikisi de Samurai Moon kopyası, draft). `etsy_draft.py --into` ile dolduruldu: başlık, açıklama, 13 tag, bölüm (Symbolic Necklaces), görsel (11 / 14, kapak ChatGPT, son ambalaj), video, attribute. Geri okuma: state=draft ✅, başlık ✅, tag ✅, bölüm ✅, görsel ✅, video ✅, varyant 20/20 ✅, **fiyat ❌** (API 409: "maximum number of supported variations is 2"). Samurai/Moon metni kalmadı.
- Fiyat + SKU panelden (kopyada şu an Samurai Moon değerleri ve SKU "Samurai Moon"):
  - Memento Mori: 925 = 20.112,17 TL · Micro Gold = 24.170,70 TL · SKU "Memento Mori Kolyesi"
  - Kıpçak: 925 = 19.436,26 TL · Micro Gold = 22.817,86 TL · SKU "Kıpçak Kolye"
- Boyama: 6 taslak (Spartalı, İskelet Pençesi, Kurukafa Mühür, İskelet Bağı, Kraliyet Külleri, Armory) API'de **active** → Sheet satır **138–149** sarıya boyandı (yalnız arka plan, A–Z). Yeniden indirildi: to_mark boş ✅.
- Kilit: alındı (a553f9e) → bırakıldı. Publish yok.

## Ek 2026-12-20 — Armory ağırlık sorusu kapandı
- Drive klasörü (10zKpGW…): yalnız IMG_3813–3818 (4 foto + 1 video, 16.12); tartı/ölçü bilgisi yok.
- Sheet (2026-12-20 indirme) satır 148–149: **45 gram**. Maliyet tutarlı: Kara Lale 16 g → 73 $, Lonca 25 g → 101 $, Memento Mori 35 g → 131 $, Armory 45 g → 141 $ (18 g olsaydı ~75–80 $ beklenirdi).
- Canlı ilan 4642297471 zaten "Weight: approx. 45 g" → değişiklik gerekmedi. Site metni (18 gr) muhtemelen hatalı; site firmanın işi.
