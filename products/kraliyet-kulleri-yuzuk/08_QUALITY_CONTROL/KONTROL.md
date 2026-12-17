# KONTROL.md — Kraliyet Külleri Yüzük / Royal Ashes Ring (kraliyet-kulleri-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-17-0600) · Tarih: 2026-12-17
Yöntem (D-028): Etsy/Chrome/API'ye girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-17T06:45:45+03:00) + `backups/sheet-snapshots/urunler_2026-12-17.xlsx` (satır 146–147) + `00_SOURCE/website_original_tr.md`. Araçlar: `listing_validator.py --ring` (tümü GEÇTİ), `price_match.py kraliyet-kulleri-yuzuk` (GEÇTİ).
Draft ID: **4642285958** · Not: registry history 07:10:05 "API active doğrulandı" → QC'den önce yayınlanmış; canlı durum bu QC'de kontrol edilmedi.
Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 146 (925, Y 196.09) / 147 (Mikro Altın, Y 235.66); B/C hücrelerinde sondaki "\n" var (veri kirliliği, eşleşmeyi etkilemedi) |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-16 snapshot boyasız; 12-17 sarı = yayın sonrası D-020 |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt; canlı Etsy taraması D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Royal Ashes Ring" |
| K05 | Web açıklaması | GEÇTİ | Kafatası + fleur-de-lis zıtlığı, "Taçlar düşer, isimler kalır" sadık çeviri |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 8.5 mm = Sheet E "8.5mm" |
| K08 ⚑ | Birimler | GEÇTİ | validator OK |
| K09 ⚑ | Ağırlık | GEÇTİ (not) | İlan 10 g = Sheet G "10 gram"; site "Yaklaşık 9 gram (ölçüye göre değişir)" — küçük fark, kural gereği Sheet |
| K10 | Drive klasörü | GEÇTİ | IMG_3809–3811 + video IMG_3812; DRIVE_FILES.md'de IMG_3809 iki satır (kayıt tekrarı, zararsız) |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14: kafatası + zambak bandı, noktalı kenar deseni |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn, 608×1080; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01 AI kapak ↔ 14 gerçek foto: çubukla bağlı kafatası sırası, fleur-de-lis kafes, parlak kenar, kenar üstü noktalı desen korunmuş |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne eklenen sembol/yazı yok; taç dekoru arka planda |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto; mockup beyan satırı var |
| K16 | SEO başlığı | GEÇTİ (not) | Ürün İngilizce adı "Royal Ashes" başlıkta yok |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime / 84 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | validator OK |
| K20 | Açıklama standardı | GEÇTİ | Tüm bölümler + RING SIZE GUIDE |
| K21 ⚑ | Materyal | GEÇTİ | Micro Gold Plated doğru; gerçek altın iddiası yok |
| K22 | Attributes | GEÇTİ | Sterling silver + Gold / Gold plated (D-034); 14k/Solid yok |
| K23 | Bölüm | GEÇTİ | 61723552 Gothic Rings |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 196.09×2×51,283 = 20.112,17 = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 235.66×2×51,283 = 24.170,70 = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51,283 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Kartlar "ROYAL ASHES RING"; ortak dosya yok |
| K29 | Görsel sırası | GEÇTİ | 01 AI kapak; 13 + ambalaj = readback 14 |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | D-021 Samet elle yayınlar; registry 07:10 active |

## Puan: 96/100
Görsel/sadakat 29/30 (07/08 web görselleri el üstü sahne; kaynak site görseli, gerçek foto mu AI mı yerelden ayırt edilemedi −1) · SEO/içerik 23/25 (başlıkta ürün adı yok −2) · Teknik 14/15 (site 9 g ↔ Sheet 10 g küçük fark −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik yok). İlan zaten aktif.
**Düzeltme önerileri (isteğe bağlı):** başlığa "Royal Ashes Ring" eklenmesi; Sheet B/C hücrelerindeki satır sonu karakteri firma sahibine bildirilebilir (Sheet'e yazılmaz).
