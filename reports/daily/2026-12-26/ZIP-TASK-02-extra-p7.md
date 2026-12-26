# ZIP-TASK-02 — Bağımsız QC · 2026-12-26 · parti extra-2026-12-26-p7

KIRMIZI: 3 taslak kritik FAIL — Tutsak Kolye + Keskin Balta Kolye fiyatı şablondan kalmış (kolye kopya hatası 5. kez), Keskin Balta kapağında Kiril gravürden "И" silinmiş, Kırık Taht kapağında 3 taş (gerçek üründe 2). Bu üçü yayınlanmamalı.

Departman: ZIP-05 · Koşu: 21:32–21:58 (Europe/Istanbul) · Mod: D-028 (Etsy/Chrome/API/Sheet/Drive'a girilmedi; yerel paket + DRAFT_READBACK.json + Sheet snapshot urunler_2026-12-26.xlsx + FX 51,604 ECB 24.12) · Bağımsızlık: hazırlayan oturumdan ayrı 3 zip-05 alt-ajanı (4+3+3). Koordinatör Kırık Taht ve Keskin Balta kapak bulgularını görsel olarak ayrıca teyit etti.
Tetik: TASK-01 p7 kaydı `production_end` 18:05:18 → QC eşiği 18:20 (not: kayıtta `start` 19:30 > production_end, readback'ler 20:17–20:40 — log saatleri tutarsız).

## Özet
| Ürün | Taslak | Görsel 30 | SEO 25 | Teknik 15 | Fiyat 20 | Politika 10 | Puan | Sonuç |
|---|---|---|---|---|---|---|---|---|
| Black Crater Ring (kara-krater-yuzuk) | [4648997710](https://www.etsy.com/your/shops/me/listing-editor/edit/4648997710) | 28 | 23 | 14 | 20 | 10 | 95 | READY_FOR_APPROVAL (A-072) |
| Broken Throne Ring (kirik-taht-yuzuk) | [4649008715](https://www.etsy.com/your/shops/me/listing-editor/edit/4649008715) | 18 | 18 | 14 | 20 | 8 | 78 | **FAIL — sadakat** (T-0015) |
| Joker Card Signet Ring (joker-muhur-yuzuk) | [4649015501](https://www.etsy.com/your/shops/me/listing-editor/edit/4649015501) | 27 | 22 | 14 | 20 | 9 | 92 | READY_FOR_APPROVAL (A-073) |
| Dragon Scale Ring (ejderha-pulu-yuzuk) | [4649014522](https://www.etsy.com/your/shops/me/listing-editor/edit/4649014522) | 28 | 21 | 14 | 20 | 10 | 93 | READY_FOR_APPROVAL (A-074) — 'spinner' etiketi önce değişmeli |
| Medusa Ring (medusa-efsanesi-yuzuk) | [4648991030](https://www.etsy.com/your/shops/me/listing-editor/edit/4648991030) | 28 | 23 | 14 | 20 | 10 | 95 | READY_FOR_APPROVAL (A-075) |
| Venus Apollo Ring (venus-apollo-yuzugu) | [4649002249](https://www.etsy.com/your/shops/me/listing-editor/edit/4649002249) | 29 | 23 | 14 | 20 | 10 | 96 | READY_FOR_APPROVAL (A-076) |
| Viking Signet Ring (viking-muhur-yuzugu) | [4649012073](https://www.etsy.com/your/shops/me/listing-editor/edit/4649012073) | 28 | 22 | 14 | 20 | 9 | 93 | READY_FOR_APPROVAL (A-077) |
| Dragon Skin Ring (ejderha-derisi-yuzuk-925-ayar-gumus) | [4649019041](https://www.etsy.com/your/shops/me/listing-editor/edit/4649019041) | 29 | 23 | 15 | 20 | 9 | 96 | READY_FOR_APPROVAL (A-078) |
| Captive Necklace (tutsak-kolye) | [4648975166](https://www.etsy.com/your/shops/me/listing-editor/edit/4648975166) | 28 | 23 | 14 | 0 | 4 | 69 | **FAIL — fiyat** (T-0013) |
| Double Axe Necklace (keskin-balta-kolye-925-ayar-gumus) | [4648975286](https://www.etsy.com/your/shops/me/listing-editor/edit/4648975286) | 20 | 22 | 14 | 0 | 4 | 60 | **FAIL — fiyat + sadakat** (T-0014) |

Kontrol edilen 10 · başarılı 7 · revizyon/FAIL 3 (hepsi kritik) · ortalama **86,7** (başarılı 7'nin ortalaması 94,3). Ayrıntı: her ürünün `08_QUALITY_CONTROL/KONTROL.md`.

## Kritik bulgular
1. **Tutsak Kolye — fiyat:** readback 19.147 / 22.538 TL; olması gereken (Sheet 214/215, Y 202,68 / 248,84 $ × 2 × 51,604) **20.918,20 / 25.682,28 TL**. `checks.prices=false`, `all_ok=false`. Değerler Samurai Moon şablon fiyatının eski kurla yuvarlanmış hâline uyuyor. SKU readback'te yok → DOĞRULANAMADI.
2. **Keskin Balta Kolye — fiyat:** readback yine 19.147 / 22.538 TL (Tutsak ile birebir aynı); olması gereken (Sheet 212/213, Y 192,79 / 229,06 $) **19.897,47 / 23.640,82 TL**. `all_ok=false`.
3. **Keskin Balta — Design Lock:** gerçek ürünün sol ağzında "СЛАВА БОГАМ И", sağda "ПРЕДКАМ НАШИМ"; kapakta (01_hero) "И" yok. Koordinatör 01_hero ↔ 03_real_unedited ile teyit etti.
4. **Kırık Taht — Design Lock + metin:** 01_hero'da 3 siyah taş ve kapalı kanal; gerçek üründe (03, 13, web 04/05) 2 taş ve açık yarık. Başlık/açıklamada "Three Black Stones" da yanlış. Koordinatör görsel olarak teyit etti.

## Doğrulananlar
- 7 geçen üründe fiyat = Sheet Y × 2 × 51,604 (H eşleşmesi); elle hesap + `price_match.py` + readback kuruşu kuruşuna aynı. `listing_validator.py` 10/10 geçti (validator fiyatı ve kapak sadakatini ölçmüyor).
- Readback 8/10 `all_ok=true` (2 kolye false); state=draft 10/10; varyant yüzük 90 (8/8), kolye 20 (2 materyal × 2 zincir × 5 uzunluk). Gold solidity = Gold plated; gerçek altın beyanı yok.
- Ölçü/ağırlık Sheet ile aynı (D-044). Son görsel ambalaj, ≥1 düzenlenmemiş gerçek foto, iade metni D-050 uyumlu, önceki üründen metin kalıntısı yok, Sheet satırları sarı değil.
- Mükerrer yok (yerel kayıtlara göre): Ejderha Derisi ≠ Ejderha Pulu (raylı/raysız, 8,5↔8 mm, farklı Sheet satırı ve Drive); Medusa ≠ canlı Medusa Signet; Viking Mühür ≠ Viking Kurukafa/Ragnarok/Valkyrie.
- Video: Medusa, Kırık Taht, Ejderha Derisi gerçek video; Kara Krater, Joker, Ejderha Pulu, Venüs, Viking PHOTO_MOTION (Drive'da video yok; D-012 izinli).

## Kritik olmayan bulgular
1. Ejderha Pulu: `spinner style ring` etiketi yanıltıcı (Spinner=No) — yayından önce değişmeli; `unisex ring` kaynakta yok; 14_real'de sarımsı ton (ışık mı kaplama mı doğrulanamadı).
2. Joker: 14/16_real'de figür/bantta kısmi altın vurgu — varyantta böyle seçenek yok, alıcı beklentisi riski; `gambler/poker` kaynakta yok; site film Joker'ine atıf yapıyor, ilan yapmıyor (düşük IP riski).
3. Kara Krater: 02/04/05 site görselleri Gemini üretimi → ilanda 4 YZ kökenli görsel; `brutalist/organic` kaynakta yok; taş türü doğrulanamadı.
4. Medusa: kapak freepik YZ site görselini izliyor (saç biraz dolgun, bant görünmüyor); Sheet "Genişlik 35 mm" muhtemelen yüz yüksekliği; canlı Medusa Signet ile etiket çakışması.
5. Venüs-Apollon: `coin portrait ring` yanlış (madalyon); `gift for couple` kaynakta yok; site 7 mm/7 g ↔ Sheet 9 mm/10 g.
6. Viking: başlıkta "for Men", `celtic knot ring` Kelt/Viking karışık; kapak köşe boncukları gerçek fotoda seçilemiyor; yalnız 9 görsel; Valknut düşük politika riski (metin tarafsız).
7. Ejderha Derisi: "smooth polished inner band" net doğrulanamadı; `reptile ring` zayıf; site ~8 g ↔ Sheet 10 g.
8. Keskin Balta: `viking axe necklace` kaynakta yok (yazı Kiril/Slav). Tutsak: 02_studio site "gemini-generated" görseli.
9. Readback'te SKU alanı yok (10/10); kolyelerde varyant bazında fiyat listesi yok.
10. D-046 altın ikiz taslakları bu ürünlerde henüz yok (TASK-14 kapsamı).
11. Registry history Tutsak için "16 görsel" diyor (gerçek 11); TASK-01 log saatleri tutarsız.

## Yayına hazır (D-021 — Samet elle yayınlar)
A-072 Kara Krater · A-073 Joker · A-074 Ejderha Pulu (önce spinner etiketi) · A-075 Medusa · A-076 Venüs-Apollon · A-077 Viking Mühür · A-078 Ejderha Derisi.

## Samet kararı bekleyen
1. 7 taslağı yayınlamak (A-072…A-078).
2. A-079: Tutsak + Balta 20'şer varyant fiyat/SKU girişi, Balta kapak yenileme, Kırık Taht kapak + "Two Black Stones" metni; ardından yeni readback ve yeniden QC.
3. İsteğe bağlı etiket/başlık düzeltmeleri (A-079 isteğe bağlı bölümü).
4. Firma sahibine: Joker (ve Ejderha Pulu) gerçek fotolardaki altın tonu ne? Kara Krater/Kırık Taht siyah taş türü? Medusa 35 mm genişlik mi yükseklik mi?

## Tekrar eden hata
- **Kolye kopya fiyat/SKU kalıntısı — 5. kez** (12.12, 14.12, 15.12, 17.12, 26.12). IB-014 hâlâ uygulanmamış. → LESSONS_LEARNED + IB-022.
- **AI kapakta taş sayısı / yazı sadakati** — Pençe (13.12) sonrası yine; kapak kabulünde taş sayısı ve gravür metni harf harf kontrol edilmiyor. → IB-022.
- Kaynakta olmayan çağrışım etiketleri — 4. parti üst üste (IB-021 açık).
