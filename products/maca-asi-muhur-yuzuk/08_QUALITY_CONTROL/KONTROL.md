# KONTROL.md — Maça Ası Mühür Yüzük / Ace of Spades Banner Ring (maca-asi-muhur-yuzuk)
Kontrol eden: ZIP-05 (ZIP-TASK-02, bağımsız alt-ajan) · Hazırlayan(lar): ZIP-00 (ek p5) + ZIP-06 (API taslak) · Tarih: 2026-12-15 (QC başlangıcı 20:31)
Etsy: Draft [4640986175](https://www.etsy.com/your/shops/me/listing-editor/edit/4640986175) · Mod: D-028 (Etsy'ye/Chrome'a/internete girilmedi; yerel paket + `DRAFT_READBACK.json` 19:44:29)
Puan: **93/100** (görsel 28/30 · SEO 23/25 · teknik 12/15 · fiyat/varyant 20/20 · taslak/politika 10/10) · Sonuç: **READY_FOR_APPROVAL**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | `backups/sheet-snapshots/urunler_2026-12-15.xlsx` satır 126 (H=925 Ayar Gümüş, Y=265,33) / 127 (H=Mikro Altın Kaplama, Y=341,16); A = `maca-asi-muhur-yuzuk`; SKU -925 / -gold |
| K02 ⚑ | Sarı değil | GEÇTİ | Snapshot satır 126–127 dolgu 00000000. (Karşılaştırma: eski Maça Ası Oymalı satır 100–101 sarı FFFFFF00) |
| K03 ⚑ | Mükerrer yok | GEÇTİ | Eski "Maça Ası Oymalı Mühür Yüzük" (4640080319, Sheet 100–101, site `maca-asi-oymali-erkek-gumus-muhur-yuzuk`) ile **farklı tasarım**, görsellerle doğrulandı: yeni `03_real_unedited.jpg` → ortadan geçen "ACE OF SPADES" kurdele bandı, düz cilalı omuzlar, alt uçta fleur-de-lis; eski `products/maca-asi-oymali-muhur-yuzuk/07_FINAL_ETSY_IMAGES/03_real_unedited.jpg` → yazısız, tüm yüz simetrik barok kıvrım, omuzlar oymalı/filigran. Farklı Sheet satırı, farklı Drive klasörü (IMG_3742–3746 vs IMG_3625–3628), farklı ağırlık/genişlik/maliyet. API taraması TASK-01 raporuna dayalı |
| K04 | Ürün adı | GEÇTİ | Ace of Spades Banner Ring = Maça Ası Mühür Yüzük ("Banner" ayrıştırıcı) |
| K05 | Web açıklaması | GEÇTİ | `00_SOURCE/website_original_tr.md`: şans/cesaret/isyan, iskambilin en güçlü kartı, barok kıvrımlar, "ACE OF SPADES" bandı, cilalı/oksitli kontrast — çeviri sadık |
| K06 | Hikâye | GEÇTİ (uyarı) | Ek iddia yok. "we also offer a separate fully engraved Ace of Spades ring without lettering" cümlesi eski ilanın (4640080319) yayında olmasına bağlı — registry'de hâlâ ETSY_DRAFT, Sheet'te sarı; eski ilan yayında değilse cümle çıkarılmalı (SEO −1) |
| K07 ⚑ | Ölçüler | GEÇTİ | Width 22 mm = Sheet E "22mm"; D/F tire → yok |
| K08 ⚑ | Birim | GEÇTİ | validator; mm / g |
| K09 ⚑ | Ağırlık | GEÇTİ (uyarı) | İlan 20 g = Sheet G "20 gram". Site "18-19 gr (bedene göre değişir)". **Sheet 126–127 maliyet/ağırlık sütunları (I=53, J=23, G=20 gram, Y=265,33/341,16) Kuru Kafa & Güller 128–129 ile birebir aynı** → olası kopyala-yapıştır; firma sahibi teyidi önerilir (teknik −3) |
| K10 | Drive klasörü | GEÇTİ | `02_DRIVE_RAW_IMAGES/DRIVE_FILES.md`: IMG_3742–3745.HEIC + IMG_3746.MOV, sha256 kayıtlı |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited: "ACE OF SPADES" kurdele, maça içinde barok kıvrım, alt uçta fleur-de-lis, düz omuz — web ile aynı |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 9,8 sn (IMG_3746.MOV); readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01_hero (AI) ↔ 02_studio (web) ↔ 03 gerçek: maça silüeti, iki ucu kıvrık kurdele, "ACE OF SPADES" (harf harf, aynı kalın serifli yazı tipi web görseliyle), üstte fleur-de-lis kıvrımı, sağ alt dalgalı kıvrımlar, alt uçta fleur-de-lis + iki nokta, düz cilalı omuz korunmuş. Fark: AI'da üst bölümdeki kıvrımlar biraz daha simetrik; gerçek fotoğrafta harfler daha ince görünüyor (çözünürlük sınırlı) (−2) |
| K14 ⚑ | Sembol/gravür | GEÇTİ | Yazı birebir "ACE OF SPADES"; eklenmiş damga/yazı yok |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03 + 13 + 14 + 15 düzenlenmemiş gerçek foto; açıklamada mockup beyanı var |
| K16 | SEO başlığı | GEÇTİ | 85 karakter, ilgili (ace of spades, spade signet, poker, biker) |
| K17 | ≤15 kelime | GEÇTİ | 15 |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json (13/13 birebir) |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator; en uzun "ace of spades ring" 18; mükerrer yok |
| K20 | Açıklama standardı | GEÇTİ | validator `--ring` tüm bölümler; garanti/sertifika ifadesi yok |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / micro gold plating over 925; gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | Material multi (Sterling silver, Gold) + Gold solidity = Gold plated; Adjustable/Raw/Spinner=No; Band color Silver; Solid/14k yok |
| K23 | Bölüm | GEÇTİ | Gothic Rings (61723552) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 27.196,33 TL = 265,33 × 2 × 51,25 (Sheet Y satır 126; price_match GEÇTİ; readback) |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 34.968,90 TL = 341,16 × 2 × 51,25 (Sheet Y satır 127; readback 34968.9) |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51,25 ECB 2026-12-15 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 90 varyant, materyal başına tek fiyat |
| K28 ⚑ | Kalıntı | GEÇTİ | Eski Maça Ası Oymalı ilanının metni/ölçüsü (20 mm, 12 g, filigran omuz) kalmamış; açıklama yeni tasarımı (banner, düz omuz, 22 mm, 20 g) anlatıyor. SKU readback dışında (IB-008) |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER 14 + ambalaj = 15 = readback images; 01 AI kapak, 03 gerçek |
| K30 ⚑ | Taslak kaydı + readback | GEÇTİ | state=draft, all_ok=true (19:44:29); sonrasında yerel listing değişikliği yok |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | Samet elle yayınlar (D-021) |

**Sonuç:** READY_FOR_APPROVAL (93, kritik yok).
**Notlar / düzeltme önerileri (kritik değil):**
- ZIP-02/Samet: Sheet 126–127 ile 128–129 (Kuru Kafa & Güller) maliyet + ağırlık birebir aynı → firma sahibine teyit (fiyat da bu maliyete dayanıyor). Site 18–19 g diyor.
- ZIP-04: eski Maça Ası Oymalı (4640080319) yayında değilse "we also offer a separate…" cümlesini kaldır.
