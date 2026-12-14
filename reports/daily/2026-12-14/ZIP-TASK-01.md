# ZIP-TASK-01 — Daily Product Production · 2026-12-14 (06:00 koşusu)

- Tarih: 2026-12-14 · Koşu: 2026-12-14-0600 · Başlangıç 06:13 · Bitiş 06:17 (+03:00)
- Hedef: 3–4 · Hazırlanan: 0 · Etsy Draft: 0 · production_end: yok (QC tetiklenmez)

## Ön koşullar
| Kontrol | Sonuç |
|---|---|
| Python 3.12.8 | ✅ |
| ffmpeg | ✅ |
| Etsy API whoami | ✅ HTTP 200 (ZipJewelryDesign, 64 aktif ilan) |
| fx_rate.py | ✅ USD/TRY 51.207 (ECB, kaynak 2026-12-11) |
| ETSY_LIVE_LOCK | ✅ boş |

## Adım 0 — Yayın tespiti + D-020 boyama
API (salt okuma, 3 GET) ile taslak durumları:
| Ürün | Listing ID | State | Sheet satırları | Sonuç |
|---|---|---|---|---|
| Memento Mori Skull Bileklik | 4639269328 | active | 84–85 | Boyandı ✅ |
| Pençelerin Gücü Yüzük | 4639272073 | active | 96–97 | Boyandı ✅ (bkz. risk) |
| Akrep Yüzük | 4639270801 | active | 98–99 | Boyandı ✅ |

- Boyanan: yukarıdaki 3 ürün (6 satır, A–Z, yalnız arka plan rengi; C sütununda SKU önceden doğrulandı, boyama sonrası yeniden okundu: 83–99 sarı, 100 beyaz).
- Taslakta bekleyen (boyanmadı): yok.
- Registry: 3 ürün → PUBLISHED_VERIFIED → SHEET_MARKED.

## Aday taraması (Sheet satır 100–107; 107 sonrası boş)
| Satır | Ürün | Durum |
|---|---|---|
| 100–101 | Maça Ası Oymalı Mühür Yüzük | WAITING_SOURCE — Y (fiyat) iki satırda boş |
| 102–103 | Hayatın Kökü Yüzük | WAITING_SOURCE — Y iki satırda boş |
| 104–105 | Hayat Güzeldir Antik Sikke Kolye | WAITING_SOURCE — 925 satırında Y boş |
| 106–107 | Mısır'ın Sırrı Yüzük | WAITING_SOURCE — 925 satırında Y boş; 107 URL'si Hayat Güzeldir'i gösteriyor, altın satırında altın maliyeti 0 |

Uygun aday yok → üretim yapılmadı, sahte/telafi ürün yok. Firma sahibinin Sheet'te fiyat hesaplamasını tamamlaması gerekiyor.

## Hatalar ve riskler
- Pençelerin Gücü Yüzük: ZIP-TASK-02 QC'de KRİTİK FAIL (K13 — AI kapakta tırnaklar gerçek üründen farklı, T-0008 / A-022) kayıtlıydı; ilan Samet tarafından yayınlanmış. Kapak sadakat sorunu canlı ilanda duruyor olabilir → A-022'nin durumunu Samet teyit etmeli.
- Q-57 (satır 100–107 Y eksik; Mısır'ın Sırrı satır 107 URL/maliyet tutarsızlığı) firma sahibine iletilmeli.
