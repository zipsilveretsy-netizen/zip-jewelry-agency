# KONTROL.md — Mistik Bahçe Yüzük / Mystic Garden Ring (mistik-bahce-yuzuk)
Kontrol eden: ZIP-05 (ZIP-TASK-02, bağımsız alt-ajan) · Hazırlayan(lar): ZIP-00 (ek p5) + ZIP-06 (API taslak) · Tarih: 2026-12-15 (QC başlangıcı 20:31)
Etsy: Draft [4640975496](https://www.etsy.com/your/shops/me/listing-editor/edit/4640975496) · Mod: D-028 (Etsy'ye/Chrome'a/internete girilmedi; yerel paket + `DRAFT_READBACK.json` 19:42:50)
Puan: **90/100** (görsel 27/30 · SEO 23/25 · teknik 13/15 · fiyat/varyant 20/20 · taslak/politika 7/10) · Sonuç: **READY_FOR_APPROVAL (sınırda, şartlı)** — yayından önce panelde genişlik satırı + 09 kartı göz kontrolü

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | `backups/sheet-snapshots/urunler_2026-12-15.xlsx` satır 124 (H=925 Ayar Gümüş, Y=199,39) / 125 (H=Mikro Altın Kaplama, Y=242,25); A = site URL `mistik-bahce-yuzuk`; SKU -925 / -gold |
| K02 ⚑ | Sarı değil | GEÇTİ | Snapshot satır 124–125 A hücresi dolgu 00000000 (boyasız) |
| K03 ⚑ | Mükerrer yok | GEÇTİ | TASK-01 p5 raporu: API active 76 / draft 12, başlık+SKU+anahtar kelime eşleşmesi yok (QC API'ye girmedi). Yerel listing.json taraması: "Mystic Garden" başka üründe yok. Not: Kuru Kafa & Güller (4640978178) ile farklı tasarım (bant vs yuvarlak mühür) |
| K04 | Ürün adı | GEÇTİ | Mystic Garden Ring = Mistik Bahçe Yüzük |
| K05 | Web açıklaması | GEÇTİ | `00_SOURCE/website_original_tr.md` çevirisi (çiçekler arasına gizlenmiş kurukafa, parmağı çepeçevre saran, barok + gotik) |
| K06 | Hikâye | GEÇTİ (uyarı) | Kaynakla uyumlu. "wide **openwork** band / openwork relief": görsellerde delik-işi (ajur) değil, zemin üzerinde kabartma görülüyor → "openwork" ifadesi düzeltilmeli ("deep relief") (SEO −1) |
| K07 ⚑ | Ölçüler | GEÇTİ (uyarı) | Sheet E "10m" → Samet onayı 2026-12-15 "10 mm" (Q-58 KAPANDI, commit afb3289). listing.json "Band width: approx. 10 mm", card.json 10 mm, 09_details.jpg "WIDTH 10 mm" (göz kontrolü). D/F tire → yok (doğru) |
| K08 ⚑ | Birim | GEÇTİ | validator; mm / g, çift birim yok |
| K09 ⚑ | Ağırlık | GEÇTİ (uyarı) | İlan 11 g = Sheet G "11 gram". Site "~10 gr" (küçük fark, kurala göre Sheet) |
| K10 | Drive klasörü | GEÇTİ | `02_DRIVE_RAW_IMAGES/DRIVE_FILES.md`: IMG_3736/3737/3738/3740.HEIC + IMG_3739.MOV (sha256 kayıtlı) |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited, 14_real: kurukafa + iki yanda gül + yaprak kıvrımları + kertikli kenar çerçevesi — web/AI ile aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12,0 sn (IMG_3739.MOV); readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01_hero (AI) ↔ 02_studio/05_web ↔ 03/14 gerçek yan yana: merkez kurukafa (sağa dönük, alt çene dişler), iki yanda tek gül + yaprak/kıvrım, kertikli ham kenar çerçevesi, bant oranı korunmuş. Fark: AI'da güller biraz daha iri/net, oksit kontrastı daha yüksek (−1) |
| K14 ⚑ | Sembol/gravür | GEÇTİ | Eklenmiş yazı/damga/taş yok |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ (uyarı) | 03 + 13 + 14 + 15 düzenlenmemiş gerçek foto; açıklama sonunda mockup beyanı var. **Ancak** 02/04/05 site görselleri `gemini-generated-*` / `cinematic-ultra-closeup-*` adlı (`01_WEBSITE_IMAGES/SOURCE_URLS.md`) → büyük olasılıkla YZ üretimi, manifestte "WEBSITE_IMAGE" diye etiketli; görseller gerçek ürünle tutarlı (kurukafa/gül/kenar birebir) ve genel YZ beyanı bunu kapsıyor (görsel −2) |
| K16 | SEO başlığı | GEÇTİ | 88 karakter; "Skull and Roses Band" ifadesi Kuru Kafa & Güller başlığıyla ("Skull and Roses Signet Ring") çakışıyor — iç rekabet riski (SEO −1) |
| K17 | ≤15 kelime | GEÇTİ | 15 kelime |
| K18 ⚑ | 13 etiket | GEÇTİ | readback tags = listing.json (13/13 birebir, sıra dahil) |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator; en uzun "gothic floral ring" 18; mükerrer yok |
| K20 | Açıklama standardı | GEÇTİ | validator `--ring`: tüm bölümler + RING SIZE GUIDE; üretim/kargo "estimates, not guarantees" |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / "micro gold plating over 925 sterling silver"; gerçek altın yalnız "SOLID GOLD ON REQUEST" |
| K22 | Attributes | GEÇTİ | readback: Material multi (Sterling silver, Gold) + **Gold solidity = Gold plated**; Adjustable/Raw/Spinner=No; Band color Silver. Solid/14k/Yellow gold yok |
| K23 | Bölüm | GEÇTİ | Gothic Rings, shop_section_id 61723552 (readback) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 20.437,48 TL = 199,39 × 2 × 51,25 (Sheet Y satır 124; price_match GEÇTİ; readback 20437.48) |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 24.830,63 TL = 242,25 × 2 × 51,25 (Sheet Y satır 125; readback 24830.63) |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019); kur ECB 2026-12-15, alındı 19:24:54 (`operations/FX_RATE.json`) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants=90 (yüzük şablonu), materyal başına tek fiyat |
| K28 ⚑ | Kalıntı | GEÇTİ | Başlık/etiket/açıklama/attribute'ta başka ürün adı/ölçü yok. SKU readback'te okunmuyor (IB-008) |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER 11 + ambalaj (D-041) = 12 = readback images; 01 AI kapak (D-040), 03 gerçek |
| K30 ⚑ | Taslak kaydı + readback | GEÇTİ (uyarı) | state=draft, all_ok=true (19:42:50). **Readback, 10 mm güncellemesinden (listing.json 20:18:44, 09_details.jpg 20:18:44, commit afb3289 ~20:19) ÖNCE alınmış**; readback açıklamayı ve görsel içeriğini okumuyor → Etsy'deki açıklamada "Band width: approx. 10 mm" satırının ve yeni 09 kartının yerinde/doğru sırada olduğu bağımsız doğrulanamadı. Registry history'de güncelleme kaydı yok (son kayıt 19:43:15) (taslak/politika −3) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | Samet elle yayınlar (D-021) |

**Sonuç:** READY_FOR_APPROVAL (90, kritik yok) — şart: yayından önce panelde açıklamadaki genişlik satırı ve 2./sonraki sıralardaki 09 kartının "WIDTH 10 mm" olduğu göz kontrolü; tercihen yeniden readback (açıklama + görsel sayısı/sırası).
**Geri gönderilen departman ve düzeltmeler (kritik değil):**
- ZIP-06: güncelleme sonrası yeniden readback (açıklama metni dahil) + registry history'ye "genişlik 10 mm güncellendi" kaydı.
- ZIP-04: "openwork" → "deep relief"; başlıkta "Skull and Roses" yerine farklı ifade (örn. "Skull Floral Band") ile Kuru Kafa & Güller'den ayrıştırma.
- ZIP-03: site görsellerinin (gemini-generated) kaynak türü manifestte AI olarak işaretlensin.
