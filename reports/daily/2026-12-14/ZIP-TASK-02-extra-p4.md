# ZIP-TASK-02 — Bağımsız QC · 2026-12-14 · parti 2026-12-14-extra-p4
KIRMIZI: 3 kolye kopyası taslağında fiyat ve SKU şablon ilandan kalmış (Y×2 değil) — yayınlanmamalı; Samet panelden düzeltmeli (A-033).

Departman: ZIP-05 · Koşu: 19:01–19:08 (Europe/Istanbul) · Mod: D-028 (Etsy'ye ve Chrome'a girilmedi; yerel paket + DRAFT_READBACK.json) · Üretim sonu 18:40 (p4b 18:40:28) → QC eşiği 18:55. Bağımsızlık: 3 ayrı zip-05 alt-ajanı (4'er ürün), hazırlayan oturumdan ayrı. 12 ilan da Draft.

## Özet
| Ürün | Draft | Puan | Sonuç |
|---|---|---|---|
| Ace of Spades Ring (maca-asi-oymali-muhur-yuzuk) | [4640080319](https://www.etsy.com/your/shops/me/listing-editor/edit/4640080319) | 94 | YAYINA HAZIR (A-024) |
| Root of Life Ring (hayatin-koku-yuzuk) | [4640082275](https://www.etsy.com/your/shops/me/listing-editor/edit/4640082275) | 95 | YAYINA HAZIR (A-025) |
| Egyptian Hieroglyph Ring (misirin-sirri-yuzuk) | [4640077400](https://www.etsy.com/your/shops/me/listing-editor/edit/4640077400) | 93 | YAYINA HAZIR (A-026) |
| Roman Legion Skull Ring | [4640079440](https://www.etsy.com/your/shops/me/listing-editor/edit/4640079440) | 94 | YAYINA HAZIR (A-027) |
| Laurel Wreath Skull Ring (defne) | [4640088143](https://www.etsy.com/your/shops/me/listing-editor/edit/4640088143) | 92 | YAYINA HAZIR (A-028) |
| Last Supper Signet Ring (II) | [4640090367](https://www.etsy.com/your/shops/me/listing-editor/edit/4640090367) | 93 | YAYINA HAZIR (A-029, önce mevcut Last Supper ile göz kontrolü) |
| Stormflower Ring (fırtına) | [4640085456](https://www.etsy.com/your/shops/me/listing-editor/edit/4640085456) | 90 | YAYINA HAZIR (A-030, sınırda; önce 14 mm teyidi) |
| Wings of Rebellion Ring | [4640094377](https://www.etsy.com/your/shops/me/listing-editor/edit/4640094377) | 94 | YAYINA HAZIR (A-031) |
| Guild Bracelet (lonca) | [4640096319](https://www.etsy.com/your/shops/me/listing-editor/edit/4640096319) | 91 | YAYINA HAZIR (A-032, kilit tipi notu) |
| Hayat Güzeldir Antik Sikke Kolye | [4640063098](https://www.etsy.com/your/shops/me/listing-editor/edit/4640063098) | 74 | KRİTİK FAIL → REVISION (A-033, T-0009) |
| Spartan Kolye | [4640069541](https://www.etsy.com/your/shops/me/listing-editor/edit/4640069541) | 77 | KRİTİK FAIL → REVISION (A-033, T-0009) |
| Kuru Kafa Zırhlı Kolye | [4640069413](https://www.etsy.com/your/shops/me/listing-editor/edit/4640069413) | 75 | KRİTİK FAIL → REVISION (A-033, T-0009) |

Kontrol edilen 12 · başarılı 9 · revizyon 3 · kritik 3 · ortalama **88,5** (9 başarılının ort. 92,9). Ayrıntı: her ürünün `08_QUALITY_CONTROL/KONTROL.md`.

## Doğrulananlar
- 9 yüzük/bileklik: fiyat = Sheet Y × 2 × 51,207 (yerel snapshot `backups/sheet-snapshots/urunler_2026-12-14.xlsx`, H sütunu), readback ile kuruşu kuruşuna; price_match + listing_validator 9/9 GEÇTİ; başlık + 13 etiket readback ile birebir; varyant 90 (yüzük) / 14 (bileklik); state=draft, all_ok.
- Attribute: Gold solidity=Gold plated; Solid/14k kalıntısı yok (12/12). Gerçek altın yalnız "on request".
- AI kapaklar 12/12 ana motif geometrisini koruyor (p2/p3'teki kayma bu partide yok). Gerçek foto + gerçek video + ambalaj son sırada.
- Kolye kopyalarında görsel sayısı = UPLOAD_ORDER + ambalaj (14/11/11): 6384e72 "eski görselleri sil" düzeltmesi tutmuş.
- Fırtına readback 18:36:20, 14 mm güncellemesinden sonra.

## Bulgular
1. **KRİTİK — 3 kolye fiyat + SKU (K24/K25/K28/K30):** Readback 925 = 21.050,33 / gold = 25.767,70 TL = `operations/etsy_api/templates/necklace_inventory.json` şablon değeri (2105033/2576770), bu ürünlerin değil. Doğru: Hayat Güzeldir ve Spartan 20.758,29 / 25.147,76 (Y 202,69 / 245,55); Kuru Kafa 19.745,42 / 23.796,92 (Y 192,80 / 232,36). SKU'lar hâlâ 'Örtülü Vestal Kolye'. Neden: kolye şablonunda 3 varyasyon, API inventory 409 (Q-53); p4b log "price_manual": true ve commit "fiyat/SKU panelden" diyor ama elle girişten sonra readback yok, checks.prices=false.
2. Kuru Kafa açıklaması "bail set with red stones" — taşlar kulpta değil, kulpun altındaki bantta (ZIP-04).
3. Hayat Güzeldir başlığında "Ancient Greek Coin Pendant" gerçek antik sikke gibi okunabilir → "Coin Style" önerisi.
4. Fırtına: 14 mm'nin kaynağı yalnız registry/TASK-01 notundaki Samet teyidi; Sheet '14m'. Gövde ince — 14 mm taş başlığı olabilir ("Top width"). Readback açıklamayı okumadığı için taslaktaki metin doğrulanamadı.
5. Sheet ↔ site ağırlık farkları: Maça 12 g ↔ ~21 g, Defne 12 g ↔ ~20 g, Lonca 25 g ↔ ~40 g. Maça/Roma/Akrep maliyet sütunları birebir aynı (satır kopyası olabilir; fiyat buna bağlı). İlanlar Sheet'i kullanıyor (kural gereği).
6. Lonca: gerçek fotoda haç rozetli istakoz kilit, AI kapak + web render'da düz kutu kilit (kritik değil; üretilen kilit teyit edilmeli).
7. Küçükler: Mısır açıklama ilk cümlesi "Egypt's Secret Ring" ↔ başlık "Egyptian Hieroglyph Ring"; Roma AI kapakta iç yüz deseni yok; Hayatın Kökü 'tree of life ring' etiketi mevcut Tree of Life ilanıyla iç rekabet; Defne 'caesar skull ring' / Son Akşam 'catholic ring' kaynaksız; Son Akşam SKU'da Sheet'teki 'lI' yazımı; Sheet satır 107 linki kolyeye gidiyor.
8. Readback açıklama/SKU/görsel sırası okumuyor (IB-008 açık).

## Yayına hazır (Samet elle yayınlar, D-021)
A-024 … A-032 (9 taslak). A-029 önce mevcut Last Supper ilanlarıyla göz kontrolü; A-030 önce 14 mm teyidi; A-032 editörde SKU.

## Samet kararı bekleyen
A-033 (3 kolye: panelden fiyat + SKU → readback → yeniden QC) · T-0009 · Fırtına 14 mm anlamı · ağırlık farkları için firma sahibine toplu soru.

## Tekrar eden hata
Kolye kopya-doldurmada fiyat/SKU şablondan kalıyor (2. kez: 12.12 Mühür/Vitruvius, 14.12 p4b) ve iş "dolduruldu" sayılıyor → LESSONS_LEARNED + IB-014.
