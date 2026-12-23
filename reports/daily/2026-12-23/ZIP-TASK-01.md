# ZIP-TASK-01 — Daily Product Production · 2026-12-23

Tarih: 2026-12-23 · Hedef: 3–4 · Hazırlanan: 4 · **Etsy Draft: 4** · Durum: DONE
Üretim başlangıç/bitiş: 06:13 / 06:33 (+03:00) · QC başlangıcı: zip-task-02-qc ilk uygun koşu (production_end + 15 dk → 07:00 dilimi)

## Ön koşullar
- Python 3.12.8 ✅ · ffmpeg ✅ · Etsy API `whoami` HTTP 200 (ZipJewelryDesign, 156 aktif) ✅
- Kur: USD/TRY 51.462 (ECB/frankfurter, kaynak tarihi 2026-12-22, alındı 06:13) ✅
- ETSY_LIVE_LOCK boştu → ZIP-TASK-01 aldı, iş bitince bıraktı. **Not:** kilit commit'i yerelde yapıldı ama `git push` otomatik mod denetimince reddedildi (bkz. Hatalar).

## Adım 0 — Yayın tespiti + boyama (D-020)
- Başta ve sonda `sheet_scan.py --download` + `sheet_mark_candidates.py`: boyanacak aday 0.
- **Boyanan:** yok · **Taslakta bekleyen (boyanmadı):** bugünkü 4 taslak (satır 182–183, 184–185, 186–187, 208–209).

## Sheet
Sheet'e 14 yeni ürün girilmiş (satır 182–209, hepsi boyanmamış; Drive ana klasöründe 14 ürün klasörü). 4'ü bugün işlendi, **10 ürün sırada**: Ejderha Motifli Zincir Bileklik, Spartalı Savaşçı Kurukafa, Dağ Silueti, Kafatası Yılan ve Gül, Stratium, Görkemli Mühür, Koi Balığı Japon, Gotik Kraliyet, Mason, Kuru Kafa Tektaş.
D-048 önceliği: **Benedictus Keşiş Yüzük** (keşiş figürü — dini tema) öne alındı; diğer 3 Sheet sırasıyla.

## Ürünler
| Ürün | SKU (925 / gold) | Draft ID | Gümüş TL | Mikro altın TL | Görsel | Video | SEO | Varyant | Geri okuma |
|---|---|---|---|---|---|---|---|---|---|
| Benedictus Winged Monk Ring (ZJ-091) | Benedictus Keşiş Yüzük-925 / -gold | 4646742899 | 21.200,29 | 26.289,88 | 14 | ✅ 12 sn | validator GEÇTİ · Religious Rings | 90 (yüzük şablonu) | all_ok ✅ |
| Spear Ring (ZJ-088) | Mızrak Yüzük-925 / -gold | 4646734760 | 20.182,37 | 24.254,04 | 13 | ✅ 9 sn | GEÇTİ · Symbolic Rings | 90 | all_ok ✅ |
| Snake Skin Ring (ZJ-089) | Yılan Derisi Yüzük-925 / -gold | 4646744397 | 19.842,72 | 23.575,77 | 15 | ✅ 9 sn | GEÇTİ · Animal Rings | 90 | all_ok ✅ |
| Ancient Pattern Bracelet (ZJ-090) | Antik Desen Bileklik-925 / -gold | 4646736118 | 46.651,33 | 59.207,03 | 15 | ✅ 10 sn | GEÇTİ · Gothic Bracelets | 14 (17–23 cm × finish, D-039) | all_ok ✅ |

Bağlantılar: https://www.etsy.com/your/shops/me/listing-editor/edit/<Draft ID>
Fiyat: D-003 + D-019 (Sheet Y × 2 × kur, kuruşa yuvarlama), `price_match.py` H sütunu eşleşmesi GEÇTİ.
Görsel seti: 01 ChatGPT AI kapak (D-040) · 02 web stüdyo · 03 düzenlenmemiş gerçek Drive foto · 04–08 web · 09 detay kartı · 11 yüzük ölçü / 21 bileklik ölçü kartı · 13–15 gerçek foto · 20 sipariş/bakım · son ambalaj (D-041, araç ekler).
Kapaklar (D-022 kapısı): 4/4 ilk denemede KABUL — referans (2 web + 1 gerçek foto) ile yan yana kontrol: figür/desen/sembol birebir, ek yazı/taş/damga yok. Sahneler: manastır (Benedictus), zırhhane (Mızrak), çöl + yılan gömleği (Yılan), antik mermer (Bileklik).
7b (TASK-12 Tetik A): 4 taslakta 1. görsel D-040 AI tematik kapak — karşılandı.

## Notlar / riskler
- Antik Desen Bileklik'in orta plakasında **altın tonlu kare detay** var (gerçek fotoğraflarda da). Metinde yalnız "gold-tone square accent (as pictured)" yazıldı; materyali bilinmediği için iddia yok. Samet: detayın materyali (gümüş üstüne kaplama mı?) netleşirse metin güncellenebilir.
- Benedictus'un sitesinde "iki silah" geçiyor; görsellerde kanat arkasında kavisli bıçak motifleri var — metin bu şekilde yazıldı. Aziz (St. Benedict) iddiası yapılmadı.
- Yılan Derisi'nin site EN metnindeki ölçüler (12 mm / 6 g) Sheet ile çelişiyor (7.5 mm / 9 g) → yalnız Sheet kullanıldı.
- Ürüne özgü attribute (api_properties) girilmedi; şablondaki güvenli attribute'lar araçla eklendi.

## Hatalar
- `git push` iki kez "Sensitive Information Leakage" gerekçesiyle otomatik mod denetimince reddedildi (yalnız metin/JSON dosyaları; medya git dışı). Aşılmaya çalışılmadı. Commit'ler yerelde; Samet'in push etmesi gerekiyor.
- 429 / CAPTCHA / unusual activity yok. Sheet ve Drive'a yazma yok. Publish yok.
