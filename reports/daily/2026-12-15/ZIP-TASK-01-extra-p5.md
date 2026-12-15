# ZIP-TASK-01 — Ek üretim 5. parti · 2026-12-15 (zamanlı görev zip-extra-2026-12-15-p5)
Üretim: 19:25 → 19:55 (+03:00) · Durum: DONE · Etsy Draft 5 (hepsi geri okumada TAMAM) · Kolye yerel paket 2 (Etsy'ye eklenmedi, Q-53) · Publish YOK.

## Ön koşullar
Python 3.12.8 ✅ · ffmpeg n8.1.4 ✅ · `etsy_api.py whoami` HTTP 200 (aktif 76) ✅ · USD/TRY 51,25 (ECB 2026-12-15, alındı 19:24) ✅ · ETSY_LIVE_LOCK boştu → ZIP-00 aldı (push), bırakıldı.
Sheet yeniden indirildi; Y değerleri koordinatör ön taramasıyla birebir aynı (H sütunu eşleşmesi, price_match 7/7 GEÇTİ).
Mükerrer kontrolü (API; active 76 / draft 12 / inactive 0; başlık + SKU + anahtar kelime): eşleşme yok. Drive "Ürün Görselleri" altında 7 klasörün hepsinde gerçek foto + video var.

## Etsy Draft (yüzük)
| Ürün | SKU | Draft ID | Gümüş TL | Mikro altın TL | Görsel | Video | Bölüm |
|---|---|---|---|---|---|---|---|
| Mystic Garden Ring (Mistik Bahçe) | Mistik Bahçe Yüzük-925/-gold | [4640975496](https://www.etsy.com/your/shops/me/listing-editor/edit/4640975496) | 20.437,48 | 24.830,63 | 12 | ✅ 12 sn | Gothic Rings |
| Ace of Spades Banner Ring (Maça Ası Mühür) | Maça Ası Mühür Yüzük-925/-gold | [4640986175](https://www.etsy.com/your/shops/me/listing-editor/edit/4640986175) | 27.196,33 | 34.968,90 | 15 | ✅ 9,8 sn | Gothic Rings |
| Skull and Roses Signet Ring (Kuru Kafa & Güller) | Kuru Kafa & Güller Yüzük-925/-gold | [4640978178](https://www.etsy.com/your/shops/me/listing-editor/edit/4640978178) | 27.196,33 | 34.968,90 | 14 | ✅ 10 sn | Gothic Rings |
| Baroque Scroll Ring (Barok Desenli) | Barok Desenli Yüzük-925/-gold | [4640988879](https://www.etsy.com/your/shops/me/listing-editor/edit/4640988879) | 21.789,45 | 27.534,58 | 15 | ✅ 12 sn | Statement Rings |
| Viking Skull Ring (Viking Kurukafa) | Viking Kurukafa Yüzüğü-925/-gold | [4640980752](https://www.etsy.com/your/shops/me/listing-editor/edit/4640980752) | 21.789,45 | 27.534,58 | 15 | ✅ 12 sn | Mythology Rings |
Fiyat: Sheet Y × 2 × 51,25 (price_match GEÇTİ). Varyant 90/90 (şablondan, yalnız fiyat). Görsel sayısı ambalaj (son) dahil. listing_validator 7/7 GEÇTİ. Geri okuma: state=draft, başlık, 13 tag, bölüm, görsel sırası, video, varyant, fiyat — 5/5 TAMAM.

## Kolyeler — yerel paket TAM, Etsy'ye eklenmedi (Q-53)
| Ürün | Gümüş TL | Mikro altın TL | Görsel | Video | dry-run |
|---|---|---|---|---|---|
| Samurai Moon Necklace | 19.085,50 (Y 186,2×2) | 22.464,93 (Y 219,17×2) | 13+ambalaj | ✅ 9,3 sn | HATA yok |
| Ouroboros Dragon Necklace | 20.437,48 (Y 199,39×2) | 24.830,63 (Y 242,25×2) | 13+ambalaj | ✅ 10,2 sn | HATA yok |
SKU: "Samurai Moon Kolye" / "Ouroboros Ejderha Kolye". **Samet'ten 2 kolye kopya ID'si bekleniyor** → `etsy_draft.py --into <ID> <slug>` (slug: `samurai-moon-kolye`, `ouroboros-ejderha-erkek-gumus-kolye-ucu-925`). Fiyat ve SKU kopyada panelden elle girilmeli (API 409).

## Görseller (V4, D-022/D-023/D-040/D-041)
- 7 üründe 01 HERO = ChatGPT web AI_MOCKUP (koleksiyon sahnesi, 3 referans: web + gerçek foto). Referansla yan yana kontrol: 7/7 ilk denemede KABUL. "ACE OF SPADES" yazısı zoom ile birebir. Kuru Kafa & Güller'de kapşonlu kafatası/omurga/güller gerçek fotoğrafla zoom karşılaştırıldı.
- 02 web stüdyo · 03 düzenlenmemiş gerçek Drive fotoğrafı · 04–08 web · 13+ gerçek · 09/11/(12)/20 Pillow kartları · son görsel ambalaj (araç ekledi). Açıklamalarda YZ beyan satırı var.
- ChatGPT indirmesi bu koşuda engellenmedi (sekme başına tek indirme). Kapak zaten AI tematik → ZIP-TASK-12 Tetik A karşılandı.

## Maça Ası kontrolü
Mevcut "Maça Ası Oymalı Mühür Yüzük" (Sheet 100–101, ilan 4640080319, site `maca-asi-oymali-erkek-gumus-muhur-yuzuk`) ile karşılaştırıldı: **FARKLI tasarım.** Yeni ürünün ortasında "ACE OF SPADES" kurdele bandı var ve omuzları düz cilalı; mevcut ilanda yazı yok, omuzlar oymalı (site metni de "ortasında yazı olmadan" diyor). Başlık "Ace of Spades **Banner** Ring … Poker Biker Ring" ve açıklamada iki sürüm farkı belirtildi.

## Sheet / veri hataları (Sheet'e yazılmadı)
- Mistik Bahçe genişlik "10m": site genişlik vermiyor (yalnız ~10 gr), fotoğraftan ölçülemez → **ilanda genişlik YOK** (yalnız 11 g). Q-58.
- Kolyelerde Yükseklik sütunu cm tanımlı ama "29mm" yazılmış → 29 mm olarak kullanıldı.
- Site ↔ Sheet çelişkileri (ilanda Sheet): Mistik site ~10 g ↔ 11 g · Maça Ası site 18–19 g ↔ 20 g · Kuru Kafa site ~13 g ↔ 20 g · Barok site ~14 g ↔ 13 g · Viking site ~10 g/~8 mm ↔ 13 g/9,5 mm · Samurai site ~10 g/~30 mm ↔ 7 g/29 mm.
- Mistik Bahçe sitedeki görseller "gemini-generated"/"cinematic" adlı (YZ olabilir) — sitedeki haliyle 02/04/05'te; ilanda ≥1 düzenlenmemiş gerçek foto (03 + 13–15) var.

## Boyama kontrolü
Koşu sonu `sheet_scan.py --download` → `sheet_mark_candidates.py`: to_mark boş → **Boyanan: yok.**
Taslakta bekleyen (boyanmadı): Mistik Bahçe, Maça Ası Mühür, Kuru Kafa & Güller, Barok Desenli, Viking Kurukafa (+ önceki taslaklar). Kolyeler: kopya bekliyor.

## Notlar / riskler
- Recipient attribute girilmedi. Gemstone boş (taş yok). CAPTCHA/429 yok (API log 429 = 0). Sheet/Drive'a yazılmadı. Etsy sayfası Chrome'da açılmadı (yalnız ChatGPT). Görsel yüklemede overwrite gönderilmedi. Altın ikiz ilan açılmadı (ZIP-TASK-14 işi).
- QC: ZIP-TASK-02 (production_end 19:55 + 15 dk).

Görev: ZIP-TASK-01 ek koşu p5 · Departman: ZIP-00 → 02 → 03 → 04 → 07 → 06
Senden bekleyen:
1. Samurai Moon ve Ouroboros için mevcut bir kolyeyi panelde Copy yapıp 2 kopya ID'si ver.
2. Mistik Bahçe genişliği 10 mm mi? Onaylarsan açıklamaya ve detay kartına eklenir.
3. 5 yüzük taslağını kontrol edip yayınla (yayını sen yaparsın).

## Ek — kolye kopyaları (~20:05, koordinatör notu: Samet kopya ID'leri verdi)
| Kolye | Kopya ID | Durum | 925 Sterling Silver (tüm zincir/boy varyantları) | Micro Gold Plated | SKU (panelden) |
|---|---|---|---|---|---|
| Samurai Moon | [4640966272](https://www.etsy.com/your/shops/me/listing-editor/edit/4640966272) | DOLDURULDU — draft; başlık/açıklama/13 tag/bölüm Symbolic Necklaces; 14 görsel (ChatGPT kapak 1., ambalaj son), video; Armored Skull metni/görseli kalmadı | 19.085,50 TL (Y 186,2×2) | 22.464,93 TL (Y 219,17×2) | Samurai Moon Kolye |
| Ouroboros | [4640975647](https://www.etsy.com/your/shops/me/listing-editor/edit/4640975647) | **DOLDURULMADI** — `--into` komutu bu oturumda izin sistemi tarafından reddedildi; kopya hâlâ Armored Skull içeriğiyle (11 görsel), dokunulmadı | 20.437,48 TL (Y 199,39×2) | 24.830,63 TL (Y 242,25×2) | Ouroboros Ejderha Kolye |
- **Fiyat + SKU API ile yazılamadı (409, 3 varyasyon).** Samurai kopyasında şu an kaynak ilandan kalan fiyat 19.745 / 23.796 TL ve SKU "Kuru Kafa Zırhlı Kolye" var — YAYINDAN ÖNCE panelden yukarıdaki değerlerle DEĞİŞTİRİLMELİ.
- Araç düzeltmesi: `etsy_draft.py fill_copy` tüm eski görselleri silmeye çalışınca Etsy "en az 1 görsel" kuralıyla 400 verdi (Samurai ilk deneme; metin güncellenmiş, 10 eski görsel silinmişti). Son eski görsel artık yeni görseller yüklendikten sonra siliniyor; ikinci denemede sorunsuz.
- Etsy kilidi yeniden alındı (push) → bırakıldı. Yayın yok.

Senden bekleyen (güncel):
1. Samurai kopyası 4640966272: panelden 20 varyant fiyatını (925: 19.085,50 / gold: 22.464,93 TL) ve SKU'yu ("Samurai Moon Kolye") gir.
2. Ouroboros kopyası 4640975647: doldurma için izin ver (ya da sohbette "Ouroboros'u doldur" de); sonra fiyat 20.437,48 / 24.830,63 TL + SKU "Ouroboros Ejderha Kolye" panelden.
3. Mistik Bahçe genişliği 10 mm mi?
4. 5 yüzük taslağını kontrol edip yayınla.

## Ek 2 — Ouroboros kopyası dolduruldu (~20:10, koordinatör, Samet'in verdiği ID ile)
4640975647: `etsy_draft.py --into` → metin/13 tag/bölüm güncellendi, 14 görsel (11 eski Armored Skull görseli kaldırıldı), video yüklendi, state=draft. Geri okuma: başlık/tag/bölüm/görsel/video/varyant TAMAM; fiyat beklendiği gibi yazılamadı (API 409, 3 varyasyon) → panelden 925: 20.437,48 / Micro Gold Plated: 24.830,63 TL, SKU "Ouroboros Ejderha Kolye". Kilit alındı/bırakıldı. Yayın yok.
