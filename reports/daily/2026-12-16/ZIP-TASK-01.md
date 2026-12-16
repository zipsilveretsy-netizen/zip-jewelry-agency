KIRMIZI: 2 canlı kolyede altın varyant fiyatı yanlış — Ouroboros 4640975647 (22.464 TL, olması gereken 24.830,63) ve Hayat Güzeldir 4640063098 (25.747 TL, olması gereken 25.147,76). A-040.

# ZIP-TASK-01 — 2026-12-16 (06:00 koşusu)
- Tarih: 2026-12-16 · Hedef: 3–4 Draft · Hazırlanan: 0 · Etsy Draft: 0
- Üretim: başlangıç 06:12 · bitiş 06:50 (yeni ürün yok)
- Ön koşullar: Python 3.12.8 ✅ · ffmpeg ✅ · Etsy API whoami HTTP 200 (88 aktif ilan) ✅ · kur USD/TRY 51,25 (ECB/frankfurter, 2026-12-15) ✅ · ETSY_LIVE_LOCK boş ✅
- Neden üretim yok: Sheet "Ürünler" son ürün satırı 137; 124–137 arası ürünlerin hepsi dün taslak olarak açıldı. Yeni (sarı olmayan, taslağı olmayan) aday yok. Mısır'ın Sırrı (106/107) Q-57 nedeniyle veri eksik, Roma Lejyonu (108–109) taslakta.

## Adım 0 — Yayın tespiti + boyama (D-020)
API ile 19 taslağın durumu okundu: 17 Active, 2 Draft.
- **Boyanan (bugün, satır 124–137, yalnız arka plan rengi A–Z):** Mistik Bahçe (124–125), Maça Ası Mühür (126–127), Kuru Kafa & Güller (128–129), Barok Desenli (130–131), Viking Kurukafa (132–133), Samurai Moon Kolye (134–135), Ouroboros Ejderha Kolye (136–137). Yeniden indirilip doğrulandı (FFFFFF00).
- Zaten sarı (kayıt güncellendi → SHEET_MARKED): Maça Ası Oymalı, Hayatın Kökü, Hayat Güzeldir, Defne Çelengi, Son Akşam Yemeği II, Fırtına Çiçeği, İsyanın Kanatları, Spartan, Lonca Bileklik, Kuru Kafa Zırhlı.
- **Taslakta bekleyen (boyanmadı):** Mısır'ın Sırrı 4640077400, Roma Lejyonu Kafatası 4640079440.
- Not: `sheet_mark_candidates.py` Samurai/Ouroboros'u yakalamadı (Etsy SKU "Samurai Moon"/"Ouroboros" ≠ Sheet adı); ürün URL + başlık + Active durumu ile elle doğrulandı.

## Kolye fiyat teyidi (A-033 / A-039, API envanter okuması)
| İlan | 925 (Etsy / beklenen) | Gold (Etsy / beklenen) | Sonuç |
|---|---|---|---|
| Samurai Moon 4640966272 | 19.085 / 19.085,50 | 22.464 / 22.464,93 | ✅ |
| Ouroboros 4640975647 | 20.437 / 20.437,48 | **22.464 / 24.830,63** | ❌ −2.366,63 TL |
| Hayat Güzeldir 4640063098 | 20.758 / 20.758,29 | **25.747 / 25.147,76** | ❌ +599,24 TL |
| Spartan 4640069541 | 20.758 / 20.758,29 | 25.147 / 25.147,76 | ✅ |
| Kuru Kafa Zırhlı 4640069413 | 19.745 / 19.745,42 | 23.796 / 23.796,92 | ✅ |
Canlı ilana dokunulmadı (D-021/D-028). Düzeltme → A-040.

## TASK-12 (7b)
Bugün yeni taslak yok. Mısır'ın Sırrı ve Roma Lejyonu taslakları için AI kapak bu koşuda yapılmadı (gece TASK-12 kapsamına bırakıldı).

## Hatalar
- Ouroboros ve Hayat Güzeldir altın fiyatı (yukarıda). 429/CAPTCHA yok. Etsy sayfası Chrome'da açılmadı; yalnız API GET.
- QC başlangıç: yok (production_end = null; yeni taslak yok).
