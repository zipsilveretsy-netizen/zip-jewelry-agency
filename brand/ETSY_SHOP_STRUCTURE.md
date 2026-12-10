# Etsy mağaza yapısı
**Durum: OKUNDU** — 2026-12-10, ZIP-06, Claude in Chrome, salt okuma (hiçbir şey kaydedilmedi). Kaynak: Shop Manager + herkese açık mağaza sayfası.

## Mağaza
- Mağaza adı / URL: **ZipJewelryDesign** — zipjewelrydesign.etsy.com (etsy.com/shop/ZipJewelryDesign)
- Shop Manager hesabı: mağaza sahibi hesabı (Samet'in Chrome'unda açık oturum)
- Konum: Istanbul, Türkiye · Etsy'de ~1 ay · 0 satış · 0 yorum · 1 takipçi
- **Mağaza para birimi: TL** (fiyatlar TL girilmiş; D-003 USD kuralıyla ilişki → Q-36)
- İlan durumu: Active 41 · Draft 0 · Expired 0 · Sold Out 0 · Inactive 0 · videolu 41/41
- Tüm ilanlarda **%45 indirim** görünüyor (Q-22 / Q-37)
- Kargo profili adı: **std** (41 ilanın hepsi) — Fixed, "Free shipping" görünüyor. (değiştirilmez)
- İade politikası: Etsy politikası **"No returns or exchanges"** (41 ilanın hepsi), "Buyer can contact seller about any issues with an order." Mağaza politikası sayfası: "See item details for return and exchange eligibility." (Son güncelleme 7 Kas 2026). (değiştirilmez)
- Üretim süresi ayarı: Processing profile **"Made to order" — 1-3 days** (değiştirilmez)
- Varyant baz yapısı: → policies/variation_baseline.json (aşağıdaki şablonlarla karşılaştırılmalı)

## Bölümler (Sections) — 41 ilan
| Bölüm | İlan |
|---|---|
| Religious Rings | 12 |
| Historical Rings | 3 |
| Mythology Rings | 7 |
| Statement Rings | 5 |
| Symbolic Rings | 2 |
| Religious Necklaces | 4 |
| Mythology Necklaces | 2 |
| Symbolic Necklaces | 2 |
| Gothic Rings | 1 |
| Animal Rings | 3 |
| No Section | 0 |
**Bileklik bölümü ve bileklik ilanı YOK.**

## Gözlemler
- Bazı ürünler **iki ayrı ilan** olarak var: gümüş başlıklı + "Gold Plated …" başlıklı (Flora, Running Horses, Saint Michael ring/necklace, Last Supper, Chi Rho, Lion Head, Roman Eagle, Baroque Cross, Wolf Moon). Gümüş ilanın içinde de "Material & Finish: 925 Sterling Silver / Micro Gold Plated" varyantı var → aynı seçenek iki ilanda (Q-38).
- Listing Manager'da başlık altındaki iç ad/SKU bazı ilanlarda ürünle uyuşmuyor: "Gold Plated Wolf Moon Necklace" → "Doğu Ejderhası Kolye"; "Wolf Moon Necklace" → "Doğu Ejderhası Kolye"; "Gold Plated Roman Eagle Ring" / "Roman Eagle Ring" → "Başmelek Mikail Yüzüğü" (Q-38).
- "Valkyrie" araması: tüm durumlarda 0 (K03). "viking" → yalnız Ragnarok Viking Ring (Ragnarök Yüzüğü).

## Şablon ilanlar (salt okuma)
### Yüzük — Saint Michael Ring (gümüş), listing 4612280896, 7 Kas 2026
- Kategori: **Signet Rings** · Physical item
- Başlık 105/140 karakter
- Foto: **7** (20 sınırı, "13 remaining") · video var · sınır **20 foto + 2 video** (Q-29 ✅)
- Varyantlar (2): **Ring size** 45 seçenek, **US** adlarıyla: 5 US … 16 US (çeyrek adımlar) — TR değil · **Material & Finish**: 925 Sterling Silver / Micro Gold Plated — fiyat bu varyanta göre değişiyor (19.053 TL / 23.968 TL)
- Custom options (kişiselleştirme): yok
- Attributes: Materials = Gold, Sterling silver · Gold solidity = Gold plated
- Etiket: 13/13
- SKU dolu (22 karakter)
- Kargo: std · Processing: Made to order 1-3 days · Returns: No returns or exchanges
- Bölüm: Religious Rings · Renewal: Automatic
- Açıklama yapısı (7.539 karakter): başlık satırı → alt başlık → giriş paragrafları → ✦ THE STORY → ✦ DETAILS (madde listesi: ad, marka, metal, tasarım, bant yüksekliği/kalınlık/ağırlık, renk, yüzey, **"Available Ring Sizes: Turkish 9–36"**, US yaklaşık, üretim, atölye) → ✦ CHOOSE YOUR FINISH → ✦ SOLID GOLD ON REQUEST → ✦ PRODUCTION & SHIPPING (1–3 iş günü, express, 3–5 iş günü tahmini) → ✦ RING SIZE GUIDE → ✦ RETURNS & CANCELLATIONS → ✦ CARE INSTRUCTIONS → …
- ⚠ Açıklama "Turkish 9–36" diyor, varyant adları US 5–16. Tutarlılık Samet kararı (LISTING_PROMPT notu).

### Kolye — Saint Michael Necklace (gümüş), listing 4620815387, 19 Kas 2026
- Kategori: **Pendant Necklaces**
- Başlık 111/140 · Foto **14** ("6 remaining") · video var
- Varyantlar (3): **Chain Style**: DOC Cable Chain / **Wheat Chain** · **Chain Length**: 15.75 in / 40 cm, 17.72 in / 45 cm, 19.69 in / 50 cm, 21.65 in / 55 cm, 23.62 in / 60 cm · **Material & Finish**: 925 Sterling Silver / Micro Gold Plated (fiyat bu varyanta göre: 20.792 / 25.132 TL)
- Custom options: yok
- Attributes: Materials = Gold, Sterling silver · **Gold solidity = Gold plated + Solid gold** · **Gold purity = 14k** · **Material features = Upcycled** → **KIRMIZI, Q-34** (Recipient alanı okundu ama hangi değerin seçili olduğu doğrulanmadı)
- Etiket 13/13 (ikisi 20 karakterde kesik: "silver angel necklac", "saint michael neckla")
- Kargo std · Made to order 1-3 days · No returns or exchanges · Bölüm: Religious Necklaces
- Açıklama (9.002 karakter): ✦ THE STORY → ✦ DETAILS (pendant 28×40×3 mm, 11 g, "Chain Style Options: DOC Cable Chain / Wheat Chain", 40–60 cm) → ✦ CHOOSE YOUR FINISH → ✦ SOLID GOLD ON REQUEST → …

### Bileklik
Etsy'de bileklik ilanı yok → +1 cm sunumu okunamadı (Q-31 açık).
