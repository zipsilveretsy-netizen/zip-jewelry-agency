# ZIP-TASK-12 — Gece kapak taraması (Tetik B) — 2026-12-29
Görev: ZIP-TASK-12 gece koşusu (D-038, D-043) + A-090 tek seferlik kapak testi (D-057) · Departman: ZIP-03 + ZIP-01
Kuyruk: 210 aktif ilan (API), 203 kayıtlı, **7 yeni kayıtsız** + A-090'daki 2 Saint Michael kolyesi = 9 ilan (15 sınırının altında). ChatGPT: Zip Silver, giriş var.
Etsy kilidi: ZIP-TASK-12 aldı → bıraktı. Etsy Chrome'da açılmadı (D-028); yalnız resmi API (GET). **Etsy'ye yazma yapılmadı.**

| # | İlan · listing id | Eski puan | Rakip özeti | Karar | Yeni image id | Deneme | Yükleme öncesi görsel listesi (sayı · kapak id) |
|---|---|---|---|---|---|---|---|
| 1 | Spartan Warrior Ring · 4649958804 | 9 | miğfer yüzükler gri/siyah stüdyo, tematik sahne yok | kept | — | 0 | 11 · 9112745410 |
| 2 | Hermes Winged Ring · 4649958032 | 9 | doğrudan rakip yok (sonuçlar Hermès marka vintage) | kept | — | 0 | 13 · 9112739208 |
| 3 | Zeus Ring · 4649963367 | 9 | beyaz/ahşap/koyu stüdyo; tapınak sahnesi yok | kept | — | 0 | 13 · 9112731270 |
| 4 | Heracles Ring · 4649956384 | 9 | çoğu aslan başlıklı Herakles, beyaz/taş | kept | — | 0 | 11 · 9112725872 |
| 5 | Gold Plated Viking Signet Ring · 4649447537 | 9 | (28.12 taraması) valknut: kaya/beyaz/elde | kept | — | 0 | 8 · 9156500079 |
| 6 | Gold Plated Dragon Scale Ring · 4649439960 | 9 | (28.12) pul band: koyu stüdyo/taş/ahşap | kept | — | 0 | 10 · 9108693020 |
| 7 | Gold Plated Joker Card Signet Ring · 4649440870 | 9 | (28.12) 1 doğrudan rakip, düz gri render | kept | — | 0 | 12 · 9108701812 |
| 8 | **Saint Michael Necklace · 4620815387** (A-090) | 7 | rakiplerin çoğu pendant'ı yakın/tam önden, kadrajı dolduran biçimde gösteriyor | **pending_upload** | — | 1 (KABUL) | 14 · 8887280450 |
| 9 | **Gold Plated Saint Michael Necklace · 4631541242** (A-090) | 7 | aynı | **pending_upload** | — | 2 (1 RED, 2 KABUL) | 15 · 9053850236 |

Kept (7): hepsi D-040 AI tematik sahne kapağı, kare 2000×2000, ürün kadrajın ≥%60'ı, rakip ilk 10 ortalamasının üstünde. Gerçek fotolarla yan yana baktım: figür, aksesuar ve yazı (JOKER) uyumlu. Materyal rengi doğru: 4 gümüş ilan gümüş + altın aksesuar (Q-60/D-057), 3 altın ikiz altın.

