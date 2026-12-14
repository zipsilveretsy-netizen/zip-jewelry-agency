# KONTROL.md — Hayat Güzeldir Antik Sikke Kolye / Life is Beautiful Coin Necklace (hayat-guzeldir-antik-sikke-kolye)
Kontrol eden: ZIP-05 ZIP-TASK-02 bağımsız alt-ajan · Hazırlayan(lar): ZIP-00 (ek p4 yerel paket) + ZIP-06 (p4b kopya doldurma `--into`) · Tarih: 2026-12-14
Etsy: Draft [4640063098](https://www.etsy.com/your/shops/me/listing-editor/edit/4640063098) (Samet'in açtığı kolye kopyası, Q-53) · Mod: D-028 (Etsy'ye/Chrome'a girilmedi; yerel paket + `DRAFT_READBACK.json` 18:39:52)
Puan: **74/100** (görsel 28/30 · SEO 23/25 · teknik 13/15 · fiyat/varyant 5/20 · taslak/politika 5/10) · Sonuç: **KALDI → REVISION (kritik: K24, K25, K28)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet snapshot 2026-12-14 satır 104–105: C Hayat Güzeldir Antik Sikke Kolye-925 / -gold, H 925 Ayar Gümüş / Mikro Altın Kaplama. Not: satır 107'nin A linki bu ürünü gösteriyor ama satır Mısır'ın Sırrı gold (Sheet link hatası, yalnız raporlandı) |
| K02 ⚑ | Sarı değil | GEÇTİ | Draft; Active değil |
| K03 ⚑ | Mükerrer yok | GEÇTİ | Registry history 17:55 API kontrolü (eşleşme yok) |
| K04 | Ürün adı | GEÇTİ | Life is Beautiful = Hayat Güzeldir |
| K05 | Web açıklaması | GEÇTİ | Sakallı figür + "Η ζωή είναι όμορφη", arka yüz telli çalgı + iki figür — kaynakla aynı |
| K06 | Hikâye | GEÇTİ | Kaynak metnin çevirisi; ek iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ (not) | Width 25 mm / Height 27 mm = Sheet E/F104 (F sütunu cm tanımlı ama "27mm" yazılmış → mm kullanıldı). Site JSON-LD "22 mm" çelişkisi → Sheet esas (D-044) |
| K08 ⚑ | Birim | GEÇTİ | validator; zincir boyu cm + in (standart şablon) |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 11 g = Sheet G104 |
| K10 | Drive klasörü | GEÇTİ | IMG_3634–3636 + IMG_3637.MOV |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited: aynı sikke, figür + Yunanca yazı, noktalı kulp |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4; readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ (−2) | 01 HERO (AI v1) ↔ web render ↔ 03 gerçek (`VISUAL_PRODUCTION/10_AI_MOCKUPS/compare_v1.jpg`): düzensiz kenarlı sikke, sola bakan kıvırcık saçlı figür + kumaş kıvrımı, üst kenar boyunca Yunanca yazı, nokta bordür, noktalı sıralı tüp kulp — sadık. Küçük fark: AI yazı harfleri referansla aynı stilde ama birebir harf doğruluğu düşük çözünürlükte teyit edilemiyor; kapak altın tonlu (Micro Gold seçeneği) |
| K14 ⚑ | Gravür/sembol | GEÇTİ | Yazı ve figür korunmuş; eklenmiş damga/yazı yok |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03/13/14 düzenlenmemiş gerçek foto; açıklamada mockup beyanı |
| K16 | SEO başlığı | GEÇTİ (not, −2) | 91 karakter. "Ancient Greek Coin Pendant" ifadesi gerçek antik sikke gibi okunabilir; ürün sikke *tarzı*. Öneri: "Ancient Greek Coin Style Pendant" |
| K17 | ≤15 kelime | GEÇTİ | 14 |
| K18 ⚑ | 13 etiket | GEÇTİ | 13; readback = listing.json birebir |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator |
| K20 | Açıklama standardı | GEÇTİ | Kolye şablonu bölümleri tam (CHAIN LENGTH & STYLE, RETURNS, CARE, ABOUT, mockup beyanı) |
| K21 ⚑ | Materyal | GEÇTİ | Site "24 ayar altın kaplama" diyor; ilanda yalnız Micro Gold Plated (kural). Gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | Material multi + Spinner=No + Gold solidity=Gold plated. Kopya kaynağından Pendant width/height veya Shape kalıntısı yok |
| K23 | Bölüm | GEÇTİ | Symbolic Necklaces (61559495) |
| K24 ⚑ | 925 fiyatı | **KALDI** | Readback 21.050,33 TL. Doğrusu 20.758,29 TL = 202,69 × 2 × 51,207 (Sheet Y104, H=925). 21.050,33 = 205,98 × 2 × ~51,098 → Vestal/Mucizevi şablonunun eski fiyatı (`operations/etsy_api/templates/necklace_inventory.json` amount 2105033; CHANGELOG A-004 "4 ilanda gümüş 21.050,33"). Fark +292,04 TL. Panelden giriş yapıldığına dair geri okuma yok |
| K25 ⚑ | Mikro altın fiyatı | **KALDI** | Readback 25.767,70 TL (şablon kalıntısı, 252,14 × 2 × ~51,098). Doğrusu 25.147,76 TL = 245,55 × 2 × 51,207 (Y105). Fark +619,94 TL |
| K26 ⚑ | Para birimi | GEÇTİ | TL |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 20 = Chain Style (DOC Cable / Wheat) × Chain Length (40–60 cm, 5) × Material & Finish (2) — kolye şablonuyla aynı; yapı değişmemiş. Not: varyant adı "Wheat Chain" (canlı şablon adı, D-017 gereği değiştirilmedi); açıklama "foxtail-style" diye açıklıyor |
| K28 ⚑ | Kalıntı | **KALDI** | Başlık/tag/bölüm/attribute temiz; görsel 14 = UPLOAD_ORDER 13 + ambalaj (eski kopya görseli kalmamış). **SKU "Örtülü Vestal Kolye"** kaynak ilandan kaldı (registry readback_note, rapor ZIP-TASK-01-extra-p4 Ek) — doğrusu Hayat Güzeldir Antik Sikke Kolye-925 / -gold. Açıklama readback'te okunmuyor (IB-008) |
| K29 | Görsel sırası | GEÇTİ (not) | Sayı tutuyor (14). Readback sıra/rank bilgisi vermiyor → 01 AI kapak + son ambalaj ayrıca doğrulanamadı |
| K30 ⚑ | Taslak kaydı + readback | KALDI | state=draft ✔, ancak all_ok=false (checks.prices=false). Fiyat/SKU elle girildikten sonra yeni readback yok |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | Revizyon bitmeden onaya gönderilmez |

**Sonuç:** REVISION_REQUIRED
**Neden checks.prices=false:** Kolye şablonunda 3 varyasyon var (zincir tipi × uzunluk × materyal); Etsy API envanter PUT'u en fazla 2 varyasyon kabul ediyor (HTTP 409, Q-53). `--into` metin/görsel/videoyu yazdı ama envanteri (fiyat + SKU) yazamadı → kopyalanan ilanın fiyatı ve SKU'su kaldı. Kontrol doğru çalışmış; fiyatlar gerçekten yanlış.
**Geri gönderilen departman ve düzeltmeler:**
1. Samet (Etsy paneli, elle — 20 varyantın hepsi): 925 Sterling Silver = **20.758,29 TL**, Micro Gold Plated = **25.147,76 TL**; SKU = Hayat Güzeldir Antik Sikke Kolye-925 / Hayat Güzeldir Antik Sikke Kolye-gold. Yapı/stok/görünürlük değiştirilmez. (Kur 51,207 2026-12-14 17:40 alındı; 36 saatten sonra girilecekse price_match yeniden çalıştırılır.)
2. ZIP-06: girişten sonra API ile salt okuma readback (prices + SKU) → DRAFT_READBACK.json güncelle; ZIP-05 K24/K25/K28/K30'u yeniden kontrol eder.
3. ZIP-04 (öneri): başlıkta "Ancient Greek Coin Style Pendant".
4. Registry: üst `status` alanı READY_FOR_DRAFT, history son kaydı ETSY_DRAFT — tutarsız (ZIP-00 düzeltsin).
