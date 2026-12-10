---
name: zip-listing-content
description: SOURCE_READY bir ürün için onaylı Zip Jewelry şablonuyla İngilizce Etsy başlığı, 13 etiket, attributes, açıklama ve bölüm önerisi hazırlar ve mekanik kontrolden geçirir. "SEO hazırla", "ilan metni yaz" isteklerinde kullan.
---
# Listeleme içeriği (ZIP-04)
Standart: `templates/LISTING_PROMPT.md` (D-010) — yazım ilkeleri, A–F kalıpları ve açıklama iskeleti oradadır. `[ONAY]` işaretli metin doğrulanmadıysa içeriği yaz ama ilanı `READY_FOR_DRAFT`'a geçirme (Q-28).
1. Girdi: `00_SOURCE/website_original_tr.md`, `04_PRODUCT_DATA/product.json`, gerçek fotoğraflar (görsel olarak incele: semboller, gravür, yazı).
2. Çıktı sırası: A SEO TITLE · B 13 TAGS · C ATTRIBUTES · D DESCRIPTION · E SEO QC · F ETSY SECTION (`templates/LISTING_OUTPUT_TEMPLATE.md`).
3. Hikâye yalnız web açıklamasından; kaynakta olmayan anlamı kesin bilgi gibi yazma ("inspired by", "evokes" gibi ölçülü dil).
4. Ölçüler yalnız Sheet'ten; değer yoksa satırı hiç yazma. Birimi bir kez yaz.
5. Materyal: `925 Sterling Silver` / `Micro Gold Plated (gold plating over 925 sterling silver)` — ikinci ifade ancak Samet/firma doğruladıysa. Gerçek altın yalnız SOLID GOLD ON REQUEST bölümünde.
6. RING SIZE GUIDE yalnız yüzüklerde.
7. `05_CHATGPT_LISTING/listing.json` + `listing.md` kaydet, `python3 automation/scripts/listing_validator.py products/<slug>/05_CHATGPT_LISTING/listing.json [--ring]` çalıştır, sonucu E bölümüne yaz.
8. Mağaza bölümü: yalnız `brand/ETSY_SHOP_STRUCTURE.md`'de kayıtlı bölümler. Yoksa "YENİ BÖLÜM GEREKİYOR → Samet" yaz.
