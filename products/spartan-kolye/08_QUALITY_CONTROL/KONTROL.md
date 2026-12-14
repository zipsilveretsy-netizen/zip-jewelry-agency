# KONTROL.md — Spartan Kolye / Spartan Warrior Necklace (spartan-kolye)
Kontrol eden: ZIP-05 ZIP-TASK-02 bağımsız alt-ajan · Hazırlayan(lar): ZIP-00 (ek p4 yerel paket) + ZIP-06 (p4b kopya doldurma `--into`) · Tarih: 2026-12-14
Etsy: Draft [4640069541](https://www.etsy.com/your/shops/me/listing-editor/edit/4640069541) (Samet'in açtığı kolye kopyası, Q-53) · Mod: D-028 (Etsy'ye/Chrome'a girilmedi; yerel paket + `DRAFT_READBACK.json` 18:37:45)
Puan: **77/100** (görsel 29/30 · SEO 24/25 · teknik 14/15 · fiyat/varyant 5/20 · taslak/politika 5/10) · Sonuç: **KALDI → REVISION (kritik: K24, K25, K28)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet snapshot 2026-12-14 satır 118–119: C Spartan Kolye-925 / -gold, H 925 Ayar Gümüş / Mikro Altın Kaplama |
| K02 ⚑ | Sarı değil | GEÇTİ | Draft |
| K03 ⚑ | Mükerrer yok | GEÇTİ | Registry history 17:55 API kontrolü |
| K04 | Ürün adı | GEÇTİ | Spartan Warrior Necklace |
| K05 | Web açıklaması | GEÇTİ | Site metniyle uyumlu |
| K06 | Hikâye | GEÇTİ | "courage and determination", "men and women alike" — kaynakta var |
| K07 ⚑ | Ölçüler | GEÇTİ (not) | Width 23 mm / Height 28 mm = Sheet E/F118 (F "28mm" yazılmış → mm). Site "Kalınlık ~4 mm" Sheet'te yok → ilanda yok (doğru) |
| K08 ⚑ | Birim | GEÇTİ | validator |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 11 g = Sheet G118 (site ~12 g; Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | IMG_3681–3683 + IMG_3684.MOV |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited: aynı madalyon |
| K12 ⚑ | Gerçek video | GEÇTİ | readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ (−1) | 01 HERO (AI v1) ↔ 02 web ↔ 03 gerçek (`compare_v1.jpg`): sorguçlu Korint miğferli savaşçı, menderes (Greek key) bordürlü + perçin noktalı yuvarlak kalkan, iki yanda bant sargılı açık çerçeve halkası, dokulu zemin, kulp — birebir. AI'da kalkan oranı çok hafif büyük |
| K14 ⚑ | Gravür/sembol | GEÇTİ | Menderes ve perçinler korunmuş; eklenmiş yazı/damga yok (arka plandaki kabartma sahne üründe değil, sahne dekoru) |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03/13/14 gerçek foto; mockup beyanı var |
| K16 | SEO başlığı | GEÇTİ | 93 karakter |
| K17 | ≤15 kelime | GEÇTİ | 14 |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json birebir |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator |
| K20 | Açıklama standardı | GEÇTİ | Kolye şablonu bölümleri tam |
| K21 ⚑ | Materyal | GEÇTİ | Micro Gold doğru; gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | Material multi + Spinner=No + Gold solidity=Gold plated; kopya kalıntısı yok |
| K23 | Bölüm | GEÇTİ (not) | Symbolic Necklaces (61559495). Mağazada Historical/Gothic kolye bölümü yok; kabul edilebilir |
| K24 ⚑ | 925 fiyatı | **KALDI** | Readback 21.050,33 TL (kolye şablonu/Vestal kalıntısı, `necklace_inventory.json` 2105033). Doğrusu **20.758,29 TL** = 202,69 × 2 × 51,207 (Sheet Y118, H=925). Not: Hayat Güzeldir ile aynı Y — Sheet'te iki ürünün maliyeti (I=34, J=13) aynı olduğu için Y de aynı; kopya hatası değil |
| K25 ⚑ | Mikro altın fiyatı | **KALDI** | Readback 25.767,70 TL (kalıntı). Doğrusu **25.147,76 TL** = 245,55 × 2 × 51,207 (Y119) |
| K26 ⚑ | Para birimi | GEÇTİ | TL |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 20 = 2 zincir × 5 boy × 2 materyal; şablonla aynı |
| K28 ⚑ | Kalıntı | **KALDI** | Başlık/tag/bölüm/attribute temiz; görsel 11 = UPLOAD_ORDER 10 + ambalaj (eski görsel kalmamış). **SKU "Örtülü Vestal Kolye"** kaldı → Spartan Kolye-925 / -gold olmalı |
| K29 | Görsel sırası | GEÇTİ (not) | Sayı tutuyor; readback sıra vermiyor |
| K30 ⚑ | Taslak kaydı + readback | KALDI | state=draft ✔; all_ok=false (prices=false); elle girişten sonra readback yok |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | Revizyon sonrası |

**Sonuç:** REVISION_REQUIRED
**Neden checks.prices=false:** 3 varyasyonlu kolye envanteri API ile yazılamıyor (409, Q-53); fiyat ve SKU kopyalanan ilandan kaldı. Kontrol doğru; fiyat yanlış.
**Geri gönderilen departman ve düzeltmeler:**
1. Samet (panel, 20 varyant): 925 = **20.758,29 TL**, Micro Gold = **25.147,76 TL**; SKU Spartan Kolye-925 / Spartan Kolye-gold. Yapı değişmez.
2. ZIP-06: yeni readback (prices + SKU) → ZIP-05 K24/K25/K28/K30 yeniden kontrol.
3. Registry üst status (READY_FOR_DRAFT) ↔ history (ETSY_DRAFT) tutarsızlığı düzeltilmeli.
