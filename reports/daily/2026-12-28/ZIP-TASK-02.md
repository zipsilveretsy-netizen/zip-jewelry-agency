# ZIP-TASK-02 — Bağımsız QC · 2026-12-28 · parti 2026-12-28-0600

Departman: ZIP-05 · Koşu: 07:32–~07:55 (Europe/Istanbul) · Mod: D-028 (Etsy/Chrome/API/Sheet/Drive'a girilmedi; yerel paket + DRAFT_READBACK.json + Sheet snapshot urunler_2026-12-28.xlsx + FX 51,604 ECB 24.12) · Bağımsızlık: hazırlayan oturumdan ayrı 2 zip-05 alt ajanı (2+2).
Tetik: TASK-01 `production_end` 07:10:03 → QC eşiği 07:25; bu parti için önceki QC kaydı yoktu.

## Özet
| Ürün | Taslak | Görsel 30 | SEO 25 | Teknik 15 | Fiyat 20 | Politika 10 | Puan | Sonuç |
|---|---|---|---|---|---|---|---|---|
| Heracles Ring (herakles-yuzuk) | [4649956384](https://www.etsy.com/your/shops/me/listing-editor/edit/4649956384) | 27 | 22 | 14 | 20 | 8 | 91 | **REVISION — materyal iddiası teyitsiz** (T-0016, Q-60) |
| Zeus Ring (zeus-tanrilarin-krali-yuzuk) | [4649963367](https://www.etsy.com/your/shops/me/listing-editor/edit/4649963367) | 28 | 24 | 14 | 20 | 10 | 96 | READY_FOR_APPROVAL (A-087) |
| Hermes Winged Ring (hermes-kanatli-yuzuk) | [4649958032](https://www.etsy.com/your/shops/me/listing-editor/edit/4649958032) | 27 | 23 | 14 | 20 | 10 | 94 | READY_FOR_APPROVAL (A-088) |
| Spartan Warrior Ring (spartan-savasci-yuzuk) | [4649958804](https://www.etsy.com/your/shops/me/listing-editor/edit/4649958804) | 27 | 23 | 14 | 20 | 10 | 94 | READY_FOR_APPROVAL (A-089) |

Kontrol edilen 4 · başarılı 3 · revizyon 1 · kritik FAIL 0 · ortalama **93,75**. Ayrıntı: her ürünün `08_QUALITY_CONTROL/KONTROL.md`.

## Revizyon bulgusu (Herakles)
Kaynak site: "Yüzük üzerindeki aksesuarlar **altın seçeneğinde** gümüş üzerine kaplama yapılmaktadır." Bu cümleye göre çark ve çekiç aksesuarları yalnız Mikro Altın seçeneğinde kaplanıyor olabilir. İlan ise 925 gümüş varyantı için "micro gold plated accents, as pictured" diyor, başlıkta da "with Gold Accents" var. Gümüş varyant düz gümüş geliyorsa alıcı yanıltılır (materyal/varyant = kritik alan). Puan 91, ancak doğrulanmamış kritik iddia nedeniyle READY verilmedi. İlan gerçek fotoğraflarla tutarlı olduğu için FAIL de verilmedi. → Firma sahibine soru (Q-60). Cevap "gümüş varyant da altın aksanlı" ise metin değişmeden yayına hazır olur. Değilse ZIP-04 başlığı ve CHOOSE YOUR FINISH bölümünü düzeltir, ardından readback ve yeniden QC yapılır.

## Doğrulananlar (4/4)
- Fiyat = Sheet Y × 2 × 51,604 (H eşleşmesi). Elle hesap, `price_match.py` ve readback kuruşu kuruşuna aynı: Herakles 31.126,50/39.293,35 · Zeus 29.765,19/36.570,72 · Hermes 31.467,09/39.973,49 · Spartan 22.279,51/27.723,73 TL.
- `listing_validator.py --ring` 4/4 8/8 GEÇTİ. Readback 4/4 all_ok, state=draft, varyant 90.
- Readback'te Gold solidity = Gold plated; gerçek altın beyanı yok.
- Ölçü/ağırlık Sheet ile aynı (D-044): Herakles 31 mm/20 g, Zeus 34 mm/24 g, Hermes 32 mm/21 g, Spartan 26 mm/15 g. Sheet 240–247 sarı değil.
- Bölüm: Mythology Rings 61388194 (3) · Historical Rings 61339250 (Spartan).
- AI kapak sadakati 4/4: eklenen yazı, damga veya taş yok. Hermes kapağında Zeus sızıntısı yok. Spartan'da kabul edilen v2 kullanılmış.
- Gerçek video 4/4 (MOV kırpma 11–12 sn). Her ilanda ≥1 düzenlenmemiş gerçek foto var.
- Ambalaj son görsel: `etsy_draft.py:122` ambalajı sona ekliyor; readback görsel sayısı = yerel dosya + 1 (4/4).
- Mükerrer yok (yerel kayıtlara göre). Spartan ≠ Spartalı Savaşçı Kurukafa (Sheet 190–191) ≠ Spartalı'nın Mirası. Zeus ≠ canlı "Greek Gods" bandı ≠ Zeus Kolyesi. Hermes ≠ Hermes Kanatlı Kolye.
- Önceki üründen metin, fiyat veya isim kalıntısı yok.

## Kritik olmayan bulgular
1. Herakles: `greek god ring` etiketi kaynakla çelişiyor; site Herakles'i tanrı değil kahraman olarak anlatıyor. Açıklamadaki "wheel and block accents" gerçek motifi (iki çekicin çaprazladığı dişli çark) eksik anlatıyor. Kapaktaki altın bloklar gerçekte olduğundan iri (site render'ından gelen sapma). 17_real'de kırmızımsı yansıma emaye gibi okunabilir.
2. Hermes: açıklamada "caduceus engraved" yazıyor, üründe kabartma var ("in relief" olmalı). `mercury ring` kaynakta yok. Kapakta caduceus yatay duruyor (web render'ından miras).
3. Spartan: açıklamadaki "a small sword motif" yanlış; gerçekte uzun kılıç yan boyunca uzanıyor. Kapakta sorguç iri boncuklu (web 02'den miras). Başlıkta "for Men" kaynakta yok. Etsy'deki görsel sırası DOĞRULANAMADI (readback sıra vermiyor).
4. 4/4 ilanda 4–5 YZ kökenli görsel var (AI kapak + Freepik site render'ları). D-022 "≤3 AI" yalnız AI_MOCKUP'ı sayıyor; her ilanda 1 AI_MOCKUP var.
5. 4/4 UPLOAD_ORDER.json notunda eski "AI_MOCKUP yok" ifadesi duruyor (manifestle çelişiyor).
6. Registry tutarsızlığı: ZJ-093 (Spartalı Savaşçı Kurukafa) NEW_PRODUCT görünüyor, oysa Sheet satırı sarı ve ilan canlıda.

## Yayına hazır (D-021 — Samet elle yayınlar)
A-087 Zeus · A-088 Hermes · A-089 Spartan. İsteğe bağlı metin düzeltmeleri (Hermes "engraved" → "in relief"; Spartan "small sword" → "a gold-tone sword running along each side") A-089 notunda.

## Samet kararı bekleyen
1. 3 taslağı yayınlamak (A-087…A-089); Spartan'da yayında görsel sırasına bir göz atmak.
2. Hermes/Spartan metin düzeltmeleri yayından önce mi yapılsın (taslağa yazma ETSY_LIVE_LOCK ile)?
3. Q-60, firma sahibine: Herakles gümüş varyantında çark ve çekiçler altın kaplamalı mı geliyor? Mikro Altın varyantı tüm yüzüğü mü kaplıyor, yalnız aksesuarları mı? (Zeus için de aynı kapsam sorusu.)

## Tekrar eden hata
- Kaynakta olmayan çağrışım etiketleri — 5. parti üst üste (greek god, mercury, for men). IB-021 hâlâ uygulanmadı.
- Yeni: iki tonlu ürünlerde varyant–aksan kapsamı kaynakta belirsizken ilan "gümüş varyant altın aksanlı" diye yazıldı (Poseidon/Pegasus emsaline dayanılarak). → LESSONS_LEARNED + IB-023.
