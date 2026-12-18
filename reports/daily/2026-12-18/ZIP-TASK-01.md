# ZIP-TASK-01 — Daily Product Production — 2026-12-18
Koşu: 2026-12-18-0600 · Başlangıç 06:13 · Bitiş 06:40 (+03:00) · Durum: PARTIAL (aday yok)

## Ön koşullar
- Python 3.12.8 ✅ · ffmpeg ✅ · Etsy API whoami HTTP 200 (ZipJewelryDesign, 118 aktif) ✅ · ETSY_LIVE_LOCK boş ✅
- Kur: USD/TRY 51.307 (ECB/frankfurter, kaynak tarihi 2026-12-17)

## Üretim
- Hedef 3–4 · Hazırlanan 0 · Etsy Draft 0
- Neden: Sheet son satır 153; 150–153 dışında tüm ürünler sarı, 150–153 (Memento Mori, Kıpçak kolye) zaten Etsy'de → yeni uygun aday YOK. Sahte/telafi ürün üretilmedi.
- Eksik kaynak nedeniyle bekleyen: yok.

## Adım 0 — Yayın tespiti / boyama
- Memento Mori Kolyesi — listing 4642295564 — API state=active ✅
- Kıpçak Kolye — listing 4642306159 — API state=active ✅
- Envanter tam okuma (20/20 varyant her ilanda): Memento 925 = 20.112 TL / gold = 24.170 TL; Kıpçak 925 = 19.436 TL / gold = 22.817 TL. A-041 hedefleriyle (Y×2×51,283) uyumlu; yalnız kuruşlar yuvarlanmış (<1 TL). SKU 'Memento Mori' / 'Kıpçak' (A-041 önerisi '... Kolyesi' / '... Kolye' idi; Samurai kalıntısı yok).
- **Boyanan:** satır 150–153 (A–Z, yalnız arka plan, D-020) → yeniden indirildi, doğrulandı: boyanmamış ürün kalmadı.
- **Taslakta bekleyen (boyanmadı):** yok.
- Not: `sheet_mark_candidates.py` bu iki ürünü yakalamadı (SKU 'Memento Mori' ↔ Sheet adı 'Memento Mori Kolyesi' eşleşmedi); elle API + C sütunu doğrulamasıyla boyandı.

## Görsel satış denetimi (7b)
- Yeni taslak yok. Gece ZIP-TASK-12 15 kapağı taradı (13 kept, 2 Vitruvian skipped — Q-54).

## Hatalar / riskler
- A-041 kolyeleri ZIP-05 yeniden QC'si yapılmadan yayına girdi (Samet elle). Fiyat riski bu koşuda kapanmış görünüyor; yeniden QC (metin/görsel) yapılmadı.
- Git Bash'te `etsy_api.py get /listings/...` `MSYS_NO_PATHCONV=1` olmadan 404 veriyor (bilinen; görev dosyasında yazılı).

## QC
- Yeni taslak olmadığı için `production_end` = null → ZIP-TASK-02 tetiklenmez.
