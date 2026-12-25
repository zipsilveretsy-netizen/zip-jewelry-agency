# ZIP-TASK-14 — Altın ikiz — 2026-12-25 (14:01–14:28)

Görev: ZIP-TASK-14 altın ikiz, zamanlı koşu (D-046, öncelik D-048)
Departman: ZIP-00 / ZIP-03 / ZIP-04 / ZIP-06

Tamamlanan işlemler: 8 altın TASLAK açıldı (state=draft, yayın yok). Gümüş ilanlara ve canlı ilanlara dokunulmadı. Varyant yapısı ve fiyatlar gümüşle aynı (90 varyant).
- Koşu başında ETSY_LIVE_LOCK ZIP-00'daydı (Aleksandra mesajı). 14:01'de ilk rapor "atlandı" diye yazıldı. ZIP-00 kilidi 14:02'de bıraktı. Ardından kilit ZIP-14 adına alındı (push edildi) ve koşu yapıldı.
- Her ürün için şu adımlar yapıldı: fetch, Sheet revizyonu, gold.json, order.json, ChatGPT altın kapak, sadakat kontrolü, create --dry-run, create. Etsy istekleri arasında en az 60 sn bırakıldı.
- Kuyrukta dini temalı API ürünü yok (D-048). Sıra eskiden yeniye.

| Ürün | Gümüş | Altın taslak | Kapak | Görsel / video | Sheet revizyonu | Geri okuma |
|---|---|---|---|---|---|---|
| Skull Snake and Rose Ring | 4647047654 | **4648297506** | 1/3 KABUL | 12 / 1 | 9 mm / 10 g aynı (194) | TAMAM |
| Skull Solitaire Ring | 4647053508 | **4648298010** | 1/3 KABUL | 13 / 1 | 11 mm / 9 g aynı (206) | TAMAM |
| Mountain Ring | 4647055213 | **4648298598** | 1/3 KABUL (ref: ilandaki altın render) | 15 / 1 | 11 mm / 7 g aynı (192) | TAMAM |
| Stratium Ring | 4647056251 | **4648299166** | 1/3 KABUL | 11 / 1 | 8 mm / 10 g aynı (196) | TAMAM |
| Majestic Signet Ring | 4647059583 | **4648308431** | 1/3 KABUL | 14 / 1 | 18 mm / 12 g aynı (198) | TAMAM |
| Koi Fish Ring | 4647060127 | **4648300476** | 1/3 KABUL | 13 / 1 | 9,5 mm / 10 g aynı (200) | TAMAM |
| Gothic Royal Ring | 4647060709 | **4648301084** | 2/3 KABUL (1. deneme RED: kıvrımlar fazla simetrik) | 14 / 1 | 19 mm / 12 g aynı (202) | TAMAM |
| Masonic Ring | 4647061185 | **4648301712** | 1/3 KABUL | 15 / 1 | 19 mm / 12 g aynı (204) | TAMAM |

Doğrulanan bilgiler:
- Sheet anlık görüntüsü `urunler_2026-12-25.xlsx` kullanıldı. 8 üründe genişlik ve ağırlık gümüş metinle aynı, düzeltme gerekmedi.
- Görsel sırası: altın kapak, Mountain'da ilandaki altın render, ham gerçek fotolar, gümüş render ve gümüş AI kapağı, bilgi kartları, en sonda ambalaj fotosu (D-041).
- Video gümüş ilandan alındı.
- Açıklamalarda "real gold", 14k ya da 18k yok. "Pictured in 925 Sterling Silver" satırı yerine şu yazıldı: "Cover pictured in Micro Gold Plated finish (digital mockup); other photos show 925 Sterling Silver".

Eksik bilgiler: yok.

Hatalar ve riskler:
- 429, CAPTCHA ya da unusual activity olmadı. Kilit bırakıldı. Sheet ve Drive'a yazılmadı. Sheet boyamasını ZIP-TASK-01 yapıyor.
- Stratium: gümüş ilanın 2. görselinde (img_02) Google Gemini filigranı var (LESSONS 23.12). Bu görsel altın ikize konmadı ve referans olarak kullanılmadı. **Gümüş ilan 4647056251'de görsel hâlâ duruyor.**
- Gothic Royal: gümüş başlıkta taş adı ("Dark Blue Cubic Zirconia") geçiyor, bu D-025'e aykırı. Altın başlıkta "Dark Blue Stone" yazıldı, gümüş ilana dokunulmadı.
- Kolyeler (panel_copy) bu koşuda hazırlanmadı, çünkü koşu başına sınır 8 ürün.

Onay bekleyen işlemler: yok.
Kalan kuyruk: API PENDING kalmadı (**API altın ikiz kuyruğu tamamlandı**). 14 kolye (panel_copy) panel kopyası bekliyor.
Sonraki adım: Yarın 14:00 koşusunda kolyeler için fetch, gold.json ve altın kapak hazırlanacak (en çok 8). Kopya ID'si gelen kolyeye `fill` uygulanacak.

Senden bekleyen:
1. 8 yeni altın taslağı Etsy'de kontrol edip yayınla: 4648297506, 4648298010, 4648298598, 4648299166, 4648308431, 4648300476, 4648301084, 4648301712.
2. Stratium gümüş ilanındaki (4647056251) Gemini filigranlı 2. görseli kaldırmamı ya da değiştirmemi istiyor musun? Canlı ilan düzenlemesi olduğu için onayın gerekiyor.
3. Kolyeler için panelde Copy yapıp kopya ID'lerini ilet.
