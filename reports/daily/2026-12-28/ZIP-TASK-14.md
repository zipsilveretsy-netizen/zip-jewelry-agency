# ZIP-TASK-14 — Altın ikiz — 2026-12-28 (14:00–14:40)

Görev: ZIP-TASK-14 altın ikiz, zamanlı koşu (D-046, öncelik D-048)
Departman: ZIP-00 / ZIP-03 / ZIP-04

Tamamlanan işlemler:
- Bu koşuda altın taslak açılmadı, Etsy'ye hiçbir yazma isteği gönderilmedi. Yalnız GET (scan + 4 fetch) yapıldı. Bu yüzden ETSY_LIVE_LOCK alınmadı; kilit koşu başında da sonunda da boştu.
- **4 API yüzük bekletildi (BLOCKED_Q60).** Kuyruktaki 4 API ürünü bugün ZIP-TASK-01'in açtığı gümüş taslaklar: Heracles 4649956384, Hermes 4649958032, Spartan 4649958804, Zeus 4649963367. Dördü de iki tonlu (altın aksanlı). Q-60 açık: "Mikro Altın varyantı tüm yüzüğü mü kaplıyor, yalnız aksesuarları mı?" sorusu cevaplanmadı. Altın ikizde tamamen altın kapak ve "Gold Plated" metni, doğrulanmamış bir materyal/kapsam iddiası olur (Kural 1, Design Lock). Ayrıca Heracles REVISION'da (T-0016), Hermes ve Spartan'da metin düzeltmesi bekliyor. Kopyalanırsa düzeltilmemiş metin ikize de geçer. Kuyrukta `status=BLOCKED_Q60` yapıldı; scan bu durumu koruyor.
- 8 ürünlük hakkın 4'ü panel kopyası bekleyen kolyelere kullanıldı: fetch, Sheet revizyonu, gold.json, ChatGPT altın kapak, sadakat kontrolü. Kolyelerde create çalıştırılmadı.

| Ürün | Gümüş | Altın taslak | Kapak | Görsel / video (fetch) | Sheet revizyonu | Geri okuma |
|---|---|---|---|---|---|---|
| Free Bird Necklace | 4644436217 | panel kopyası bekliyor | 1/3 KABUL | 13 / 1 | 21×33 mm / 15 g aynı (174) | — |
| Poseidon Coin Necklace | 4644436299 | panel kopyası bekliyor | 1/3 KABUL | 13 / 1 | 23×23 mm / 10 g aynı (172) | — |
| Captive Necklace | 4648975166 | panel kopyası bekliyor | 1/3 KABUL | 11 / 1 | 20×33 mm / 11 g aynı (214) | — |
| Double Axe Necklace | 4648975286 | panel kopyası bekliyor | 2/3 KABUL | 16 / 1 | 25×42 mm / 9 g aynı (212) | — |
| Heracles / Hermes / Spartan / Zeus Ring | 4649956384 / 4649958032 / 4649958804 / 4649963367 | — (BLOCKED_Q60) | — | — | — | — |

Doğrulanan bilgiler:
- Sheet anlık görüntüsü `urunler_2026-12-28.xlsx` kullanıldı. 4 kolyede ölçü ve ağırlık gümüş metinle aynı, düzeltme gerekmedi.
- gold.json kalıbı önceki koşularla aynı. `check_gold` 4/4 GEÇTİ: 13 etiket ≤20 karakter, başlık ≤140. Metinde "real gold", 14k ya da 18k yok; "solid gold" yalnız "not solid gold" ve "solid gold on request" bağlamında geçiyor. Gümüşe özgü yüzey ifadeleri ("oxidized/antique finish", "polished") altın ilanda "micro gold plated finish" yapıldı; CHOOSE YOUR FINISH'teki gümüş seçenek açıklaması aynen bırakıldı.
- Kapak referansları: Free Bird ve Poseidon'da ilandaki altın görseller (img_02/08, img_04/02) ve gümüş kapak kullanıldı. Captive ve Double Axe'te altın görsel yok; gümüş kapak, ön yüz gerçek foto ve detay görseli kullanıldı. Kapaklar 2000×2000 `cover_gold.jpg` (depo dışı medya klasörü).
- Sadakat kontrolü: Free Bird'de kuş, hilal kanat, tüp bail ve koyu göz noktası aynı. Poseidon'da oturan figür, trident, meander bandı ve dalga motifi aynı. Captive'de düzensiz oval, çukurlar ve "#" parmaklıklı pencere aynı (pencere biraz büyük, kabul edilebilir). Double Axe deneme 1 RED: kiril yazıt bozuktu ("САВАА БОЛАМ", "ПРБДКАМ"). Deneme 2'de yazıt gerçek ürünle aynı ("СЛАВА БОГАМ И" / "ПРЕДКАМ НАШИМ"). Hiçbir kapakta ek yazı, taş, filigran, el ya da insan yok.

Eksik bilgiler: Q-60 cevabı (4 yüzük için).

Hatalar ve riskler:
- 429, CAPTCHA ya da unusual activity olmadı. Sheet'e ve Drive'a yazılmadı. Ücretli API kullanılmadı (ChatGPT web, Zip Silver hesabı).
- ChatGPT referansları geçici olarak git dışı bir klasörden yüklendi, sonra silindi. Medya depoya girmedi.

Onay bekleyen işlemler: yok. Taslakları yayına Samet alır (D-021).
Kalan kuyruk: API PENDING 0 (4 yüzük BLOCKED_Q60). 16 kolye (panel_copy) panel kopyası bekliyor; **16'sının da metni ve altın kapağı hazır.**
Sonraki adım: Q-60 cevaplanınca 4 yüzüğün durumu PENDING'e alınır ve sonraki 14:00 koşusunda ikizleri açılır. Cevap "yalnız aksesuarlar kaplanıyor" olursa altın ikiz kapak ve metni ona göre yazılır ya da ikiz hiç açılmaz. Kopya ID'si gelen kolyeye `fill <silver_id> <copy_id>` uygulanır.

Senden bekleyen:
1. Q-60'ı firma sahibine sor: Heracles, Hermes, Spartan ve Zeus yüzüklerinde Mikro Altın varyantı tüm yüzüğü mü kaplıyor, yalnız aksesuarları mı? 4 altın ikiz bu cevabı bekliyor.
2. 16 kolyeyi Etsy panelinde Copy yapıp kopya ID'lerini ilet (metin ve kapak hazır): Chinese Dragon, Miraculous Medal, Seal, Life is Beautiful, Armored Skull, Spartan, Samurai Moon, Ouroboros, Memento Mori, Kipchak, Medieval Sword, Bullet Skull, Free Bird, Poseidon Coin, Captive, Double Axe.
