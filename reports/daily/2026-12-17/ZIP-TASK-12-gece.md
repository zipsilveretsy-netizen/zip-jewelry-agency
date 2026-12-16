# ZIP-TASK-12 — Gece kapak taraması (Tetik B) — 2026-12-17
Görev: ZIP-TASK-12 gece koşusu (D-038, D-043 güvenli yükleme) · Departman: ZIP-03 + ZIP-01
Kuyruk: 103 aktif ilan (API), 68 kayıtsız → en eski 15 işlendi. Etsy kilidi alındı (push) → bırakıldı. ChatGPT: Zip Silver (Plus) oturumu açık; indirme çalıştı.

| # | İlan · listing id | Eski puan | Rakip özeti | Karar | Yeni image id | Deneme |
|---|---|---|---|---|---|---|
| 1 | Gold Plated Saint Michael Necklace, 925 Sterling · 4631541242 | 3 | beyaz/ahşap stüdyo, sahne az | replaced | 9053850236 | 1 |
| 2 | Gold Plated Wolf Moon Necklace, 925 Sterling Sil · 4631542536 | 3 | ahşap/koyu stüdyo, renkli taşlar | replaced | 9101673571 | 1 |
| 3 | Running Horses Ring, 925 Sterling Silver Horse B · 4632181990 | 6 | koyu/beyaz stüdyo, el çekimi | replaced | 9101696019 | 1 |
| 4 | Gold Running Horses Ring, Gold Plated 925 Sterli · 4632176651 | 6 | koyu/beyaz stüdyo, el çekimi | replaced | 9053873654 | 1 |
| 5 | Flora Goddess Ring, 925 Sterling Silver Floral S · 4632179785 | 4 | ahşap/kumaş mühür yüzükler | replaced | 9101715705 | 1 |
| 6 | Gold Plated Flora Goddess Ring, 925 Sterling Sil · 4632193051 | 8 | ahşap/kumaş mühür yüzükler | kept | — | 0 |
| 7 | Valkyrie Ring, 925 Sterling Silver Norse Warrior · 4637860772 | 8 | ahşap/kum/taş stüdyo | kept | — | 0 |
| 8 | Dragon Ring, 925 Sterling Silver Japanese Ryu Dr · 4637866971 | 8 | karışık beyaz/siyah stüdyo | kept | — | 0 |
| 9 | Saint Mark Lion Ring, 925 Sterling Silver Winged · 4637865285 | 9 | koyu/taş stüdyo | kept | — | 0 |
| 10 | Miraculous Medal Necklace, 925 Sterling Silver V · 4637866390 | 3 | krem/beyaz stüdyo, çoğu altın | replaced | 9101727461 | 1 |
| 11 | Veiled Vestal Necklace, 925 Sterling Silver Veil · 4637867784 | 6 | koyu stüdyo, yansıma (2 sonuç) | replaced | 9101739713 | 1 |
| 12 | Gold Plated Valkyrie Ring, 925 Sterling Silver N · 4638267055 | 9 | ahşap/kum/taş stüdyo | kept | — | 0 |
| 13 | Dragon Ring, 925 Sterling Silver Japanese Ryu Dr · 4638268055 | 8 | karışık beyaz/siyah stüdyo | kept | — | 0 |
| 14 | Gold Plated Saint Mark Lion Ring, 925 Sterling S · 4638269203 | 9 | koyu/taş stüdyo | kept | — | 0 |
| 15 | Gold Plated Veiled Vestal Necklace, 925 Sterling · 4638271517 | 6 | koyu stüdyo, yansıma (2 sonuç) | replaced | 9053937272 | 1 |