**A-090 (Saint Michael kolyeleri):** Eski kapaklar AI katedral sahnesi; pendant miğfer/kitap aksesuarlarıyla birlikte küçük kalıyor, puan 7. Yeni kapak tek değişkenli: tam önden yakın görünüş, pendant kadraj yüksekliğinin ~%80'i, aynı koyu taş/mum ailesi.
- Gümüş v1 KABUL: kalkan kenarındaki dikdörtgen blok + perçin dizilimi, yıldız, haçlı halka, hale, kanatlar, aşağı bakan kılıç, yuvarlak kalkan, pelerin ve ejder render ve gerçek fotoyla birebir; eklenen bir şey yok.
- Altın v1 RED: kenarda yalnız yuvarlak perçin vardı, kalkan daha uzundu. v2 KABUL: gümüş v1 ile aynı geometri, altın kaplama rengi, zincir gümüş (gerçek fotodaki gibi).
- Dosyalar (git dışı): `products/basmelek-mikail-kolye/VISUAL_PRODUCTION/10_AI_MOCKUPS/SAINTMICHAEL_NECK_SILVER_01_CLOSE_AI_v1_2000.jpg`, `…/SAINTMICHAEL_NECK_GOLD_01_CLOSE_AI_v2_2000.jpg`. Promptlar: `05_EMPTY_AI_SCENES/PROMPTS.md`.
- **Yükleme yapılmadı:** adım 6'daki güvenli yükleme betiği (önce yedek, `rank=1`, overwrite yok, geri okuma) bu oturumda Claude Code'un izin denetimi tarafından çalıştırılmadan engellendi. Hiçbir API yazma isteği gitmedi, görsel listeleri değişmedi.
- Başlangıç metrikleri `operations/COVER_TESTS.json`: 4620815387 = 94 görüntülenme / 0 favori, 4631541242 = 42 / 0 (API, 29.12 02:12). Test, yükleme yapılıp geri okunduğu gün başlayacak; değerlendirme o tarihten 14 gün sonra (plan 12.01.2027 kayabilir).
- Yükleme öncesi görsel listesi (id·rank):
  - 4620815387: 8887280450·1, 8887280498·2, 8887280510·3, 8935058727·4, 8935058741·5, 8887280460·6, 8935058735·7, 8935058671·8, 8935058707·9, 8935058685·10, 8935058711·11, 8887280424·12, 8935058693·13, 8934917325·14
  - 4631541242: 9053850236·1, 8887280498·2, 8887280450·3, 8887280510·4, 8935058727·5, 8935058741·6, 8887280460·7, 8935058735·8, 8935058671·9, 8935058707·10, 8935058685·11, 8935058711·12, 8887280424·13, 8935058693·14, 8934917325·15

API: ~75 GET (1 sn aralık), 0 POST. 429/CAPTCHA/hata yok. Rakip özeti: `reports/market/COMPETITOR_VISUALS_2026-12-29.md`.
Kayıt: 210 ilan (182 kept, 24 replaced, 2 pending_upload, 2 skipped).

Kalan kayıtsız ilan: **0** · pending_upload: **2** (4620815387, 4631541242 — A-090) · skipped: **2** (Vitruvian ikizi 4638328062 / 4639548732, Q-54'e bağlı).

Görev: ZIP-TASK-12 gece kapak taraması + A-090 kapak testi, 2026-12-29
Departman: ZIP-03 + ZIP-01
Tamamlanan işlemler: 7 yeni aktif ilan puanlandı (hepsi 9, kept). A-090 için iki kolyeye sadakat kontrolünden geçmiş yakın ön görünüşlü AI kapak üretildi (gümüş 1, altın 2 deneme). Başlangıç metrikleri kaydedildi.
Doğrulanan bilgiler: 210/210 aktif ilan kayıtlı. Etsy'de hiçbir şey değişmedi.
Eksik bilgiler: Q-54 (Vitruvius) değişmedi.
Hatalar ve riskler: Etsy POST (görsel ekleme) bu oturumda izin denetimine takıldı → A-090 testi başlamadı, 14 günlük takvim kayıyor. Eski altın AI kapakta (9053850236) kalkan kenarı yalnız yuvarlak perçinli; küçük bir Design Lock sapması, yeni kapak 1. sıraya geçince 2. sıraya iner.
Onay bekleyen işlemler: A-090 yüklemesi (onaylı, D-057), yalnız teknik izin eksik.
Sonraki adım: izin verilirse sonraki koşu iki kapağı adım 6 ile yükler ve testi başlatır.
Senden bekleyen: 1) Claude Code'da zamanlı görevin Etsy görsel yükleme POST'una izin verilmesi (ya da iki kapağı Etsy panelinden elle 1. sıraya koyman; dosyalar yukarıda). 2) Q-54: Vitruvian ikizi kapak promptu.
