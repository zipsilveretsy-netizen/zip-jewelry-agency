# ZIP-TASK-12 — Gece kapak taraması (Tetik B) — 2026-12-14
Görev: ZIP-TASK-12 gece koşusu (D-038, D-043 güvenli yükleme) · Departman: ZIP-03 + ZIP-01
Kuyruk: 64 aktif ilan, 63 kayıtsız → en eski 15 işlendi. Etsy kilidi alındı (push) → bırakıldı. ChatGPT: Zip Silver (Plus) oturumu açık.

| # | İlan · listing id | Eski puan | Rakip özeti | Karar | Yeni image id | Deneme | Yükleme öncesi görsel listesi |
|---|---|---|---|---|---|---|---|
| 1 | Last Supper Ring · 4612278322 | 8 | stüdyo ağırlıklı, sahne az | kept | — | 0 | — |
| 2 | Saint Michael Ring · 4612280896 | 6 | koyu stüdyo/taş, mühür tipi | **replaced** | 9083611279 | 1 | 8816873740, 8864732677, 8864689099, 8816873746, 8816873738, 8864689067, 8930367947 (r1–r7) |
| 3 | Roman Eagle Ring · 4612285646 | 6 | stüdyo/el, sahne yok | **replaced** | 9035800526 | 1 | 8864728197, 8816913256, 8864728237, 8816912724, 8816912740, 8816912704, 8816912738, 8864728183, 8864728201, 8864728191, 8864728193, 8930367643 (r1–r12) |
| 4 | Greek Gods Ring · 4614245049 | 5 | mühür tipi, koyu stüdyo | skipped | — | 1 | yükleme yok |
| 5 | Dragon and Koi Ring · 4614258465 | 8 | koyu stüdyo, 1 sahne | kept | — | 0 | — |
| 6 | Lion Head Signet · 4614277573 | 9 | stüdyo/el | kept | — | 0 | — |
| 7 | Chi Rho Ring · 4620103290 | 8 | stüdyo/el | kept | — | 0 | — |
| 8 | Eagle Ring · 4620119694 | 8 | beyaz stüdyo | kept | — | 0 | — |
| 9 | Saint George Ring · 4620132780 | 9 | karışık stüdyo | kept | — | 0 | — |
| 10 | Happiness Kanji Ring · 4620145290 | 8 | beyaz stüdyo | kept | — | 0 | — |
| 11 | Ragnarok Viking Ring · 4620146869 | 9 | 2–3 taş/ateş sahnesi | kept | — | 0 | — |
| 12 | Baroque Cross Necklace · 4620811152 | 9 | beyaz stüdyo/boyunda | kept | — | 0 | — |
| 13 | Saint Michael Necklace · 4620815387 | 9 | beyaz stüdyo/el | kept | — | 0 | — |
| 14 | Chinese Dragon Necklace · 4620824749 | 8 | koyu stüdyo + yeşim | kept | — | 0 | — |
| 15 | Wolf Moon Necklace · 4620840873 | 6 | beyaz/renkli stüdyo | skipped | — | 0 | yükleme yok |

Yükleme ayrıntısı (her ikisi aynı): POST rank=1 (overwrite yok) 201 → yeni görsel eski kapakla aynı sırada, eski kapak altta değil üstte listelendi → eski kapak `listing_image_id` rank=2 (overwrite yok) 201 → geri okuma: 1. = yeni kapak, eski görsellerin tamamı yerinde, ilan active. DELETE yok. Son kontrol ~02:30 geri okuma ✅.
Rakip özeti: `reports/market/COMPETITOR_VISUALS_2026-12-14.md`. Prompt/karar: `products/{basmelek-mikail-yuzugu,roma-kartali}/VISUAL_PRODUCTION/05_EMPTY_AI_SCENES/PROMPTS.md`.

**Atlanan 2 ilanın nedeni:** ChatGPT görseli üretiyor, ancak 3. indirmeden sonra Chrome chatgpt.com için "otomatik çoklu indirme"yi engelledi (ChatGPT'nin kendi İndir düğmesi de dosya bırakmadı). Tarayıcı ayarını değiştirmedim. Greek Gods için v1 görsel ChatGPT sohbetinde duruyor (chatgpt.com/c/6b1f29e9-3be0-83eb-8dc8-50dde27004ec), tam çözünürlükte sadakat kontrolü yapılamadı. Etsy'ye hiçbir şey yüklenmedi.

Kalan kayıtsız ilan: **48** · pending_upload: **yok** (önceki gecelerden de yok) · skipped (yarın tekrar): 4614245049, 4620840873.

Tamamlanan işlemler: 15 kapak puanlandı; 11 kept, 2 replaced (AI kapak 1. sırada), 2 skipped.
Doğrulanan bilgiler: iki ilanda yeni kapak 1. sırada, eksik görsel yok, state=active (API geri okuma).
Eksik bilgiler: Greek Gods ve Wolf Moon AI kapağı.
Hatalar ve riskler: Chrome indirme engeli (chatgpt.com) — kaldırılmazsa sonraki gecelerin AI kapakları kaydedilemez. Sıra numaraları çift (ör. iki görsel rank 2) görünüyor; görüntüleme sırası doğru, zararsız.
Onay bekleyen işlemler: yok.
Sonraki adım: yarın gece 2 skipped + sıradaki 13 kayıtsız ilan.
Senden bekleyen:
1. Chrome'da chatgpt.com için "Otomatik indirmeler"e izin ver (Ayarlar → Gizlilik ve güvenlik → Site ayarları → Ek izinler → Otomatik indirmeler, ya da adres çubuğundaki engellenen indirme simgesi). Bu yapılmazsa gece görevi AI kapakları kaydedemez.
2. Saint Michael ve Roman Eagle yüzüklerinin yeni kapaklarına göz atman (isteğe bağlı).
