# ZIP-TASK-12 — Gece kapak taraması (Tetik B) — 2026-12-30
Görev: ZIP-TASK-12 gece koşusu (D-038, D-043) + A-090 kapak testi yüklemesi (D-057) · Departman: ZIP-03 + ZIP-01
Kuyruk: 215 aktif ilan (API), 210 kayıtlı → **5 yeni kayıtsız** + 2 pending_upload (A-090) = 7 ilan (15 sınırının altında).
Etsy kilidi: ZIP-TASK-12 aldı (push) → bıraktı. Etsy Chrome'da açılmadı (D-028); yalnız resmi API. ChatGPT bu gece gerekmedi (yeni kapak üretimi yok).

| # | İlan · listing id | Eski puan | Rakip özeti | Karar | Yeni image id | Deneme | Yükleme öncesi görsel listesi (sayı · kapak id) |
|---|---|---|---|---|---|---|---|
| 1 | Arcus Cuff Bracelet · 4650747607 | 9 | beyaz/koyu stüdyo, bilekte; farklı desenler | kept | — | 0 | 9 · 9166823239 |
| 2 | Poseidon Necklace · 4650435334 | 9 | trident + coin madalyon, düz stüdyo | kept | — | 0 | 11 · 9166828861 |
| 3 | Hermes Necklace · 4650441375 | 9 | coin/caduceus; Hermès marka karışıyor | kept | — | 0 | 9 · 9166834789 |
| 4 | Medusa Necklace · 4650441259 | 9 | beyaz/gri stüdyo, coin, boyunda küçük | kept | — | 0 | 10 · 9166840555 |
| 5 | Zeus Necklace · 4650441097 | 9 | coin madalyon, koyu taş stüdyo | kept | — | 0 | 10 · 9166846211 |
| 6 | **Saint Michael Necklace · 4620815387** (A-090) | 7 | (29.12) rakipler pendant'ı yakın/önden gösteriyor | **replaced** | **9172259101** | 1 (29.12 KABUL) | 14 · 8887280450 |
| 7 | **Gold Plated Saint Michael Necklace · 4631541242** (A-090) | 7 | aynı | **replaced** | **9124456658** | 2 (29.12 1 RED, 2 KABUL) | 15 · 9053850236 |

**Kept (5):** hepsi D-040 AI tematik sahne kapağı (katedral / dalgalı kaya / Yunan sütunları / tapınak + mum / fırtınalı dağ), kare 2000×2000, ürün kadrajın ~%80–85'i. Gerçek fotolarla yan yana: Arcus haç + zambak deseni ve tırtıllı kenar; Poseidon tacı; Hermes kanatlı miğfer + güneş yüzü; Medusa yılan saçları + alt halka; Zeus saç/sakal — uyumlu, ekleme yok. Hepsi gümüş ilan, kapak gümüş (doğru materyal).

**A-090 yüklemesi (adım 6, D-043):**
- 4620815387: a) liste yedeklendi (`backups/cover-audit/4620815387_2026-12-30_before.json`) · b) POST rank=1 → 201, id 9172259101 · c) yeni kapak 1. değildi → eski kapak 8887280450 rank=2 → 201 · d) geri okuma: 1. = 9172259101, 14 eski görselin hepsi var, toplam 15, state=active.
- 4631541242: a) yedek (`…/4631541242_2026-12-30_before.json`) · b) 201, id 9124456658 · c) eski kapak 9053850236 rank=2 → 201 · d) 1. = 9124456658, 15 eski görselin hepsi var, toplam 16, state=active.
- Yükleme öncesi listeler (id·rank):
  - 4620815387: 8887280450·1, 8887280498·2, 8887280510·3, 8935058727·4, 8935058741·5, 8887280460·6, 8935058735·7, 8935058671·8, 8935058707·9, 8935058685·10, 8935058711·11, 8887280424·12, 8935058693·13, 8934917325·14
  - 4631541242: 9053850236·1, 8887280498·2, 8887280450·3, 8887280510·4, 8935058727·5, 8935058741·6, 8887280460·7, 8935058735·8, 8935058671·9, 8935058707·10, 8935058685·11, 8935058711·12, 8887280424·13, 8935058693·14, 8934917325·15
- Test başladı 2026-12-30 02:20: başlangıç 94 gör./0 fav ve 42 gör./0 fav (29.12 ile aynı). **Değerlendirme 2027-01-13** (14 gün; plan 12.01'den 1 gün kaydı). `operations/COVER_TESTS.json` güncellendi.
- Başlık/etiket/fiyat/varyant/diğer görseller değişmedi; DELETE yok, overwrite yok.

API: ~85 GET + 4 POST (hepsi 201). 429/CAPTCHA/hata yok. Rakip özeti: `reports/market/COMPETITOR_VISUALS_2026-12-30.md`.
Kayıt: 215 ilan (187 kept, 26 replaced, 0 pending_upload, 2 skipped).

Kalan kayıtsız ilan: **0** · pending_upload: **0** · skipped: **2** (Vitruvian ikizi 4638328062 / 4639548732, Q-54'e bağlı).

Görev: ZIP-TASK-12 gece kapak taraması + A-090 yükleme, 2026-12-30
Departman: ZIP-03 + ZIP-01
Tamamlanan işlemler: 5 yeni aktif ilan puanlandı (hepsi 9, kept). A-090'ın iki kapağı güvenli yöntemle 1. sıraya yüklendi, geri okundu; test başladı.
Doğrulanan bilgiler: 215/215 aktif ilan kayıtlı; iki Saint Michael ilanında görsel kaybı yok, state=active.
Eksik bilgiler: Q-54 (Vitruvius) değişmedi. Saint Michael kolyesinin PRODUCT_REGISTRY kaydı yok, hero_image yazılamadı.
Hatalar ve riskler: Yok. Eski altın AI kapak (9053850236, kalkan kenarında yalnız yuvarlak perçin) artık 3. konumda.
Onay bekleyen işlemler: Yok.
Sonraki adım: A-090 değerlendirmesi 2027-01-13 (ZIP-TASK-13). Sonraki geceler yalnız yeni aktif ilanları işler.
Senden bekleyen: 1) Q-54: Vitruvian ikizi kapak promptu (2 ilan skipped bekliyor).
