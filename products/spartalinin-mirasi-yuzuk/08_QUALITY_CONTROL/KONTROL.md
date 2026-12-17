# KONTROL.md — Spartalı’nın Mirası Yüzük / Legacy of the Spartan Ring (spartalinin-mirasi-yuzuk)
Kontrol eden: ZIP-05 (bağımsız QC alt ajanı, ZIP-TASK-02, parti 2026-12-17-0600) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 oturumu) · Tarih: 2026-12-17 · QC bitiş 07:35+03:00
Draft ID: 4642282584 · Yöntem (D-028): yalnız yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json`; Etsy/Chrome/API'ye girilmedi.
Not: Registry history 07:10:05 → "API active doğrulandı; Sheet satırları sarıya boyandı" — ilan QC'den önce Samet tarafından yayınlanmış görünüyor (Etsy'de doğrulanmadı).
Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik; KALDI ise yayın yok)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Google Sheets ürünü seçildi | GEÇTİ | Snapshot `backups/sheet-snapshots/urunler_2026-12-17.xlsx` satır 138 (H=925 Ayar Gümüş, C=…-925) ve 139 (H=Mikro Altın Kaplama, C=…-gold), A linki /spartalinin-mirasi-yuzuk = product.json sheet_rows [138,139] |
| K02 ⚑ | Ürün sarı işaretli değil | GEÇTİ (üretim anında) | Snapshot'ta 138–139 artık sarı (FFFFFF00); bu, yayın sonrası D-020 boyaması (registry 07:10:05). Üretim 06:13–06:48 arası boyalı değildi (rapor Adım 0) |
| K03 ⚑ | Mükerrer ürün kontrolü (canlı + taslak) | GEÇTİ (yerel) | Registry'de aynı yüzük yok (Spartan Kolye = farklı ürün/kategori). Etsy tarafı yalnız TASK-01 raporundaki etsy_draft.py sonucu ("eşleşme yok"); QC Etsy'ye girmediği için bağımsız doğrulanamadı |
| K04 | Ürün adı doğru | GEÇTİ | Site EN adı "Legacy of the Spartan Ring" = açıklama + 09/20 kartları |
| K05 | Web sitesi açıklaması doğru | GEÇTİ | THE STORY = `00_SOURCE/website_original_tr.md` EN metninin özeti; küçük sapma: kaynak "shield, sword, and helmet", ilan "shield, spear and helmet" (görselde hem kılıç hem mızrak var) |
| K06 | Ürün hikâyesi doğru (kaynak dışı iddia yok) | GEÇTİ | Kaynak dışı tarih/mitoloji iddiası yok |
| K07 ⚑ | Teknik ölçüler doğru | GEÇTİ | Sheet E=10mm → "Width: 10 mm"; D/F "-" → yazılmamış |
| K08 ⚑ | Ölçü birimleri doğru (çift birim yok) | GEÇTİ | "10 mm", "approx. 13 g"; 09_details kartı aynı |
| K09 ⚑ | Ağırlık doğru | GEÇTİ | Sheet G=13 gram = ilan 13 g (site ~13 g ile de aynı) |
| K10 | Google Drive klasörü doğru | GEÇTİ | `02_DRIVE_RAW_IMAGES/DRIVE_FILES.md` klasör 1jYrNAEv…, IMG_3790–3794; içerik görsel olarak doğru ürün (Drive'a QC erişimi yok, liste üzerinden) |
| K11 ⚑ | Gerçek fotoğraflar doğru ürüne ait | GEÇTİ | 03_real_unedited, 13/14/15_real: aynı Sparta bandı (miğferli kafatası, kalkan sırası, boncuk kenar) |
| K12 ⚑ | Gerçek video doğru ürüne ait | GEÇTİ | video_etsy.mp4 12,0 sn (kaynak IMG_3794.MOV 12,9 sn); kare örnekleri aynı yüzük |
| K13 ⚑ | Hazırlanan görseller gerçek ürünü doğru temsil ediyor | GEÇTİ | 01_hero (AI) ↔ 02_studio ↔ 03 gerçek yan yana: geometri (açık uçlu bant), miğferli kafatası + çapraz silahlar, menderes zemin, çift boncuk kenar, yan kalkanlar korunmuş |
| K14 ⚑ | Gravür ve semboller korunmuş | GEÇTİ | Lambda (Λ) kalkanlar, menderes, merkez figür değişmemiş; ürüne yazı/damga eklenmemiş. Arka plandaki Λ kalkan sahne aksesuarı (ürün değil) |
| K15 ⚑ | Etsy YZ görsel kurallarına uygun | GEÇTİ | Açıklama sonunda dijital mockup beyanı var; ≥1 düzenlenmemiş gerçek foto (03 + 13–15) |
| K16 | SEO başlığı uygun | GEÇTİ (not) | 94 karakter. LISTING_PROMPT §3A "İngilizce ana ad başta" → başlık "Spartan Skull Ring" ile başlıyor, "Legacy of the Spartan" geçmiyor (küçük sapma) |
| K17 | Başlık ≤15 kelime | GEÇTİ | listing_validator: 15 kelime, 94 karakter; readback başlığı listing.json ile birebir |
| K18 ⚑ | Tam 13 etiket | GEÇTİ | validator + readback 13/13, birebir aynı |
| K19 ⚑ | Her etiket ≤20 karakter | GEÇTİ | En uzun "spartan helmet ring" (19); mükerrer yok; hepsi ürünle ilgili |
| K20 | Açıklama marka standardına uygun | GEÇTİ | Şablon bölümleri tam (validator K20 GEÇTİ) |
| K21 ⚑ | Materyal bilgileri doğru (Micro Gold ≠ gold) | GEÇTİ | "925 Sterling Silver" / "Micro Gold Plated … micro gold plating over 925 sterling silver"; solid gold yalnız "on request" bloğunda; validator K21 GEÇTİ |
| K22 | Etsy Attributes doğru | GEÇTİ | Readback: Material multi = Sterling silver + Gold, Gold solidity = Gold plated (D-034 ile uyumlu); Solid gold / 14k / Gold purity YOK. Not: Adjustable = No şablon değeri (kaynakta ayarlanabilirlik bilgisi yok) |
| K23 | Mağaza bölümü doğru | GEÇTİ | shop_section_id 61339250 = "Historical Rings" (`operations/etsy_api/templates/sections.json`) |
| K24 ⚑ | 925 fiyatı doğru | GEÇTİ | Y=212.58 × 2 × 51,283 = 21.803,48 TL = readback (tüm 925 varyantlarında tek değer); price_match GEÇTİ |
| K25 ⚑ | Mikro altın fiyatı doğru | GEÇTİ | Y=268.63 × 2 × 51,283 = 27.552,30 TL = readback; gümüş < altın ✔ |
| K26 ⚑ | Para birimi doğru | GEÇTİ | Mağaza TL (D-019), kur 51,283 (FX_RATE.json, 06:13) |
| K27 ⚑ | Varyant yapısı bozulmamış | GEÇTİ | Readback 90 varyant (45 ölçü × 2 materyal), materyal adları "925 Sterling Silver"/"Micro Gold Plated". Not: ölçü adları tek tek readback'te yok; variation_before/after dosyası yok (API akışı D-030) |
| K28 ⚑ | Önceki üründen kalan içerik yok | GEÇTİ | listing.json'da başka ürün adı yok (Samurai/Moon/Vestal/Roman/Viking vb. taraması temiz); kartlar "LEGACY OF THE SPARTAN RING" |
| K29 | Görsel sıralaması doğru | GEÇTİ | UPLOAD_ORDER: 01 ChatGPT AI kapak → … → 20; readback 15 görsel = 14 + ambalaj (D-041). Ambalajın sonda olduğu readback'te dosya bazında listelenmiyor → sayı üzerinden dolaylı |
| K30 ⚑ | Taslak kaydedildi ve geri okundu | GEÇTİ | DRAFT_READBACK.json 06:38:55, state=draft, all_ok=true. Açıklama metni readback'te yok → Etsy'deki açıklama doğrulanamadı |
| K31 ⚑ | Yayın onayı alındı | UYGULANAMAZ | APPROVAL_QUEUE'da ID yok; D-021 gereği yayını Samet elle yapar — registry'ye göre ilan QC'den önce active olmuş |

## Puan
Görsel/sadakat 29/30 · SEO/içerik 22/25 · Teknik 15/15 · Fiyat/varyant 20/20 · Taslak/politika 9/10 → **95/100**
Kesinti: başlık ürün adıyla başlamıyor (−2), "sword"→"spear" kaynak sapması (−1), açıklama readback'te yok (−1), 07/08 web görselleri sitedeki haliyle (lifestyle; kaynak siteye ait) (−1).

**Sonuç:** READY_FOR_APPROVAL (kritik yok, ≥90) — ilan zaten active görünüyor (Etsy'de doğrulanmadı).
**Geri gönderilen departman ve düzeltmeler (isteğe bağlı, ZIP-04):** Başlığa "Legacy of the Spartan Ring" ifadesini başa almak; hikâyede "sword" ifadesini kaynağa uygun geri koymak. Canlı ilan düzenlemesi Samet onayı ister.
