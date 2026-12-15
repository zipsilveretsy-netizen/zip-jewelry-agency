# KONTROL.md — Ouroboros Ejderha Kolye / Ouroboros Dragon Necklace (ouroboros-ejderha-erkek-gumus-kolye-ucu-925)
Kontrol eden: ZIP-05 ZIP-TASK-02 bağımsız alt-ajan · Hazırlayan(lar): ZIP-00 (p5 yerel paket + Ek 2 kopya doldurma `--into`) · Tarih: 2026-12-15
Etsy: Draft [4640975647](https://www.etsy.com/your/shops/me/listing-editor/edit/4640975647) (Samet'in açtığı kolye kopyası; kaynak "Kuru Kafa Zırhlı / Armored Skull") · Mod: D-028 (Etsy'ye/Chrome'a/internete girilmedi; yerel paket + `DRAFT_READBACK.json` 20:05:52, henüz commit edilmemiş)
Puan: **74/100** (görsel 28/30 · SEO 23/25 · teknik 14/15 · fiyat/varyant 5/20 · taslak/politika 4/10) · Sonuç: **KRİTİK FAIL → REVISION (K24, K25, K28, K30)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | `backups/sheet-snapshots/urunler_2026-12-15.xlsx` satır 136–137: C Ouroboros Ejderha Kolye-925 / -gold, H 925 Ayar Gümüş / Mikro Altın Kaplama (B hücresinde sonda satır sonu karakteri var, zararsız) |
| K02 ⚑ | Sarı değil | GEÇTİ | Snapshot satır 136–137 stilleri: dolgu yok / beyaz / EFEFEF (sarı değil) |
| K03 ⚑ | Mükerrer yok | GEÇTİ | Registry history 19:26:11 API kontrolü, SKU eşleşmesi yok |
| K04 | Ürün adı | GEÇTİ | Ouroboros Dragon Necklace (site EN adı yok; TR "Ouroboros Ejderha Kolye" çevirisi) |
| K05 | Web açıklaması | GEÇTİ | `00_SOURCE/website_original_tr.md` ile birebir anlam (sonsuzluk, döngü, Mısır → Jörmungandr, pul/pençe, oksitli yüzey) |
| K06 | Hikâye | GEÇTİ | Kaynakta olmayan iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ (not) | Width 25 mm / Height 29 mm = Sheet E/F136; F "(cm)" sütununda "29mm" → 29 mm. Site ölçü vermiyor |
| K08 ⚑ | Birim | GEÇTİ | Yalnız mm |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 11 g = Sheet G136 (site ağırlık vermiyor) |
| K10 | Drive klasörü | GEÇTİ | `02_DRIVE_RAW_IMAGES/DRIVE_FILES.md`: IMG_3770–3772 + IMG_3773.MOV |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | `07_FINAL_ETSY_IMAGES/03_real_unedited.jpg`: kuyruğunu ısıran pullu ejderha halkası |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 (10,2 sn, IMG_3773'ten); readback videos=1 (eski video 860317127 silinip yenisi yüklendi, ETSY_API_LOG 20:05:34–40) |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ (−2) | 01_hero (AI) ↔ 02_studio (web) birebir: sağa bakan ejderha başı, ağız kuyruk ucunda, dış kenarda sivri yüzgeç dikenleri, iç kenarda segmentli karın bandı, halka + iki nervürlü kulp. 03 gerçek fotoya göre: geometri aynı, ancak **kulp gerçekte daha küçük/ince**; AI ve web render'da büyük çift nervürlü kulp. 02 web görseli de render görünümlü (sitedeki haliyle) |
| K14 ⚑ | Gravür/sembol | GEÇTİ | Üründe yazı/damga yok, eklenmemiş; arka plandaki rün kazıları taş dekoru, ürün üzerinde değil |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03/13/14 düzenlenmemiş gerçek foto; mockup beyanı açıklama sonunda |
| K16 | SEO başlığı | GEÇTİ (−1) | 92 karakter; readback = listing.json birebir. "Norse Mythology Gift" — ouroboros çok kültürlü; kaynak Jörmungandr'ı andığı için kabul, ama başlıkta ürünü yalnız İskandinav gibi konumluyor |
| K17 | ≤15 kelime | GEÇTİ | 12 kelime |
| K18 ⚑ | 13 etiket | GEÇTİ | readback 13 tag = listing.json birebir |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator; en uzun "ouroboros necklace" 18 |
| K20 | Açıklama standardı | GEÇTİ (−1) | Kolye şablonu bölümleri tam. Readback açıklamayı okumuyor → taslaktaki metnin Armored Skull metnini tamamen değiştirdiği doğrudan doğrulanamadı (rapor Ek 2 "metin güncellendi"; IB-008) |
| K21 ⚑ | Materyal | GEÇTİ | Micro Gold doğru; gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | Material multi + Spinner=No + Gold solidity=Gold plated; kaynak ilanın 4 eski property'si silinmiş (API log 20:05:42–46) |
| K23 | Bölüm | GEÇTİ | 61559229 = Mythology Necklaces = listing.json |
| K24 ⚑ | 925 fiyatı | **KALDI** | Readback 19.745,00 TL (kaynak Kuru Kafa Zırhlı ilanından kalma; Samurai ile aynı değer). Doğrusu **20.437,48 TL** = 199,39 × 2 × 51,25 (Sheet Y136); price_match GEÇTİ. PUT inventory 409 (ETSY_API_LOG 20:05:40). Readback sonrası elle giriş kaydı yok |
| K25 ⚑ | Mikro altın fiyatı | **KALDI** | Readback 23.796,00 TL (kalıntı). Doğrusu **24.830,63 TL** = 242,25 × 2 × 51,25 (Y137) |
| K26 ⚑ | Para birimi | GEÇTİ | TL |
| K27 ⚑ | Varyant yapısı | GEÇTİ | variants=20 (2 × 5 × 2), şablonla aynı |
| K28 ⚑ | Kalıntı | **KALDI** | Başlık/tag/bölüm/attribute/video temiz; görsel 14 = 13 + ambalaj (11 eski görsel silindi, son eski görsel 9039239212 yeni yüklemeden sonra silindi, log 20:05:33). **SKU büyük olasılıkla "Kuru Kafa Zırhlı Kolye"** (kaynak ilan; API SKU yazamadı, readback SKU okumuyor) → Ouroboros Ejderha Kolye-925 / -gold olmalı. Fiyat da kalıntı |
| K29 | Görsel sırası | GEÇTİ (not) | UPLOAD_ORDER doğru; readback sırayı vermiyor |
| K30 ⚑ | Taslak kaydı + readback | **KALDI** | state=draft ✔; checks.prices=false, all_ok=false. Ayrıca registry tutarsız: status READY_FOR_DRAFT (stage ETSY_DRAFT), doldurma için history kaydı yok, son not "kopyaya dokunulmadı" ve `copy_id_pending_fill` alanı duruyor; `readback_all_ok/price_manual` alanları yok |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | Revizyon sonrası |

**Sonuç:** REVISION_REQUIRED (kritik FAIL: fiyat + kalıntı SKU)
**Geri gönderilen departman ve düzeltmeler:**
1. Samet (Etsy paneli, 20 varyant): 925 Sterling Silver = **20.437,48 TL**, Micro Gold Plated = **24.830,63 TL**; SKU "Ouroboros Ejderha Kolye-925" / "Ouroboros Ejderha Kolye-gold". Yapı değişmez.
2. ZIP-06: elle girişten sonra yeni readback → ZIP-05 K24/K25/K28/K30 yeniden kontrol; registry'ye Ek 2 doldurma history kaydı (ETSY_DRAFT) eklenmeli, `copy_id_pending_fill` kaldırılmalı.
3. ZIP-04 (kritik değil): başlıkta "Norse Mythology Gift" yerine daha kapsayıcı ifade (ör. "Infinity Symbol Gift") düşünülebilir.
4. ZIP-03 (kritik değil): AI kapakta kulp gerçek ürüne göre büyük; sonraki revizyonda gerçek foto oranı esas alınmalı.
