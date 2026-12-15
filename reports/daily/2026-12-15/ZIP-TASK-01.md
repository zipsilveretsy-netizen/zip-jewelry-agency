# ZIP-TASK-01 — Daily Product Production — 2026-12-15 (06:00 koşusu)
Görev: ZIP-TASK-01 (D-028/D-029) · Departman: ZIP-00 → ZIP-02 → ZIP-06
Tarih: 2026-12-15 · Hedef: 3–4 · Hazırlanan: 0 · Etsy Draft: 0
Üretim başlangıç/bitiş: 06:13 / 06:25 (+03:00) · production_end: yok (üretim olmadı → QC tetiklenmez)

Ön koşullar: Python 3.12.8 ✅ · `etsy_api.py whoami` HTTP 200 (ZipJewelryDesign, 74 aktif) ✅ · USD/TRY 51,231 (ECB/frankfurter, 2026-12-14) ✅ · ETSY_LIVE_LOCK boş ✅

## Adım 0 — Yayın tespiti / boyama
- `sheet_scan.py --download` + `sheet_mark_candidates.py`: **boyanacak satır yok** (to_mark boş).
- Boyanmamış görünenler: Hayat Güzeldir (104–105 dünkü ZIP-TASK-14'te boyandı; 107 satırı adı Mısır'ın Sırrı olan yanlış linkli satır → tutarsız görünüyor, Active ürüne ait değil) · Mısır'ın Sırrı 4640077400 = **draft** · Roma Lejyonu 4640079440 = **draft**.
- Boyanan: — · Taslakta bekleyen (boyanmadı): Mısır'ın Sırrı (106–107), Roma Lejyonu (108–109).

## Aday tarama
Sheet "Ürünler" satır 2–123: tüm ürünler sarı (Active) veya Etsy'de taslak. 123. satırdan sonra yeni ürün yok → **uygun aday 0**. Sahte/telafi ürün üretilmedi.

## 7b — TASK-12 (Tetik A)
Yeni taslak yok. Mevcut 2 taslağın (Mısır, Roma Lejyonu) kapakları 2026-12-14 p4'te ChatGPT mockup (D-040) ile kuruldu. ChatGPT indirme engeli (TASK-12 gece raporu) sürdüğü için ek kapak işi yapılmadı.

Tamamlanan işlemler: ön koşul kontrolü, Sheet indirme + boyama kontrolü, 3 taslak/aktif durum okuması (API, salt okuma).
Doğrulanan bilgiler: Hayat Güzeldir kolye 4640063098 Active; Mısır'ın Sırrı ve Roma Lejyonu draft.
Eksik bilgiler: Sheet'te yeni ürün yok.
Hatalar ve riskler: Sheet satır 107 (A linki Hayat Güzeldir, ad Mısır'ın Sırrı) hâlâ düzeltilmedi → tarayıcılar "tutarsız" uyarısı veriyor. A-033 kolyeleri QC bulgusu açıkken Active (analytics raporu KIRMIZI) — bu görevin kapsamı değil.
Onay bekleyen işlemler: yok (yeni).
Sonraki adım: yarın 06:00 koşusu; firma sahibi Sheet'e yeni ürün eklerse işlenir.
Senden bekleyen:
1. Mısır'ın Sırrı (4640077400) ve Roma Lejyonu (4640079440) taslaklarını kontrol edip aktif etmek.
2. Firma sahibinden yeni ürün satırları (Sheet 124+) — üretim hattı boşta.
3. Sheet satır 107 link düzeltmesi (firma sahibi).
