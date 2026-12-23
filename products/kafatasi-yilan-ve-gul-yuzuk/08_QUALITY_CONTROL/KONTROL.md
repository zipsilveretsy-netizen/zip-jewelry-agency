# KONTROL.md — Kafatası Yılan ve Gül Yüzük / Skull, Snake & Rose Ring (kafatasi-yilan-ve-gul-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek parti extra-2026-12-23-p6) · Tarih: 2026-12-23 (QC başlangıç ~19:36 +03)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T17:23:11+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 194–195, XML salt okuma) + `00_SOURCE/website_original_tr.md`. Araçlar (QC koşusu): `price_match.py` GEÇTİ, `listing_validator.py --ring` 0 KALDI; fiyatlar Sheet Y'den ayrıca elle yeniden hesaplandı.
Draft ID: **4647047654** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 194 (H 925 Ayar Gümüş, Y 196.09) / 195 (H Mikro Altın Kaplama, Y 235.65); A = .../kafatasi-yilan-ve-gul-yuzuk |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-23 snapshot A194/A195 dolgu yok; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel, not) | Registry'de tek ZJ-095. Benzer temalar: "Mystic Garden Ring" (mistik-bahce-yuzuk, Sheet 124–125, 10 mm/11 g, tek kafatası + oyma güller, yılan yok) ve "Skull and Roses Signet Ring" (kuru-kafa-guller-yuzuk, oval mühür) — görsel kıyasla farklı tasarımlar. Mükerrer değil. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Skull, Snake & Rose Ring" (kart 09/20 + açıklama); başlık "Skull Snake and Rose Ring" |
| K05 | Web açıklaması | GEÇTİ | güzellik/tehlike/ölümlülük, hayatın çelişkili doğası, derin kabartma + oksit kontrastı, gotik estetik, karanlık estetiği sevenler — sadık |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok (açıklamada) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 9 mm = Sheet E194/E195 "9mm"; D/F "-" kullanılmamış |
| K08 ⚑ | Birimler | GEÇTİ | mm / g tek birim |
| K09 ⚑ | Ağırlık | GEÇTİ | İlan + 09_details "10 g" = Sheet G "10 gram"; sitede ağırlık yok |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4076–4079 HEIC + IMG_4081.MOV |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03_real_unedited, 13–15: kafatasları + pullu yılan + güller çevre boyunca kabartma |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn 608×1080; 3. sn karesi aynı yüzük (yan görünüm), parke taşı zemin; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero (= SKULLSNAKE_01_HERO_AI_v1.png) ↔ 02_studio: merkez kafatası, iki yan kafatası, kafatasları arasından geçen pullu yılan, üst/alt sıra güller, iç duvarda delik dokusu — yerleşim birebir. ↔ 13_real: motif seti aynı; ancak gerçek parçada güller ve kafatasları daha küçük/sık ve kabartma daha alçak; kapak oranları 02_studio (site görseli) ile örtüşüyor |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne eklenen damga/yazı/taş yok; sahnedeki mum, gül yaprağı, kitap dekor |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ (not) | 03 düzenlenmemiş gerçek foto 3. sırada; mockup beyan satırı var. Not: 02_studio/04_web site dosya adları "professional-macro-product-photography-…" — sitenin kendi AI render'ı olabilir; manifestte WEBSITE_IMAGE etiketli, yerelden doğrulanamadı (beyan satırı kapsıyor) |
| K16 | SEO başlığı | GEÇTİ (not) | "Memento Mori" kaynakta geçmiyor ("ölümlülük" yorumu); "mens silver ring"/"gift for him" kaynakta cinsiyet yok |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime (sınırda) / 91 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "memento mori ring" 17 |
| K20 | Açıklama standardı | GEÇTİ (not) | Bölümler tam (RING SIZE GUIDE US/TR); RETURNS şablon metni — iade önermiyor (D-050 uyumlu). Not: DETAILS "smooth polished inner band" — 02_studio iç duvarda delikli/petek doku gösteriyor; gerçek fotolarda iç yüzey net görünmüyor → doğrulanamadı |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated; gerçek altın yalnız "on request"; "Pictured in 925 Sterling Silver" doğru |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, Gold solidity = Gold plated (D-034); 14k/Solid yok |
| K23 | Bölüm | GEÇTİ | shop_section_id 61723552 = "Gothic Rings" = listing.json + registry |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 196.09×2×51.462 = 20.182,37 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 235.65×2×51.462 = 24.254,04 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 (ECB 2026-12-22) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09_details / 20_order_care "SKULL, SNAKE & ROSE RING"; açıklama/etiketlerde başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER `order` = `manifest` (10 dosya; 3 site görselinden 2'si kullanılmış); 1. AI kapak, 3. gerçek foto; +ambalaj = readback images 11 (D-041) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 93/100
Görsel/sadakat 27/30 (kapak oranları site render'ını izliyor; gerçek parçada motifler daha küçük ve kabartma daha alçak −2; 02/04 site görsellerinin gerçek foto/AI ayrımı yerelden doğrulanamadı −1) · SEO/içerik 22/25 ("Memento Mori" kaynak dışı yorum −1; "smooth polished inner band" doğrulanamadı / 02_studio ile çelişiyor −1; "mens"/"gift for him" kaynakta cinsiyet yok −1) · Teknik 14/15 (registry `status` NEW_PRODUCT / `stage` ETSY_DRAFT tutarsız −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok; geometri, sembol seti ve taşsızlık korunmuş). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** DETAILS'ten "smooth polished inner band" çıkarmak veya firma sahibine iç yüzeyi sormak (ZIP-04); "memento mori ring" etiketi yerine "skull snake ring" gibi kaynağa dayalı ifade (ZIP-04); registry status eşitleme (ZIP-00).
