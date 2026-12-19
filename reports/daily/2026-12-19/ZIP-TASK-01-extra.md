# ZIP-TASK-01 — Ek üretim — 2026-12-19 (Samet: "yeni ürünler gelmiş onlara başla girmeye")
Görev: ZIP-TASK-01 ek koşu · Departman: ZIP-00 → 02 → 03 → 04 → 07 → 06
Sheet: 154–181 (14 boyanmamış satır grubu) · Hazırlanan: 12/13 · Etsy Draft: 8 yüzük · Kolye yerel paket: 4 (kopya ID bekliyor) · Bekleyen: 1 (Şövalye Yemini, kaynak yok) · Atlanan: 1 (Sezar, zaten aktif) · Publish YOK

## Ön koşullar
Python 3.12.8 ✅ · ffmpeg n8.1.4 ✅ · `etsy_api.py whoami` HTTP 200 (131 aktif, 0 taslak) ✅ · USD/TRY 51,417 (ECB 2026-12-18; alındı 2026-12-19 23:04) ✅ · ETSY_LIVE_LOCK boştu → ZIP-00 aldı, bırakıldı.
Öncelik (D-048): Musa'nın Bakışı (dini tema, Michelangelo'nun Musa'sı) ilk sırada alındı; diğerleri Sheet sırasıyla.

