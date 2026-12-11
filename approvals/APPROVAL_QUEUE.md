# APPROVAL_QUEUE — Samet onayı bekleyen işlemler

Durumlar: BEKLİYOR / ONAYLANDI (tarih, Samet) / REDDEDİLDİ / İPTAL
Onay olmadan uygulanmaz. Onay tek işlem içindir; kalıcı yetki ayrıca DECISIONS'a yazılır.

| ID | Tarih | Departman | Ürün/SKU | İşlem | Gerekçe | Risk | Durum |
|---|---|---|---|---|---|---|---|
| A-001 | 2026-12-10 | ZIP-00 | — | Ajans klasörünü özel GitHub deposuna bağlama | Kalıcılık + ekip senkronu | Düşük | ONAYLANDI (Samet, D-005) — GitHub bağlantısı bekleniyor |
| A-002 | 2026-12-10 | ZIP-06 | 24 canlı ilan (liste: reports/ETSY_ATTRIBUTE_AUDIT_2026-12-10.md) | Attribute düzeltme: Solid gold, 14k, Upcycled, Yellow gold kaldır; kolyelerde Recipient Boys/Unisex kids kaldır (Samet kararı) | Kural 2 + Etsy yanlış materyal beyanı | Orta (canlı düzenleme; başlık/açıklama/foto değişmez, satış 0) | UYGULANDI 2026-12-11 — 25/25 (reports/A-002_PROGRESS_2026-12-11.md) |
| A-003 | 2026-12-11 | ZIP-06 | 5 Draft: 4637860772, 4637865285, 4637866971, 4637866390, 4637867784 | Taslakları yayınla (Active) | ZIP-TASK-01 deneme ürünleri | Orta (canlı yayın; bağımsız QC henüz koşmadı — Samet kararıyla atlandı) | UYGULANDI 2026-12-11 — 5/5 Active (ücret 5×0,20 USD, Samet ayrıca onayladı: "Evet, yayınla") |
| A-004 | 2026-12-11 | ZIP-06/07 | 4637860772, 4637866971, 4637866390, 4637867784 | Yalnız "925 Sterling Silver" fiyat alanı 21.051,35 → 21.050,33 TL | Sheet Y güncel değeri 205,98 (kayıtta eski 205,99 vardı); D-003/D-019 | Düşük (4 canlı fiyat düzenlemesi, −1,02 TL) | UYGULANDI 2026-12-11 — 4/4, Listings fiyat aralığında doğrulandı |
| A-005 | 2026-12-11 | ZIP-03/06 | 4637865285 (Saint Mark Lion Ring) | Yeni kapak görseli (SAINTMARK_01_HERO_v1: gerçek ürün + ChatGPT boş sahne kompoziti) yüklenip 1. sıraya alınır; diğer görseller ve alanlar değişmez | Görsel kalite kapısı; eski kapak geniş web render | Düşük | İPTAL 2026-12-11 — Samet görseli amatör buldu; yükleme kaydedilmeden geri alındı (Discard), canlı ilan değişmedi |
| A-005 | 2026-12-11 | ZIP-05→ZIP-06 | 4637860772, 4637865285, 4637866971, 4637866390, 4637867784 | QC (ZIP-TASK-02) düzeltmeleri: (a) Dragon: Stone source kaldır + açıklamada 'red zircon stone' → 'a red stone' (Q-46 teyidine kadar); (b) 4 taşsız ilanda Stone source=Natural kaldır; (c) 2 kolyede Shape=Cross/Style=Minimalist/Occasion=Anniversary/Holiday=Valentine's Day kaldır; (d) Vestal alıcı ↔ 'for Her' tutarsızlığı + 'ancient art jewelry' etiketi (Samet seçer) | reports/daily/2026-12-11/ZIP-TASK-02.md; Kural 1, LISTING_PROMPT §C | Orta (canlı attribute/metin düzenlemesi, ≤12 düzenleme; satış yok) | BEKLİYOR |
