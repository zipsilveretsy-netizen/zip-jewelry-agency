# ZIP-TASK-01 — Daily Product Production — 2026-12-25

- **Tarih:** 2026-12-25 · **Hedef:** 3–4 Draft · **Hazırlanan:** 0 · **Etsy Draft:** 0
- **Üretim:** 06:13–06:22 (+03:00) · production_end: yok (taslak üretilmedi → QC tetiklenmez)

## Ön koşullar
| Kontrol | Sonuç |
|---|---|
| Python 3.12.8 | ✅ |
| Etsy API `whoami` | ✅ HTTP 200 (aktif ilan 181) |
| Kur (fx_rate.py) | ✅ 51.604 USD/TRY (ECB/frankfurter, 2026-12-24) |
| ETSY_LIVE_LOCK | ✅ boş |

## Adım 0 — Yayın tespiti / boyama
- **Boyanan:** Spartalı Savaşçı Kurukafa Yüzük — listing 4647046504, API `state=active`; Sheet satır 190–191 (C sütunu SKU `…-925` / `…-gold` doğrulandı) yalnız arka plan sarı (D-020), yeniden indirilip doğrulandı. Registry → `SHEET_MARKED`.
- **Taslakta bekleyen (boyanmadı):** yok.
- `sheet_mark_candidates.py` son kontrol: 0 aday.

## Aday tarama
- Sheet son satır 209; **boyanmamış ürün kalmadı** (`sheet_scan.py`: "Sıradaki boyanmamış ürün: YOK").
- D-048 dini öncelik: uygulanacak aday yok.
- Eksik kaynak nedeniyle bekleyen: yok.

## Notlar / riskler
- 2. gün üst üste üretim yok: firma sahibinin Sheet'e yeni ürün girmesi gerekiyor.
- `TASK_QUEUE.json`'da 2026-12-10 dönemine ait 12 açık eski kayıt (T-0001…T-0012: IN_PROGRESS/ON_HOLD/READY/REVISION) duruyor; ilgili ürünler Etsy'de. Temizlik Samet onayıyla (dokunulmadı).
- Bilinen Sheet veri uyarısı: bazı kolye satırlarında cm sütununda 'mm' değeri (yalnız uyarı, yayınlanmış ürünler).
- `sheet_scan.py` argümansız çalışınca IndexError veriyor (yalnız `--download` ya da dosya yolu ile çalışıyor).
