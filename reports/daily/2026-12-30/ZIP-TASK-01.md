# ZIP-TASK-01 — Daily Product Production · 2026-12-30
- Üretim başlangıç: 06:13 (+03:00) · bitiş: 06:30 · Hedef 3–4 · **Hazırlanan 0 · Etsy taslağı 0** (Sheet'te uygun aday yok)
- Ön koşullar: Python 3.12.8 ✅ · `etsy_api.py whoami` HTTP 200 ✅ (aktif ilan 215) · ETSY_LIVE_LOCK boş ✅ (Etsy yazma işlemi olmadığı için kilit alınmadı) · Kur USD/TRY 51.677 (ECB/frankfurter, kaynak 2026-12-29, alındı 06:13) ✅
- Chrome kullanılmadı. Etsy sayfası açılmadı. Drive'a yazma yok. Sheet'e yalnız D-020 sarı boyama.

## Adım 0 — Yayın tespiti + boyama
- API (salt okuma): Arcus 4650747607, Poseidon 4650435334, Hermes Kanatlı 4650441375, Medusa 4650441259, Zeus 4650441097 → **active** (Samet yayınladı).
- `sheet_mark_candidates.py` → 10 satır (230–239). C sütunu SKU'ları doğrulandı → **Boyanan: Sheet 230–239** (yalnız arka plan, A–Z, Sayfa1). Yeniden indirildi: 230–239 sarı, boyanmamış ürün 0, yeni aday 0 ✅ → registry 5 ürün `SHEET_MARKED`.
- **Taslakta bekleyen (boyanmadı):** yok.
- A-092 kontrolü (salt okuma, envanter): 4 kolyede fiyatlar panelde girilmiş — Poseidon 21.276 / 26.384, Hermes 22.979 / 28.768, Medusa 21.616 / 27.066, Zeus 20.254 / 24.341 TL (925 / Micro Gold; önerinin kuruşsuz hâli) ✅. SKU'lar ürün adı olarak girilmiş (ör. "Poseidon Kolyesi"), -925/-gold eki yok — Keskin Balta kalıntısı giderilmiş ✅.

## Aday seçimi
Sheet son satırı 247, tamamı sarı. `sheet_scan.py`: "Sıradaki boyanmamış ürün: YOK". D-048 dini öncelik: aday yok. → Üretim yapılmadı; telafi için sahte/uydurma ürün YOK.

## 7a / 7b
Bekleyen taslak yok; önceki taslakların çevirileri (10/10) ve TASK-12 kapak denetimi (gece koşusu, 5/5 kept) tamam.

## Hatalar / riskler
- Ürün hattı boş: firma sahibi Sheet'e yeni ürün ekleyene kadar ZIP-TASK-01 üretim yapamaz (1000+ hedefi için darboğaz).
- Hermes Kanatlı Kolye Sheet satır 235 SKU hatası (Q-63) firma sahibinde hâlâ açık.
- Git Bash'te `etsy_api.py get /listings/...` `MSYS_NO_PATHCONV=1` olmadan 404 veriyor (yol dönüşümü) — ilk denemede yaşandı, düzeltildi.
- QC: bugün yeni taslak yok → zip-task-02-qc için iş yok (production_end boş).
