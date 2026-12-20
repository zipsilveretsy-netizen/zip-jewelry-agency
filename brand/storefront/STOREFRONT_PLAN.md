# Etsy Plus vitrin planı — 2026-12-20 (Samet isteği)

## Etsy seçenekleri (Shop Home editor, okundu)
- Banner: Carousel / Collage / Big Banner / Mini / None. Carousel = birden çok foto, her biri ilan/bölüme bağlanır. Min 1200×300.
- Color theme: banner + mağaza ikonundan türetilen renk seçenekleri.
- Featured: Standard grid / **Mixed grid** (1 büyük + 4 küçük, min 5 öğe). Öğe = ilan veya **bölüm**; bölüm kutucuğuna özel görsel (min 680×540).

## Plan
### Carousel (4:1, 3072×768; ChatGPT, metin dahil, harf kontrolü)
| # | Başlık / alt satır | Ürün referansları | Bağlantı |
|---|---|---|---|
| 1 | ZIP JEWELRY / HANDCRAFTED 925 STERLING SILVER · ISTANBUL | Saint Benedict 4612030863, Dragon Red Stone 4638824864, Memento Mori Necklace 4642295564 | (tüm ürünler) |
| 2 | THE FAITH COLLECTION / SAINTS & SACRED SYMBOLS | Saint Benedict, Gold Saint Michael 4630628997, Gold Last Supper 4630639250 | Religious Rings |
| 3 | MYTHOLOGY / GODS, HEROES & LEGENDS | Medusa 4628906603, Valkyrie 4637860772, Viking Skull 4640980752 | Mythology Rings |
| 4 | GOTHIC & MEMENTO MORI / SKULLS, DRAGONS & DARK ROMANCE | Dragon Red Stone, Skull and Roses 4640978178, Wings of Rebellion 4640094377 | Gothic Rings |
| 5 | ANCIENT HISTORY / ROME · SPARTA · EMPIRES | Roman Emperor 4623348780, Spartan Skull 4642282584, Ancient Roman 4638829561 | Historical Rings |

### Mixed grid (bölüm kutucukları, 1700×1350, metinsiz)
1 (büyük) Religious Rings · 2 Gothic Rings · 3 Mythology Rings · 4 Historical Rings · 5 Symbolic Necklaces (Memento Mori, Spartan Warrior, Samurai Moon)

### Renk teması: yeni banner yüklendikten sonra koyu/antik tonlardan seçilir.

## Kurallar
Design Lock: ürün geometrisi/gravürü/taşı/metal rengi referansla aynı; eklenmiş yazı/damga yok. Metin iddiası: yalnız doğrulanmış (925 sterling silver, handcrafted, Istanbul). Gerçek altın ifadesi yok.

## UYGULANDI — 2026-12-20 (Samet isteği, D-028 tek seferlik; Claude in Chrome)
- **Banner → Carousel (en fazla 4 slayt):** 1 ZIP JEWELRY (bağlantısız) · 2 THE FAITH COLLECTION → Religious Rings, buton "Shop Faith Rings" · 3 MYTHOLOGY → Mythology Rings, "Shop Mythology Rings" · 4 GOTHIC & MEMENTO MORI → Gothic Rings, "Shop Gothic Rings". ANCIENT HISTORY banner hazır ama 4 slayt sınırı yüzünden kullanılmadı (final/banner_5_hist.jpg).
- Eski banner yedeği: backup/ETSY_BANNER_OLD_backup.jpg (içinde mağazada olmayan güneş/grifon yüzükler vardı).
- **Featured → Mixed grid, 5 bölüm, özel kapak:** Religious Rings · Gothic Rings · Mythology Rings · Historical Rings · Symbolic Necklaces. Önceki 4 öne çıkan ilan (Saint Benedict, Gold Veiled Vestal, Baroque Cross, Gold Saint Michael) kuyruktan çıkarıldı.
- **Renk teması:** koyu antik kahve (banner'dan türetilen palet).
- Doğrulama: herkese açık mağaza sayfası açıldı; carousel dönüyor, 5 kutucuk doğru section_id'ye gidiyor.
- Görseller: ChatGPT web (Zip Silver), referans = ilanların 1. görselleri; yazı harf harf kontrol edildi; ürünler referansla yan yana kontrol edildi (Viking yüzük zoom ile birebir).
- Kayıt sırasında Etsy JS hatası (onLeaveEditMode) — sayfa yenilenince kaydın tamam olduğu görüldü.

## Öneriler (uygulanmadı)
- Mağaza ikonu yalnız düz "ZIP JEWELRY" yazısı; profesyonel logo ikonu önerilir (marka kararı Samet'te).
- Banner'lar ~2 ayda bir mevsime göre yenilenebilir (Sevgililer Günü slaytı Ocak ortası).

## Logo seçenekleri — 2026-12-20 (Samet: "logo hazırla" → "A olsun"; A YÜKLENDİ)
ChatGPT web, banner_1 tipografi referansı; zemin #5B3A29 (vitrin renk teması ile uyumlu). Dosyalar: brand/storefront/logo/ (karşılaştırma: LOGO_OPTIONS.jpg, 1000 px JPG'ler).
- A — mühür madalyon "ZIP / JEWELRY" (küçük boyutta en okunur; mühür yüzük kimliğiyle uyumlu) ← öneri
- B — "ZJ" monogram + "ZIP JEWELRY" (küçükte alt yazı kayboluyor)
- C — "ZIP" yazı + sekiz köşeli yıldız + "JEWELRY"
Etsy mağaza ikonu: en az 500×500, kare. Samet seçince Shop Home editor → logo yükleme.
- **UYGULANDI 2026-12-20:** A (ZIP_LOGO_A_seal_1000.jpg) mağaza ikonu yapıldı; herkese açık sayfada doğrulandı. Eski ikon (düz "ZIP JEWELRY" yazısı) yedeği: backup/ETSY_SHOP_ICON_OLD_backup.jpg.
