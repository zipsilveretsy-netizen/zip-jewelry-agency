# KONTROL.md — Maça Ası Oymalı Mühür Yüzük / Ace of Spades Ring (maca-asi-oymali-muhur-yuzuk)
Kontrol eden: ZIP-05 (ZIP-TASK-02, bağımsız alt-ajan) · Hazırlayan(lar): ZIP-00 (ek p4) + ZIP-06 (API taslak) · Tarih: 2026-12-14 19:04
Etsy: Draft [4640080319](https://www.etsy.com/your/shops/me/listing-editor/edit/4640080319) · Mod: D-028 (Etsy'ye/Chrome'a girilmedi; yerel paket + `DRAFT_READBACK.json` 18:04:30; .bak yok)
Puan: **94/100** (görsel 27/30 · SEO 24/25 · teknik 13/15 · fiyat/varyant 20/20 · taslak/politika 10/10) · Sonuç: **GEÇTİ → READY_FOR_APPROVAL (A-024)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet snapshot `backups/sheet-snapshots/urunler_2026-12-14.xlsx` satır 100 (H=925 Ayar Gümüş) / 101 (H=Mikro Altın Kaplama); A linki = site URL; SKU -925 / -gold |
| K02 ⚑ | Sarı değil (taslak anında) | GEÇTİ | Registry ETSY_DRAFT; boyama yalnız Active sonrası (D-020) — hücre rengi yerel snapshot'tan okunmadı |
| K03 ⚑ | Mükerrer yok | GEÇTİ | TASK-01 p4 raporu: API active 64 / draft 0, başlık+SKU+anahtar kelime eşleşmesi yok (QC API'ye girmedi, rapora dayalı) |
| K04 | Ürün adı | GEÇTİ | Ace of Spades Ring = Maça Ası Oymalı Mühür Yüzük |
| K05 | Web açıklaması | GEÇTİ | 00_SOURCE/website_original_tr.md çevirisi (yazısız maça, barok/gotik oyma, yanlar filigran, oksitli) |
| K06 | Hikâye | GEÇTİ | "İskambilin en güçlü kartı…" kaynakla aynı; ek iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ | Genişlik 20 mm = Sheet E "20mm"; D/F tire → ilanda yok (doğru) |
| K08 ⚑ | Birim | GEÇTİ | validator; mm / g |
| K09 ⚑ | Ağırlık | GEÇTİ (uyarı) | İlan 12 g = Sheet G "12 gram". **Site ~21–22 gr diyor** ve Sheet 100–101 maliyet/ağırlık sütunları Akrep (98–99) satırlarıyla birebir aynı → olası kopyala-yapıştır; ilan kurala uygun (Sheet), firma sahibi teyidi önerilir (teknik −2) |
| K10 | Drive klasörü | GEÇTİ | IMG_3625–3627.HEIC + IMG_3628.MOV (DRIVE_FILES.md, sha256 kayıtlı) |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited, 13_real, 14_real: oymalı maça mühür, sapta fleur-de-lis, yanlar filigran — aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12,0 sn (IMG_3628); readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01 HERO (AI) ↔ 02 studio (web) ↔ 03 real yan yana: maça silüeti, çift çerçeveli kenar, iç simetrik barok kıvrımlar, üst uçta lale/yaprak motifi, sapta fleur-de-lis + noktalar, filigranlı omuzlar korunmuş. Farklar: AI'da kıvrımlar daha simetrik/düzenli, üst uçtaki motif daha belirgin fleur-de-lis'e dönmüş, mühür yüzeyi bandına göre biraz daha büyük/düz görünüyor (−3, kritik değil). Eklenmiş yazı/damga yok |
| K14 ⚑ | Sembol | GEÇTİ | Maça; ürün "yazısız" — hiçbir görselde harf/damga yok |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03 + 13 + 14 düzenlenmemiş gerçek foto; açıklama sonunda mockup beyanı var |
| K16 | SEO başlığı | GEÇTİ | 89 karakter, ilgili anahtar kelimeler |
| K17 | ≤15 kelime | GEÇTİ | 15 |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json (13/13 birebir) |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator; mükerrer yok |
| K20 | Açıklama standardı | GEÇTİ | validator `--ring` bölümler tam; boy tablosu, iade, bakım, YZ beyanı |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / "micro gold plating over 925 sterling silver"; gerçek altın yalnız "SOLID GOLD ON REQUEST" metni |
| K22 | Attributes | GEÇTİ | Material multi (Sterling silver, Gold) + Gold solidity=Gold plated (D-034); Adjustable/Spinner/Raw=No; Band color Silver; Solid/14k/Yellow gold yok |
| K23 | Bölüm | GEÇTİ | Gothic Rings (61723552, sections.json ile doğrulandı) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 21.095,24 TL = 205,98×2×51,207 (Sheet Y satır 100; readback; price_match GEÇTİ) |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 25.822,67 TL = 252,14×2×51,207 (Sheet Y satır 101) |
| K26 ⚑ | Para birimi | GEÇTİ | TL, D-019; kur ECB 2026-12-11, alındı 17:40 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 90 varyant (yüzük şablonu); her materyalde tek fiyat |
| K28 ⚑ | Kalıntı | GEÇTİ | Başlık/etiket/açıklama/attribute'ta başka ürün adı/ölçü/taş yok; SKU readback dışında (IB-008) |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER 13 + ambalaj (D-041) = 14 = readback images; 01 AI kapak (D-040); 03 gerçek |
| K30 ⚑ | Taslak kaydı + readback | GEÇTİ | state=draft, all_ok=true (18:04:30) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | A-024 — Samet elle yayınlar (D-021) |

**Notlar:** Sheet ağırlığı (12 g) ile site (~21–22 gr) arasında büyük fark var; Sheet 100–101'in Akrep satırlarıyla aynı değerleri taşıması ağırlık/maliyetin kopyalanmış olabileceğini düşündürüyor. İlan kurala uygun; Samet/firma sahibine teyit sorusu önerilir (fiyat da aynı maliyete dayanıyor). Açıklamadaki "hand-engraved" ifadesi site "el işçiliği oymalı" ile destekleniyor.
