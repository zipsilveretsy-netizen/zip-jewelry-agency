# ZIP-TASK-02 — Bağımsız QC · 2026-12-29 · parti 2026-12-29-0600

KIRMIZI: 4 kolye taslağı (Poseidon, Hermes Kanatlı, Medusa, Zeus) FAIL — fiyatlar Keskin Balta/Double Axe kopyasından kalma (19.897,00 / 23.640,00 TL), SKU 'Keskin Balta Kolye'. A-092 panel girişi yapılmadan YAYINLANMAMALI.

Departman: ZIP-05 · Koşu: 08:01–~08:22 (Europe/Istanbul) · Mod: D-028 (Etsy/Chrome/API/Sheet/Drive'a girilmedi; yerel paket + DRAFT_READBACK.json + Sheet snapshot `backups/sheet-snapshots/urunler_2026-12-29.xlsx` + FX 51.648) · Bağımsızlık: hazırlayan oturumdan ayrı 2 zip-05 alt ajanı (2+3).
Tetik: TASK-01 `production_end` 07:17:51 → QC eşiği 07:32; bu parti için önceki QC kaydı yoktu.

## Özet
| Ürün | Taslak | Görsel 30 | SEO 25 | Teknik 15 | Fiyat 20 | Politika 10 | Puan | Sonuç |
|---|---|---|---|---|---|---|---|---|
| Arcus Bileklik (arcus-bileklik) | [4650747607](https://www.etsy.com/your/shops/me/listing-editor/edit/4650747607) | 28 | 23 | 14 | 20 | 9 | 94 | READY_FOR_APPROVAL (A-093) |
| Poseidon Kolyesi | [4650435334](https://www.etsy.com/your/shops/me/listing-editor/edit/4650435334) | 28 | 23 | 14 | 0 | 4 | 69 | **FAIL — fiyat/SKU kalıntısı** |
| Hermes Kanatlı Kolye | [4650441375](https://www.etsy.com/your/shops/me/listing-editor/edit/4650441375) | 27 | 23 | 14 | 0 | 4 | 68 | **FAIL — fiyat/SKU kalıntısı** |
| Medusa Karanlık Güç Kolyesi | [4650441259](https://www.etsy.com/your/shops/me/listing-editor/edit/4650441259) | 24 | 24 | 14 | 0 | 4 | 66 | **FAIL — fiyat/SKU kalıntısı** |
| Zeus Kolyesi | [4650441097](https://www.etsy.com/your/shops/me/listing-editor/edit/4650441097) | 27 | 21 | 14 | 0 | 4 | 66 | **FAIL — fiyat/SKU kalıntısı** |

Kontrol edilen 5 · başarılı 1 · revizyon 4 · kritik FAIL 4 · ortalama **72,6**. Ayrıntı: her ürünün `08_QUALITY_CONTROL/KONTROL.md`.

## Kritik bulgu (4 kolye) — T-0017
Readback'te dördünde de 19.897,00 / 23.640,00 TL = Keskin Balta (192,79×2×51,604 / 229,06×2×51,604). `prices=false`, `all_ok=false`. Olması gereken (Sheet Y×2×51.648; price_match GEÇTİ):
| Ürün | 925 | Micro Gold | SKU 925 / gold |
|---|---|---|---|
| Poseidon | 21.276,91 | 26.384,90 | Poseidon Kolyesi-925 / -gold |
| Hermes Kanatlı | 22.979,23 | 28.768,97 | Hermes Kanatlı Kolye-925 / **açık (Sheet 235 hatalı, Q-63)** |
| Medusa | 21.616,75 | 27.066,65 | Medusa Karanlık Güç Kolyesi-925 / -gold |
| Zeus | 20.254,28 | 24.341,70 | Zeus Kolyesi-925 / -gold |
Panel girişinden sonra ZIP-06 yeni readback alır, ZIP-05 K24/K25/K28/K30'u yeniden kontrol eder. Metinde, etiketlerde, alt text'te ve 10 dil çeviride Double Axe kalıntısı YOK (axe/balta karşılıkları aranıp 0 bulundu).

## Doğrulananlar
- Arcus: fiyat 48.522,26 / 62.826,69 TL = Y×2×51.648 = readback; 6 varyant (S/M/L × materyal, fiyat yalnız materyale bağlı, D-057/A-085); bölüm Gothic Bracelets 61973228; 12,5 mm / 45 g Sheet 230–231 ile aynı; fleur-de-lis gerçek fotolarda (13/16_real) var; kapak sadık, altın eklenmemiş; boy kartı S 19 / M 20 / L 21 cm (+1 cm kuralı uygulanmamış — doğru).
- 5/5: `listing_validator.py` 8/8 GEÇTİ; gerçek altın beyanı yok (Gold plated); ≥3 düzenlenmemiş gerçek foto; gerçek Drive videosu (kare kontrolü yapıldı); ölçü/ağırlık Sheet ile aynı (Poseidon 18/28 mm 12 g · Hermes 28/38 mm 18 g · Medusa 20/33 mm 13 g · Zeus 18/30 mm 10 g); bölüm Mythology Necklaces (kolyeler); 20 varyant yapısı (sayıyla).
- Poseidon: altın taçlı render setten çıkarılmış, kapakta taç gümüş, metinde/çevirilerde altın taç iddiası yok; "ZIP and 925 marks" 16_real'de doğrulandı.
- Mükerrer yok: Hermes kolye ≠ Hermes yüzük, Zeus kolye ≠ Zeus yüzük, Medusa kolye ≠ Medusa yüzükleri, Poseidon ≠ Poseidon Coin; yüzük metni sızıntısı yok.

## Kritik olmayan bulgular
1. Bail sapması (Hermes/Medusa/Zeus): kapak + site render'ı bail'i büyük ve oymalı gösteriyor, gerçekte küçük/yivli. Hermes kapağında kanat tüyleri iki katman (gerçekte tek). Ana motif sadık.
2. Medusa: 04_web'de çene–boyun arasında sıcak altın/bronz bant görünümü; kapakta yok. listing.json "altın boyun bandı" der, TASK-01 "gölge" der → teyitsiz (Q-63). Poseidon emsaliyle 04_web'in setten çıkarılması önerilir.
3. Zeus açıklaması "engraved scroll-pattern bail" — gerçekte yivli bail (EN + 10 dil düzeltilmeli).
4. IB-021 tekrarı: kaynakta olmayan alıcı/cinsiyet ifadeleri — Arcus başlık "Mens Statement Cuff" + mens etiketleri, Zeus başlık "for Men", Hermes/Zeus/Poseidon 'mens…'/'gift for him', Medusa 'gift for her'. Arcus 'silver bangle' açık uçlu kelepçe için isabetsiz; 'fleur de lis' etiketi eklenebilir.
5. Arcus SKU readback'te yok; cuff şablonunda SKU boş olabilir → yayından önce panelde `Arcus Bileklik-925 / -gold` kontrolü. 16_real'de üçüncü taraf saat markası (SEIKO) okunuyor (küçük risk).
6. Poseidon: açıklama "Wheat Chain (foxtail-style)", kart "FOXTAIL CHAIN" (D-017 terim tutarlılığı; emsal kolyelerle aynı kalıp).
7. Ambalaj son görseli yerelde yok; görsel sayısı readback'le tutarlı (etsy_draft.py sona ekliyor).
8. Registry: kolyelerde status/stage çelişkisi (READY_FOR_DRAFT vs ETSY_DRAFT) ve Arcus'ta D-057 ile kapanmış eski data_issue notu → bu koşuda status/stage güncellendi.
9. Araç: `listing_validator.py` cp1254 konsolda `≤` karakterinde çöküyor (PYTHONIOENCODING=utf-8 gerekir); openpyxl kurulu değil → `sheet_scan.py` çalışmadı, snapshot XML olarak okundu.

## Yayına hazır (D-021 — Samet elle yayınlar)
A-093 Arcus Bileklik (yayından önce panelde SKU kontrolü).

## Samet kararı bekleyen
1. A-093: Arcus'u yayınlamak (panelde SKU'ya bakarak).
2. A-092: 4 kolyede panel fiyat + SKU girişi (Hermes gold SKU'su dahil) → sonra yeniden readback + QC.
3. Cinsiyet/alıcı etiketleri (mens, gift for him/her, "for Men") mağaza standardı mı, yoksa kaynakla sınırlı mı (IB-021)?
4. Medusa 04_web setten çıkarılsın mı; Zeus bail cümlesi düzeltilsin mi (taslağa yazma ETSY_LIVE_LOCK ile)?
5. Q-63 (firma sahibine): Hermes Sheet 235 SKU; Medusa çene altı aksan; ağırlık farkları (site Medusa ~18 g / Zeus ~12 g, Sheet 13 g / 10 g); Arcus bant genişliği (site ~11 mm, Sheet 12,5 mm).

## Tekrar eden hata
- Kolye kopyasında fiyat/SKU kalıntısı — 6. kez (4 taslak). Bilinen yapısal neden: API 3+ varyasyonlu envantere yazamıyor (Q-53); TASK-01 bunu raporladı (A-092) ama parti yine DONE kaydedildi (IB-022a hâlâ uygulanmadı). → LESSONS_LEARNED + IB-025.
- Kaynakta olmayan çağrışım etiketleri — 6. parti üst üste (IB-021).
- Yeni: site render'ından gelen bail/tüy sapması kapağa taşınıyor → IB-025(b).
