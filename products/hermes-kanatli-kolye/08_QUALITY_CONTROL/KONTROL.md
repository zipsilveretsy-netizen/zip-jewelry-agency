# KONTROL.md — Hermes Kanatlı Kolye / Hermes Winged Necklace (hermes-kanatli-kolye)
Kontrol eden: ZIP-05 (ZIP-TASK-02, parti 2026-12-29-0600, koşu 2026-12-29-qc, bağımsız oturum) · Hazırlayan(lar): ZIP-00 (paket), ZIP-06 (panel kopyası --into, ZIP-TASK-01) · Tarih: 2026-12-29 (QC 08:01–08:10)
Yöntem (D-028): Etsy/Chrome/API/Sheets/Drive'a girilmedi. Kaynak: yerel paket, `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-29T06:34:28+03:00), Sheet snapshot `backups/sheet-snapshots/urunler_2026-12-29.xlsx` (07:17, zipfile/XML ile salt okundu — openpyxl kurulu değil), `operations/FX_RATE.json` (USD/TRY 51.648, ECB 2026-12-28), `operations/translations/work/4650441375.json`.
Listing ID: 4650441375 (draft, D-057 kopyası) · Puan: Görsel 27/30 · SEO 23/25 · Teknik 14/15 · Fiyat/varyant 0/20 · Taslak/politika 4/10 = **68/100** · **FAIL (kritik: fiyat + SKU kalıntısı)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Google Sheets ürünü seçildi | GEÇTİ | Snapshot satır 234 (H=925 Ayar Gümüş, Y=222.46) ve 235 (H=Mikro Altın Kaplama, Y=278.51); A=https://zipjewelrydesign.com/hermes-kanatli-kolye. **Veri hatası:** satır 235 C='Hermes Kanatlı Kolye-925' (Mikro Altın satırı) — price_match H sütununa göre eşleştirdi, SKU uyarısı verdi (exit 1) |
| K02 ⚑ | Ürün sarı işaretli değil | GEÇTİ | Snapshot 234–235 A hücresi dolgu yok (240 FFFFFF00 = sarı, karşılaştırma) |
| K03 ⚑ | Etsy mükerrer ürün kontrolü yapıldı (canlı + taslak) | GEÇTİ | Registry'de tek kayıt ZJ-114. Hermes Kanatlı **Yüzük** (ZJ-119, Sheet 244–245) ayrı ürün; ortak etiket yalnız 'greek mythology', 'gift for him'; yüzük metninden sızan cümle yok ("ring" eşleşmeleri yalnız "wearing"/"arrives"). Canlı Etsy taraması D-028 gereği yapılmadı |
| K04 | Ürün adı doğru | GEÇTİ | "Hermes Kanatlı Kolye" → "Hermes Winged Necklace" (card.json, 09_details) |
| K05 | Web sitesi açıklaması doğru | GEÇTİ | 00_SOURCE: kanatlı miğfer + güneş sembolü, ışık/hız/ilahi mesaj, Tanrılar Koleksiyonu → THE STORY ile aynı |
| K06 | Ürün hikâyesi doğru (kaynakta olmayan iddia yok) | GEÇTİ | Ek iddia yok; "güç, bilgelik ve koruyuculuk" atlanmış (sorun değil) |
| K07 ⚑ | Teknik ölçüler doğru | GEÇTİ | Sheet E=28mm, F=38mm (F "cm" başlıklı ama değer mm — data_issues kayıtlı) ↔ açıklama 28/38 mm, 09_details aynı, 10 dil çevirisinde 28/38/18. Site uzun metni ~37 mm (Sheet esas) |
| K08 ⚑ | Ölçü birimleri doğru (çift birim yok) | GEÇTİ | Yalnız mm/g; validator çift birim bulmadı |
| K09 ⚑ | Ağırlık doğru | GEÇTİ | Sheet G=18 gram ↔ "approx. 18 g" (site ~18 gr ile de aynı) |
| K10 | Google Drive klasörü doğru | GEÇTİ | DRIVE_FILES.md klasör 1or8xaHz… = registry drive.folder_id; IMG_4365–4367.HEIC + IMG_4368.MOV |
| K11 ⚑ | Gerçek ürün fotoğrafları doğru ürüne ait | GEÇTİ | 03_real_unedited, 13_real, 14_real açıldı: genç yüz, güneş yüzlü miğfer, iki yanda dik kanat, buğday zincir — web render ile aynı ürün |
| K12 ⚑ | Gerçek ürün videosu doğru ürüne ait | GEÇTİ | video_etsy.mp4 6.8 sn ← IMG_4368.MOV (6.88 sn); 3. sn karesi açıldı: aynı kanatlı Hermes kolye, eldiven üstünde. Readback videos=1 |
| K13 ⚑ | Hazırlanan görseller gerçek ürünü doğru temsil ediyor | GEÇTİ (not, −3) | 01_hero (AI, HERMES_NECK_01_HERO_AI_v1) ↔ 03/13/14 gerçek: yüz, kıvırcık saç, miğfer kenarı, güneş yüzü amblemi, dik kanat uçları korunmuş. **Sapma:** kapak (ve 02_studio/04_web site render'ları) bail'i büyük, kıvrım (scroll) oymalı gösteriyor; gerçek bail küçük ve sade/noktalı. Kanatlar kapakta iki katmanlı tüy, gerçekte tek katman uzun tüy. Ana motif sadık; kritik sayılmadı |
| K14 ⚑ | Gravür ve semboller korunmuş | GEÇTİ | Güneş yüzü amblemi her görselde; eklenen yazı/damga/logo yok |
| K15 ⚑ | Etsy YZ görsel kurallarına uygun (ETSY_POLICY.md) | GEÇTİ | Düzenlenmemiş gerçek foto 3 adet (03, 13, 14); açıklama sonunda dijital mockup beyanı var |
| K16 | SEO başlığı uygun | GEÇTİ | Ürün adı başta, materyal, ayırt edici detay (winged helmet), kategori |
| K17 | Başlık ≤15 kelime | GEÇTİ | listing_validator: 13 kelime / 93 karakter |
| K18 ⚑ | Tam 13 etiket | GEÇTİ | Readback 13 = listing.json |
| K19 ⚑ | Her etiket ≤20 karakter | GEÇTİ | validator OK; mükerrer yok |
| K20 | Açıklama marka standardına uygun | GEÇTİ (not, −2 SEO) | Bölümler tam (validator), D-050 iade metni, üretim/kargo "estimate". **IB-021 tekrarı:** 'mens necklace', 'mens silver pendant', 'gift for him' kaynakta yok (site alıcı/cinsiyet belirtmiyor; listing.json attributes da "Recipient: boş — kaynakta alıcı yok" diyor → kendi içinde çelişki) |
| K21 ⚑ | Materyal bilgileri doğru (Micro Gold ≠ gold) | GEÇTİ | "micro gold plating over 925 sterling silver"; solid gold yalnız "on request". 10 dilde kaplama olarak (mikro-vergoldet, micro-placage, Микропозолота…) |
| K22 | Etsy Attributes doğru | GEÇTİ | Readback: Material multi = Sterling silver + Gold, Gold solidity = Gold plated, Spinner = No (önceki kolye QC standardı; gerçek altın beyanı yok) |
| K23 | Mağaza bölümü doğru | GEÇTİ | shop_section_id 61559229 = Mythology Necklaces (`operations/etsy_api/templates/sections.json`) |
| K24 ⚑ | 925 Ayar Gümüş fiyatı doğru | **KALDI** | Beklenen 222.46×2×51.648 = **22.979,23 TL** (price_match). Readback **19.897,00 TL** = Keskin Balta (Double Axe) fiyatı (192.79×2×51.604 = 19.897,47). checks.prices=false |
| K25 ⚑ | Mikro Altın Kaplama fiyatı doğru | **KALDI** | Beklenen 278.51×2×51.648 = **28.768,97 TL**; readback **23.640,00 TL** = Double Axe gold (229.06×2×51.604 = 23.640,82). Medusa ve Zeus taslaklarıyla birebir aynı |
| K26 ⚑ | Para birimi doğru (USD) | GEÇTİ | Mağaza TL (D-019); hesap USD Y × kur — yöntem doğru, girilen değer yanlış (K24/K25) |
| K27 ⚑ | Varyant yapısı bozulmamış (önce/sonra) | GEÇTİ (kısmi) | Readback variants=20 = 2 materyal × 2 zincir × 5 boy (kolye standardı). Before/after dosyası yok → yalnız sayıyla doğrulandı |
| K28 ⚑ | Önceki üründen kalan içerik yok | **KALDI** | Fiyat Double Axe'tan (K24/K25); SKU hâlâ 'Keskin Balta Kolye' (TASK-01 raporu + A-092; readback'te SKU alanı yok). Metin/etiket/bölüm/görsel/video ve 10 dil çeviri temiz: paket ve çeviri dosyalarında axe/balta/hache/Axt/ascia/hacha/topór/yxa/bijl/топор/斧 araması 0 sonuç |
| K29 | Görsel sıralaması doğru | GEÇTİ | UPLOAD_ORDER 10 + ambalaj (D-041, etsy_draft) = readback images=11; 1. AI kapak (D-040), 3. düzenlenmemiş gerçek foto. Sıra readback'te görünmüyor (sayı ile doğrulandı) |
| K30 ⚑ | Etsy taslağı kaydedildi ve yeniden açılarak doğrulandı | **KALDI** | state=draft ama all_ok=false (prices=false). Panel girişinden sonra yeni readback yok |
| K31 ⚑ | Yayın onayı alındı (APPROVAL_QUEUE ID) | UYGULANAMAZ | QC FAIL → yayın onayı satırı açılmamalı (A-092 BEKLİYOR) |

