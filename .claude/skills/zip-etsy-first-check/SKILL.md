---
name: zip-etsy-first-check
description: Claude in Chrome ile Etsy mağazasının ilk SALT OKUMA keşfi — mağaza kimliği, Valkyrie mükerrer kontrolü, mağaza bölümleri, şablon ilan yapısı (yüzük/kolye/bileklik), iade politikası. "Etsy ilk kontrol", "Etsy'yi incele", "başla" isteklerinde kullan.
---
# Etsy ilk keşif (ZIP-06, salt okuma)
**Etsy'de hiçbir şeyi değiştirme, kaydetme, yayınlama, mesaj gönderme.** `policies/ETSY_SPEED_RULES.md`: tek sekme, istekler arası ≥20 sn, ≤60 sayfa. CAPTCHA/429/"unusual activity" → DUR, Samet'e bildir.
Samet'i yorma: adımları kendin yürüt, yalnız giriş/izin gerekirse sor.

0. `git pull`. `python3 automation/scripts/task_lock.py etsy-lock` (yoksa ETSY_LIVE_LOCK.json'u elle kilitle).
1. Chrome sekmelerini listele, Etsy Shop Manager'ı aç. Giriş yoksa Samet'ten girmesini iste. Mağaza adı + hesap → `memory/TOOLS_AND_ACCESS.md`.
2. Listings'te "valkyrie" ara (Active / Draft / Inactive / Expired). Sonuç → `products/valkyrie-yuzuk/08_QUALITY_CONTROL/KONTROL.md` K03 + PRODUCT_REGISTRY history.
3. Mağaza bölümleri (Sections) + her bölümdeki ilan sayısı → `brand/ETSY_SHOP_STRUCTURE.md`.
4. Bir yüzük, bir kolye/madalyon, varsa bir bileklik ilanının **düzenleme ekranını sadece oku** (kaydetme!): kategori, attributes, varyantlar (adlar, sıra, seçenekler, fiyat yöntemi), kişiselleştirme, kargo profili, üretim süresi, iade politikası, foto/video sayısı ve sınırı, mağaza bölümü, etiket sayısı, açıklama yapısı. Sayfadan **kaydetmeden çık** ("Leave without saving"). → `brand/ETSY_SHOP_STRUCTURE.md` "Şablon ilanlar" bölümü. Bilekliklerde +1 cm sunumu (Q-31), foto sınırı (Q-29), yüzük ölçü adları TR mi (LISTING_PROMPT notu).
5. Mağaza iade/iptal politikası metnini birebir → `templates/LISTING_PROMPT.md` RETURNS bölümündeki [ONAY] yerine (Q-28a).
6. `etsy-unlock`. `memory/OPEN_QUESTIONS.md` (Q-05, Q-12, Q-28, Q-29, Q-31) ve `memory/CHANGELOG.md` güncelle. `git add -A && git commit -m "Etsy ilk keşif (salt okuma)" && git push`.
7. Samet'e CLAUDE.md §8 formatında kısa Türkçe rapor.
