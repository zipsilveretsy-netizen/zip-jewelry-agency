KIRMIZI: Bugünkü üretim koşusu Etsy Draft aşamasına geçemedi — fiyat birimi kararı (Q-36) ve Python (Q-42) eksik.

# ZIP-TASK-01 — 2026-12-11 (manuel ilk koşu, D-018)
- Hedef: 7 · Hazırlanan (Draft): 0 · Etsy Draft sayısı: 0
- Başlangıç: 2026-12-11 16:4x · Bitiş: aynı gün (BLOCKED) · QC: tetiklenmedi (draft yok)

## Adım 1–5: aday tespiti ✅ (Google Sheets bağlayıcısı, salt okuma, A sütunu dolgu rengi)
Sarı olmayan ürünler (her biri 2 varyant satırı) — tam 7:
| # | Ürün (web slug) | Etsy mükerrer |
|---|---|---|
| 1 | valkyrie-yuzuk | YOK (2026-12-10 tüm durumlarda arandı) |
| 2 | saintmark-aslani-yuzugu | Aranmadı (bugünkü Etsy sayfa bütçesi doldu) |
| 3 | ejderhasi-gumus-yuzuk | Aranmadı |
| 4 | mucizevi-madalyon | Aranmadı |
| 5 | ortulu-vestal-kolye | Aranmadı |
| 6 | vitruvius-kolye | Aranmadı |
| 7 | muhur-kolye | Aranmadı |
Drive ham klasörleri 7'sinde de var (DATA_SOURCES, 2026-12-10).

## Engeller
1. **Q-36** — Etsy mağaza para birimi TL, D-003 fiyat kuralı Sheet Y (USD) × 2. Onaylı Etsy fiyatı hesaplanamaz → fiyat girilemez → draft oluşturulmaz.
2. **Q-42** — Bu PC'de Python yok: sheet_scan.py, price_match.py, listing_validator.py ve görsel betikleri (V4, bilgi kartı, video) çalışmıyor.
3. Bugünkü Etsy oturumu A-002 düzeltmesinde ~53 sayfa kullandı (≤60) → bugün Etsy'de taslak açılamaz.
4. Pipeline hiç uçtan uca denenmedi (D-013); ilk gerçek koşu deneme niteliğinde olacak.

## Sonraki adım
Q-36 ve Q-42 çözülünce yarın 06:00 koşusu bu 7 ürünle başlar (önce Etsy mükerrer araması).
