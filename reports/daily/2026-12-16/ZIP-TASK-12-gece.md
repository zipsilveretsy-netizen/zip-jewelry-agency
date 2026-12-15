# ZIP-TASK-12 — Gece kapak taraması (Tetik B) — 2026-12-16
Görev: ZIP-TASK-12 gece koşusu (D-038, D-043 güvenli yükleme) · Departman: ZIP-03 + ZIP-01
Kuyruk: 88 aktif ilan (API). Dünkü 9 skipped + en eski 6 kayıtsız = 15 işlendi. Etsy kilidi alındı (push) → bırakıldı. ChatGPT: Zip Silver (Plus) oturumu açık. **Chrome indirme engeli bu gece yoktu**: test indirmesi ve 13 AI kapağın indirilmesi çalıştı.

| # | İlan · listing id | Eski puan | Rakip özeti | Karar | Yeni image id | Deneme |
|---|---|---|---|---|---|---|
| 1 | Wolf Moon Necklace · 4620840873 | 6 | beyaz/renkli stüdyo | replaced | 9095576779 | 1 |
| 2 | Greek Gods Ring · 4614245049 | 5 | mühür tipi, koyu stüdyo | replaced | 9047768918 | 2 (1'i 14.12) |
| 3 | Twin Serpent Ring · 4622831926 | 6 | stüdyo/el, sahne yok | replaced | 9095582221 | 1 |
| 4 | Gothic Knight Ring · 4623297799 | 7 | koyu stüdyo + taş | replaced | 9095592247 | 1 |
| 5 | Crown of Thorns Ring · 4623317717 | 7 | karışık stüdyo/el | replaced | 9095596863 | 1 |
| 6 | Gothic Shadow Ring · 4628253592 | 5 | koyu stüdyo, dağınık | replaced | 9095611479 | 1 |
| 7 | Eve and Serpent Ring · 4628281132 | 6 | koyu stüdyo + taş | replaced | 9095600467 | 1 |
| 8 | Wolf Pack Ring · 4628896387 | 7 | ahşap/taş makro | replaced | 9095604901 | 1 |
| 9 | Tree of Life Signet · 4628927568 | 6 | ahşap/keten makro | replaced | 9047794592 | 1 |
| 10 | Gold Last Supper Ring · 4630639250 | 6 | beyaz/gri stüdyo, 1 tematik | replaced | 9095619165 | 1 |
| 11 | Gold Saint Michael Ring · 4630628997 | 8 | stüdyo/taş, çoğu gümüş | kept | — | 0 |
| 12 | Gold Roman Eagle Ring · 4630630069 | 9 | taş/ahşap stüdyo | kept | — | 0 |
| 13 | Gold Lion Head Signet · 4630643928 | 3 | taş/kumaş/ahşap stüdyo | replaced | 9047803616 | 1 |
| 14 | Gold Chi Rho Ring · 4631531405 | 4 | beyaz/gri stüdyo, 1 mumlu | replaced | 9047807592 | 1 |
| 15 | Gold Baroque Cross Necklace · 4631532927 | 3 | beyaz/siyah stüdyo, inci | replaced | 9095630067 | 2 (v1 RED: zincir altın, gerçekte gümüş) |

Yükleme yöntemi (her ilan): görsel listesi yedeklendi → `POST images rank=1` (overwrite YOK) 201 → eski kapak `listing_image_id rank=2` (overwrite YOK) 201 → geri okuma. Hiçbir görsel silinmedi. Son toplu doğrulama: 13 ilanın hepsinde 1. görsel = yeni kapak, yedek listedeki tüm görseller duruyor, state=active. İlanlar arası ≥60 sn.
Altın/gümüş renk: 4 altın kaplama ilanın yeni kapağı altın, 9 gümüş ilanınki gümüş; kept edilen 2 altın ilanın kapağı altın — doğru. Baroque Cross'ta gerçek fotoğraftaki gümüş zincir korundu.
Dikkat: Gothic Knight (4623297799) artık 20 görselde — Etsy sınırında, bu ilana yeni görsel eklenemez.
Rakip özeti: `reports/market/COMPETITOR_VISUALS_2026-12-16.md` (yeni 6 ilan; 9 ilan için 2026-12-15 dosyası). API ~150 istek, 429 yok.
Kayıt: `operations/COVER_AUDIT.json` (35 ilan: 19 kept, 16 replaced). Medya `products/<slug>/VISUAL_PRODUCTION/10_AI_MOCKUPS/` (git dışı), prompt/karar `05_EMPTY_AI_SCENES/PROMPTS.md`. PRODUCT_REGISTRY `hero_image` güncellenmedi: bu ilanların çoğunun registry kaydı yok (yalnız son-aksam-yemegi-yuzugu-ii var, o da gümüş/altın ortak kayıt) — bilinçli atlandı.

### Yükleme öncesi görsel listeleri (geri dönüş listesi, sırayla rank 1…n)
- 4614245049: 8881062893,8833282396,8881062885,8881062847,8881062871,8833264352,8881062897,8881062883,8833264348,8833264322,8833264360,8833264358,8930367365
- 4620840873: 8935277387,8887497786,8887497732,8887497878,8935277449,8887497716,8935277415,8935277391,8887497706,8935277427,8887497746,8935277411,8887497738,8935277433,8935277439,8887497724,8887497752,8934917325
- 4622831926: 8951591777,8951591877,8903812252,8903812236,8903812240,8951591835,8903812076,8951591799,8951591785,8951591805,8951591787,8903812094,8951591817,8951591837,8951591825,8951591827,8903812124,8930362653
- 4623297799: 8908007722,8908007824,8955782939,8908007962,8955782731,8908007726,8955782719,8955782757,8955782715,8908007764,8908007736,8908007740,8955782743,8908007754,8908007762,8908007774,8908007772,8955782739,8930362653
- 4623317717: 8955943433,8955943473,8955943469,8955943435,8955943457,8908168102,8908168086,8955943427,8908168060,8955943461,8955943503,8955943487,8955943465,8930362653,8908168108,8908168114
- 4628253592: 8948790374,8948790556,8996581781,8948790988,8996581337,8948790430,8996581309,8948790440,8996581245,8948790472,8996581331,8948790454,8948790486,8948790450,8930362653,8948790468
- 4628281132: 8949022650,8949022708,8996813525,8996813461,8949022876,8949022686,8996813275,8996813287,8949022656,8996813311,8996813293,8949022704,8949022672,8996813307,8949022720,8996813289,8996813315,8930362653
- 4628896387: 8954155478,9001943975,8954155668,8954155480,8954155524,9001943941,8954155526,9001943939,8954155548,8954155530,9001943949,8954155542,8954155528,9001943935,8930362653
- 4628927568: 8954325686,8954325778,8954325872,8954325878,9002112391,9002112437,9002112397,8954325740,8954325708,9002112449,9002112479,8954325766,9002112419,8954325758,9002112455,9002112489,8954325750,8930362653
- 4630639250: 8816922342,8816850290,8864665393,8864665479,8816850220,8816850218,8816850224,8864665433,8816850232,8864665419,8816850246,8816850240,8864665403,8882592562
- 4630643928: 8833522796,8833522806,8833522764,8833522790,8881320789,8881320791,8833522836,8833522828,8833522784,8833522792,8881320803,8881320809,8930366289
- 4631531405: 8881493128,8881493112,8929267905,8929267819,8929267813,8881493116,8929267787,8929267793,8929267799,8929267809,8929267807,8930363661
- 4631532927: 8887184884,8934963003,8934971275,8934963027,8934963009,8887184870,8934963011,8887184866,8887184862,8887184850,8934963007,8887184868,8934963025,8934917325

Kalan kayıtsız ilan: **53** · pending_upload: **yok** (önceki gecelerden de yok) · skipped: **yok**.

Tamamlanan işlemler: 15 kapak puanlandı; 13 AI kapak üretildi, sadakat kontrolünden geçti ve 1. sıraya eklendi; 2 kept.
Doğrulanan bilgiler: 13 ilanda yeni kapak 1. sırada, eksik görsel yok, hepsi active (API geri okuma). Chrome'da chatgpt.com indirmesi çalışıyor.
Eksik bilgiler: yok.
Hatalar ve riskler: Aynı sayfada art arda 2 otomatik indirme denenince Chrome o sekmede indirmeyi engelledi (sekme kapatılıp yeni sekmede çözüldü; ayar değiştirilmedi). Knight ilanı 20 görsel sınırında. Athena Coin başlığındaki "24K Gold Plated" notu (15.12) hâlâ ZIP-04'te açık.
Onay bekleyen işlemler: yok.
Sonraki adım: yarın gece sıradaki en eski 15 kayıtsız ilan (53 kaldı ≈ 4 gece).
Senden bekleyen:
1. Yeni 13 kapağa göz atman (isteğe bağlı); beğenmediğin olursa eski kapak 2. sırada duruyor, geri almak tek sıra değişikliği.
