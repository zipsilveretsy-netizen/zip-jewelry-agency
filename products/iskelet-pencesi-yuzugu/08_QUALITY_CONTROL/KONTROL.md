# KONTROL.md — İskelet Pençesi Yüzüğü / Skeleton Claw Ring (iskelet-pencesi-yuzugu)
Kontrol eden: ZIP-05 (bağımsız QC alt ajanı, ZIP-TASK-02, parti 2026-12-17-0600) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 oturumu) · Tarih: 2026-12-17 · QC bitiş 07:35+03:00
Draft ID: 4642283420 · Yöntem (D-028): yalnız yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json`; Etsy/Chrome/API'ye girilmedi.
Not: Registry history 07:10:05 → "API active doğrulandı" — ilan QC'den önce yayınlanmış görünüyor (Etsy'de doğrulanmadı).
Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Google Sheets ürünü seçildi | GEÇTİ | Snapshot urunler_2026-12-17.xlsx satır 140 (H=925 Ayar Gümüş) / 141 (H=Mikro Altın Kaplama), A linki /iskelet-pencesi-yuzugu |
| K02 ⚑ | Ürün sarı işaretli değil | GEÇTİ (üretim anında) | 140–141 şu an sarı = yayın sonrası D-020 boyaması (registry 07:10:05) |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de benzer ad "Pençelerin Gücü Yüzük" (4639272073) farklı ürün (pençe/tırnak, kafatası çerçevesi yok). Etsy tarafı TASK-01 sonucuna dayanıyor; bağımsız doğrulanamadı |
| K04 | Ürün adı doğru | GEÇTİ | Site EN "Skeleton Claw Ring" = açıklama + kartlar |
| K05 | Web açıklaması doğru | GEÇTİ | THE STORY = site metni (bold dark style, strength and mystery) |
| K06 | Hikâye doğru | GEÇTİ (not) | "a skull that refuses to stay hidden, pulling itself out of the frame" yorumdur, görselle uyumlu; kaynak dışı olgu iddiası yok |
| K07 ⚑ | Teknik ölçüler doğru | GEÇTİ | Sheet E=19mm → "Top face width: 19 mm"; D/F "-" yazılmamış |
| K08 ⚑ | Ölçü birimleri | GEÇTİ | Tek birim; 09 kartı 19 mm / 14 g |
| K09 ⚑ | Ağırlık doğru | GEÇTİ | Sheet G=14 gram = ilan 14 g (site ~12 g → TASK-01 raporunda not edilmiş; kural gereği Sheet) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md 1cunsWbz…, IMG_3795–3798 |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03, 13, 14: kalkan çerçeve, çatlak alınlı açık çeneli kafatası, iki iskelet el |
| K12 ⚑ | Gerçek video doğru ürün | GEÇTİ | video_etsy.mp4 10,2 sn (IMG_3798.MOV 10,5 sn), aynı yüzük |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01_hero ↔ 02 ↔ 03/04: sivri kalkan çerçeve, alın çatlağı, açık çene, iki elde parmak sayısı/konumu, düz omuzlar korunmuş. Hero'daki dokulu çukur zemin gerçek foto 04/14 ile uyumlu |
| K14 ⚑ | Gravür/semboller korunmuş | GEÇTİ | Eklenen yazı/damga yok |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | Mockup beyanı var; düzenlenmemiş gerçek foto 03 + 13–14 |
| K16 | SEO başlığı uygun | GEÇTİ | Ürün adıyla başlıyor; 89 karakter |
| K17 | ≤15 kelime | GEÇTİ | 15 kelime; readback birebir |
| K18 ⚑ | 13 etiket | GEÇTİ | 13/13, readback birebir |
| K19 ⚑ | Etiket ≤20 | GEÇTİ (not) | Hepsi ≤20. "memento mori ring" kaynakta geçmiyor (tematik, yanıltıcı değil; isteğe bağlı değişim) |
| K20 | Açıklama standardı | GEÇTİ | Validator GEÇTİ |
| K21 ⚑ | Materyal doğru | GEÇTİ | Sabit ifadeler; yasak iddia yok |
| K22 | Attributes | GEÇTİ | Readback: Sterling silver + Gold, Gold solidity = Gold plated (D-034); solid/14k YOK |
| K23 | Bölüm | GEÇTİ | 61723552 = "Gothic Rings" |
| K24 ⚑ | 925 fiyatı | GEÇTİ | Y=219.17 × 2 × 51,283 = 22.479,39 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | Y=278.52 × 2 × 51,283 = 28.566,68 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL, kur 51,283 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 90 varyant (45×2); materyal adları doğru. Ölçü adları tek tek readback'te yok |
| K28 ⚑ | Önceki ürün kalıntısı yok | GEÇTİ | Başka ürün adı/metni yok |
| K29 | Görsel sırası | GEÇTİ | 01 AI kapak ilk; readback 14 = 13 + ambalaj (sonda olduğu dolaylı) |
| K30 ⚑ | Taslak kaydı + geri okuma | GEÇTİ | DRAFT_READBACK.json 06:40:47, state=draft, all_ok=true. Açıklama readback'te yok → doğrulanamadı |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | APPROVAL_QUEUE ID yok; Samet elle yayınlamış görünüyor (D-021) |

## Puan
Görsel/sadakat 30/30 · SEO/içerik 23/25 · Teknik 15/15 · Fiyat/varyant 20/20 · Taslak/politika 9/10 → **97/100**
Kesinti: kaynakta olmayan "memento mori" etiketi (−1), hikâyede yorum cümlesi (−1), açıklama readback'te yok (−1).

**Sonuç:** READY_FOR_APPROVAL (kritik yok) — ilan zaten active görünüyor.
**Düzeltme önerisi (isteğe bağlı, ZIP-04):** "memento mori ring" yerine kaynağa dayalı bir etiket (ör. "skeleton ring").
