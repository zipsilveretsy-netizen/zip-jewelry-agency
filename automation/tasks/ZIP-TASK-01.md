# ZIP-TASK-01 — Daily Product Production (her gün 06:00)
Departmanlar: ZIP-00 → ZIP-02 → ZIP-03 → ZIP-04 → ZIP-07 → ZIP-06. Hedef: 7 Etsy **Draft**. Kalite > adet.

## Ön koşul kontrolü (biri eksikse üretim yapma, BLOCKED raporla)
- Python: `C:\Users\Administrator\tools\python312\python.exe` (kullanıcı PATH'inde `python`; zamanlı oturum PATH'i görmezse tam yolu kullan). ffmpeg yoksa (Q-45) video kırpma/PHOTO_MOTION yapılmaz; Drive'daki gerçek video olduğu gibi yüklenebiliyorsa yüklenir, yoksa ürün WAITING_SOURCE.
- Fiyat (D-019): önce `python automation/scripts/fx_rate.py` (kur alınamazsa fiyat girilmez → draft yok). Etsy TL fiyatı = `price_match.py <slug>` çıktısındaki "ETSY FİYATI TL"; kur, kaynak ve tarih ürün kaydına yazılır.
- Claude in Chrome bağlı + Etsy oturumu açık mı?
- `ETSY_LIVE_LOCK` boş mu?

## Akış
1. Sheet "Ürünler": sarı olmayan, örnek olmayan, 2 varyant satırlı sıradaki ürünler (`.claude/skills/zip-new-product-check`).
2. Mükerrer kontrolü: `operations/PRODUCT_REGISTRY.json` + Etsy Active/Draft/Inactive/Expired araması (ad + SKU). Varsa atla.
3. İlk 7 uygun ürün → `operations/TASK_QUEUE.json`'a ürün başına görev + kilit.
4. Her ürün: kaynak topla (`zip-collect-sources`) → görsel (`zip-visual-production`, V4, Design Lock, ≥1 gerçek foto, gerçek video) → metin (`zip-listing-content`) → fiyat (`fx_rate.py` + `price_match.py`, D-003 + D-019, H sütunu eşleşmesi, TL) → mekanik kontrol (`listing_validator.py`).
5. Eksik veri / fiyat uyuşmazlığı / yetersiz görsel → ürün `WAITING_SOURCE` olur, sıradakine geçilmez telafi için sahte ürün YOK.
6. Etsy: Shop Manager → Add a listing → kaydet **Draft** (Publish YOK). Varyant yapısı `policies/ETSY_VARIATION_LOCK.md`'ye birebir; yalnız fiyat alanı. Görsel sırası manifestten. Video yükle.
7. Taslağı yeniden aç → başlık, fiyatlar, foto/video sayısı, varyantları oku → doğrula.
8. `PRODUCT_REGISTRY.json`: draft_id, draft_url, stage=ETSY_DRAFT, saatler. Sheet'e DOKUNMA.
9. Bitiş: `logs/runs/ZIP-TASK-01.jsonl` → `production_end` (ISO, +03:00). QC tetiklemesi: `zip-task-02-qc` her 30 dk (07:00–23:30) bu alanı kontrol eder ve production_end + 15 dk geçince başlar (zamanlı koşular kendileri yeni zamanlı görev açamaz — 2026-12-11 doğrulandı). Gerçek gecikme: 15–45 dk.

## Rapor alanları (reports/daily/<tarih>/ZIP-TASK-01.md)
Tarih · Hedef 7 · Hazırlanan · Etsy Draft sayısı · Eksik kaynak nedeniyle bekleyenler · ürün başına: ad, SKU, Draft ID, bağlantı, gümüş fiyatı, mikro altın fiyatı, görsel sayısı, video, SEO durumu, varyant kontrolü · üretim başlangıç/bitiş · hatalar · QC başlangıç saati.
Not: Aynı gün ikinci üretim koşusu açma (`logs/runs` bugünün koşusunu gösteriyorsa çık).
