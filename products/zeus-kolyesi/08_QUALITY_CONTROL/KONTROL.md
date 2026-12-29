# KONTROL.md — Zeus Kolyesi / Zeus Necklace (zeus-kolyesi)
Kontrol eden: ZIP-05 (ZIP-TASK-02, parti 2026-12-29-0600, koşu 2026-12-29-qc, bağımsız oturum) · Hazırlayan(lar): ZIP-00 (paket), ZIP-06 (panel kopyası --into, ZIP-TASK-01) · Tarih: 2026-12-29 (QC 08:01–08:10)
Yöntem (D-028): Etsy/Chrome/API/Sheets/Drive'a girilmedi. Kaynak: yerel paket, `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-29T06:37:31+03:00), Sheet snapshot `backups/sheet-snapshots/urunler_2026-12-29.xlsx` (salt okuma), `operations/FX_RATE.json` (51.648), `operations/translations/work/4650441097.json`.
Listing ID: 4650441097 (draft, D-057 kopyası) · Puan: Görsel 27/30 · SEO 21/25 · Teknik 14/15 · Fiyat/varyant 0/20 · Taslak/politika 4/10 = **66/100** · **FAIL (kritik: fiyat + SKU kalıntısı)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Google Sheets ürünü seçildi | GEÇTİ | Snapshot 238 (H=925 Ayar Gümüş, C=Zeus Kolyesi-925, Y=196.08), 239 (H=Mikro Altın Kaplama, C=Zeus Kolyesi-gold, Y=235.65); A=https://zipjewelrydesign.com/zeus-kolyesi |
| K02 ⚑ | Ürün sarı işaretli değil | GEÇTİ | 238–239 dolgu yok (240 sarı başlıyor) |
| K03 ⚑ | Etsy mükerrer ürün kontrolü yapıldı (canlı + taslak) | GEÇTİ | Registry tek kayıt ZJ-116. Zeus Tanrıların Kralı **Yüzük** (ZJ-118, Sheet 242–243) ayrı ürün (yüzükte altın defne tacı; kolyede yok). Ortak etiket yalnız 'greek mythology', 'gift for him'; yüzük metni ("laurel", "gold") sızmamış. 'king of gods' etiketi yüzük adından değil, Zeus'un mitolojik sıfatı — kabul |
| K04 | Ürün adı doğru | GEÇTİ | "Zeus Necklace" (card.json) |
| K05 | Web sitesi açıklaması doğru | GEÇTİ | Tanrısal kudret/otorite, gökyüzünün efendisi, kararlı ifade, şimşek enerjisi → THE STORY aynı |
| K06 | Ürün hikâyesi doğru (kaynakta olmayan iddia yok) | GEÇTİ (not) | Hikâye kaynakla aynı. **Ancak DETAILS:** "engraved scroll-pattern bail on top" — gerçek fotolarda (03, 14) bail küçük ve **yivli/oluklu**, kıvrım (scroll) oyması yok; bu detay site AI render'ından/kapaktan alınmış → düzeltilmeli (SEO/içerik −2) |
| K07 ⚑ | Teknik ölçüler doğru | GEÇTİ | Sheet E=18mm, F=30mm (cm sütununda mm) ↔ açıklama 18/30 mm, 09_details, 10 dil aynı; site ~30 mm |
| K08 ⚑ | Ölçü birimleri doğru (çift birim yok) | GEÇTİ | validator OK |
| K09 ⚑ | Ağırlık doğru | GEÇTİ | Sheet 10 gram ↔ "approx. 10 g". Site ~12 gr → çelişki (Sheet esas; firma sahibine soru) |
| K10 | Google Drive klasörü doğru | GEÇTİ | 1SOS3J_9… = registry; IMG_4369–4372.HEIC + IMG_4373.MOV |
| K11 ⚑ | Gerçek ürün fotoğrafları doğru ürüne ait | GEÇTİ | 03_real_unedited, 14_real açıldı: sakallı Zeus başı, dalgalı saç, alın kıvrımı, rolo zincir — render ile aynı ürün |
| K12 ⚑ | Gerçek ürün videosu doğru ürüne ait | GEÇTİ | video_etsy.mp4 10.4 sn ← IMG_4373.MOV (10.5 sn); kare açıldı: aynı Zeus kolye. Readback videos=1 |
| K13 ⚑ | Hazırlanan görseller gerçek ürünü doğru temsil ediyor | GEÇTİ (not, −3) | 01_hero (AI) ↔ gerçek: yüz oranı, alın bandı/kıvrımı, saç bukleleri, uzun katmanlı sakal, oval silüet korunmuş; altın ton yok. **Sapma:** bail kapakta ve 02/04 render'larda büyük, kıvrım oymalı; gerçekte küçük yivli. Ana motif sadık |
| K14 ⚑ | Gravür ve semboller korunmuş | GEÇTİ | Gravür/yazı yok; eklenen damga/logo/şimşek sembolü yok |
| K15 ⚑ | Etsy YZ görsel kurallarına uygun (ETSY_POLICY.md) | GEÇTİ | Düzenlenmemiş gerçek foto 4 (03, 13, 14, 15); mockup beyanı var |
| K16 | SEO başlığı uygun | GEÇTİ (not) | Ürün adı başta, materyal, detay. "for Men" kaynakta yok (IB-021) |
| K17 | Başlık ≤15 kelime | GEÇTİ | validator: 14 kelime / 93 karakter |
| K18 ⚑ | Tam 13 etiket | GEÇTİ | Readback 13 = listing.json |
| K19 ⚑ | Her etiket ≤20 karakter | GEÇTİ | validator OK |
| K20 | Açıklama marka standardına uygun | GEÇTİ (not, −2 SEO) | Bölümler tam, D-050, estimate ifadesi. **IB-021 tekrarı:** başlıkta "for Men", etiketlerde 'mens necklace', 'mens silver pendant', 'gift for him' — kaynakta cinsiyet/alıcı yok (listing.json "Recipient: boş — kaynakta alıcı yok" ile çelişkili) |
| K21 ⚑ | Materyal bilgileri doğru (Micro Gold ≠ gold) | GEÇTİ | "micro gold plating over 925 sterling silver"; 10 dilde kaplama |
| K22 | Etsy Attributes doğru | GEÇTİ | Material multi = Sterling silver + Gold, Gold solidity = Gold plated, Spinner = No (standart) |
| K23 | Mağaza bölümü doğru | GEÇTİ | 61559229 = Mythology Necklaces |
| K24 ⚑ | 925 Ayar Gümüş fiyatı doğru | **KALDI** | Beklenen 196.08×2×51.648 = **20.254,28 TL**; readback **19.897,00 TL** (Double Axe kalıntısı) |
| K25 ⚑ | Mikro Altın Kaplama fiyatı doğru | **KALDI** | Beklenen 235.65×2×51.648 = **24.341,70 TL**; readback **23.640,00 TL** (Double Axe kalıntısı) |
| K26 ⚑ | Para birimi doğru (USD) | GEÇTİ | TL mağaza (D-019); yöntem doğru, değer yanlış |
| K27 ⚑ | Varyant yapısı bozulmamış (önce/sonra) | GEÇTİ (kısmi) | variants=20 (2×2×5); before/after dosyası yok |
| K28 ⚑ | Önceki üründen kalan içerik yok | **KALDI** | Fiyat + SKU ('Keskin Balta Kolye', A-092) kalıntı. Metin, etiket, 10 dil çeviri temiz (çok dilli axe/balta araması 0) |
| K29 | Görsel sıralaması doğru | GEÇTİ | UPLOAD_ORDER 11 + ambalaj = readback 12; 1. AI kapak, 3. gerçek foto |
| K30 ⚑ | Etsy taslağı kaydedildi ve yeniden açılarak doğrulandı | **KALDI** | state=draft, all_ok=false (prices=false) |
| K31 ⚑ | Yayın onayı alındı (APPROVAL_QUEUE ID) | UYGULANAMAZ | QC FAIL |

