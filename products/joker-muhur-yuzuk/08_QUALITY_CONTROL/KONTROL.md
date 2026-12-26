# KONTROL.md — Joker Mühür Yüzük / Joker Card Signet Ring (joker-muhur-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek üretim, parti extra-2026-12-26-p7) · Tarih: 2026-12-26 (QC ~21:20–21:45 İstanbul)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-26T20:46:40+03:00) + `backups/sheet-snapshots/urunler_2026-12-26.xlsx` (satır 224–225) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.604). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py joker-muhur-yuzuk` GEÇTİ.
Draft ID: **4649015501** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 224 (H 925 Ayar Gümüş, Y 212.57) / 225 (H Mikro Altın Kaplama, Y 268.62) |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | Snapshot dolgusu sarı değil |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry tek kayıt (ZJ-109); listings_2026-12-26.json'da "Joker/Jester" yok |
| K04 | Ürün adı | GEÇTİ | "Joker Card Signet Ring" (yüzükte "JOKER" bandı var) |
| K05 | Web açıklaması | GEÇTİ (not) | Site metni film/çizgi roman Joker'ine atıf yapıyor ("Neden bu kadar ciddisin?", "sinema ve çizgi roman tarihinin… anti-kahramanı"); ilan bu atıfları bilinçli olarak dışarıda bırakıp kart/soytarı temasına çevirmiş — marka/IP riski açısından doğru tercih |
| K06 | Hikâye | GEÇTİ (not) | "Rules, plans and order… a single laugh" kaynakta var; "The joker is the wild card of the deck" kaynakta yok (yorum) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 20 mm = Sheet E |
| K08 ⚑ | Birimler | GEÇTİ | mm / g |
| K09 ⚑ | Ağırlık | GEÇTİ | 14 g = Sheet G (site "~15 gr" — Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | IMG_4259–4263.HEIC (video yok) |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15/16: dikdörtgen kart yüzü, başlıklı soytarı, kafatasları, "JOKER" bandı, parlak omuzlar |
| K12 ⚑ | Gerçek video | GEÇTİ (not) | Drive'da video yok → PHOTO_MOTION 12.0 sn 1080×1080 (D-012); 4. sn karesi aynı yüzük |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero ↔ web 04 + 03/13: yüzsüz başlık + sarkan püskül, sağ üst kafatası, elde kafatası, dokulu zemin, "JOKER" bandı harfleri birebir, çerçeve ve omuz formu korunmuş. **Not:** 14_real ve 16_real'de figür/band üzerinde **kısmi altın tonlu vurgu** (iki renkli yüzey) görünüyor; ilan varyantları yalnız tam gümüş / tam mikro altın. Bu yüzeyin hangi seçeneğe ait olduğu DOĞRULANAMADI → alıcı beklentisi riski |
| K14 ⚑ | Gravür/semboller | GEÇTİ | "JOKER" yazısı doğru; eklenen yazı/damga yok; sahnedeki iskambil/fiş dekor |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş + 13–16 gerçek; beyan satırı var; filigran yok |
| K16 | SEO başlığı | GEÇTİ (not) | "Gambler Ring", "gambler/poker ring" etiketleri kaynakta yok (tema çağrışımı) |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime / 94 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13; readback = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun 17 |
| K20 | Açıklama standardı | GEÇTİ | Bölümler tam; D-050 uyumlu |
| K21 ⚑ | Materyal | GEÇTİ | 925 / Micro Gold Plated doğru |
| K22 | Attributes | GEÇTİ | Gold solidity = Gold plated |
| K23 | Bölüm | GEÇTİ | 61388624 = Statement Rings |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 212.57×2×51.604 = 21.938,92 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 268.62×2×51.604 = 27.723,73 TL = readback |
| K26 ⚑ | Para birimi | GEÇTİ | TL, 51.604 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Kartlar "JOKER CARD SIGNET RING" |
| K29 | Görsel sırası | GEÇTİ | 11 dosya + ambalaj = readback 12; 3. düzenlenmemiş; son ambalaj |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021 |

## Puan: 92/100
Görsel/sadakat 27/30 (14/16_real kısmi altın vurgu — varyantlarda yok −2; PHOTO_MOTION −1) · SEO/içerik 22/25 ("wild card" yorumu −1; gambler/poker kaynakta yok −2) · Teknik 14/15 (yüzey/iki renk bilgisi belirsiz −1) · Fiyat/varyant 20/20 · Taslak/politika 9/10 ("Joker" adı — düşük IP riski −1)

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri:** (1) Firma sahibine: 14/16_real'deki altın vurgulu yüzey hangi seçenek? Satılmıyorsa bu iki foto çıkarılsın ya da açıklamaya not (ZIP-06/ZIP-04). (2) İsteğe bağlı: "gambler ring"/"poker ring" → "jester signet ring"/"card ring" türevi.
