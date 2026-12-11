# ZIP-TASK-02 — Bağımsız QC · 2026-12-11 · Parti: ZIP-TASK-01 `2026-12-11-test5`
Departman: ZIP-05 · Koşu: 19:03–19:08 (Europe/Istanbul) · Hazırlayan oturumdan bağımsız (zamanlı görev oturumu).
Özel durum: Parti QC'den **önce yayınlandı** (A-003, Samet kararıyla QC atlandı) ve A-004 ile gümüş fiyatı düzeltildi. Bu QC **canlı ilanlar** üzerinde salt okuma yapıldı; hiçbir alan düzenlenmedi. Bulgular canlı düzenleme **önerisi** olarak A-005'e yazıldı.

## Yöntem (kaynağa geri dönüş)
- Sheet `Ürünler` satır 66–75 bağlayıcıyla yeniden okundu → product.json ile **birebir** aynı (ölçü, ağırlık, Y).
- `listing_validator.py` (5/5 GEÇTİ), `price_match.py` (5/5 GEÇTİ; kur 51,098, ECB 2026-12-10).
- Etsy Shop Manager (Claude in Chrome, ETSY_LIVE_LOCK alındı/bırakıldı, 7 sayfa, ≥20 sn): durum, başlık, açıklama (normalize hash = listing.json), 13 etiket, fiyat alanları, varyant sayıları, bölüm, SKU, foto/video sayısı, attribute değerleri.
- Mükerrer: Dragon Ring ↔ canlı "Dragon and Koi Fish Ring" (4614258465) görsel karşılaştırma → **farklı tasarım** (Koi: geniş bant, koi balığı kabartması; Dragon: ejder başı + küçük tırnaklı kırmızımsı taş).
- Görseller: AI_MOCKUP yok, set web görseli + düzenlenmemiş gerçek foto (V4-lite). Sadakat riski düşük; tam V4 HERO kompoziti yok.

## Puanlar (görsel 30 · SEO 25 · teknik 15 · fiyat/varyant 20 · taslak/politika 10)
| Ürün | Etsy ID | Görsel | SEO | Teknik | Fiyat/Varyant | Politika | **Toplam** | Sonuç |
|---|---|---|---|---|---|---|---|---|
| Valkyrie Ring | 4637860772 | 27 | 24 | 12 | 20 | 9 | **92** | GEÇTİ (küçük düzeltme önerisi) |
| Saint Mark Lion Ring | 4637865285 | 27 | 24 | 12 | 20 | 9 | **92** | GEÇTİ (küçük düzeltme önerisi) |
| Dragon Ring | 4637866971 | 27 | 23 | 10 | 20 | 6 | **86** | **FAIL — kritik (doğruluk/politika)** |
| Miraculous Medal Necklace | 4637866390 | 27 | 23 | 8 | 20 | 9 | **87** | REVISION |
| Veiled Vestal Necklace | 4637867784 | 27 | 21 | 9 | 20 | 9 | **86** | REVISION |
Ortalama: **88,6** · Başarılı 2 · Revizyon 2 · Kritik FAIL 1. ("READY_FOR_APPROVAL" uygulanamaz: ilanlar zaten yayında.)

## Doğrulananlar (5/5)
Active · başlık ≤15 kelime/≤140 karakter · tam 13 etiket ≤20 karakter · açıklama = onaylı listing.json (kolyede iade bölümü kopyalanan canlı kolyeden; zincir uzunluğu metnine uyarlanmış) · ölçü/ağırlık = Sheet · fiyat gümüş 21.050,33 / 26.104,95 TL, mikro altın 25.767,70 / 32.843,75 TL = Y×2×kur · varyant: yüzük 45 ölçü × 2 materyal, kolye 2 zincir × 5 uzunluk × 2 materyal · bölümler doğru · 1 video · foto: 13/9/13/11/10 · işleme profili Made to order 1–3 gün · iade "No returns or exchanges" · Who made "I did", Made to order.

## Hatalar
1. **KRİTİK — Dragon Ring taş beyanı doğrulanmamış.** Attribute `Stone source = Natural` + açıklama/başlık "red zircon stone / Red Stone". Kaynak: web TR "zirkon taş", web JSON-LD "cabochon taş" (çelişkili); gerçek fotoğrafta taş **tırnaklı, facetalı, pembe-kırmızı** görünüyor (cabochon değil). Kübik zirkonya (sentetik) ise "Natural" ve "zircon" yanlış materyal beyanı olur (Kural 1, Etsy doğru tanıtım). Firma teyidi yok (hazırlayan ekip de not etmişti).
2. Tüm 5 ilanda şablon kalıntısı `Stone source = Natural`; Valkyrie, Saint Mark, Mucizevi, Vestal'de **taş yok** → yanlış attribute.
3. Kolyelerde (Mucizevi, Vestal) şablon kalıntısı: `Shape = Cross` (ürünler oval madalyon / büst), `Style = Minimalist`, `Occasion = Anniversary`, `Holiday = Valentine's Day` — LISTING_PROMPT: "Occasion/Holiday uydurulmaz".
4. Vestal: başlık "for Her" + etiket "gift for her", alıcı attribute'u şablondan **Men** (hazırlık notu: Samet kararı) → tutarsızlık; ayrıca başlık "Ancient Sculpture Inspired" + etiket "ancient art jewelry" — "ancient" yasak listesinde (inspired kullanımı sınırda).
5. Mucizevi/Vestal yüksekliği Sheet'in "cm" sütununda "30MM/25MM" (Q-07 açık); ilanda mm kullanıldı — web sitesiyle tutarlı (~30 mm), risk düşük.
6. Tüm ilanlarda `Materials = Gold` + `Gold solidity = Gold plated` (Q-40 açık; puan kesilmedi, karar bekliyor).
7. Görsel seti V4-lite: 01 HERO kompozit yok (−3 görsel, Samet'in deneme kabulü).

## Düzeltme önerileri (A-005 — Samet onayı olmadan uygulanmaz)
a) Dragon: taş türü firma sahibinden teyit (Q-46). Teyide kadar öneri: `Stone source` değerini kaldır; açıklamada "red zircon stone" → "a red stone" (başlık "Red Stone" kalabilir).
b) 4 taşsız ilanda `Stone source = Natural` kaldır.
c) 2 kolyede Shape/Style/Occasion/Holiday kalıntılarını kaldır (Shape gerekiyorsa Oval — Mucizevi).
d) Vestal: alıcıyı Women/Unisex yap **veya** başlık/etiketteki "for Her"i değiştir (Samet seçer); "ancient art jewelry" etiketi → ör. "classical art pendant".

## Samet kararı bekleyen
A-005 (canlı attribute/metin düzeltmesi) · Q-46 (Dragon taş türü) · Q-40 (Materials Gold) · Vestal alıcı/başlık tercihi.

## Tekrar eden hata → önleyici kontrol
Kopyalanan şablon ilandan attribute kalıntısı (LESSONS 2026-12-10 PlushNestCraft dersi tekrarlandı) → IB-004: TASK-01'de kopyalamadan sonra **tüm attribute'ların** (Show all attributes) listelenip ürüne göre beyaz liste kontrolü; Stone source/Shape/Occasion/Holiday varsayılan boş.
