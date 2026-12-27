# ZIP-TASK-14 — Altın ikiz — 2026-12-27 (14:02–14:30)

Görev: ZIP-TASK-14 altın ikiz, zamanlı koşu (D-046, öncelik D-048)
Departman: ZIP-00 / ZIP-03 / ZIP-04 / ZIP-06

Tamamlanan işlemler:
- 7 altın TASLAK açıldı (state=draft, yayın yok). Gümüş ve canlı ilanlara dokunulmadı. Varyant yapısı ve fiyatlar gümüşle aynı (90 varyant). Bu ürünler 26.12'de açılan p7 yüzükleri; kuyrukta dini temalı API ürünü yoktu (D-048), sıra eskiden yeniye.
- ETSY_LIVE_LOCK koşu başında boştu. ZIP-14 adına alındı (edeaf26, push edildi), koşu sonunda bırakıldı.
- Her ürün için şu adımlar yapıldı: fetch, Sheet revizyonu, gold.json, ChatGPT altın kapak, sadakat kontrolü, order.json, create --dry-run, create. Ürünler arasında 60 sn'den fazla süre bırakıldı.
- 8. hak bir kolyeye kullanıldı (panel_copy): Bullet Skull için fetch, gold.json ve cover_gold.jpg hazırlandı. Bu kolye için create çalıştırılmadı.

| Ürün | Gümüş | Altın taslak | Kapak | Görsel / video | Sheet revizyonu | Geri okuma |
|---|---|---|---|---|---|---|
| Medusa Ring | 4648991030 | **4649436298** | 1/3 KABUL | 13 / 1 | 35 mm / 21 g aynı (210) | TAMAM |
| Black Crater Ring | 4648997710 | **4649445685** | 1/3 KABUL | 14 / 1 | 17 mm / 11 g aynı (218) | TAMAM |
| Broken Throne Ring | 4649008715 | **4649438186** | 1/3 KABUL | 13 / 1 | 13 mm / 10 g aynı (220) | TAMAM |
| Viking Signet Ring | 4649012073 | **4649447537** | 1/3 KABUL | 9 / 1 | 11 mm / 9 g aynı (222) | TAMAM |
| Dragon Scale Ring | 4649014522 | **4649439960** | 1/3 KABUL | 11 / 1 | 8 mm / 10 g aynı (228) | TAMAM |
| Joker Card Signet Ring | 4649015501 | **4649440870** | 1/3 KABUL | 13 / 1 | 20 mm / 14 g aynı (224) | TAMAM |
| Dragon Skin Ring | 4649019041 | **4649441808** | 1/3 KABUL | 11 / 1 | 8,5 mm / 10 g aynı (226) | TAMAM |
| Bullet Skull Necklace (kolye) | 4644429672 | panel kopyası bekliyor | 1/3 KABUL | 15 / 1 (fetch) | 8×25 mm / 8 g aynı (170) | — |

Doğrulanan bilgiler:
- Sheet anlık görüntüsü `urunler_2026-12-27.xlsx` kullanıldı. 8 üründe ölçü ve ağırlık gümüş metinle aynı, düzeltme gerekmedi.
- Görsel sırası: altın kapak, gümüş ilanın görselleri sırasıyla (AI kapak, ham gerçek fotolar, bilgi kartları), en sonda ambalaj fotosu (D-041). Her üründe en az 3 düzenlenmemiş gerçek foto var. Video gümüş ilandan alındı.
- Kapak referansı olarak gümüş AI kapak, ön yüz gerçek foto ve yan foto kullanıldı. İlanlarda gerçek altın foto ya da altın render yoktu. Kapaklar referansla yan yana kontrol edildi; figür, taş sayısı, yazı ve oran aynı. Joker'deki "JOKER" yazısı ürünün kendi yazısı. Ek yazı, filigran, el ya da insan yok.
- gold.json kalıbı önceki koşularla aynı: altın vurgulu giriş, "Base Material: 925 Sterling Silver · Finish: Micro Gold Plated (also available in oxidized 925 sterling silver)", "Gold plating is a surface finish; it is not solid gold." ve "Cover pictured in Micro Gold Plated finish (digital mockup)". Metinlerde "real gold", 14k ya da 18k yok.
- Altın ilanda yanıltıcı olmasın diye yalnız şu ifadeler uyarlandı. Medusa ve Bullet Skull: hikâyedeki "oxidized/dark silver" cümlesi "in the oxidized silver option" bağlamına alındı. Dragon Scale: "oxidized channel" ifadesi "recessed channel (oxidized in the 925 Sterling Silver option)" olarak yazıldı. Joker: "piece of silver" yerine "piece of jewelry" yazıldı.

Eksik bilgiler: yok.

Hatalar ve riskler:
- 429, CAPTCHA ya da unusual activity olmadı. Sheet'e ve Drive'a yazılmadı. Sheet boyamasını ZIP-TASK-01 yapıyor.
- ChatGPT referansları depo içindeki `products/<slug>/VISUAL_PRODUCTION/10_AI_MOCKUPS/refs/` klasöründen yüklendi. Bu klasör git dışı (.gitignore).
- Bullet Skull kapağında Chrome bağlantısı bir kez koptu. Prompt yalnız bir kez gönderilmişti, görsel sayfadan indirildi. Tekrar gönderim yapılmadı.

Onay bekleyen işlemler: yok. Taslakları yayına Samet alır (D-021).
Kalan kuyruk: **API PENDING kalmadı.** 16 kolye (panel_copy) panel kopyası bekliyor. 12'sinin metni ve kapağı hazır. 4'ü hazırlanmadı: Free Bird 4644436217, Poseidon Coin 4644436299, Captive 4648975166, Double Axe 4648975286.
Sonraki adım: Yarın 14:00 koşusunda kalan 4 kolye hazırlanacak. Kopya ID'si gelen kolyeye `fill <silver_id> <copy_id>` uygulanacak.

Senden bekleyen:
1. 7 yeni altın taslağı kontrol edip yayına alabilirsin: 4649436298, 4649445685, 4649438186, 4649447537, 4649439960, 4649440870, 4649441808.
2. Metni ve altın kapağı hazır 12 kolyeyi Etsy panelinde Copy yapıp kopya ID'lerini ilet: Chinese Dragon, Miraculous Medal, Seal, Life is Beautiful, Armored Skull, Spartan, Samurai Moon, Ouroboros, Memento Mori, Kipchak, Medieval Sword, Bullet Skull. Ajans `fill` ile altın ikizleri tamamlar.
