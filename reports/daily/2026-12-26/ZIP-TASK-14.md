# ZIP-TASK-14 — Altın ikiz — 2026-12-26 (14:00–14:50)

Görev: ZIP-TASK-14 altın ikiz, zamanlı koşu (D-046)
Departman: ZIP-00 / ZIP-03 / ZIP-04

Tamamlanan işlemler:
- Kuyrukta `method=api` PENDING ürün yok. Bu yüzden Etsy'ye yazma yapılmadı, create çalıştırılmadı ve ETSY_LIVE_LOCK alınmadı. Kullanılan Etsy erişimi yalnız resmi API ile fetch okuması oldu.
- 8 kolye (panel_copy) için hazırlık yapıldı. 3'ünün gold.json'u önceden vardı, bunlara altın kapak üretildi. 5'ine fetch, Sheet revizyonu, gold.json ve altın kapak yapıldı.
- Kapaklar ChatGPT web'de (Zip Silver, Plus) üretildi. Referanslar `products/<slug>/…/refs` klasöründen yüklendi. Her kapak 2000×2000 `cover_gold.jpg` olarak `~/zip-media/gold_twins/<id>/` klasörüne kondu. fetch'ler arasında 60 sn bırakıldı.

| Ürün | Gümüş | Altın taslak | Kapak | Görsel / video | Sheet revizyonu | Geri okuma |
|---|---|---|---|---|---|---|
| Life is Beautiful Coin Necklace | 4640063098 | panel kopyası bekliyor | 1/3 KABUL | 14 / 1 (22.12 fetch) | 25×27 mm / 11 g aynı (104) | — |
| Armored Skull Necklace | 4640069413 | panel kopyası bekliyor | 2/3 KABUL (1. RED: halkaya fazladan silindir bağlantı eklenmişti) | 11 / 1 | 12×39 mm / 9 g aynı (122) | — |
| Spartan Warrior Necklace | 4640069541 | panel kopyası bekliyor | 1/3 KABUL | 11 / 1 | 23×28 mm / 11 g aynı (118) | — |
| Samurai Moon Necklace | 4640966272 | panel kopyası bekliyor | 2/3 KABUL (1. RED: sağdaki çiçekler büyütülmüştü) | 14 / 1 | 27×29 mm / 7 g aynı (134) | — |
| Ouroboros Dragon Necklace | 4640975647 | panel kopyası bekliyor | 1/3 KABUL | 13 / 1 | 25×29 mm / 11 g aynı (136) | — |
| Memento Mori Necklace | 4642295564 | panel kopyası bekliyor | 1/3 KABUL (kemer ucundaki küçük pim belirgin değil, küçük fark) | 11 / 1 | 27×27 mm / 10 g aynı (150) | — |
| Kipchak Warrior Necklace | 4642306159 | panel kopyası bekliyor | 1/3 KABUL | 13 / 1 | 17×33 mm / 8 g aynı (152) | — |
| Medieval Sword Necklace | 4644429394 | panel kopyası bekliyor | 1/3 KABUL | 13 / 1 | 16×50 mm / 7 g aynı (176) | — |

Doğrulanan bilgiler:
- Sheet anlık görüntüsü `urunler_2026-12-26.xlsx` kullanıldı. 8 kolyede ölçü ve ağırlık gümüş metinle aynı, düzeltme gerekmedi.
- gold.json kalıbı önceki kolyelerle (Seal/Spartan) aynı: giriş altın vurgulu, "Base Material: 925 Sterling Silver · Finish: Micro Gold Plated (also available in oxidized 925 sterling silver)", "Surface: micro gold plated finish", "Gold plating is a surface finish; it is not solid gold." Metinlerde "real gold", 14k ya da 18k yok. Başlıklar 140 karakterin altında, her üründe 13 benzersiz etiket var.
- Ouroboros ve Medieval Sword: gümüş hikâyedeki "oxidized … surface" cümlesi altın ilanda yanıltıcı olmasın diye "in the oxidized silver option …" olarak yazıldı. Başka bir bilgi değiştirilmedi.
- Kapaklarda yazı yalnız ürünün kendi yazısı olarak var (Life is Beautiful'da Yunanca yazı, Memento Mori'de "Memento Mori"). Ek yazı, filigran, el ya da insan yok.

Eksik bilgiler: yok.

Hatalar ve riskler:
- 429, CAPTCHA ya da unusual activity olmadı. Sheet'e, Drive'a ve Etsy'ye yazılmadı.
- Kolyelerde order.json hazırlanmadı. `fill` komutu yalnız başlık, açıklama, etiket ve altın kapağı yazıyor; diğer görseller panel kopyasından geliyor.

Onay bekleyen işlemler: yok (create yok).
Kalan kuyruk: API PENDING kalmadı. 14 kolye panel kopyası bekliyor. 11'inin metni ve kapağı hazır. 3'ü hazırlanmadı: Bullet Skull 4644429672, Free Bird 4644436217, Poseidon Coin 4644436299.
Sonraki adım: Yarın 14:00 koşusunda kalan 3 kolye hazırlanacak. Kopya ID'si gelen kolyeye `fill <silver_id> <copy_id>` uygulanacak.

Senden bekleyen:
1. 11 kolyenin metni ve altın kapağı hazır: Chinese Dragon, Miraculous Medal, Seal, Life is Beautiful, Armored Skull, Spartan, Samurai Moon, Ouroboros, Memento Mori, Kipchak, Medieval Sword. Etsy panelinde bunları Copy yapıp kopya ID'lerini ilet; ajans `fill` ile altın ikizi tamamlar.
