Görev: ZIP-TASK-14 altın ikiz, zamanlı koşu 2026-12-23 14:00 (D-046, öncelik D-048)
Departman: ZIP-00 / ZIP-03 / ZIP-04 / ZIP-06

Tamamlanan işlemler: 3 altın TASLAK açıldı (state=draft, yayın yok). Gümüş ilanlara dokunulmadı. Varyant yapısı ve fiyatlar gümüşle aynı (90 varyant).
- Yükleme engeli çözüldü: referanslar `~/zip-media` yerine çalışma klasöründeki `products/<slug>/07_FINAL_ETSY_IMAGES` dosyalarından yüklendi. Kopyalama yapılmadı.
- Öncelik (D-048): Benedictus dini temalı olduğu için ilk sırada işlendi, ardından en eski ürünler geldi.
- 8 ürünün 8'ine de ChatGPT altın kapak üretildi ve sadakat kontrolünde 1/3 denemede KABUL aldı. 3'ü indirildi; 5'i Chrome'un çoklu indirme engeline takıldı.
- Yeni gümüş ilanlar (Benedictus, Mızrak, Antik Desen) için fetch + gold.json + order.json yapıldı.

| Ürün | Gümüş | Altın taslak | Kapak | Görsel / video | Sheet revizyonu | Geri okuma |
|---|---|---|---|---|---|---|
| Benedictus Winged Monk Ring | 4646742899 | **4646951511** | 1/3 KABUL (haleli keşiş, kanatlar, çerçeve, burgu bordür) | 14 / 1 | 10 mm / 12 g aynı (satır 208) | TAMAM |
| Leonidas Ring | 4644345728 | **4646953095** | 1/3 KABUL (hoplitler, mızrak, lambda kalkan) | 16 / 1 | 9 mm / 12 g aynı (162) | TAMAM |
| Poseidon Ring | 4644346264 | **4646954533** | 1/3 KABUL (gümüş yüz + altın taç ve yan süs, referanstaki gibi iki renkli) | 17 / 1 | 27 mm / 27 g aynı (164) | TAMAM |
| Song of Leaves Ring | 4644346858 | — PENDING | 1/3 KABUL, indirilemedi | hazır | 12 mm / 8 g aynı (168) | — |
| Honeycomb Bee Ring | 4644353939 | — PENDING | 1/3 KABUL, indirilemedi | hazır | 13 mm / 8 g aynı (178) | — |
| Two Stone Pinky Ring | 4644354421 | — PENDING | 1/3 KABUL, indirilemedi | hazır | 9 mm / 7 g aynı (180) | — |
| Spear Ring | 4646734760 | — PENDING | 1/3 KABUL, indirilemedi | 12 / 1 hazır | 8,5 mm / 10 g aynı (182) | — |
| Ancient Pattern Bracelet | 4646736118 | — PENDING | 1/3 KABUL, indirilemedi | 14 / 1 hazır (14 varyant) | 12 mm / 40 g aynı (186) | — |

Doğrulanan bilgiler: Sheet anlık görüntüsü `urunler_2026-12-23.xlsx`. 8 üründe genişlik ve ağırlık gümüş metinle aynı, düzeltme gerekmedi. Görsel sırası şöyle: altın kapak, gümüş ilanın görselleri (ham gerçek fotolar dahil), gümüş AI kapağı ve en sonda ambalaj fotosu (D-041). Son görselin ambalaj fotosu olduğu otomatik karşılaştırmayla doğrulandı.
Eksik bilgiler: yok.

Hatalar ve riskler:
- Chrome, chatgpt.com'dan 3 indirmeden sonra gelen indirmeleri engelledi; ChatGPT'nin kendi indirme düğmesi de çalışmadı (21.12'deki engelle aynı). Engeli aşmak için başka bir yol denenmedi. Kapaksız taslak açılmasın diye (21.12 uygulaması) 5 ürün PENDING bırakıldı. Kapakların ChatGPT sohbet bağlantıları `operations/gold_twins/<id>/cover_pending.json` dosyalarında; sonraki koşu kapağı yeniden üretmeden indirip create çalıştırabilir.
- 429, CAPTCHA ya da unusual activity olmadı. ETSY_LIVE_LOCK alındı (push edildi) ve koşu sonunda bırakıldı. Sheet ve Drive'a yazılmadı.
- Kolye (panel_copy) hazırlığı bu koşuda yapılmadı, çünkü ChatGPT görsel kotası 8 API ürününe harcandı.

Onay bekleyen işlemler: yok.
Kalan kuyruk: 6 API ürünü PENDING. Bunların 5'inin kapağı ChatGPT'de hazır, yalnız indirme + create kalıyor; Snake Skin henüz başlanmadı. 14 kolye panel kopyası bekliyor.
Sonraki adım: yarın 14:00'te 5 kapağı sohbetlerden indirip taslakları açmak (indirme engeli kalkarsa), ardından Snake Skin ve kolye hazırlıkları.

Senden bekleyen:
1. Chrome'da chatgpt.com için "Otomatik indirmeler" iznini aç (Ayarlar → Gizlilik ve güvenlik → Site ayarları → Ek izinler → Otomatik indirmeler → chatgpt.com: İzin ver). Açılmadıkça her koşuda yalnız 3–4 kapak indirilebiliyor.
2. 3 yeni altın taslağı (Benedictus 4646951511, Leonidas 4646953095, Poseidon 4646954533) Etsy'de kontrol edip yayınla.
3. Kolyeler için panelde Copy yapıp kopya ID'lerini ilet.
