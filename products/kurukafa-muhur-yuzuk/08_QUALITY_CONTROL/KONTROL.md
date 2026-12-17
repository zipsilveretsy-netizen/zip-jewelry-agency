# KONTROL.md — Kurukafa Mühür Yüzük / Double Skull Signet Ring (kurukafa-muhur-yuzuk)
Kontrol eden: ZIP-05 (bağımsız QC alt ajanı, ZIP-TASK-02, parti 2026-12-17-0600) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 oturumu) · Tarih: 2026-12-17 · QC bitiş 07:35+03:00
Draft ID: 4642284352 · Yöntem (D-028): yalnız yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json`; Etsy/Chrome/API'ye girilmedi.
Not: Registry history 07:10:05 → "API active doğrulandı" — ilan QC'den önce yayınlanmış görünüyor (Etsy'de doğrulanmadı).
Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheets ürünü | GEÇTİ | Snapshot satır 142 (H=925 Ayar Gümüş) / 143 (H=Mikro Altın Kaplama), A linki /kurukafa-muhur-yuzuk |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ (üretim anında) | 142–143 şu an sarı = yayın sonrası D-020 boyaması |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de çift kafatası dikdörtgen mühür yok (Kuru Kafa & Güller, Viking Kurukafa, Maça Ası farklı). Etsy tarafı TASK-01 sonucuna dayanıyor; bağımsız doğrulanamadı |
| K04 | Ürün adı doğru | GEÇTİ (not) | Sitede EN ad yok ("None"); "Double Skull Signet Ring" ajans çevirisi — TR ad (Kurukafa Mühür) ve "İkili Form" açıklamasıyla uyumlu |
| K05 | Web açıklaması doğru | GEÇTİ | THE STORY = TR site metninin çevirisi (ölüm, yeniden doğuş, sonsuzluk; ikili form = birlik/dayanışma) |
| K06 | Hikâye doğru | GEÇTİ | Kaynak dışı iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ | Sheet E=8mm → "Face width: 8 mm"; D/F "-" yazılmamış |
| K08 ⚑ | Birimler | GEÇTİ | Tek birim; 09 kartı 8 mm / 10 g |
| K09 ⚑ | Ağırlık | GEÇTİ | Sheet G=10 gram = ilan 10 g (site ~10 gr) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md 1B1JB1hm…, IMG_3799–3803 |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03, 13, 14, 15: dikdörtgen çerçeve içinde iki kafatası |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 11,7 sn (IMG_3803.MOV 12,0 sn), aynı yüzük |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01_hero ↔ 02 ↔ 03: uzun dikdörtgen üst, ince parlak çerçeve, iki açık çeneli kafatası (yön ve yerleşim aynı), kemik/taş dokulu koyu zemin, düz parlak yanlar korunmuş |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Eklenen yazı/damga yok |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | Mockup beyanı var; gerçek foto 03 + 13–15 |
| K16 | SEO başlığı | GEÇTİ (not) | Ürün adıyla başlıyor, 93 karakter. "Ring" 3 kez geçiyor (LISTING_PROMPT §3A: aynı kelime en fazla 2 kez) |
| K17 | ≤15 kelime | GEÇTİ | 15 kelime; readback birebir |
| K18 ⚑ | 13 etiket | GEÇTİ | 13/13, readback birebir |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | Hepsi ≤20, ilgili, mükerrer yok |
| K20 | Açıklama standardı | GEÇTİ | Validator GEÇTİ |
| K21 ⚑ | Materyal | GEÇTİ | Sabit ifadeler; yasak iddia yok |
| K22 | Attributes | GEÇTİ | Readback: Sterling silver + Gold, Gold solidity = Gold plated (D-034); solid/14k YOK |
| K23 | Bölüm | GEÇTİ | 61723552 = "Gothic Rings" |
| K24 ⚑ | 925 fiyatı | GEÇTİ | Y=196.09 × 2 × 51,283 = 20.112,17 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | Y=235.66 × 2 × 51,283 = 24.170,70 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL, kur 51,283 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 90 varyant (45×2); materyal adları doğru. Ölçü adları tek tek readback'te yok |
| K28 ⚑ | Önceki ürün kalıntısı yok | GEÇTİ | Başka ürün adı/metni yok |
| K29 | Görsel sırası | GEÇTİ | 01 AI kapak ilk; readback 15 = 14 + ambalaj (sonda olduğu dolaylı) |
| K30 ⚑ | Taslak kaydı + geri okuma | GEÇTİ | DRAFT_READBACK.json 06:42:25, state=draft, all_ok=true. Açıklama readback'te yok → doğrulanamadı |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | APPROVAL_QUEUE ID yok; Samet elle yayınlamış görünüyor (D-021) |

## Puan
Görsel/sadakat 30/30 · SEO/içerik 23/25 · Teknik 15/15 · Fiyat/varyant 20/20 · Taslak/politika 9/10 → **97/100**
Kesinti: başlıkta "Ring" 3 kez (−1), EN ad kaynakta yok / ajans çevirisi (−1), açıklama readback'te yok (−1).

**Sonuç:** READY_FOR_APPROVAL (kritik yok) — ilan zaten active görünüyor.
**Düzeltme önerisi (isteğe bağlı, ZIP-04):** Başlıktaki "Gothic Ring for Men" → "Gothic Jewelry for Men" (Ring tekrarı 2'ye iner).
