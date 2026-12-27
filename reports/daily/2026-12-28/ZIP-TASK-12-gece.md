# ZIP-TASK-12 — Gece kapak taraması (Tetik B) — 2026-12-28
Görev: ZIP-TASK-12 gece koşusu (D-038, D-043) · Departman: ZIP-03 + ZIP-01
Kuyruk: 203 aktif ilan (API), 195 kayıtlı, **8 yeni kayıtsız** → 8'i de işlendi (15 sınırının altında). ChatGPT: 1 ilan için açıldı (Zip Silver, giriş var).
Etsy kilidi: ZIP-TASK-12 aldı → bıraktı → yükleme için yeniden aldı → bıraktı. Etsy Chrome'da açılmadı (D-028); yalnız resmi API.

| # | İlan · listing id | Eski puan | Rakip özeti | Karar | Yeni image id | Deneme | Yükleme öncesi görsel listesi (sayı · kapak id) |
|---|---|---|---|---|---|---|---|
| 1 | Viking Signet Ring · 4649012073 | 9 | valknut: kaya/beyaz/elde, runik çerçeveli; tematik sahne az | kept | — | 0 | 8 · 9105162196 |
| 2 | Joker Card Signet Ring · 4649015501 | 9 | doğrudan rakip 1 (aynı Joker tasarımı, düz gri render) | kept | — | 0 | 12 · 9105186770 |
| 3 | Dragon Skin Ring · 4649019041 | 9 | ejderha pulu band: taş/ahşap/beyaz, az lav sahnesi | kept | — | 0 | 10 · 9105214264 |
| 4 | Dragon Scale Ring · 4649014522 | 9 | pul band: koyu stüdyo, bej taş, ahşap kütük | kept | — | 0 | 10 · 9105240486 |
| 5 | Gold Plated Medusa Ring · 4649436298 | 9 | altın Medusa: beyaz/elde/düz stüdyo, çoğu 10K–14K solid | kept | — | 0 | 12 · 9156474153 |
| 6 | Gold Plated Black Crater Ring · 4649445685 | 9 | doğrudan rakip yok | kept | — | 0 | 14 · 9156482745 |
| 7 | **Gold Plated Broken Throne Ring · 4649438186** | **5** (sadakat RED) | ham taş yüzükler beyaz/ahşap/yosun; doğrudan rakip yok | **replaced** | **9159646869** | 2 | 13 · 9108676686 → tam liste aşağıda |
| 8 | Gold Plated Dragon Skin Ring · 4649441808 | 9 | altın pul band: koyu stüdyo/taş/beyaz/kutu | kept | — | 0 | 10 · 9108711456 |

**Broken Throne altın ikiz (4649438186):** Eski AI kapak 3 siyah taş + dolu dokulu yatak gösteriyordu; gerçek ürün (gerçek ön foto 9108677266 + web yan render) **2 tırnaklı siyah taş, açık yarık, taşlar arasında yukarı sivri boşluk** (A-079/3, A-084 ile aynı bulgu). Görsel puan 9 olsa da Design Lock ihlali → puan 5.
- ChatGPT deneme 1: RED (taşlar arasına aşağı sarkan metal diken eklemiş). Deneme 2: KABUL — 2 taş, açık yarık, yukarı sivri boşluk, pahlı iki tabla, oyuk doku, omuz delikleri birebir; altın kaplama rengi (altın ilan).
- Yükleme (D-043): önce liste yedeklendi → `POST images rank=1` (overwrite YOK) → Etsy eski kapağı önde listeledi → eski kapak `listing_image_id=9108676686 rank=2` → geri okuma: 1. = 9159646869, 13/13 eski görsel yerinde, toplam 14. DELETE yok.
- Yükleme öncesi liste (id·rank): 9108676686·1, 9108677266·2, 9108676918·3, 9156491893·4, 9156491961·5, 9156492261·6, 9108677082·7, 9108677404·8, 9108677480·9, 9156492595·10, 9156492669·11, 9108677726·12, 9156492823·13.
- Dosya: `products/kirik-taht-yuzuk/VISUAL_PRODUCTION/10_AI_MOCKUPS/BTHRONE_GOLD_01_HERO_AI_v2(_2000).jpg/png` (git dışı); prompt: `05_EMPTY_AI_SCENES/PROMPTS.md`.

Kept (7): hepsi D-040 AI tematik sahne kapağı, kare 2000×2000, ürün kadrajın ≥%60'ı, rakip ilk 10 ortalamasının üstünde; gerçek fotolarla yan yana: figür/geometri/taş uyumlu. Materyal rengi doğru (4 altın ikiz altın kapak, 4 gümüş ilan gümüş kapak).
API: ~95 GET + 2 POST (1 sn aralık), 429/CAPTCHA/hata yok.
Rakip özeti: `reports/market/COMPETITOR_VISUALS_2026-12-28.md`. Kayıt: 203 ilan (176 kept, 25 replaced, 2 skipped).

Kalan kayıtsız ilan: **0** · pending_upload: **yok** · skipped: **2** (Vitruvian ikizi 4638328062 / 4639548732, Q-54'e bağlı).

Görev: ZIP-TASK-12 gece kapak taraması 2026-12-28
Departman: ZIP-03 + ZIP-01
Tamamlanan işlemler: 8 yeni aktif ilan puanlandı ve rakiplerle karşılaştırıldı; 7 kept; Gold Broken Throne'a sadık yeni AI kapak eklendi ve 1. sıraya alındı (9159646869).
Doğrulanan bilgiler: geri okumada yeni kapak 1. sırada, eski 13 görselin hepsi ilanda; 203/203 aktif ilan kayıtlı.
Eksik bilgiler: Q-54 (Vitruvius kapağı) değişmedi.
Hatalar ve riskler: (1) Gümüş Broken Throne 4649008715'in kapağı da aynı 3 taşlı hatayı taşıyor; 27.12 gecesi yanlışlıkla "kept" kaydedildi (kayıtlı olduğu için bu geceki kuyruğa girmedi). (2) Altın ikizde 4. görsel 9156491893 de 3 taşlı AI görsel — silme yetkimiz yok, ilanda duruyor. (3) Başlık/açıklama "Three Black Stones" hâlâ canlı (A-084, metin değişikliği bu görevin kapsamı dışında).
Onay bekleyen işlemler: A-079/3 ve A-084 (metin düzeltmesi) BEKLİYOR.
Sonraki adım: sonraki geceler yalnız yeni aktif ilanlar + skipped ikizler (Q-54 sonrası).
Senden bekleyen: 1) Gümüş Broken Throne 4649008715 kapağını aynı yöntemle (gümüş) yeniletmemi onaylıyor musun? 2) Altın ikizdeki 3 taşlı 4. görseli (9156491893) elle kaldırmak ister misin? 3) A-084 / A-079(3) başlık+açıklama "Two Black Stones" düzeltmesi. 4) Q-54 — Vitruvian ikizi kapak promptu.
