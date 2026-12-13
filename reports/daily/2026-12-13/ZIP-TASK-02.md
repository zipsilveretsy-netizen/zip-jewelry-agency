# ZIP-TASK-02 — Bağımsız QC · 2026-12-13 · parti 2026-12-13-extra-p2
Departman: ZIP-05 · Koşu: 09:31–09:35 (Europe/Istanbul) · Mod: D-028 (Etsy'ye ve Chrome'a girilmedi; yerel paket + DRAFT_READBACK.json) · Üretim sonu 12.12 23:50 → QC eşiği 00:05.
**Not:** 3 ilan QC'den önce Samet tarafından yayınlandı (12.12 ~23:42). Bu nedenle QC yayın sonrası yapıldı; "YAYINA HAZIR" satırı yazılmadı, bulgular canlı düzeltme önerisi olarak onaya kondu.

## Özet
| Ürün | Etsy | Puan | Sonuç |
|---|---|---|---|
| Kara Lale Bileklik / Black Tulip Bracelet | [4638826070](https://www.etsy.com/listing/4638826070) | 92 | GEÇTİ |
| Antik Roma Yüzüğü / Ancient Roman Ring | [4638829561](https://www.etsy.com/listing/4638829561) | 89 | REVISION (kritik yok) |
| Ejderha Taşlı Yüzük / Twin Dragon Ring | [4638824864](https://www.etsy.com/listing/4638824864) | 88 | REVISION (kritik yok) |

Kontrol edilen 3 · başarılı 1 · revizyon 2 · kritik 0 · ortalama **89,7**. Ayrıntı: her ürünün `08_QUALITY_CONTROL/KONTROL.md`.

## Doğrulananlar (3/3)
- Fiyat: readback = Sheet Y × 2 × 51,207 (price_match.py GEÇTİ, H sütunu eşleşmesi).
- Varyant: yüzükler 90, bileklik 14 (7 uzunluk × 2 materyal, D-039). state=draft okunmuş, all_ok.
- Başlık ≤15 kelime/≤140 karakter, 13 etiket ≤20 karakter, readback = listing.json, validator GEÇTİ, riskli iddia yok, Micro Gold Plated dili doğru, CZ yalnız açıklamada (D-025).
- Attribute kalıntısı yok (Gold solidity=Gold plated).
- Gerçek video 3/3, düzenlenmemiş gerçek foto 3/3.
- Görsel sadakat: 01 HERO ↔ gerçek fotolar yan yana incelendi. Kara Lale ve Ejderha (14_real ön görünüm) sadık.

## Bulgular
1. **Ejderha — "Twin Dragon" teyitsiz (Kural 1):** Site metni tekil "ejderha figürü" diyor. Ön görünümde tek merkezi baş görünüyor; başlık, etiket ("twin dragon ring") ve açıklama ("two sculpted dragons", "two dragon heads") iki ejderha iddia ediyor. → A-018.
2. **Antik Roma — kapak sadakati (orta):** Gerçek üründe kenar bordürleri ince, parlak ve düz. AI kapakta bunlar kalın ve çekiç dokulu, band da daha yüksek ve bilezik gibi görünüyor. Figür frizi teması korunmuş. → A-019 (Samet gözle karar).
3. Antik Roma ağırlık: Sheet 7 g, site ~12 g (büyük fark). İlanda Sheet var (kural); firma sahibine teyit önerilir.
4. Kara Lale: taslakta bölüm yok (D-039). Gothic Bracelets sonradan açıldı ve 1 ilan içeriyor; atamayı Samet bir bakışta teyit etsin.
5. D-041 ambalaj fotosu 3 ilanda yok. Karar taslaklardan sonra geldi; geriye dönük ekleme ayrı onaya tabi (D-041).
6. Readback SKU ve açıklamayı karşılaştırmıyor (IB-008 açık) → SKU kalıntısı doğrulanamadı.

## Samet kararı bekleyen
A-018 (Ejderha metin düzeltmesi) · A-019 (Roma yeni kapak) — `approvals/APPROVAL_QUEUE.md`. Görev: T-0007.
