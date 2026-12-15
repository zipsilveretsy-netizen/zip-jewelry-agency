# KONTROL.md — Barok Desenli Yüzük / Baroque Scroll Ring (barok-desenli-erkek-gumus-yuzuk-vintage)
Kontrol eden: ZIP-05 (ZIP-TASK-02, bağımsız alt-ajan) · Hazırlayan(lar): ZIP-00 (ek p5) + ZIP-06 (API taslak) · Tarih: 2026-12-15 20:33
Etsy: Draft [4640988879](https://www.etsy.com/your/shops/me/listing-editor/edit/4640988879) · Mod: D-028 (Etsy'ye/Chrome'a/internete girilmedi; yerel paket + `DRAFT_READBACK.json` 19:48:09)
Puan: **93/100** (görsel 27/30 · SEO 22/25 · teknik 14/15 · fiyat/varyant 20/20 · taslak/politika 10/10) · Sonuç: **GEÇTİ → READY_FOR_APPROVAL**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | `backups/sheet-snapshots/urunler_2026-12-15.xlsx` satır 130 (H=925 Ayar Gümüş) / 131 (H=Mikro Altın Kaplama); A = site URL; B = Barok Desenli Yüzük |
| K02 ⚑ | Sarı değil | GEÇTİ | Snapshot satır 130–131 dolgu 00000000; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer yok | GEÇTİ | TASK-01 p5 API taraması (aktif 76/taslak 12, SKU eşleşmesi yok — rapora dayalı). Yerel registry + `operations/analytics/listings_2026-12-12.json`: "Baroque" geçen ilanlar Lion Head Signet, Eagle, Compass Rose, Baroque Cross Necklace, Aslan Başlı Barok Mühür — hepsi farklı tasarım; Barok Desenli Kolye ayrı kategori |
| K04 | Ürün adı | GEÇTİ | Baroque Scroll Ring (Sheet B "Barok Desenli Yüzük") |
| K05 | Web açıklaması | GEÇTİ | `00_SOURCE/website_original_tr.md` barok kıvrım/yaprak motifleri, dolgun form, oksitli yüzey — çeviri/özet uyumlu |
| K06 | Hikâye | GEÇTİ | "splendor of palaces… Baroque era…" kaynakla aynı; kaynakta olmayan iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ | Width 14 mm = Sheet E "14mm" (satır 130/131); D/F tire → kullanılmadı |
| K08 ⚑ | Birim | GEÇTİ | validator: çift birim yok; detay kartı 09 "14 mm / 13 g" |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 13 g = Sheet G "13 gram". Site "~14 gr (bedene göre değişir)" ile çelişiyor → ilan doğru şekilde Sheet'i kullanıyor (teknik −1, veri çelişkisi açık) |
| K10 | Drive klasörü | GEÇTİ | `02_DRIVE_RAW_IMAGES/DRIVE_FILES.md`: klasör 1ed6kftq… = registry drive.folder_id; IMG_3754–3758.HEIC + IMG_3759.MOV |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited / 14_real: kubbeli geniş bant, açık oyma barok kıvrımlar, kademeli cilalı kenar çizgileri, omuzlarda kıvrımlı uçlar — web 02 ile aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12,02 sn (ffprobe); 5. sn karesi: eldivenli elde aynı açık oyma barok bant; readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01 HERO ↔ 02 web ↔ 03/14 real: kubbeli bant, çift çizgili kademeli kenarlar, açık oyma (arkası görünen) akanthus tipi kıvrımlar, omuz altındaki kıvrım terminalleri, düz iç yüz korunmuş. Farklar: AI'da kıvrımlar daha iri/az sayıda ve dizilim birebir değil; omuz terminalleri daha belirsiz (−2). Eklenmiş yazı/damga/taş yok; arka plandaki mermer oyma ürün değil |
| K14 ⚑ | Sembol | GEÇTİ | Üründe sembol/gravür/yazı yok; AI kapakta da eklenmemiş |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03 + 13–16 düzenlenmemiş gerçek (5 adet); açıklama sonunda mockup beyanı. Not: web görselleri (02, 04–07) stüdyo/render görünümlü, sitedeki haliyle (−1) |
| K16 | SEO başlığı | GEÇTİ | 90 karakter; ürün tipi + materyal + öne çıkan özellik. Not: "Filigree" teknik olarak tel işi anlamına gelir, ürün döküm açık oyma — hafif yanıltıcı (SEO −1) |
| K17 | ≤15 kelime | GEÇTİ | 14 kelime (validator) |
| K18 ⚑ | 13 etiket | GEÇTİ | 13; readback tags = listing.json birebir (sıra dahil) |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator OK; en uzun "vintage mens ring"/"ornate band ring" 17 |
| K20 | Açıklama standardı | GEÇTİ | validator `--ring` tüm bölümler OK (RING SIZE GUIDE dahil). Not: "gothic ring" etiketi barok ürünle stil uyumu zayıf, "acanthus ring" kaynakta yok (site "bahçe/yaprak motifli") — yorum (SEO −2) |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated ("micro gold plating over 925 sterling silver"); solid gold yalnız "on request" bölümünde |
| K22 | Attributes | GEÇTİ | readback: Material multi [Sterling silver, Gold] + Gold solidity = Gold plated; Solid/14k yok; Adjustable/Raw/Spinner = No |
| K23 | Bölüm | GEÇTİ | 61388624 = Statement Rings (aynı ID'de Eagle "Statement Ring", Lion Head "Statement Jewelry" — analytics 2026-12-12) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 21.789,45 TL = 212,58 × 2 × 51,25 (Sheet Y satır 130, H=925); readback tek değer |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 27.534,58 TL = 268,63 × 2 × 51,25 (Sheet Y satır 131, H=Mikro Altın); price_match GEÇTİ |
| K26 ⚑ | Para birimi | GEÇTİ | TL (mağaza para birimi; önceki partilerle aynı) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants=90 (2 materyal × 45 beden, şablon), yalnız fiyat |
| K28 ⚑ | Kalıntı | GEÇTİ | listing.json'da başka ürün adı yok (spades/rose/garden/samurai/legion… taraması 0); SKU Barok Desenli Yüzük-925/-gold |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER 14 + ambalaj (son, D-041) = 15 = readback images; 01 AI kapak (D-040), 03 gerçek |
| K30 ⚑ | Taslak kaydı + readback | GEÇTİ | state=draft, checks hepsi true, all_ok (19:48:09) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | Samet elle yayınlar (D-021) |

**Ek not (Sheet):** Barok (130–131) ve Viking (132–133) maliyet satırları I–Y birebir aynı (I=37, J=0/17, K=1, L=25 … Y=212,58/268,63). Satır kopyası DEĞİL görünüyor: E (14mm ↔ 9.5mm), B, C farklı; Sheet'te I (gümüş maliyeti) ağırlığa bağlı — 13 g olan 4 ürünün hepsi I=37 (Son Akşam Yemeği II, İsyanın Kanatları dahil). Aynı ağırlık → aynı fiyat beklenen sonuç. Bilgi notu, aksiyon yok.

**Sonuç:** READY_FOR_APPROVAL (kritik madde KALDI yok)
**İsteğe bağlı iyileştirmeler (ZIP-04 SEO):** başlıkta "Filigree" yerine "Openwork"/"Ornate"; "gothic ring" yerine "baroque jewelry"/"scroll band ring" gibi stile uygun etiket. Site ~14 g ↔ Sheet 13 g çelişkisi firma sahibine sorulabilir (ZIP-01/Q kaydı).
