# LISTING_PROMPT — Zip Jewelry Etsy Listeleme Standardı V1
Durum: **AKTİF** (D-010, 2026-12-10). Kaynak: Master Prompt §8 (Samet ayrı ChatGPT promptu yerine master promptu iletti ve sistemi Claude'a bıraktı).
Kullanan: ZIP-04. İçeriği Claude doğrudan yazar; ChatGPT "Etsy Listeleme Şablonu" sohbeti isteğe bağlı ikinci görüştür, zorunlu değildir.
`[ONAY]` işaretli sabit metinler Samet onayı veya Etsy mağaza politikasıyla doğrulanınca kilitlenir (Q-28).

## 1. Girdi paketi (eksikse DUR)
- `00_SOURCE/website_original_tr.md` — Türkçe ad, açıklama, hikâye
- `04_PRODUCT_DATA/product.json` — SKU, ölçüler (yalnız geçerli değerler), ağırlık, varyantlar, onaylı fiyatlar
- Gerçek fotoğraflar — sembol, figür, gravür, yazı envanteri (`VISUAL_PRODUCTION/PRODUCT_SOURCE_INVENTORY.md`)
- `brand/ETSY_SHOP_STRUCTURE.md` — mevcut mağaza bölümleri

## 2. Yazım ilkeleri
- İngilizce, sıcak ama ölçülü, premium; abartı ve emoji yok.
- Hikâye yalnız web açıklamasından. Kaynakta olmayan tarih/mitoloji bilgisi yazılmaz; yorum gerekiyorsa "inspired by", "evokes", "a nod to".
- Ölçü yalnız Sheet'ten; birim bir kez (12 mm, 12 g). Değer yoksa satır yazılmaz.
- Materyal ifadeleri sabit: `925 Sterling Silver` · `Micro Gold Plated` (gerçek altın değildir; "gold ring", "18k" gibi ifadeler yasak). Kaplama 24 ayardır (D-035): "24K micro gold plating" / "24K Gold Plated" yazılabilir; tek başına "24K gold" yazılamaz.
- Yasak iddialar: solid gold (SOLID GOLD ON REQUEST dışında), certified, hypoallergenic, tarnish-free, waterproof, lifetime, guaranteed delivery, antique/ancient (ürün yeni üretimdir; "antique finish" serbest).
- Rakip metni kopyalanmaz. Anahtar kelime tekrarı doğal sınırda.

## 3. Çıktı sırası
### A. SEO TITLE
- ≤15 kelime, ≤140 karakter. Ürünün İngilizce ana adı başta.
- Kalıp: `<Product Name> Ring, <Primary Theme> <Style> Ring, Sterling Silver <Category>, <Gift/Use Phrase>`
- Aynı kelime en fazla 2 kez.

### B. 13 TAGS
- Tam 13, her biri ≤20 karakter, virgülle ayrılmış, başlıkla aynı ifadelerin birebir tekrarı en aza indirilir.
- Dağılım: 3 ürün/figür · 3 tema (mitoloji/tarih) · 3 materyal-stil · 2 kategori · 2 alıcı/hediye.

### C. ATTRIBUTES (Etsy kategori alanları)
| Alan | Kural |
|---|---|
| Category | Jewelry › Rings › (Statement / Signet / Bands …) — Etsy listesinden, mevcut ilanla aynı mantık |
| Primary color | Silver |
| Secondary color | Yalnız görselde açıkça varsa (oksit → Black/Gray) |
| Material | Sterling silver (altın kaplama varyant metninde) |
| Style | Doğrulanabilir olanlar: Boho/Gothic/Art Deco gibi; şüpheliyse boş |
| Occasion / Holiday | Boş bırakılabilir; uydurulmaz |
| Gemstone | None (taş yoksa) |
| Can be personalized | Mevcut şablon ilandaki ayar (değiştirilmez) |
Her satıra kaynak yazılır (Sheet / web / foto / şablon ilan).

### D. PRODUCT DESCRIPTION (iskelet)
```
<Introduction — 2–3 cümle: ürün adı, ana figür, materyal, el işçiliği>

THE STORY
<Web açıklamasından 2–4 cümle. Kaynak dışı bilgi yok.>

DETAILS
• Material: 925 Sterling Silver
• Finish options: 925 Sterling Silver / Micro Gold Plated
• Width: <E> mm            (yalnız geçerliyse)
• Height: <F> cm / Depth: <D> cm (yalnız geçerliyse; Q-07 birim teyidi)
• Weight: approx. <G> g    (yalnız geçerliyse)
• Design details: <fotoğraf envanterinden: figür, semboller, oksit>
• Handmade to order in our Balat workshop, Istanbul

CHOOSE YOUR FINISH
• 925 Sterling Silver — <web'deki yüzey tanımı, ör. oxidized antique finish>
• Micro Gold Plated — micro gold plating over 925 sterling silver (D-014).

SOLID GOLD ON REQUEST
This design can be crafted in solid gold on request. Send us a message for a personal quote.

PRODUCTION & SHIPPING
Each piece is made to order. Production usually takes 1–3 business days. Express shipping is estimated at 3–5 business days. Delivery times are estimates, not guarantees.

RING SIZE GUIDE            (yalnız yüzük)
Sizes are listed in Turkish (TR) sizing. Approximate US equivalents: TR 9 = US 4.75 · TR 12 = US 6 · TR 17 = US 8 · TR 22 = US 10 · TR 27 = US 12 · TR 32 = US 14 · TR 36 = US 15.5. The full chart is in the listing photos. Approximate conversions — confirm your fit before ordering, or message us if you are unsure.
[Kaynak: brand/SIZE_GUIDES.json (D-014). Etsy varyant ölçü adlarının TR olduğu ilk Chrome kontrolünde teyit edilecek. → 2026-12-10 KONTROL: canlı şablon yüzükte varyant adları **US** (5 US … 16 US, çeyrek adımlar, 45 seçenek); açıklama "Turkish 9–36" diyor. Uyumsuzluk → Q-35, Samet kararı.]

CHAIN LENGTH            (yalnız kolye/madalyon)
Available chain lengths: 40 cm (15.7 in) · 45 cm (17.7 in) · 50 cm (19.7 in) · 55 cm (21.7 in) · 60 cm (23.6 in). Pendant position varies with neck size and body shape.
Choose your chain: Doc Cable Chain (classic rounded links) or Foxtail Chain (refined woven texture). (D-015, tüm kolye/madalyonlar)

BRACELET SIZE            (yalnız bileklik)
Available lengths: 18 cm (7.1 in) · 19 cm (7.5 in) · 20 cm (7.9 in) · 21 cm (8.3 in) · 22 cm (8.7 in) · 23 cm (9.1 in). +1 cm option available for every length.

RETURNS & CANCELLATIONS
Each Zip Jewelry ring is prepared to order according to the selected specifications.

We do not generally accept order cancellations or returns for a change of mind or an incorrectly selected ring size, where permitted by applicable law.

If your order arrives with a manufacturing defect, you receive an incorrect item, or we produce a size different from the size ordered, please contact us through Etsy Messages.

We will review the issue and work toward an appropriate resolution.

These conditions do not limit any rights available under applicable consumer protection laws or Etsy's applicable buyer protection policies.

We encourage all customers to confirm their ring size before ordering.
[Kaynak: canlı ilan 4612280896 (Saint Michael Ring) açıklaması, birebir — 2026-12-10 Chrome salt okuma. Etsy iade politikası ayarı: "No returns or exchanges". Yüzük metnidir; kolye/bileklik için "ring"/"ring size" ifadelerinin uyarlaması Samet onayı ister (Q-28a).]

CARE INSTRUCTIONS
Avoid direct contact with perfumes and chemicals. Remove before swimming or showering. Clean gently with a soft cloth. Store in a dry place.

ABOUT ZIP JEWELRY
Founded in 2024, Zip Jewelry creates jewelry inspired by history, mythology, art and symbolism, handcrafted in our workshop in Balat, Istanbul.

<AI_MOCKUP kullanıldıysa beyan satırı — ETSY_POLICY.md>
```

### E. SEO QUALITY CONTROL
`python3 automation/scripts/listing_validator.py products/<slug>/05_CHATGPT_LISTING/listing.json [--ring]` + manuel: anahtar kelime uyumu, teknik veri = product.json, materyal ifadeleri, yasak iddia taraması.

### F. ETSY SECTION
Yalnız `brand/ETSY_SHOP_STRUCTURE.md`'deki mevcut bölümler. Uygun yoksa: `NEW SECTION NEEDED → Samet`.

## 4. Kayıt
`05_CHATGPT_LISTING/listing.json` (title, tags[], attributes{}, description, section, sources{}) + `listing.md` (okunabilir). Revizyonlar `listing_V02.json` … ; onaylı sürüm `listing_APPROVED.json`.

## Taş beyanı (D-025)
Zirkon görünen taşlar **cubic zirconia (CZ)** olarak yalnız açıklamada (DETAILS / Design details) yazılır; başlıkta taş adı geçmez, "zircon" kelimesi kullanılmaz.
