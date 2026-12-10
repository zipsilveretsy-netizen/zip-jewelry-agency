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
- Materyal ifadeleri sabit: `925 Sterling Silver` · `Micro Gold Plated` (gerçek altın değildir; "gold ring", "18k" gibi ifadeler yasak).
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
• Micro Gold Plated — a thin gold plating over 925 sterling silver. [ONAY: altın kaplamanın gümüş üzerine olduğu]

SOLID GOLD ON REQUEST
This design can be crafted in solid gold on request. Send us a message for a personal quote.

PRODUCTION & SHIPPING
Each piece is made to order. Production usually takes 1–3 business days. Express shipping is estimated at 3–5 business days. Delivery times are estimates, not guarantees.

RING SIZE GUIDE            (yalnız yüzük)
Select your US ring size from the menu. If you are unsure of your size, message us before ordering. [ONAY: onaylı TR–US tablo]

RETURNS & CANCELLATIONS
[ONAY: Etsy mağaza politikasından birebir — Chrome ile okunacak. Doldurulmadan ilan taslağa gitmez.]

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
