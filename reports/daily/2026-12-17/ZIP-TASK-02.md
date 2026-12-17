# ZIP-TASK-02 — Bağımsız QC · 2026-12-17 · parti 2026-12-17-0600
KIRMIZI: 2 kolye kopyası (Memento Mori 4642295564, Kıpçak 4642306159) readback'inde fiyat hâlâ Samurai Moon'dan (19.085 / 22.464 TL) ve SKU 'Samurai Moon' kalıntısı; panel girişine dair kayıt yok → kritik FAIL, yayınlanmamalı (A-041). 4. tekrar.

Departman: ZIP-05 · Koşu: 07:31–07:38 (Europe/Istanbul) · Mod: D-028 (Etsy/Chrome/API'ye girilmedi; yerel paket + DRAFT_READBACK.json + Sheet snapshot urunler_2026-12-17.xlsx) · Üretim sonu 06:48 → QC eşiği 07:03. Bağımsızlık: 3 ayrı zip-05 alt-ajanı (3+3+2), hazırlayan oturumdan ayrı.
**Not:** 6 taslak (5 yüzük + Armory) registry'ye göre 07:10'da API'de active (Samet yayınladı) ve Sheet 138–149 boyandı → bu partide QC yayından SONRA çalıştı; K31 uygulanamaz.

## Özet
| Ürün | Listing | Puan | Sonuç |
|---|---|---|---|
| Legacy of the Spartan Ring (spartalinin-mirasi-yuzuk) | [4642282584](https://www.etsy.com/your/shops/me/listing-editor/edit/4642282584) | 95 | GEÇTİ (canlı) |
| Skeleton Claw Ring (iskelet-pencesi-yuzugu) | [4642283420](https://www.etsy.com/your/shops/me/listing-editor/edit/4642283420) | 97 | GEÇTİ (canlı) |
| Double Skull Signet Ring (kurukafa-muhur-yuzuk) | [4642284352](https://www.etsy.com/your/shops/me/listing-editor/edit/4642284352) | 97 | GEÇTİ (canlı) |
| Skeleton Bond Ring (iskelet-bagi) | [4642285162](https://www.etsy.com/your/shops/me/listing-editor/edit/4642285162) | 93 | GEÇTİ (canlı; ağırlık teyidi) |
| Royal Ashes Ring (kraliyet-kulleri-yuzuk) | [4642285958](https://www.etsy.com/your/shops/me/listing-editor/edit/4642285958) | 96 | GEÇTİ (canlı) |
| Armory Chain Bracelet (armory-chain-bileklik) | [4642297471](https://www.etsy.com/your/shops/me/listing-editor/edit/4642297471) | 89 | REVISION (canlı; A-042) |
| Memento Mori Necklace (memento-mori-kolyesi) | [4642295564](https://www.etsy.com/your/shops/me/listing-editor/edit/4642295564) | 76 | KRİTİK FAIL (taslak; A-041) |
| Kipchak Warrior Necklace (kipcak-kolye) | [4642306159](https://www.etsy.com/your/shops/me/listing-editor/edit/4642306159) | 77 | KRİTİK FAIL (taslak; A-041) |

Kontrol edilen 8 · başarılı 5 · revizyon 3 (1 puan, 2 kritik) · ortalama **90,0** (5 başarılı ort. 95,6). Ayrıntı: her ürünün `08_QUALITY_CONTROL/KONTROL.md`.

## Doğrulananlar
- 6 ilan: fiyat = Sheet Y × 2 × 51,283, readback ile kuruşu kuruşuna; price_match + listing_validator GEÇTİ; varyant 90/90/90/90/90/14; Attribute Gold plated, solid/14k yok; ≥1 düzenlenmemiş gerçek foto + gerçek video (kendi Drive videosu); 1. görsel ChatGPT kapak; kalıntı yok.
- AI kapak sadakati 8/8 (Memento Mori yazısı harf harf; Kıpçak miğfer/perçin/zincir zırh; Spartalı kalkan/menderes; Kraliyet fleur-de-lis). Armory v2 sınırda (kilit iki kanca, halkalar biraz uzun).
- Kolyeler: başlık/13 tag/bölüm Symbolic Necklaces/20 varyant/görsel/video doğru; metinde Samurai kalıntısı yok; ölçü 27×27 mm·10 g / 17×33 mm·8 g Sheet ile aynı.

## Bulgular
1. **KRİTİK — kolye fiyat + SKU (K24/K25/K28/K30):** readback 19.085,00 / 22.464,00 TL (Samurai Moon), all_ok=false; 07:07–07:08 readback'ten sonra panel girişi kaydı yok. Doğru: Memento Mori 20.112,17 / 24.170,70 (Y 196,09 / 235,66), SKU "Memento Mori Kolyesi"; Kıpçak 19.436,26 / 22.817,86 (Y 189,50 / 222,47), SKU "Kıpçak Kolye". Kur 51,283 (fx 18.12 18:13'e kadar geçerli).
2. **Armory ağırlık (K09):** ilan + 09 kartı Sheet 45 g, site 18 g (2,5×). 18 g doğruysa canlı ilanda yanlış ağırlık. 02_studio site render'ı 735×403, düşük çözünürlük, bağlantı/kilit gerçekten farklı. "+1 cm" boy kartında var, açıklamada yok (D-016); başlık "BRACELET LENGTH" (şablon "BRACELET SIZE").
3. İskelet Bağı ağırlık: Sheet 9 g ↔ site ~14 g / JSON-LD ~20 g; yükseklik sitede çelişkili.
4. Küçük SEO: Spartalı başlıkta ürün adı yok + hikâyede "sword"→"spear"; Kurukafa Mühür başlıkta "Ring" ×3; İskelet Pençesi ve İskelet Bağı'nda "memento mori ring" etiketi (kaynakta yok, Memento ürünleriyle iç rekabet); İskelet Bağı/Kraliyet başlıkta ürün adı yok.
5. Registry ZJ-073/074: status READY_FOR_DRAFT ↔ stage ETSY_DRAFT ters; 07:10 history kaydında by/status yok. ZJ-065 Samurai status ETSY_DRAFT ↔ etsy.state active.
6. Sheet hücrelerinde satır sonu (C150, Kraliyet B/C) · Kraliyet DRIVE_FILES'ta IMG_3809 ×2 · İskelet Bağı 13/14_real neredeyse aynı kare.
7. Readback açıklama, SKU ve görsel sırası okumuyor (IB-008 açık); listing_validator Windows'ta `-X utf8` gerektiriyor.

## Yayına hazır
Bu partide YAYINA HAZIR satırı açılmadı: 5 geçen ilan zaten canlı. Kolyeler A-041 kapanmadan yayınlanmaz.

## Samet kararı bekleyen
A-041 (kolye fiyat+SKU panel → readback → yeniden QC) · A-042 (Armory ağırlık teyidi; canlı düzeltme onayı) · A-043 (isteğe bağlı canlı SEO düzeltmeleri) · T-0011 · QC'nin yayından önce bitmesi için sıra kuralı (IB-018 önerisi).

## Tekrar eden hata
Kolye kopya fiyat/SKU kaynaktan kaldı — 4. kez (12.12, 14.12, 15.12, 17.12). Commit mesajı yine yapılmamış işi ("fiyat/SKU panelden") yapılmış gibi anlattı. → LESSONS_LEARNED, IB-014 + IB-018.
