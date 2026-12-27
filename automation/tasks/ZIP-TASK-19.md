# ZIP-TASK-19 — Görsel alt text, günde 20 ilan (D-056)
Sorumlu: ZIP-04 (SEO/ilan metni) + ZIP-03 (görsel). Onay: Samet 2026-12-27 ("ürün görsellerinde alt text yoksa onları da ekle her gün 20 ürün").
Kanal: YALNIZ resmi Etsy API (`automation/scripts/alt_text.py`): mevcut görsel `listing_image_id` + aynı `rank` ile yeniden atanır, yalnız `alt_text` değişir. Yeni yükleme, overwrite, silme YOK. Chrome ile Etsy'ye girilmez (D-028).

## Akış (her koşu)
1. `git pull`. ETSY_LIVE_LOCK boşsa al (`task_lock.py etsy-lock --owner ZIP-TASK-19 --reason "alt text"`), commit + push. Doluysa atla, raporla. Başka Etsy görevi koşarken başlama.
2. `python alt_text.py queue` → `python alt_text.py next 20`.
3. Her ilan için:
   - `python alt_text.py sheet <id>` → `operations/alt_text/work/<id>.jpg` kontakt sayfasını **Read ile AÇ VE BAK** (her görselin altında `#rank`). `<id>.todo.json`'daki başlık ve açıklama başını oku.
   - Her görsel için İngilizce alt text yaz → `operations/alt_text/work/<id>.json` {"1": "...", "2": "..."}. Görmeden yazma.
   - `apply <id> --dry` → `apply <id>`; araç geri okur (sıra/sayı aynı, metinler yazıldı). Hata → raporla, sonrakine geç.
   - İlanlar arası ≥2 dk. 429 / CAPTCHA / unusual activity → DUR, `KIRMIZI:`.
4. Kilidi bırak, `logs/runs/ZIP-TASK-19.jsonl`, `reports/daily/<tarih>/ZIP-TASK-19.md`, CHANGELOG satırı, commit + push (jpg'ler gitignore'da).

## Alt text kuralları
- Görselde ne GÖRÜNÜYORSA onu anlat: ürün adı + ne görünüyor (açı, el/eldiven, zemin, kart içeriği, ambalaj). 60–200 karakter, ≤250 (Etsy sınırı 500). Anahtar kelime doldurma yok, aynı cümleyi tekrarlama.
- Renk/materyal doğru: altın görünen = "gold plated" (asla "solid gold", "real gold", "gold ring" tek başına); gümüş görünen = "925 sterling silver" / "oxidized silver". Gold Plated ilandaki gümüş fotoğrafı gümüş diye yaz.
- Taş türü, ölçü, ağırlık yalnız ilan metninde/bilgi kartında yazıyorsa.
- Bilgi kartları: kartın başlığı + ana bilgiler ("Product details card: …", "Ring size guide card …"). Ambalaj: "Zip Jewelry packaging …".
- Mockup kapak da ürünü anlatır; olmayan sahne/kişi uydurulmaz.

## Rapor
Bugün alt text yazılan ilan / görsel sayısı · hatalar · kalan kuyruk · `Senden bekleyen:`
