# ZIP-TASK-12 — Gece kapak taraması (Tetik B) — 2026-12-18
Görev: ZIP-TASK-12 gece koşusu (D-038, D-043) · Departman: ZIP-03 + ZIP-01
Kuyruk: 118 aktif ilan (API), 68 kayıtsız → en eski 15 işlendi. Etsy kilidi alındı (push) → bırakıldı. ChatGPT: Zip Silver (Plus) oturumu açık; bu gece görsel üretimi gerekmedi.

| # | İlan · listing id | Eski puan | Rakip özeti | Karar | Yeni image id | Deneme |
|---|---|---|---|---|---|---|
| 1 | Seal Necklace, 925 Sterling Silver Textured Bar  · 4638325368 | 8 | tematik az; çoğu beyaz/ahşap, el çekimi, mühür madalyonlar | kept | — | 0 |
| 2 | Vitruvian Man Necklace, 925 Sterling Silver Da V · 4638328062 | 5 | mermer/taş, parşömen sahne, koyu stüdyo; 2 altın | skipped | — | 0 |
| 3 | Broken Stone Ring, 925 Sterling Silver Wide Band · 4638565176 | 8 | karışık beyaz/siyah stüdyo, alakasız taşlı yüzükler | kept | — | 0 |
| 4 | Wind and Flowers Ring, 925 Sterling Silver Japan · 4638568729 | 8 | koyu stüdyo, ahşap, el çekimi | kept | — | 0 |
| 5 | Explorer's Seal Ring, 925 Sterling Silver Compas · 4638569443 | 9 | yalnız 3 sonuç: koyu/sokak bokeh, altın mühür | kept | — | 0 |
| 6 | Japanese Lotus Ring, 925 Sterling Silver Floral  · 4638567262 | 8 | koyu stüdyo/taş, beyaz kumaş | kept | — | 0 |
| 7 | Dragon Ring with Red Stone, 925 Sterling Silver  · 4638824864 | 9 | beyaz/siyah stüdyo, ahşap; ejderha+taş | kept | — | 0 |
| 8 | Ancient Roman Ring, 925 Sterling Silver Classica · 4638829561 | 9 | beyaz stüdyo, coin yüzükler, el çekimi | kept | — | 0 |
| 9 | Fleur de Lis Bracelet, 925 Sterling Silver Gothi · 4638826070 | 8 | beyaz/ahşap, el/bilek çekimi | kept | — | 0 |
| 10 | Scorpion Ring, 925 Sterling Silver Gothic Scorpi · 4639270801 | 8 | koyu stüdyo, kum, mozaik zemin | kept | — | 0 |
| 11 | Claw Ring, 925 Sterling Silver Gothic Talon Ring · 4639272073 | 9 | koyu/mermer stüdyo, el çekimi | kept | — | 0 |
| 12 | Memento Mori Bracelet, 925 Sterling Silver Skull · 4639269328 | 8 | beyaz/gri stüdyo, bilek çekimi | kept | — | 0 |
| 13 | Seal Necklace, 925 Sterling Silver Textured Bar  · 4639546616 | 8 | tematik az; çoğu beyaz/ahşap, el çekimi | kept | — | 0 |
| 14 | Gold Plated Vitruvian Man Necklace, 925 Sterling · 4639548732 | 5 | mermer/taş, parşömen sahne, koyu stüdyo; 2 altın | skipped | — | 0 |
| 15 | Armored Skull Necklace, 925 Sterling Silver Goth · 4640069413 | 9 | taş/mermer/odun doku, koyu stüdyo | kept | — | 0 |

Kept (13): hepsi önceki üretimden kalma (D-040) ChatGPT/AI tematik sahne kapakları; kare, ürün kadrajın ≥%60'ı, rakip ilk 10 ortalamasının üstünde. Altın/gümüş renk: 4639546616 (Mühür, altın kapak) dışında tümü gümüş ilan + gümüş kapak — doğru.
Skipped (2) — Vitruvian Man ikizi (4638328062 gümüş, 4639548732 altın): kapak siyah kumaş üzerinde telefon fotoğrafı (5/10). **Q-54 AÇIK**: ChatGPT standart HERO promptunu 2026-12-12'de "fraud/scam" gerekçesiyle reddetti; kural gereği red yeniden yazılmış promptla aşılmaya çalışılmaz. AI kapak üretilmedi, Etsy'ye hiçbir şey yüklenmedi. Q-54 kapanana kadar bu iki ilan her gece skipped kalır.
Etsy'ye yazma: **yok** (POST/DELETE yok). API ~300 GET (ilan görselleri + rakip araması + CDN indirme), 429 yok.
Not (ZIP-04): 4639546616 başlığı "Seal Necklace, 925 Sterling Silver…" (gümüş ikiz 4638325368 ile aynı), kapak altın — altın kaplama ilanında başlık "Gold Plated" içermiyor. Değiştirilmedi. (Dün 4638268055 Dragon için de aynı not düşüldü.)
Teknik not: oturumlu `requests` oturumuyla Etsy CDN'den görsel indirmek bazı dosyalarda XML "AuthenticationRequired" döndürüyor; CDN'e başlıksız ayrı oturumla indirilince düzeldi.
Rakip özeti: `reports/market/COMPETITOR_VISUALS_2026-12-18.md`.
Kayıt: `operations/COVER_AUDIT.json` (65 ilan: 39 kept, 24 replaced, 2 skipped).

### Görsel listeleri (skipped ilanlar; yükleme yapılmadı, bilgi amaçlı)
- 4638328062: 9073863861,9073863937,9073864037,9073864099,9073864193,9026034258,9073864353
- 4639548732: 9035189224,9073863937,9073864037,9073864099,9073864193,9026034258,9073864353

Kalan kayıtsız ilan: **53** (yarın gece ≈ 15 daha; 4 gece) · pending_upload: **yok** (önceki gecelerden de yok) · skipped: **2** (Vitruvian, Q-54'e bağlı).

Görev: ZIP-TASK-12 gece kapak taraması 2026-12-18
Departman: ZIP-03 + ZIP-01
Tamamlanan işlemler: 15 kapak puanlandı ve rakip kapaklarıyla (API) karşılaştırıldı; 13 kept, 2 skipped; Etsy'de değişiklik yok.
Doğrulanan bilgiler: 13 ilanın kapağı kare AI tematik sahne, puan 8–9; kilit alındı/bırakıldı, push edildi.
Eksik bilgiler: Vitruvius kapağı için Q-54 kararı.
Hatalar ve riskler: yok (429/CAPTCHA yok). Altın ikiz başlıklarında "Gold Plated" eksikliği (4639546616, dünkü 4638268055).
Onay bekleyen işlemler: yok.
Sonraki adım: yarın gece sıradaki en eski 15 kayıtsız ilan (Ouroboros/Spartan/Life is Beautiful kolyeler, altın yüzük ikizleri…).
Senden bekleyen:
1. Q-54 Vitruvius kapağı: (a) ChatGPT'de sen dene, (b) gerçek kare koleksiyon fotoğrafı çekilsin, (c) bu ürün için AI kapak şartı kaldırılsın — hangisi?
2. 4639546616 (altın Mühür kolye) ve 4638268055 (altın Dragon) başlıklarına "Gold Plated" eklensin mi? (ZIP-04, canlı ilan değişikliği → onayınla)
