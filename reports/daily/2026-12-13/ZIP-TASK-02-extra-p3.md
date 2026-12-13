# ZIP-TASK-02 — Bağımsız QC · 2026-12-13 · parti 2026-12-13-extra-p3
Departman: ZIP-05 · Koşu: 17:31–17:35 (Europe/Istanbul) · Mod: D-028 (Etsy'ye ve Chrome'a girilmedi; yerel paket + DRAFT_READBACK.json) · Üretim sonu 17:05 → QC eşiği 17:20. 3 ilan da Draft (yayınlanmamış).

## Özet
| Ürün | Draft | Puan | Sonuç |
|---|---|---|---|
| Akrep Yüzük / Scorpion Ring | [4639270801](https://www.etsy.com/your/shops/me/listing-editor/edit/4639270801) | 93 | GEÇTİ → YAYINA HAZIR (A-020) |
| Memento Mori Bileklik | [4639269328](https://www.etsy.com/your/shops/me/listing-editor/edit/4639269328) | 91 | GEÇTİ → YAYINA HAZIR (A-021, editörde 2 madde) |
| Pençelerin Gücü / Claw Ring | [4639272073](https://www.etsy.com/your/shops/me/listing-editor/edit/4639272073) | 86 | KRİTİK FAIL (sadakat) → REVISION (T-0008, A-022) |

Kontrol edilen 3 · başarılı 2 · revizyon 1 · kritik 1 · ortalama **90,0**. Ayrıntı: her ürünün `08_QUALITY_CONTROL/KONTROL.md`.

## Doğrulananlar (3/3)
- Fiyat: readback = Sheet Y × 2 × 51,207 (`price_match.py` GEÇTİ, H sütunu). Akrep/Pençe 21.095,24 / 25.822,67 TL; Memento 44.732,39 / 57.563,84 TL.
- Varyant: yüzükler 90, bileklik 14 (17–23 cm × 2, D-044). state=draft, all_ok.
- `listing_validator.py` 8/8 × 3 (yüzükler `--ring`); başlık ≤15 kelime/≤140 kr; 13 etiket readback ile birebir.
- Attribute: Material multi + Gold solidity=Gold plated; Solid/14k/taş kalıntısı yok. Gerçek altın yalnız "on request".
- Gerçek video 3/3, düzenlenmemiş gerçek foto 3/3, ambalaj fotosu son sırada 3/3 (D-041), mockup beyanı 3/3.
- Ölçüler Sheet'ten (D-044).

## Bulgular
1. **KRİTİK — Pençe kapak sadakati (K13):** Gerçek üründe tırnaklar kısa ve aşağı kıvrık kanca; AI kapakta uzun, neredeyse düz sivri mızrak (parmak boyuna yakın). Parmaklardaki girdap/göz kabartması da kaybolmuş. Ana motif değiştiği için Design Lock ihlali. Açıklamadaki "long, smooth, pointed talon" da büyük olasılıkla kapaktan türemiş → "curved" önerisi.
2. Memento readback 16:52'de alındı; 17:25 açıklama (D-044 kafatası kaplaması) ve 17:29 boy kartı (rank 12) değişikliklerinden sonra yeni geri okuma kaydı yok → Samet editörde 13 görsel + "CHOOSE YOUR FINISH" metnine bakmalı.
3. Memento ölçü: Sheet 20 mm / 35 g ↔ site ~10 mm / 40–45 g. İlanda Sheet var (D-044). Fotoya göre 20 mm medalyon çapı olabilir; firma sahibine teyit önerilir (soru açılmadı, D-044).
4. Memento AI kapakta kilidin desenli plakası görünmüyor (küçük eksik, kritik değil).
5. Pençe: Sheet "width 17 mm" = sitedeki "yükseklik 17 mm"; ağırlık Sheet 12 g ↔ site EN 14 g (Sheet esas).
6. Akrep: Sheet'te genişlik yok; "wide band ring" etiketi yalnız görsele dayanıyor. Bölüm Animal Rings (Gothic Rings alternatif).
7. Readback SKU ve açıklamayı hâlâ karşılaştırmıyor (IB-008).

## Yayına hazır (Samet elle yayınlar, D-021)
- A-020 Akrep Yüzük — Draft 4639270801
- A-021 Memento Mori Bileklik — Draft 4639269328 (önce editörde 2 madde)

## Samet kararı bekleyen
A-022 (Pençe yeni AI kapak + açıklamada "curved") · T-0008.

## Tekrar eden hata
AI kapakta ana motif geometrisi kayıyor: Roma bordürü (p2, A-019) → Pençe tırnakları (p3). TASK-01 "KABUL" verdi; kabulde gerçek foto ile ölçek/kavis karşılaştırması yapılmadı. → LESSONS_LEARNED + IB-012.