Diğer: Registry ZJ-116 status=READY_FOR_DRAFT / stage=ETSY_DRAFT çelişkili (−1 teknik).

**Puan dökümü:** Görsel/sadakat 27/30 (bail −3) · SEO/içerik 21/25 (kaynaksız "for Men"/cinsiyet etiketleri −2, yanlış "scroll-pattern bail" detayı −2) · Teknik 14/15 · Fiyat/varyant 0/20 · Taslak/politika 4/10 = **66/100**

**Sonuç:** REVISION_REQUIRED (QC: **FAIL — kritik fiyat/SKU kopya kalıntısı**, 66/100)
**Geri gönderilen departman ve düzeltmeler:**
1. Samet (panel, A-092): 20 varyantta 925 = **20.254,28 TL**, Micro Gold = **24.341,70 TL**; SKU `Zeus Kolyesi-925` / `Zeus Kolyesi-gold`.
2. ZIP-06: sonra yeni DRAFT_READBACK (fiyat + SKU); all_ok=true → ZIP-05 yeniden QC.
3. ZIP-04: DETAILS'ta "engraved scroll-pattern bail" → "ribbed bail on top" (gerçek fotoya göre); 10 dil çeviride aynı cümle güncellensin (D-053).
4. ZIP-04 (kritik değil): "for Men" ve 'mens…'/'gift for him' etiketleri yerine kaynakla ilgili ifade (ör. 'lightning god', 'sky god pendant') — ya da Samet bu standardı onaylasın (IB-021).
5. ZIP-03 (kritik değil): kapak bail'i gerçekteki küçük yivli bail'e uymuyor — sonraki üretimde kontrol maddesi.
