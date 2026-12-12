KIRMIZI: Kolye taslakları Etsy API'de varyantsız kalıyor — API en fazla 2 varyasyon kabul ediyor, kolye şablonunda 3 var (Q-53).

# ZIP-TASK-01 — Daily Product Production · 2026-12-12
Üretim: 06:12:51 → 06:22:28 (+03:00) · Durum: PARTIAL · QC (ZIP-TASK-02) en erken 06:37'de başlar.

| Alan | Değer |
|---|---|
| Hedef | 3–4 |
| Sheet'teki aday | 2 (Vitruvius Kolye, Mühür Kolye — başka boyanmamış ürün yok) |
| Hazırlanan | 1 (Mühür) |
| Etsy Draft | 1 — eksik (varyant + attribute yok) |
| Eksik kaynak / kapı nedeniyle bekleyen | 1 (Vitruvius → WAITING_SOURCE) |

## Ön koşullar
Python 3.12.8 ✅ · ffmpeg ✅ · `etsy_api.py whoami` HTTP 200 (ZipJewelryDesign, 50 aktif) ✅ · USD/TRY 51.207 (ECB, 2026-12-11) ✅ · ETSY_LIVE_LOCK boş ✅ (alındı 06:20, bırakıldı 06:22).
Adım 0: Registry'deki 5 taslak zaten Active + SHEET_MARKED — yeni yayın yok, Sheet'e yazılmadı.

## Mühür Kolye — Seal Necklace
| | |
|---|---|
| SKU | Mühür Kolye-925 / Mühür Kolye-gold |
| Draft ID | 4638321370 — https://www.etsy.com/your/shops/me/listing-editor/edit/4638321370 |
| Gümüş fiyatı | 19.745,42 TL (Y 192,80 × 2 × 51,207) |
| Mikro altın fiyatı | 23.796,92 TL (Y 232,36 × 2 × 51,207) — **taslağa girilemedi** (varyant yok) |
| Görsel | 8: 01 HERO AI_MOCKUP (ChatGPT, 1/3 deneme, KABUL), 03 düzenlenmemiş gerçek foto, 04 web (arka yüz), 13 gerçek foto (arka), 09/11/12/20 bilgi kartları |
| Video | ✅ gerçek video IMG_3348 (5,8 sn, sessiz) |
| SEO | ✅ başlık 15 kelime, 13 tag, validator GEÇTİ; bölüm Symbolic Necklaces; AI beyan satırı var |
| Varyant kontrolü | ❌ API 409: "maximum number of supported variations is 2". Şablon: Chain Length (5) × Chain Style (2) × Material & Finish (2) = 20. Taslakta tek fiyat (gümüş). Yapı değiştirilmedi. |
| Attribute | ❌ adım çalışmadı (hata sonrası durdu) |
| Geri okuma | draft, başlık ✅, 13 tag ✅, bölüm ✅, 8 görsel ✅, 1 video ✅, varyant 0/20 ❌ → `all_ok: false`, durum REVISION |

Notlar:
- Web'deki "gemini-generated" ön yüz görseli RED (gerçekte 4 zımba var, görselde farklı) → sete alınmadı.
- Genişlik Sheet'te "11m" → birim doğrulanmadı, ilana yazılmadı (Q-52). Site "~7 gr" diyor, Sheet 9 g → Sheet esas.
- 01 HERO'da sıcak ışık metali bronza çekiyordu → yalnız global doygunluk %70'e indirildi (geometri dokunulmadı).
- Zincir: varyant adı kilitli "Wheat Chain"; açıklamada "Foxtail Chain (… shown as "Wheat Chain" in the chain style menu)" (D-017 + kilit).
- `listing_validator.py` D-035'i tanımıyor ("24K micro gold plating" → KALDI); bu yüzden metinde "24K" kullanılmadı.

## Vitruvius Kolye — WAITING_SOURCE
- Kaynak: 1 Drive foto (IMG_3350), 2 video, 2 web görseli (AI render; oval çerçeve ve farklı halka — gerçek üründen farklı geometri).
- 01 HERO AI_MOCKUP: ChatGPT ilk denemede "may violate our guardrails around potential fraudulent or scam activity" diyerek üretmedi. Reddi aşmak için yeniden yazılmış prompt denemesi yapılmadı. Görsel kapısı geçilemedi → taslak yok.
- Fiyat hazır: 19.069,49 / 22.446,08 TL. Sheet ölçüleri: 25 mm × 25 mm, 7 g (site: 30 mm, 10 g → çelişki, Sheet esas).

## Hatalar
1. Etsy API 409 (varyasyon sınırı) — kolyeler için `etsy_draft.py` şu haliyle çalışamaz.
2. `etsy_draft.py --readback` varyantsız ilanda StopIteration ile çöküyor (elle okundu).
3. ChatGPT guardrail reddi (Vitruvius).
Etsy'de CAPTCHA/429 yok. Publish yok. Sheet/Drive'a yazılmadı.
