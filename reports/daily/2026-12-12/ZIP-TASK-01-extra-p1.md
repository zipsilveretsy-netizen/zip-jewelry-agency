# ZIP-TASK-01 — Ek üretim 1. parti · 2026-12-12
Üretim: 16:25 → 17:35 (+03:00) · Durum: DONE · Hedef 4 · Etsy Draft 4 (hepsi geri okumada all_ok) · Publish YOK.
Samet talimatı: "8 ürün eklendi 4 şimdi 4 gece 00:00'da başlasın".

## Ön koşullar
Python 3.12.8 ✅ · ffmpeg 8.1 ✅ · `etsy_api.py whoami` HTTP 200 (52 aktif) ✅ · USD/TRY 51,207 (ECB 2026-12-11) ✅ · ETSY_LIVE_LOCK boş → ZIP-00 aldı (16:25), bırakıldı.
Mükerrer kontrolü (API): active 52, draft/inactive/expired 0; yeni 8 ürünün SKU'su/başlığı Etsy'de yok.

## Sheet'teki yeni 8 ürün (satır 80–95) — hepsinin Drive klasörü var
| # | Ürün | Tür | Drive | Bu partide |
|---|---|---|---|---|
| 1 | Kırık Taş Dokulu Yüzük | yüzük | 3 foto + video | ✅ Draft |
| 2 | Rüzgar ve Çiçekler Yüzüğü | yüzük | 3 foto + video | ✅ Draft |
| 3 | Memento Mori Skull Bileklik | bileklik | 4 foto, **video yok** | ATLANDI — API bileklik şablonu yok (Q-56) |
| 4 | Kaşifin Mührü Yüzüğü | yüzük | 3 foto + video | ✅ Draft |
| 5 | Kara Lale Bileklik | bileklik | 2 foto + video | ATLANDI — API bileklik şablonu yok (Q-56) |
| 6 | Japon Lotus & Kanji Yüzük | yüzük | 3 foto + video | ✅ Draft |
| 7 | Ejderha Taşlı Yüzük | yüzük | 3 foto + video | → 2. parti (00:00) |
| 8 | Antik Roma Yüzüğü | yüzük | 3 foto + video | → 2. parti (00:00) |

## Taslaklar
| Ürün | SKU | Draft ID | Gümüş TL | Mikro altın TL | Görsel | Video | SEO | Varyant |
|---|---|---|---|---|---|---|---|---|
| Broken Stone Ring | Kırık Taş Dokulu Yüzük-925/-GOLD | [4638565176](https://www.etsy.com/your/shops/me/listing-editor/edit/4638565176) | 21.095,24 | 25.822,67 | 13 | ✅ 10,3 sn | ✅ Statement Rings | 90/90 ✅ |
| Wind and Flowers Ring | Rüzgar ve Çiçekler YüzüğÜ-925/-GOLD | [4638568729](https://www.etsy.com/your/shops/me/listing-editor/edit/4638568729) | 19.407,45 | 23.122,01 | 13 | ✅ 12 sn | ✅ Symbolic Rings | 90/90 ✅ |
| Explorer's Seal Ring | Kaşifin Mührü Yüzüğü-925/-gold | [4638569443](https://www.etsy.com/your/shops/me/listing-editor/edit/4638569443) | 25.485,72 | 31.562,97 | 12 | ✅ 7,4 sn | ✅ Symbolic Rings | 90/90 ✅ |
| Japanese Lotus Ring | Japon Lotus & Kanji Yüzük-925/-gold | [4638567262](https://www.etsy.com/your/shops/me/listing-editor/edit/4638567262) | 19.745,42 | 23.796,92 | 13 | ✅ 12 sn | ✅ Symbolic Rings | 90/90 ✅ |
Fiyat: Sheet Y × 2 × 51,207 (price_match GEÇTİ, H sütunu eşleşmesi). Ölçüler yalnız Sheet (genişlik, ağırlık); site ölçüleri kullanılmadı.

## Görseller (V4, D-022/D-023)
- 01 HERO = ChatGPT AI_MOCKUP, referansla yan yana kontrol: Kırık 1/3 KABUL · Rüzgar v1 RED (çiçekler 5 yapraklı sakura; gerçekte çok yapraklı) → v2 KABUL · Kaşif 1/3 KABUL (final JPG'de yalnız global doygunluk %80) · Lotus 1/3 KABUL.
- 02 web stüdyo · 03 düzenlenmemiş gerçek Drive fotoğrafı · 04–08 web · 13–14 gerçek · 09/11/20 bilgi kartları (Pillow). Açıklamada YZ beyan satırı var.
- Kaşif web görsellerinin çoğu dosya adına göre YZ (gemini/ultra-realistic); sete en fazla 2 tanesi alındı (01 ile toplam AI ≤3). Diğer web görsellerinin kökeni doğrulanmadı (önceki ürünlerle aynı uygulama).
- ZIP-TASK-12 (D-038, Tetik A): rakip ilk 12 kapak (API) — çoğu beyaz/gri zemin, küçük ürün, el çekimi. Bizim kapaklar tematik sahne, ürün ~%75, kare → ≥8/10, değişiklik yapılmadı.

## Notlar / hatalar
- Kaşif geri okumasında başlık "false" çıktı: API başlığı `Explorer&#39;s` diye HTML-escape döndürüyor. `etsy_draft.py` readback karşılaştırması `html.unescape` ile düzeltildi → yeniden okuma all_ok.
- Lotus: site "kanji" diyor, görsellerde görülmedi → ilanda kanji iddiası yok (Q-55).
- Bileklikler: mağazada/araçta bileklik şablonu yok → varyant uydurulmadı (Q-56). 2. parti (00:00) Sheet sırasında bu iki bileklikle karşılaşacak; yalnız 2 yüzük (Ejderha Taşlı, Antik Roma) taslağa uygun.
- Mükerrer Etsy işlemi yok; CAPTCHA/429 yok. Sheet/Drive'a yazılmadı. Etsy sayfası Chrome'da açılmadı (Chrome yalnız ChatGPT).

QC: ZIP-TASK-02 en erken 17:50'de (production_end + 15 dk) başlar.
