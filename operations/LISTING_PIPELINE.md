# ÜRÜN LİSTELEME HATTI — Operasyon akışı

| Aşama | İş | Departman / Ekip | Skill / betik | Çıkış durumu | Kapı (geçiş şartı) |
|---|---|---|---|---|---|
| 01 | Sheet'te sıradaki boyanmamış ürün, mükerrer kontrol | ZIP-02 / EKİP-1 | zip-new-product-check, sheet_scan.py | NEW_PRODUCT → ASSIGNED | Sarı değil, link geçerli, Etsy'de yok (K01–K03) |
| 02 | Web sitesi metni ve hikâye | ZIP-02 / EKİP-1 | zip-collect-sources | SOURCE_COLLECTION | Metin birebir kaydedildi |
| 03 | Sheet teknik verileri | ZIP-02 / EKİP-1 | zip-collect-sources | | Birimler doğrulandı / soru açıldı |
| 04 | Drive ham foto/video | ZIP-02 / EKİP-1 | zip-collect-sources | | Klasör ↔ ürün eşleşmesi doğrulandı |
| 05 | Web görselleri (en yüksek çözünürlük) | ZIP-02 / EKİP-1 | zip-collect-sources | | Olası YZ görselleri işaretli |
| 06 | Merkezi ürün klasörü + kart | ZIP-02 / EKİP-1 | templates/product-folder | SOURCE_READY / MISSING_INFORMATION | Kart eksiksiz |
| 07a | Görsel üretim | ZIP-03 / EKİP-2 | VISUAL_SYSTEM.md | VISUAL_IN_PROGRESS → VISUAL_READY | Design Lock + Etsy politika |
| 07b | SEO + ilan metni (paralel) | ZIP-04 / EKİP-3 | zip-listing-content | SEO_IN_PROGRESS → SEO_READY | listing_validator GEÇTİ |
| 08 | Fiyat eşleştirme + onay | ZIP-07 / EKİP-5 | price_match.py | PRICE_REVIEW | Samet fiyat onayı |
| 09 | Bağımsız kalite kontrol | ZIP-05 / EKİP-4 | zip-qc-review | QUALITY_CONTROL → READY_FOR_DRAFT / REVISION_REQUIRED | Kritik K maddeleri GEÇTİ |
| 10 | Etsy taslak (şablon kopyası) | ZIP-06 / EKİP-5 | ETSY_LIVE_LOCK, VARIATION_LOCK | ETSY_DRAFT | Taslak yeniden açılıp doğrulandı (K30) — D-018 ile yetkili |
| 11 | Yayın onayı | Samet | APPROVAL_QUEUE | WAITING_APPROVAL → APPROVED | K31 |
| 12 | **Yayın: Samet/ekip elle** (D-021) → ajans Active listesini salt okuyarak doğrular | Samet → ZIP-06 | | PUBLISHED → PUBLISHED_VERIFIED | Listing ID + URL kayıtlı |
| 13 | Sheet sarı işaretleme | ZIP-06 / EKİP-5 | Sheets bağlayıcısı, yalnız arka plan rengi A–Z | SHEET_MARKED → COMPLETED | Yalnız PUBLISHED_VERIFIED sonrası — D-020 kalıcı yetki |

Herhangi bir aşamada çözülemeyen engel → `BLOCKED` (+ neden). Durum geçmişi `PRODUCT_REGISTRY.json → history`.

## Paralellik ve ekip kuralları
- 07a ve 07b paralel yürüyebilir; ikisi de SOURCE_READY şartına bağlıdır.
- Aynı ürünün aynı aşaması iki kişiye atanamaz (`task_lock.py claim` reddeder).
- ZIP-05'i yapan kişi o ürünün 07a/07b'sini yapmamış olmalı.
- Biten iş yeniden yapılmaz: teslim `templates/TASK_HANDOFF.md` formatında `TASK_QUEUE.json → handoff`'a yazılır.

## Çok bilgisayarlı ekip için önerilen paylaşım modeli
1. **Tek özel GitHub deposu** (bu klasör): kurallar, ajanlar, registry, görev kuyruğu, kilitler. Her işten önce `git pull`, kilit/durum değişikliğinden hemen sonra `commit + push`. Push reddi = başkası önce davrandı → pull, tekrar bak.
2. **Büyük dosyalar** (HEIC, MOV, 2000px JPG) git'e değil, ajansa ait ayrı bir **Drive klasörüne** (firma sahibinin arşivinden ayrı) konur; ürün klasöründe yalnız bağlantı + sha256 tutulur. `.gitignore` bunu zorlar.
3. İleride: TASK_QUEUE'yu Google Sheets'te ayrı bir "Ajans Görev Takibi" dosyasına veya bir proje aracına taşımak (Samet kararı).
