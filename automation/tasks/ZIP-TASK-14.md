# ZIP-TASK-14 — Altın ikiz (Gold Plated) taslak ilanlar (D-046)

Samet (2026-12-15): "ürün hem normal 925 ayar olarak açılmalı hem de micro altın kaplama olarak… geçmiş ürünleri tarayıp micro altın kaplama olarak açılmamışsa drafta ekle."

Her ürün mağazada iki ilanla durur: gümüş ilan + **"Gold Plated …"** ilanı. Varyant yapısı ve fiyatlar ikisinde aynıdır (925 Sterling Silver / Micro Gold Plated). Altın ilanı farklı kılan dört şey: başlık, 13 etiket, açıklama (altın vurgulu) ve 1. sıradaki **altın kapak** (ChatGPT mockup, D-040). Kalan görseller ve video gümüş ilandan kopyalanır.

Araç: `automation/scripts/gold_twin.py` · Kuyruk: `operations/gold_twins/GOLD_TWIN_QUEUE.json` · Medya: `~/zip-media/gold_twins/<silver_id>/` (depo dışı).

## Zamanlama
Önerilen zamanlı görev `zip-task-14-gold-twins` (Samet onayı bekliyor, kurulmadı): her gün 14:00, koşu başına **en çok 8 ürün** (ChatGPT görsel sınırı + Etsy hızı). Yeni gelen gümüş ilanlar tarama ile kendiliğinden kuyruğa girer, yani her yeni ürünün altın ikizi de bu görevle açılır.

## Adımlar (ürün başına)
0. Koşu başında: `git pull`, `python gold_twin.py scan` (salt okuma, ilerleme korunur). Sıra: `method=api` ve `status=PENDING`, önce aktif olanlar.
1. `python gold_twin.py fetch <silver_id>`: gümüş ilanı, görselleri ve videoyu indirir.
2. **gold.json** yaz (`operations/gold_twins/<silver_id>/gold.json`), İngilizce:
   - title: `Gold Plated <gümüş başlığın ilk bölümü>, 925 Sterling Silver …` (≤140 karakter, gümüş başlıktaki anahtar kelimeleri koru).
   - tags: 13 benzersiz etiket (≤20 karakter); altın odaklı olanları öne al (`gold … ring`, `gold plated ring`, `gold signet ring` …), ürüne özgü olanları koru.
   - description: gümüş açıklamanın tüm bilgileri **aynen** (ölçü, ağırlık, tasarım detayı, hikâye, CHOOSE YOUR FINISH, SOLID GOLD ON REQUEST, ölçü, üretim/kargo, bakım, iade, hakkımızda). Yalnız giriş ve DETAILS altın vurgulu: "Base Material: 925 Sterling Silver · Finish: Micro Gold Plated (also available in oxidized 925 sterling silver)". Yeni bilgi uydurulmaz. "solid gold" yalnız "not solid gold" / "solid gold on request" bağlamında geçer; "real gold", 14k ya da 18k yazılmaz (D-002, D-034, D-035).
3. **Altın kapak (ChatGPT web, Zip Silver hesabı; ücretli API yok):** referans olarak ilandaki gerçek altın foto varsa onu, yoksa altın render ya da kapak, artı en detaylı ön yüz ve yan görsel (≤1400 px, toplam <10 MB). Prompt: ZIP-TASK-12 "Onaylı örnek prompt" kalıbı, ürünün temasına uygun sahne + STRICT PRODUCT FIDELITY. İndirme: JS fetch + a[download] → Downloads → `~/zip-media/gold_twins/<id>/` → Lanczos 2000×2000 JPG `cover_gold.jpg`.
4. **Sadakat kontrolü (zorunlu, D-012):** referansla yan yana bak. Figür, yazı, sembol, taş, çerçeve, omuz süsleri ve oran aynı olmalı. Fark varsa RED: promptu düzelt, en fazla 3 deneme. Üçünde de RED → `cover_gold.jpg` yok; taslak yine oluşturulur, durum `_NO_COVER`, rapora yazılır.
5. `python gold_twin.py create <silver_id> --dry-run`, hata yoksa `python gold_twin.py create <silver_id>`. ETSY_LIVE_LOCK alınır ve push edilir; koşu sonunda bırakılır. Geri okuma `TAMAM` olmalı; değilse rapor.
6. Ürünler arası ≥60 sn bekle. 429 / unusual activity → dur, KIRMIZI.

## Kolyeler (3 varyant, `method=panel_copy`)
Etsy API 3 varyasyonlu envanteri yazamaz (409). Samet gümüş kolyeyi panelde **Copy** yapar ve kopyanın ID'sini iletir; ajan `fetch` + gold.json + altın kapak hazırlar, sonra `python gold_twin.py fill <silver_id> <copy_id>`. Bu komut yalnız başlık, açıklama ve etiketi yazar, altın kapağı 1. sıraya ekler; envantere dokunmaz. Görev, panel kopyası bekleyen kolyeler için metni ve kapağı önceden hazırlar.

## Sınırlar
- Yalnız TASLAK. state=active gönderilmez; yayını Samet yapar (D-021). Gümüş ilana dokunulmaz.
- Mükerrer kontrolü: aynı başlık varsa durur. Kuyrukta `duplicates` alanı dolu olan ürünler (aynı ürünün iki gümüş ilanı) için yalnız bir altın ikiz açılır.
- Rapor: `reports/daily/<tarih>/ZIP-TASK-14.md` (ürün · gümüş id · altın taslak id · kapak deneme sayısı · geri okuma), CLAUDE.md §8 formatı, son satır "Senden bekleyen:". Commit + push.

## Pilot (2026-12-15)
Medusa: gümüş 4628906603 → altın taslak **4640350415** (18 görsel, altın kapak 1/3 deneme KABUL, video, 90 varyant aynı, geri okuma TAMAM).
