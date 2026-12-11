# Etsy Open API v3 — taslak ekleme için uygunluk (2026-12-11, Q-49)
Kaynak: developers.etsy.com (documentation, authentication, tutorials/listings, rate-limits). API Kullanım Şartları sayfası (etsy.com/legal/api) okunamadı (403); ücret konusu doğrulanmadı.

## Teknik olarak yapılabilenler
- createDraftListing → taslak ilan (zorunlu: quantity, title, description, price, who_made, when_made, taxonomy_id, shipping_profile_id, readiness_state_id). Görselsiz ilan taslak kalır.
- uploadListingImage → görsel; ilan başına 2 video (uç nokta adı doğrulanmadı).
- updateListingInventory → varyantlar ve varyant başına fiyat (Material & Finish, Ring size yapısı).
- updateListingProperty → attributes (ayrıntı okunmadı). Tags / materials / section alanları doğrulanmadı.
- Yayın = updateListing state=active → D-021 gereği KULLANILMAZ; yayın Samet'te.

## Erişim
- "Seller App": kendi mağazası için; aktif ve iyi durumdaki mağaza; onay otomatik, dakikalar içinde; yalnız kendi mağaza; ticari kullanım yok. Ücret belirtilmemiş.
- OAuth 2.0 (PKCE), kapsam listings_w (+ listings_r, shops_r). Access token 1 saat, refresh token ~90 gün.
- Hız sınırı: uygulamaya özel (portalda görünür); aşılırsa 429.
- Etsy kriterleri "screen-scraping yok, API'yi atlatma yok" diyor → mevcut Chrome otomasyonu tam da bu riski taşıyor.

## Açık konular (Samet kararı)
1. Uygulamayı Samet açar (developers.etsy.com → Seller App; giriş ve onay Samet'te).
2. CLAUDE.md Kural 11: token hiçbir dosyaya yazılmaz → refresh token nerede tutulacak? Öneri: Windows Kimlik Bilgisi Yöneticisi (dosya değil, depoya girmez) — kural değişikliği/istisnası gerekir.
3. Ücret: API ile taslak oluşturma ücreti yok sayılır; listeleme ücreti yayında alınır (doğrulanmadı).