Yükleme yöntemi (her ilan): görsel listesi yedeklendi → `POST images rank=1` (overwrite YOK) 201 → eski kapak `listing_image_id rank=2` (overwrite YOK) 201 → geri okuma. DELETE yok, hiçbir görsel silinmedi. Son toplu doğrulama: 8 ilanın hepsinde 1. görsel = yeni kapak, yedek listedeki tüm görseller duruyor, state=active. İlanlar arası ≥60 sn (her ilan arası üretim ~3–5 dk).
Altın/gümüş renk: 4 altın kaplama ilanın (Saint Michael, Wolf Moon, Running Horses, Vestal) yeni kapağı altın; gerçek fotolarda zincir gümüş olduğu için zincir gümüş bırakıldı. 4 gümüş ilanın kapağı gümüş. Kept edilen 4 altın ilanın (Flora, Valkyrie, Dragon 4638268055, Saint Mark) kapağı altın — doğru.
Kept (7): Flora altın, Valkyrie ×2, Dragon ×2, Saint Mark ×2 — hepsi D-040 ChatGPT/AI kapaklar, kare, ürün ≥%65.
Not: Saint Michael altın ilanda eski kapak 2. değil 3. konuma düştü (eşit rank sıralaması; kayıp yok). Wolf Moon altın ilan artık 19 görselde (20 sınırına 1 kaldı).
Not (ZIP-04): 4638268055 başlığı "Dragon Ring, 925 Sterling Silver…" ama kapak ve görseller altın — başlıkta altın kaplama ifadesi yok; değiştirilmedi, kontrol önerilir. 4637866971 ile aynı başlık → olası mükerrer/altın varyant ilanı.
Rakip özeti: `reports/market/COMPETITOR_VISUALS_2026-12-17.md`. API ~250 istek, 429 yok. ChatGPT'de 1 kez 504 (Flora istemi gönderilmeden düştü; deneme sayılmadı, yeniden gönderildi).
Kayıt: `operations/COVER_AUDIT.json` (50 ilan: 26 kept, 24 replaced). Medya `products/<slug>/VISUAL_PRODUCTION/10_AI_MOCKUPS/` (git dışı), prompt/karar `05_EMPTY_AI_SCENES/PROMPTS.md`. PRODUCT_REGISTRY `hero_image` güncellenmedi (bu ilanların registry kaydı yok/ortak kayıt).

### Yükleme öncesi görsel listeleri (geri dönüş listesi, sırayla rank 1…n)
- 4631541242: 8887280498,8887280450,8887280510,8935058727,8935058741,8887280460,8935058735,8935058671,8935058707,8935058685,8935058711,8887280424,8935058693,8934917325
- 4631542536: 8887497786,8935277387,8887497732,8887497878,8935277449,8887497716,8935277415,8935277391,8887497706,8935277427,8887497746,8935277411,8887497738,8935277433,8935277439,8887497724,8887497752,8934917325
- 4632181990: 9028090747,9028090871,9028090981,9028090955,8980284992,8980284772,9028090795,9028090775,9028090769,9028090759,9028090777,9028090791,9028090797,9028090803,9028090793,9028090799,8930363661
- 4632176651: 9028090871,9028090747,9028090981,9028090955,8980284992,8980284772,9028090795,9028090775,9028090769,9028090759,9028090777,9028090791,9028090797,9028090803,9028090793,9028090799,8930363661
- 4632179785: 8980323492,9028129705,9028129711,8980323500,9028129707,9028129821,9028129807,8980323596,8980323494,8930363661
- 4637866390: 9070656379,9070656403,9070656513,9070656369,9022826282,9022826322,9070656405,9070656473,9070656515,9070656521,9022826346
- 4637867784: 9022835750,9022835372,9070665889,9070666007,9022835448,9022835512,9070665737,9070665881,9070665899,9022835540
- 4638271517: 9025627450,9070666007,9022835372,9022835750,9070665889,9022835448,9022835512,9070665737,9070665881,9070665899,9022835540

Kalan kayıtsız ilan: **53** · pending_upload: **yok** (önceki gecelerden de yok) · skipped: **yok**.

Görev: ZIP-TASK-12 gece kapak taraması 2026-12-17
Departman: ZIP-03 + ZIP-01
Tamamlanan işlemler: 15 kapak puanlandı; 8 AI kapak üretildi (hepsi 1. denemede), sadakat kontrolünden geçti ve 1. sıraya eklendi; 7 kept.
Doğrulanan bilgiler: 8 ilanda yeni kapak 1. sırada, eksik görsel yok, hepsi active (API geri okuma). Madalyon yazısı harf harf doğrulandı.
Eksik bilgiler: yok.
Hatalar ve riskler: ChatGPT 504 (1 kez, etkisiz). Wolf Moon altın 19/20 görsel. Dragon 4638268055 başlık/kapak materyal tutarsızlığı (ZIP-04).
Onay bekleyen işlemler: yok.
Sonraki adım: yarın gece sıradaki en eski 15 kayıtsız ilan (53 kaldı ≈ 4 gece).
Senden bekleyen:
1. Yeni 8 kapağa göz atman (isteğe bağlı); beğenmediğin olursa eski kapak 2.–3. sırada duruyor.
2. Dragon Ring 4638268055: başlık gümüş, görseller altın — altın kaplama ilanı mı? (ZIP-04 düzeltmesi senin onayınla).
