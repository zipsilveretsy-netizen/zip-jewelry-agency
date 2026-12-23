# ZIP-TASK-01 ek üretim p6 — 2026-12-23 (Samet: "ürünleri gir direkt")

Görev: Sheet satır 188–207'deki 10 ürünü Etsy Draft olarak eklemek
Departman: ZIP-00 → 02 → 03 → 04 → 07 → 06
Not: 14:05 zamanlı görevi (zip-extra-2026-12-23-p6) ilk komutta izin isteminde bekleyip ~50 dk sonra durdu; iş bu oturumda elle yürütüldü (16:51–19:00).

## Tamamlanan işlemler
| Ürün | Draft ID | Gümüş TL | Mikro altın TL | Bölüm | Görsel | Video | Geri okuma |
|---|---|---|---|---|---|---|---|
| Dragon Chain Bracelet (Ejderha Motifli Zincir Bileklik, 188–189) | 4647045966 | 46.651,33 | 59.207,03 | Gothic Bracelets | 13+ambalaj | 12 sn | TAMAM |
| Spartan Warrior Skull Ring (190–191) | 4647046504 | 21.878,55 | 27.647,44 | Historical Rings | 14+ambalaj | 12 sn | TAMAM |
| Mountain Ring (Dağ Silueti, 192–193) | 4647055213 | 19.164,45 | 22.218,20 | Symbolic Rings | 13+ambalaj | 8 sn | TAMAM |
| Skull Snake and Rose Ring (194–195) | 4647047654 | 20.182,37 | 24.254,04 | Gothic Rings | 10+ambalaj | 12 sn | TAMAM |
| Stratium Ring (196–197) | 4647056251 | 20.182,37 | 24.254,04 | Symbolic Rings | 10+ambalaj | 12 sn | TAMAM |
| Majestic Signet Ring (Görkemli Mühür, 198–199) | 4647059583 | 21.200,29 | 26.289,88 | Statement Rings | 14+ambalaj | 12 sn | TAMAM |
| Koi Fish Ring (200–201) | 4647060127 | 20.182,37 | 24.254,04 | Animal Rings | 12+ambalaj | 12 sn | TAMAM |
| Gothic Royal Ring (202–203) | 4647060709 | 21.200,29 | 26.289,88 | Gothic Rings | 12+ambalaj | 8 sn | TAMAM |
| Masonic Ring (204–205) | 4647061185 | 21.200,29 | 26.289,88 | Symbolic Rings | 14+ambalaj | 12 sn | TAMAM |
| Skull Solitaire Ring (Kuru Kafa Tektaş, 206–207) | 4647053508 | 19.842,72 | 23.575,77 | Gothic Rings | 12+ambalaj | 12 sn | TAMAM |

Geri okuma (etsy_draft.py): state=draft, başlık, 13 etiket, bölüm, görsel sırası, video, varyant (yüzük 90 / bileklik 14), fiyatlar — 10/10 TAMAM.
Fiyat: D-003 + D-019, Y × 2 × 51,462 (ECB 2026-12-22), price_match.py H sütunu eşleşmesi 10/10 GEÇTİ.
Metin: listing_validator 10/10 GEÇTİ. Ölçüler yalnız Sheet'ten.
Görsel: 01 ChatGPT AI kapak (D-040) 10/10 ilk denemede KABUL (2 web + 1 gerçek foto ile yan yana kontrol), 03 düzenlenmemiş gerçek foto, web görselleri, gerçek fotolar, bilgi kartları, son görsel ambalaj (D-041).

## Doğrulanan bilgiler
- 10 ürünün hepsinde Drive'da gerçek foto (4–6) + gerçek video var.
- Mükerrer kontrolü: Spartalı Savaşçı ≠ Spartalı'nın Mirası; Kafatası Yılan ve Gül ≠ Kuru Kafa & Güller (mühür); Kuru Kafa Tektaş ≠ Kurukafa Mühür; Koi ≠ Dragon and Koi. Hepsi farklı tasarım.
- Boyama kontrolü: koşu sonunda aday 0 (taslaklar boyanmaz).

## Hatalar ve riskler / notlar
- Gotik Kraliyet: site "Zirkon" diyor → ilanda "dark blue cubic zirconia" (doğal zirkon iddiası yok). Kuru Kafa Tektaş: site "Zirkon / Doğal Taş Seçeneği" → ilanda "red princess-cut stone (cubic zirconia)"; site 7×7 mm ölçüsü Sheet'te olmadığı için yazılmadı.
- Görkemli Mühür'ün yüzü boş (gravürsüz) — ilan böyle tanıtıyor.
- Mason: gönye-pergel ve G sembolü; marka/kurum iddiası yok.
- Dağ Silueti ve Gotik Kraliyet videoları 11,7 sn → 8 sn kırpıldı.
- Kafatası Yılan ve Gül ile Stratium'da site görselleri büyük olasılıkla AI üretimi (dosya adları); her ilanda düzenlenmemiş gerçek foto var.
- 429 / CAPTCHA yok. Sheet/Drive'a yazma yok. Publish yok.

Senden bekleyen:
1. 10 taslağı kontrol edip yayınla (yayınlananlar sonraki koşuda sarıya boyanır).
