# ZIP-TASK-14 — Altın ikiz — 2027-01-01 (14:00–14:20)

Görev: ZIP-TASK-14 altın ikiz, zamanlı koşu (D-046, öncelik D-048)
Departman: ZIP-00 / ZIP-03 / ZIP-04 / ZIP-06

Tamamlanan işlemler:
- git pull yapıldı. `scan`: 225 ilan, 97 eşli, 27 ikizi eksik (API'de 2 PENDING: bugün açılan Kıpçak ve Ejderhanın Öfkesi gümüş taslakları). 429, CAPTCHA ya da unusual activity olmadı.
- 2 altın taslak açıldı (aşağıda). ETSY_LIVE_LOCK ilk create'ten önce alındı ve push edildi (26e8d33), koşu sonunda bırakıldı.
- Dini temalı PENDING ürün yoktu (D-048 önceliği uygulanacak ürün çıkmadı).

| Ürün | Gümüş | Altın taslak | Kapak | Görsel / video | Sheet revizyonu | Geri okuma |
|---|---|---|---|---|---|---|
| Kipchak Warrior Ring | 4652973333 | **4653089302** (draft) | 1/3 KABUL | 17 (altın kapak + 16 gümüş: 5 ham foto, son görsel ambalaj) / 1 | 25 mm / 14 g, Sheet ile aynı (254–255) | TAMAM (90 varyant aynı) |
| Dragon's Fury Ring | 4652973789 | **4653096649** (draft) | 1/3 KABUL | 16 (altın kapak + 15 gümüş: 3 ham foto, son görsel ambalaj) / 1 | 10 mm / 11 g, Sheet ile aynı (256–257) | TAMAM (90 varyant aynı) |

Doğrulanan bilgiler:
- Sheet anlık görüntüsü `urunler_2027-01-01.xlsx`. Ölçü/ağırlık gümüş metinle aynı; düzeltme gerekmedi.
- gold.json 2/2 `check_gold` GEÇTİ (dry-run hata 0). "real gold", 14k, 18k yok; "solid gold" yalnız "not solid gold" / "solid gold on request" bağlamında.
- Sadakat: Kıpçak — sivri külah ve sırt, alında iki perçin, iki yan rozet, zincir zırh, kıvrık bıyık, omuz düğüm motifleri aynı. Ejderha — iki parlak kenar rayı, sola bakan açık ağızlı baş, geriye yatık boynuzlar, üstten kavis yapan boynuz/bıyık, yele, koyu dokulu zemin aynı. Ek yazı, taş, filigran, el, insan yok.
- 20 panel_copy kolyenin gold.json + cover_gold.jpg'si hazır (yeni hazırlık gerekmedi).

Eksik bilgiler: Q-64, Q-65 cevapları. Q-66 (ağırlık site↔Sheet farkı) — altın ikizlerde de Sheet değeri kullanıldı.

Hatalar ve riskler:
- Gümüş ilanlar (4652973333, 4652973789) de henüz taslak; altınlar gümüşlerle birlikte yayınlanmalı.
- Q-66'da Sheet yanlış çıkarsa düzeltme altın ikizlere de uygulanmalı.
- Sheet ve Drive'a yazılmadı, Sheet boyama yapılmadı (zamanlı görev yasağı; yeni taslaklar active değil). Ücretli API yok; kapaklar ChatGPT web (Zip Silver). Referans görseller geçici klasörden silindi; medya depoya girmedi.

Onay bekleyen işlemler: Gold Plated Kipchak 4653089302 ve Gold Plated Dragon's Fury 4653096649 yayına hazır; yayını Samet yapar (D-021).
Kalan kuyruk: API PENDING 0 (beklemede 5: 4 × BLOCKED_SOLID_GOLD/Q-64, Başmelekler BLOCKED_Q65). panel_copy PENDING 20, hepsi hazır. Yeniden tarama: 227 ilan, 99 eşli, 25 eksik.
Altın ikiz kuyruğunda API tarafında PENDING kalmadı; kalanlar karar ya da panel kopyası bekliyor.
Sonraki adım: Q-64/Q-65 cevabı gelince create; kopya ID'si gelen kolyeye `fill`.

Senden bekleyen:
1. Gold Plated Kipchak 4653089302 ve Dragon's Fury 4653096649 taslaklarını gümüşleriyle (A-098, A-099) birlikte kontrol edip yayınla.
2. Q-64: Som altınlı 4 yüzüğün ikizi için A / B / C.
3. Q-65: Başmelekler iç yüzey yazısı var mı?
4. 20 kolyeyi panelde Copy yapıp kopya ID'lerini ilet.
