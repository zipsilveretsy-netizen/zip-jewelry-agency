# ZIP-TASK-14 — Altın ikiz — 2026-12-30 (14:00–15:05)

Görev: ZIP-TASK-14 altın ikiz, zamanlı koşu (D-046, öncelik D-048)
Departman: ZIP-00 / ZIP-03 / ZIP-04 / ZIP-06

Tamamlanan işlemler:
- git pull yapıldı, `scan` çalıştırıldı: 215 ilan, 93 eşli, 25 eksik ikiz (5 API, 20 panel_copy). Bugün 429, CAPTCHA ya da unusual activity olmadı (ZIP-TASK-18'de de 429 yok).
- 8 ürün işlendi: fetch, Sheet revizyonu, ChatGPT altın kapak ve sadakat kontrolü. 1 altın taslak açıldı.
- ETSY_LIVE_LOCK create'ten önce alındı ve push edildi (d330879), koşu sonunda bırakıldı.

| Ürün | Gümüş | Altın taslak | Kapak | Görsel / video | Sheet revizyonu | Geri okuma |
|---|---|---|---|---|---|---|
| Arcus Cuff Bracelet | 4650747607 | **4651742294** (draft) | 1/3 KABUL | 10 (altın kapak + 9 gümüş: 4 ham foto, son görsel ambalaj) / 1 | 12,5 mm / 45 g aynı (230) | TAMAM (6 varyant aynı) |
| Heracles Ring | 4649956384 | — BLOCKED_SOLID_GOLD | 1/3 KABUL | 11 / 1 (fetch) | 31 mm / 20 g aynı (240) | — |
| Hermes Winged Ring | 4649958032 | — BLOCKED_SOLID_GOLD | 1/3 KABUL | 13 / 1 | 32 mm / 21 g aynı (244) | — |
| Spartan Warrior Ring | 4649958804 | — BLOCKED_SOLID_GOLD | 2/3 KABUL | 11 / 1 | 26 mm / 15 g aynı (246) | — |
| Zeus Ring | 4649963367 | — BLOCKED_SOLID_GOLD | 1/3 KABUL | 13 / 1 | 34 mm / 24 g aynı (242) | — |
| Poseidon Necklace | 4650435334 | panel kopyası bekliyor | 1/3 KABUL | 11 / 1 | 18×28 mm / 12 g aynı (232) | — |
| Zeus Necklace | 4650441097 | panel kopyası bekliyor | 1/3 KABUL | 10 / 1 | 18×30 mm / 10 g aynı (238) | — |
| Medusa Necklace | 4650441259 | panel kopyası bekliyor | 1/3 KABUL | 10 / 1 | 20×33 mm / 13 g aynı (236) | — |

Doğrulanan bilgiler:
- Sheet anlık görüntüsü `urunler_2026-12-30.xlsx` kullanıldı. 8 üründe de ölçü ve ağırlık gümüş metinle aynı, düzeltme gerekmedi.
- gold.json yazıldı (Arcus + 3 kolye). `check_gold` 4/4 GEÇTİ. Metinde "real gold", 14k ya da 18k yok; "solid gold" yalnız "not solid gold" ve "solid gold on request" bağlamında geçiyor.
- Sadakat kontrolü: Arcus'ta halka içinde haçlar, fleur-de-lis, boncuklu kenarlar ve açık uç aynı. Heracles'te sakal, başlık kıvrımları, çark ve blok aksesuarlar aynı. Hermes'te güneş amblemi, iki kanat ve omuzdaki kadüse aynı. Spartan deneme 1 RED: omuz dokusu düzenli pullara dönüşmüştü. Deneme 2'de gerçek üründeki gibi çatlak taş dokusu, miğfer çatlakları ve haç var. Zeus yüzükte defne tacı, bukleler ve sakal aynı. Poseidon kolyede taç ve oymalı bail aynı. Zeus kolyede taç ya da şimşek eklenmedi. Medusa kolyede yılan saçlar ve boyna dolanan yılanlar aynı. Hiçbir kapakta ek yazı, taş, filigran, el ya da insan yok.

Eksik bilgiler: Q-64 cevabı (4 yüzük). Q-63'te Medusa ve Zeus kolye ağırlığı (site 18/12 g, Sheet 13/10 g) açık; altın metinde de Sheet değeri yazıldı (D-044).

Hatalar ve riskler:
- **Yüzükler bekletildi (Q-64):** 4 gümüş yüzüğe bugün ZIP-TASK-18 ile 14K/18K/24K Solid Gold eklendi (225 varyant). İkiz envanteri birebir kopyalandığı için som altın iki ilanda olurdu; bu D-055'teki "her ürün bir kez" kuralıyla çelişiyor. Ayrıca açıklamadaki "14K, 18K and 24K" ifadesi check_gold'da yasak. Kapaklar hazır; gold.json karara göre yazılacak.
- Arcus gümüş ilanındaki "Gold solidity: Gold plated + Solid gold" niteliği altın taslağa da aynen kopyalandı (D-034 uygulaması). Kelepçede som altın varyantı yok. Yayından önce bakılması iyi olur.
- Sheet boyama yapılmadı: zamanlı görev Sheet'e yazmayı yasaklıyor, yeni taslak da active değil.
- Sheet'e ve Drive'a yazılmadı. Ücretli API kullanılmadı (ChatGPT web, Zip Silver). ChatGPT referansları geçici klasörden yüklenip silindi; medya depoya girmedi.

Onay bekleyen işlemler: Gold Plated Arcus 4651742294 yayına hazır (yayını Samet yapar, D-021).
Kalan kuyruk: API: 4 yüzük BLOCKED_SOLID_GOLD, PENDING 0. panel_copy PENDING 20; 19'unun metni ve kapağı hazır, Hermes Kanatlı Kolye 4650441375 yarın hazırlanacak.
Sonraki adım: Q-64 cevaplanınca 4 yüzüğün gold.json'u yazılır ve create çalışır (A seçilirse gold_twin.py'ye 2 materyalle envanter filtresi eklenmesi gerekir). Kopya ID'si gelen kolyeye `fill` uygulanır.

Senden bekleyen:
1. Q-64: Som altın almış gümüş yüzüklerin altın ikizi nasıl açılsın? (A) ikizde yalnız 925 / Micro Gold Plated olsun, (B) 5 materyal birebir kopyalansın, (C) ikiz açılmasın.
2. Gold Plated Arcus 4651742294 taslağını kontrol edip yayınla.
3. 19 kolyeyi panelde Copy yapıp kopya ID'lerini ilet. Bugünkü 3 kolye: Poseidon 4650435334, Zeus 4650441097, Medusa 4650441259 (diğer 16'sı 2026-12-28 raporunda).
