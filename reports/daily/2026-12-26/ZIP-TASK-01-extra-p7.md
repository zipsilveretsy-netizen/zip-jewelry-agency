# ZIP-TASK-01 ek üretim p7 — 2026-12-26 (Samet: "yeni ürünler girdiyse onları girmeye başla direkt hepsini")

Görev: Sheet satır 210–229'daki 10 yeni ürünü Etsy'ye taslak olarak eklemek (+ D-053 10 dil)
Departman: ZIP-00 → 02 → 03 → 04 → 07 → 06

## Tamamlanan işlemler
| Ürün (Sheet satırı) | Taslak ID | Gümüş TL | Mikro altın TL | Görsel | Video | 01 AI kapak |
|---|---|---|---|---|---|---|
| Medusa Efsanesi Yüzük (210–211) | 4648991030 | 24.661,55 | 33.167,95 | 15+ambalaj | gerçek 9,7 sn | KABUL 1. deneme |
| Keskin Balta Kolye (212–213) | 4648975286 (Samet kopyası) | 19.897,47* | 23.640,82* | 15+ambalaj | gerçek 9,3 sn | KABUL 2. deneme (v1 Kiril yazıyı silmişti → RED) |
| Tutsak Kolye (214–215) | 4648975166 (Samet kopyası) | 20.918,20* | 25.682,28* | 10+ambalaj | gerçek 7,4 sn | KABUL 1. deneme |
| Venus ve Apollo Yüzüğü (216–217) | 4649002249 | 20.238,06 | 23.640,82 | 15+ambalaj | PHOTO_MOTION 12 sn | KABUL 1. deneme |
| Kara Krater Yüzük (218–219) | 4648997710 | 20.918,20 | 25.682,28 | 12+ambalaj | PHOTO_MOTION 12 sn | KABUL 1. deneme |
| Kırık Taht Yüzük (220–221) | 4649008715 | 20.238,06 | 23.640,82 | 11+ambalaj | gerçek 9,9 sn | KABUL 1. deneme |
| Viking Mühür Yüzüğü (222–223) | 4649012073 | 19.897,47 | 23.640,82 | 8+ambalaj | PHOTO_MOTION 9 sn | KABUL 2. deneme (v1 yanlış ürün → RED) |
| Joker Mühür Yüzük (224–225) | 4649015501 | 21.938,92 | 27.723,73 | 11+ambalaj | PHOTO_MOTION 12 sn | KABUL 1. deneme |
| Ejderha Derisi Yüzük (226–227) | 4649019041 | 20.238,06 | 23.640,82 | 13+ambalaj | gerçek 12 sn | KABUL 1. deneme |
| Ejderha Pulu Yüzük (228–229) | 4649014522 | 20.238,06 | 23.640,82 | 13+ambalaj | PHOTO_MOTION 9 sn | KABUL 2. deneme (v1 orta pul sırtı yok → RED) |

\* Kolye fiyatları API ile yazılamıyor (Q-53, 3 varyasyon → 409): Samet elle girer. SKU'lar: Keskin Balta Kolye-925 / Keskin Balta Kolye-gold; Tutsak Kolye-925 / Tutsak Kolye-gold.

- 8 yüzük: `etsy_draft.py` ile API taslağı, geri okuma 8/8 TAMAM (state=draft, başlık, 13 etiket, bölüm, görsel sırası, video, 90 varyant, fiyatlar).
- 2 kolye: Samet'in kopyaları `etsy_draft.py --into` ile dolduruldu (metin, etiket, bölüm, görseller, video TAMAM; fiyat hariç).
- Fiyat: D-003 + D-019, Y × 2 × 51,604 (ECB 2026-12-24), price_match 10/10 GEÇTİ. Metin: listing_validator 10/10 GEÇTİ. Ölçüler yalnız Sheet'ten.
- Görsel: 01 ChatGPT AI kapak (D-040) referansla yan yana kontrol 10/10 KABUL; 03 düzenlenmemiş gerçek foto; son görsel ambalaj (D-041).
- 10 dil (D-053): 10 ilanın çevirileri hazırlandı, dry-run 10/10 geçti, sırayla yükleniyor (log: logs/runs/ZIP-TASK-16.jsonl).

## Doğrulanan bilgiler
- Mükerrer yok: Medusa Efsanesi ≠ mevcut Medusa mühür; Viking Mühür (Valknut) ≠ Viking Kurukafa; Ejderha Derisi ≠ Ejderha Pulu.
- Drive'da 10 ürünün klasörü ve gerçek fotoları var. Videosu olmayan 5 yüzükte (Venus-Apollo, Kara Krater, Viking, Joker, Ejderha Pulu) gerçek fotolardan PHOTO_MOTION video (V4 §2, piksel değişmez).
- Boyama kontrolü: aday 0 (taslaklar boyanmaz).

## Hatalar ve riskler / notlar
- Keskin Balta: bıçak kenarlarında Kiril harfli yazı var ("СЛАВА БОГАМ … ПРЕДКАМ НАШИМ" görünüyor); ilanda "Cyrillic-letter inscription" denildi, anlamı yazılmadı.
- Kara Krater (2) ve Kırık Taht (3) küçük siyah taşlı; taş türü kaynakta yok → yalnız "small black stones".
- Venus-Apollo: gümüş varyantta portreler altın renkli (site "gold reliefs"); ilanda "micro gold plated portrait reliefs" (Pegasus/Poseidon ile aynı kalıp).
- Joker: film/çizgi roman karakterine atıf ve site alıntısı ilana alınmadı (marka/IP riski); oyun kartı jokeri olarak anlatıldı.
- Tutsak: arka yüzünde "ZIP 925" damgası gösteren AI site görseli setten çıkarıldı (gerçek fotoda doğrulanamadı).
- Medusa: site "~30 mm / ~28 gr" diyor, Sheet 35 mm / 21 g → ilanda Sheet.
- `etsy_draft.py --into ... --dry-run` bayrağı yok sayıyor (gerçek yazdı) — Keskin Balta kopyası istenen şekilde dolduruldu ama araç hatası not edildi.
- 429 / CAPTCHA yok. Sheet/Drive'a yazma yok. Publish yok.

Senden bekleyen:
1. 2 kolye kopyasına fiyat ve SKU gir (yukarıdaki değerler), sonra 10 taslağı kontrol edip yayınla.
2. Kara Krater ve Kırık Taht'taki siyah taşın türü (zirkon mu?) — bilinirse ilana eklerim.
