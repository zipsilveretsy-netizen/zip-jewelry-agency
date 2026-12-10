# Etsy materyal attribute taraması — 2026-12-10 (ZIP-06, salt okuma)
Yöntem: Claude in Chrome, her ilanın düzenleme ekranı açıldı, seçili attribute değerleri okundu ("Remove value …" düğmeleri), **kaydedilmeden** çıkıldı. 41/41 ilan. İstekler arası ≥20 sn, CAPTCHA/429 yok. Bugünkü Etsy sayfa sayısı ≈56 (≤60) → bir sonraki Etsy işi için en az 1 saat ara.

## Sonuç
**KIRMIZI: 41 ilanın 24'ünde gerçek altın beyanı var.** Ürünler 925 gümüş / mikro altın kaplama (Kural 2).

### Kolyeler — 8/8 hatalı
Hepsinde: Gold solidity = Gold plated · **Gold purity = 14k** · **Material features = Upcycled** · Recipient = **Boys, Men, Unisex kids**

| Listing ID | İlan | Solid gold |
|---|---|---|
| 4631541242 | Gold Plated Saint Michael Necklace | ✔ |
| 4620815387 | Saint Michael Necklace | ✔ |
| 4631542536 | Gold Plated Wolf Moon Necklace | ✔ |
| 4620840873 | Wolf Moon Necklace | ✔ |
| 4626252956 | Athena Coin Necklace | ✔ |
| 4620824749 | Chinese Dragon Necklace | ✔ |
| 4631532927 | Gold Plated Baroque Cross Necklace | — |
| 4620811152 | Baroque Cross Necklace | — |

### Yüzükler — 16/33 hatalı (Gold solidity = Gold plated **+ Solid gold**)
4620146869 Ragnarok Viking · 4628927568 Tree of Life · 4628906603 Medusa · 4628896387 Wolf Pack · 4628281132 Eve and Serpent · 4628253592 Gothic Shadow · 4626288576 Compass Rose · 4626238148 Creation of Adam · 4623348780 Roman Emperor · 4623317717 Crown of Thorns · 4623297799 Gothic Knight · 4622831926 Twin Serpent · 4620145290 Japanese Kanji · 4620132780 Saint George · 4620119694 Eagle · 4614258465 Dragon and Koi

### Temiz yüzükler — 17/33 (Materials = Gold, Sterling silver · Gold solidity = Gold plated)
Flora ×2, Running Horses ×2, Chi Rho ×2, Lion Head ×2, Roman Eagle ×2, Saint Michael ×2, Last Supper ×2, Greek Gods, Gold Plated Saint Benedict (⚠ ek olarak Materials = **Yellow gold** — gerçek altın gibi okunabilir, düzeltmeye dahil edilmesi önerilir).

## Önerilen düzeltme (UYGULANMADI — onay A-002)
- Tüm ilanlarda: **Solid gold**, **14k**, **Upcycled**, **Yellow gold** kaldırılır; Gold solidity = yalnız Gold plated.
- Kolyelerde Recipient: **Boys / Unisex kids** kaldırılması önerilir (çocuk ürünü güvenlik kuralları riski; ürün yetişkin takısı). Karar Samet'in.
- Mağazada satış 0 → "satan ilan yeniden yazılmaz" kuralı engel değil; yalnız attribute değişir, başlık/açıklama/foto değişmez.
- Hız: 24 düzenleme, oturum ≤30 düzenleme sınırına sığar; ama bugün sayfa sınırı dolmak üzere → ayrı oturumda.