## Etsy Draft (API, D-030) — geri okuma 8/8 TAMAM
| Ürün | SKU | Draft ID | Gümüş TL | Mikro altın TL | Görsel* | Video | Bölüm |
|---|---|---|---|---|---|---|---|
| Moses Gaze Ring (Musa'nın Bakışı) | Musa’nın Bakışı Yüzüğü | 4644350431 | 20.164,72 | 24.232,83 | 14 | ✅ 10,5 sn | Religious Rings |
| School of Athens Ring (Atina Okulu) | Atina Okulu Yüzük | 4644344320 | 20.504,07 | 24.911,54 | 18 | ✅ 12 sn | Historical Rings |
| Pegasus Signet Ring | Pegasus Yüzük | 4644344918 | 22.538,13 | 26.606,24 | 15 | ✅ 11,9 sn | Mythology Rings |
| Leonidas Ring | Leonidas Yüzüğü | 4644345728 | 21.181,75 | 25.928,56 | 15 | ✅ 12 sn | Historical Rings |
| Poseidon Ring | Poseidon Yüzük | 4644346264 | 34.743,50 | 44.914,81 | 16 | ✅ 11,5 sn | Mythology Rings |
| Song of Leaves Ring (Yaprakların Şarkısı) | Yaprakların Şarkısı Yüzük | 4644346858 | 19.486,01 | 22.877,48 | 15 | ✅ 10,6 sn | Statement Rings |
| Honeycomb Bee Ring (Bal Peteği Arı) | Bal Peteği Arı Yüzük | 4644353939 | 19.486,01 | 22.877,48 | 14 | ✅ 10,8 sn | Animal Rings |
| Two Stone Pinky Ring (Soprano) | Soprano Yüzüğü | 4644354421 | 19.147,69 | 22.198,78 | 13 | ✅ 12 sn | Statement Rings |
*Ambalaj (son, D-041) dahil. Fiyat: Sheet Y × 2 × 51,417 (price_match 12/12 GEÇTİ). Varyant 90/90 şablondan, yalnız fiyat. listing_validator 12/12 GEÇTİ. Mükerrer (API active/draft/inactive başlık + SKU): yok.

## Kolyeler — yerel paket TAM (Q-53, API 3 varyasyon → 409)
| Ürün | Gümüş TL | Mikro altın TL | SKU | Görsel | Video | dry-run |
|---|---|---|---|---|---|---|
| Bullet Skull Necklace (`mermi-kurukafa-erkek-gumus-kolye`) | 19.486,01 | 22.877,48 | Mermi Kurukafa Kolye | 15+ambalaj | ✅ 9,9 sn | HATA yok |
| Poseidon Coin Necklace (`poseidon-madalyon-altin-kaplama-kolye`) | 20.164,72 | 24.232,83 | Poseidon Madalyon Kolye | 12+ambalaj | ✅ 11,7 sn | HATA yok |
| Free Bird Necklace (`kus-figurlu-kadin-gumus-kolye`) | 22.877,48 | 29.319,00 | Özgür Kuş Kolye | 12+ambalaj | ✅ 10 sn | HATA yok |
| Medieval Sword Necklace (`ortacag-kilic-erkek-gumus-kolye-ucu`) | 19.147,69 | 22.538,13 | Ortaçağ Kılıç Kolye | 14+ambalaj | ✅ 11,9 sn | HATA yok |
Kolye yüksekliği Sheet cm sütununda 'mm' yazılı (25/23/33/50 mm) → mm kullanıldı. Samet 4 kopya ID'si verince `etsy_draft.py --into <ID> <slug>`; fiyat + SKU panelden.

## Görseller (V4, D-022/D-040/D-041)
- 12/12 kapak ChatGPT web AI_MOCKUP (3 referans, referansla yan yana kontrol). 11 ilk denemede KABUL; **Leonidas v1 RED** (savaşçı kalkanına Λ eklenmişti — referansta yok) → v2 KABUL 2/3. Pegasus yazısı "LEG • III / AVGVSTA" zoom ile birebir.
- 02 web stüdyo · 03 düzenlenmemiş gerçek Drive fotoğrafı · 04–08 web · 13+ gerçek · Pillow kartları · son ambalaj.
- **Bal Peteği:** Drive'da foto yok, yalnız 2 gerçek video (gümüş + altın). 03/13+ = videodan alınmış düzenlenmemiş kareler (FRAME_IMG_3937/3942). Site görselleri büyük olasılıkla YZ (eller, karışık renkler). Kapakta arı, gerçek karelere göre hafif büyük (site görseline yakın).
- Leonidas site görselleri "gemini-generated / ultra-realistic" adlı (YZ olabilir) → 02/04–08'de sitedeki haliyle; ≥1 gerçek foto (03 + 13+) var.

## Atlananlar / bekleyenler
- **Şövalye Yemini Yüzük (166–167):** Drive klasörü (1ckNpfMT…) boş (2 kez kontrol) → WAITING_SOURCE. Foto + video gelince girilir.
- **Roma İmparatorluğu Sezar Yüzük (156–157):** Etsy'de zaten aktif (4623348780 gümüş, 4640779432 altın) → atlandı; satırlar sarıya boyandı.

## Sheet / veri notları (Sheet'e yazılmadı)
- Site ↔ Sheet ağırlık farkları (Sheet kullanıldı): Musa site ~17 g ↔ 10 g · Atina site 17 g ↔ 11 g · Leonidas site ~8 g ↔ 12 g · Poseidon yüzük site ~20 g ↔ 27 g · Mermi site 5 g ↔ 8 g · Soprano 7 g (eş).
- Kolye satırları 170–177: yükseklik cm sütununda 'mm'.
- Sezar 156–157, 43–44'ün tekrarı (ağırlık 11 g ↔ 10 g).
- **Pegasus / Poseidon yüzük iki renkli:** fotoğraflarda yaldız/altın kaplama detay var; Poseidon'un bir stüdyo görselinde taç tamamen gümüş. 925 Sterling Silver varyantının iki renkli mi tek renk mi teslim edildiği teyit edilmeli (ilanda "as pictured / photos" olarak yazıldı).
- **Soprano:** site metni HBO dizisi karakterine dayanıyor → ilanda karakter/dizi adı KULLANILMADI (Etsy fikri mülkiyet riski); "Two Stone Pinky Ring". Taş türü kaynakta yok → "clear stone / red stone".
- Yaprakların Şarkısı: kırmızı taş site metninde yok, fotoğraflarda var → "red stone (type not specified)".
- Poseidon Madalyon site metni "24 ayar altın kaplama" diyor; ilanda Micro Gold Plated varyant adı kullanıldı.

## Boyama
Boyanan: 156, 157 (Sezar, API active). Yeniden indirildi: to_mark boş ✅. Taslakta bekleyen (boyanmadı): bugünkü 8 yüzük.

## Notlar
CAPTCHA / 429 / unusual activity yok. Etsy sayfası Chrome'da açılmadı (yalnız ChatGPT). Drive'a yazma yok. Publish yok.

Senden bekleyen:
1. 4 kolye için panelde kopya ID'si (sırayla: Mermi Kurukafa, Poseidon Madalyon, Özgür Kuş, Ortaçağ Kılıç).
2. Pegasus ve Poseidon yüzüğün 925 varyantı iki renkli mi (yaldızlı detay) yoksa tamamen gümüş mü?
3. Şövalye Yemini için Drive'a foto + video yüklenmesi.
4. 8 yüzük taslağını kontrol edip yayınla.
