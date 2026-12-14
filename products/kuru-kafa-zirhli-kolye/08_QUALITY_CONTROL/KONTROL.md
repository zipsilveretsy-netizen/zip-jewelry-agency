# KONTROL.md — Kuru Kafa Zırhlı Kolye / Armored Skull Necklace (kuru-kafa-zirhli-kolye)
Kontrol eden: ZIP-05 ZIP-TASK-02 bağımsız alt-ajan · Hazırlayan(lar): ZIP-00 (ek p4 yerel paket) + ZIP-06 (p4b kopya doldurma `--into`) · Tarih: 2026-12-14
Etsy: Draft [4640069413](https://www.etsy.com/your/shops/me/listing-editor/edit/4640069413) (Samet'in açtığı kolye kopyası, Q-53) · Mod: D-028 (Etsy'ye/Chrome'a girilmedi; yerel paket + `DRAFT_READBACK.json` 18:38:39)
Puan: **75/100** (görsel 29/30 · SEO 23/25 · teknik 14/15 · fiyat/varyant 4/20 · taslak/politika 5/10) · Sonuç: **KALDI → REVISION (kritik: K24, K25, K28)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet snapshot 2026-12-14 satır 122–123: C Kuru Kafa Zırhlı Kolye-925 / -gold, H 925 Ayar Gümüş / Mikro Altın Kaplama |
| K02 ⚑ | Sarı değil | GEÇTİ | Draft |
| K03 ⚑ | Mükerrer yok | GEÇTİ | Registry history 17:55 API kontrolü |
| K04 | Ürün adı | GEÇTİ | Armored Skull Necklace (site EN adıyla aynı) |
| K05 | Web açıklaması | GEÇTİ | Site metniyle uyumlu |
| K06 | Hikâye | GEÇTİ | "darkness and mystery… reminiscent of armor" kaynakta var |
| K07 ⚑ | Ölçüler | GEÇTİ (not) | Width 12 mm / Height 39 mm = Sheet E/F122 (F "39mm" → mm); 09_details kartı aynı |
| K08 ⚑ | Birim | GEÇTİ | validator |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 9 g = Sheet G122 (site ~12 g; Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | IMG_3689–3690 + IMG_3692.MOV |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited: aynı uç |
| K12 ⚑ | Gerçek video | GEÇTİ | readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ (−1) | 01 HERO (AI v1) ↔ web render ↔ 03 gerçek (`compare_v1.jpg`): uzun sivri zırh formu, çift çizgili baklava kafes, her hücrede küçük kafatası, üstte kırmızı taş sıralı bilezik + U kulp — sadık. AI'da hücre sayısı/kafatası dizilimi gerçeğe yakın; küçük oran farkı |
| K14 ⚑ | Gravür/sembol | GEÇTİ | Kafatası + kafes korunmuş; eklenmiş yazı/damga yok (arka plandaki haç bayrağı sahne dekoru, üründe değil) |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03/13 gerçek foto; mockup beyanı var |
| K16 | SEO başlığı | GEÇTİ | 95 karakter |
| K17 | ≤15 kelime | GEÇTİ | 14 |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json birebir |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator |
| K20 | Açıklama standardı | GEÇTİ (not, −2) | Bölümler tam. Taş konumu ifadesi kısmen yanlış: "U-shaped bail set with a row of small red stones" — gerçekte taşlar kulpta değil, kulpun altındaki üst bilezik/yakada. Öneri: "a band of small red stones below the U-shaped bail". Taş türü belirtilmemiş (doğru; uydurma yok) |
| K21 ⚑ | Materyal | GEÇTİ | Micro Gold doğru; gerçek altın yalnız "on request"; taş türü iddiası yok |
| K22 | Attributes | GEÇTİ | Material multi + Spinner=No + Gold solidity=Gold plated; Gemstone boş (doğru); kopya kalıntısı yok |
| K23 | Bölüm | GEÇTİ (not) | Symbolic Necklaces (61559495); mağazada Gothic kolye bölümü yok |
| K24 ⚑ | 925 fiyatı | **KALDI** | Readback 21.050,33 TL (şablon kalıntısı). Doğrusu **19.745,42 TL** = 192,80 × 2 × 51,207 (Sheet Y122, H=925). Fark +1.304,91 TL (en büyük sapma) |
| K25 ⚑ | Mikro altın fiyatı | **KALDI** | Readback 25.767,70 TL (kalıntı). Doğrusu **23.796,92 TL** = 232,36 × 2 × 51,207 (Y123). Fark +1.970,78 TL |
| K26 ⚑ | Para birimi | GEÇTİ | TL |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 20 = 2 zincir × 5 boy × 2 materyal; şablonla aynı |
| K28 ⚑ | Kalıntı | **KALDI** | Başlık/tag/bölüm/attribute temiz; görsel 11 = UPLOAD_ORDER 10 + ambalaj. **SKU "Örtülü Vestal Kolye"** kaldı → Kuru Kafa Zırhlı Kolye-925 / -gold olmalı |
| K29 | Görsel sırası | GEÇTİ (not) | Sayı tutuyor; readback sıra vermiyor. Yalnız 2 gerçek foto var (03, 13) — kural (≥1) sağlanıyor |
| K30 ⚑ | Taslak kaydı + readback | KALDI | state=draft ✔; all_ok=false (prices=false); elle girişten sonra readback yok |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | Revizyon sonrası |

**Sonuç:** REVISION_REQUIRED
**Neden checks.prices=false:** 3 varyasyonlu kolye envanteri API ile yazılamıyor (409, Q-53); fiyat ve SKU kopyalanan ilandan kaldı. Bu üründe şablon fiyatı Sheet Y×2'den belirgin yüksek.
**Geri gönderilen departman ve düzeltmeler:**
1. Samet (panel, 20 varyant): 925 = **19.745,42 TL**, Micro Gold = **23.796,92 TL**; SKU Kuru Kafa Zırhlı Kolye-925 / -gold. Yapı değişmez.
2. ZIP-04: açıklamada taş konumu ("band of small red stones below the U-shaped bail").
3. ZIP-06: yeni readback (prices + SKU) → ZIP-05 K24/K25/K28/K30 yeniden kontrol.
4. Registry üst status (READY_FOR_DRAFT) ↔ history (ETSY_DRAFT) tutarsızlığı.
