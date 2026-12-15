# KONTROL.md — Kuru Kafa & Güller Yüzük / Skull and Roses Signet Ring (kuru-kafa-guller-yuzuk)
Kontrol eden: ZIP-05 (ZIP-TASK-02, bağımsız alt-ajan) · Hazırlayan(lar): ZIP-00 (ek p5) + ZIP-06 (API taslak) · Tarih: 2026-12-15 (QC başlangıcı 20:31)
Etsy: Draft [4640978178](https://www.etsy.com/your/shops/me/listing-editor/edit/4640978178) · Mod: D-028 (Etsy'ye/Chrome'a/internete girilmedi; yerel paket + `DRAFT_READBACK.json` 19:46:27)
Puan: **91/100** (görsel 28/30 · SEO 23/25 · teknik 10/15 · fiyat/varyant 20/20 · taslak/politika 10/10) · Sonuç: **READY_FOR_APPROVAL (şartlı: yayından önce ağırlık teyidi önerilir)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | `backups/sheet-snapshots/urunler_2026-12-15.xlsx` satır 128 (H=925 Ayar Gümüş, Y=265,33) / 129 (H=Mikro Altın Kaplama, Y=341,16); A = `kuru-kafa-guller-yuzuk`; SKU -925 / -gold |
| K02 ⚑ | Sarı değil | GEÇTİ | Snapshot satır 128–129 dolgu 00000000 |
| K03 ⚑ | Mükerrer yok | GEÇTİ | TASK-01 p5 API taraması (active 76 / draft 12) eşleşme yok (rapora dayalı). Yerel taramada "Skull and Roses" başka yüzük başlığı yok; Mistik Bahçe (bant) ve Kuru Kafa Zırhlı (kolye) farklı ürün |
| K04 | Ürün adı | GEÇTİ | Skull and Roses Signet Ring = Kuru Kafa & Güller Yüzük (site EN adı "Skull & Roses Ring") |
| K05 | Web açıklaması | GEÇTİ | `00_SOURCE/website_original_tr.md` (ölüm ve yaşamın dansı; kuru kafa = geçicilik; güller = aşk/güzellik) — sadık |
| K06 | Hikâye | GEÇTİ | Ek iddia yok; "memento mori" başlık/etikette tematik tanım (kaynakta yok ama anlamla uyumlu, iddia değil). Sitedeki "kalitenin garantisi" ifadesi alınmamış (doğru) |
| K07 ⚑ | Ölçüler | GEÇTİ | Width 23 mm = Sheet E "23mm"; D/F tire → yok |
| K08 ⚑ | Birim | GEÇTİ | validator; mm / g |
| K09 ⚑ | Ağırlık | GEÇTİ (uyarı) | İlan 20 g = Sheet G "20 gram" (kural: Sheet). **Site TR + EN "~13 g" diyor (%54 fark).** Ayrıca Sheet 128–129 maliyet/ağırlık sütunları Maça Ası Mühür 126–127 ile birebir aynı (I=53, J=23, G=20) → olası kopyala-yapıştır; fiyat da bu maliyete dayanıyor. Firma sahibi teyidi önerilir (teknik −5) |
| K10 | Drive klasörü | GEÇTİ | `02_DRIVE_RAW_IMAGES/DRIVE_FILES.md`: IMG_3747–3750.HEIC + IMG_3751.MOV, sha256 kayıtlı |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited: yuvarlak mühür, kapşonlu kafatası (sola bakan), uzun saç, omurga, üst-sağda ve sağda iki gül, solda yapraklar, işlemeli omuzlar — web ile aynı |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 10,0 sn (IMG_3751.MOV); readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01_hero (AI) ↔ 02_studio (web) ↔ 03 gerçek: kapşonlu kafatası profili, saç akışı, omurga + göğüs kafesi alt kısmı, iki gül konumu (üst-sağ, sağ), sol yapraklar, düz çerçeve kenar korunmuş. Fark: AI'da omuzlardaki güller daha belirgin/iri ve çerçeve kenarı biraz daha kalın (−2). Eklenmiş yazı/damga/taş yok |
| K14 ⚑ | Sembol/gravür | GEÇTİ | Kafatası + gül sayısı/konumu korunmuş |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03 + 13 + 14 + 15 düzenlenmemiş gerçek foto; mockup beyanı var |
| K16 | SEO başlığı | GEÇTİ (uyarı) | 81 karakter, ilgili. Mistik Bahçe başlığındaki "Skull and Roses Band" ve ortak etiketler ("skull rose ring", "mens skull ring") ile iç rekabet (SEO −1) |
| K17 | ≤15 kelime | GEÇTİ | 14 |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json (13/13 birebir) |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator; en uzun "gothic signet ring"/"dark romantic ring" 18; mükerrer yok |
| K20 | Açıklama standardı | GEÇTİ | validator `--ring` tüm bölümler. "with flowing hair and spine" gözlemle doğru; "in profile" doğru (−1 değil). "biker ring" etiketi kaynakta yok, kategori tanımı (SEO −1 toplamda başlık notuyla) |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / micro gold plating over 925; gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | Material multi (Sterling silver, Gold) + Gold solidity = Gold plated; Adjustable/Raw/Spinner=No; Band color Silver; Solid/14k yok |
| K23 | Bölüm | GEÇTİ | Gothic Rings (61723552) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 27.196,33 TL = 265,33 × 2 × 51,25 (Sheet Y satır 128; price_match GEÇTİ; readback) |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 34.968,90 TL = 341,16 × 2 × 51,25 (Sheet Y satır 129; readback) |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51,25 ECB 2026-12-15 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 90 varyant, materyal başına tek fiyat |
| K28 ⚑ | Kalıntı | GEÇTİ | Başka ürün adı/ölçü yok; SKU readback dışında (IB-008) |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER 13 + ambalaj = 14 = readback images; 01 AI kapak, 03 gerçek |
| K30 ⚑ | Taslak kaydı + readback | GEÇTİ | state=draft, all_ok=true (19:46:27) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | Samet elle yayınlar (D-021) |

**Sonuç:** READY_FOR_APPROVAL (91, kritik yok) — ilan kurala uygun (ölçü Sheet'ten), fakat ağırlık 20 g ↔ site ~13 g ve Sheet satırlarının Maça Ası Mühür ile birebir aynı olması nedeniyle yayından önce firma sahibi teyidi önerilir.
**Düzeltme önerileri (kritik değil):**
- ZIP-02/Samet: firma sahibine "Kuru Kafa & Güller gerçek ağırlığı ve maliyeti (Sheet 128–129) Maça Ası Mühür ile aynı mı?" sorusu; değişirse ZIP-07 fiyatı yeniden hesaplar, ZIP-04 ağırlık satırını + 09 kartını günceller.
- ZIP-04: Mistik Bahçe ile anahtar kelime ayrıştırması (bkz. Mistik KONTROL.md K16).