Diğer: Registry ZJ-114 `status`=READY_FOR_DRAFT ama `stage`=ETSY_DRAFT — alanlar çelişkili (teknik −1).

**Puan dökümü:** Görsel/sadakat 27/30 (bail/kanat sapması −3) · SEO/içerik 23/25 (kaynaksız cinsiyet etiketleri −2) · Teknik 14/15 (registry status/stage çelişkisi −1) · Fiyat/varyant 0/20 (iki materyal fiyatı + SKU kalıntı, Sheet SKU hatası) · Taslak/politika 4/10 (all_ok=false) = **68/100**

**Sonuç:** REVISION_REQUIRED (QC: **FAIL — kritik fiyat/SKU kopya kalıntısı**, 68/100)
**Geri gönderilen departman ve düzeltmeler:**
1. Samet (panel, A-092, Q-53): 20 varyantta 925 Sterling Silver = **22.979,23 TL**, Micro Gold Plated = **28.768,97 TL** (kur 51.648; kur yenilenirse price_match yeniden).
2. SKU: 925 → `Hermes Kanatlı Kolye-925`. Gold SKU: Sheet satır 235 hatalı ('-925') → **firma sahibi düzeltmeli**; Samet karar verene kadar 'Keskin Balta Kolye' SKU'su kalmamalı (canlı Double Axe ile çakışıyor).
3. ZIP-06: panel girişinden sonra yeni DRAFT_READBACK (fiyat + SKU, varyant bazında); all_ok=true olmadan READY_FOR_APPROVAL yok → ZIP-05 yeniden QC.
4. ZIP-04 (kritik değil): 'mens necklace' / 'mens silver pendant' / 'gift for him' yerine kaynakla ilgili etiket (ör. 'messenger god', 'sun emblem', 'hermes jewelry') — ya da Samet bu cinsiyet etiketlerini mağaza standardı olarak onaylasın (IB-021).
5. ZIP-03 (kritik değil): kapak bail'i gerçekte küçük/sade; sonraki kapak üretiminde "bail gerçek fotodaki gibi" ölçütü eklensin (site render'ı bail için referans alınmasın).
6. ZIP-00: registry ZJ-114 status/stage alanlarını eşitle.
