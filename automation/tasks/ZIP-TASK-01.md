# ZIP-TASK-01 — Daily Product Production (her gün 06:00)
Departmanlar: ZIP-00 → ZIP-02 → ZIP-03 → ZIP-04 → ZIP-07 → ZIP-06. Hedef: 3–4 Etsy **Draft** (D-029; Samet artırana kadar). Kalite > adet.

> **TEK GÜN EKİ — 2026-12-29 (D-057, Samet onayı 2026-12-28):** Bu koşu normal 3–4 hedefine EK olarak:
> (a) **4 kolye kopyası** Samet panelde açtı (taslak, şu an Double Axe içeriği): Poseidon Kolyesi (Sheet 232–233) → 4650435334, Hermes Kanatlı Kolye (234–235) → 4650441375, Medusa Karanlık Güç Kolyesi (236–237) → 4650441259, Zeus Kolyesi (238–239) → 4650441097. Her biri için tam paket (D-040 ChatGPT kapak, gerçek foto+video, D-041 ambalaj son, kalite kapısı) → `etsy_draft.py --into <id> <slug>` → geri okuma; eşleşme sırası API'den ilk okumada doğrulanır (dört kopya aynı başlıkta, sıra yukarıdaki gibi atanır ve registry'ye yazılır). Kolye yüksekliği Sheet cm sütununda mm (28/38/33/30 mm). Hermes Kanatlı Kolye satır 235 SKU hatası: SKU'yu varyanta göre yazma, raporda belirt. Fiyat/SKU: kolyelerde API envanter yazamaz (Q-53) → raporda panelde girilecek fiyat/SKU tablosu.
> (b) **Arcus Bileklik (kelepçe)** — kategori `cuff` (Cuff Bracelets 1198), varyant S (19 cm / 7.5 in), M (20 cm / 7.9 in), L (21 cm / 8.3 in) × materyal; açıklamada ölçüler cm + inç; diğer tüm bilgiler (ağırlık, genişlik) Sheet'ten. Boy kartı S/M/L ile.
> Kalite > adet: kapıdan geçmeyen atlanır ve raporlanır. Bu blok 2026-12-30'da geçersizdir.

> **TEK GÜN İSTİSNASI — 2026-12-17 (Samet: "Yarın hepsini gir", 2026-12-17 00:40):** Bu günün koşusunda hedef 3–4 değil, **Sheet satır 138–153'teki 8 ürünün hepsi**: 5 yüzük (Spartalı'nın Mirası, İskelet Pençesi, Kurukafa Mühür, İskelet Bağı, Kraliyet Külleri) + Armory Chain bileklik (D-039, 17–23 cm) → Etsy Draft; Memento Mori Kolyesi ve Kıpçak Kolye → yerel paket (kolye API yazamaz; Samet panel kopyası ID'si gönderince `etsy_draft.py --into`). Kolye yüksekliği Sheet'te cm sütununda '27mm'/'33mm' → mm olarak kullan. Diğer tüm kurallar (D-022 kalite kapısı, D-040 ChatGPT kapak, D-041 ambalaj son, mükerrer kontrol, geri okuma, sarı boyama) aynen geçerli. Kalite > adet: bir ürün kapıdan geçmezse atla ve raporla. **2026-12-18'den itibaren hedef yine 3–4; bu blok o gün geçersizdir.**

## Ön koşul kontrolü (biri eksikse üretim yapma, BLOCKED raporla)
- Python: `C:\Users\Administrator\tools\python312\python.exe` (kullanıcı PATH'inde `python`; zamanlı oturum PATH'i görmezse tam yolu kullan). ffmpeg yoksa (Q-45) video kırpma/PHOTO_MOTION yapılmaz; Drive'daki gerçek video olduğu gibi yüklenebiliyorsa yüklenir, yoksa ürün WAITING_SOURCE.
- Fiyat (D-019): önce `python automation/scripts/fx_rate.py` (kur alınamazsa fiyat girilmez → draft yok). Etsy TL fiyatı = `price_match.py <slug>` çıktısındaki "ETSY FİYATI TL"; kur, kaynak ve tarih ürün kaydına yazılır.
- Etsy API bağlı mı? `python automation/scripts/etsy_api.py whoami` → HTTP 200 olmalı (D-032). Değilse üretim yok, BLOCKED + Samet'e 'auth' adımı. Chrome yalnız ChatGPT görselleri için (Etsy sayfası Chrome'da AÇILMAZ).
- `ETSY_LIVE_LOCK` boş mu?

## Akış
1. Sheet "Ürünler": sarı olmayan, örnek olmayan, 2 varyant satırlı sıradaki ürünler (`.claude/skills/zip-new-product-check`).
2. Mükerrer kontrolü: `operations/PRODUCT_REGISTRY.json` + `etsy_draft.py` kendi içinde API ile Active+Draft başlık/SKU kontrolü yapar. Varsa atla.
2b. **Öncelik (D-048, 2026-12-19):** uygun adaylar arasında önce dini/Hristiyan temalı ürünler (aziz, İsa, Son Akşam, haç, melek, Meryem, dua vb. — Sheet adı veya site açıklamasıyla belli olan), sonra diğerleri; her grup kendi içinde Sheet sırasıyla. Raporda hangi ürünün öncelikle alındığını yaz.
3. İlk 4 uygun ürün (en az 3 hedeflenir) → `operations/TASK_QUEUE.json`'a ürün başına görev + kilit.
4. Her ürün: kaynak topla (`zip-collect-sources`) → görsel (`zip-visual-production`, V4, Design Lock, ≥1 gerçek foto, gerçek video; **görsel kalite kapısı** aşağıda) → metin (`zip-listing-content`) → fiyat (`fx_rate.py` + `price_match.py`, D-003 + D-019, H sütunu eşleşmesi, TL) → mekanik kontrol (`listing_validator.py`).
5. Eksik veri / fiyat uyuşmazlığı / yetersiz görsel → ürün `WAITING_SOURCE` olur, sıradakine geçilmez telafi için sahte ürün YOK.
6. Etsy (API, D-030): önce registry `etsy.price_try` yaz, sonra `python automation/scripts/etsy_draft.py <slug> --dry-run` (HATALAR: yok olmalı) → `python automation/scripts/etsy_draft.py <slug>`. Araç: taslak + görseller (UPLOAD_ORDER sırası) + video + varyantlar (şablondan birebir, yalnız fiyat) + güvenli attribute'lar. Ürüne özgü attribute (ölçü, alıcı, şekil, taş) gerekiyorsa listing.json `api_properties`'e taksonomiden doğru id ile yaz; emin değilsen boş bırak ve raporla. Publish YOK. Git Bash'te `MSYS_NO_PATHCONV=1` kullan.
7. Geri okuma araç içinde otomatik: `08_QUALITY_CONTROL/DRAFT_READBACK.json` (`all_ok` true olmalı; değilse ürün REVISION, rapora yaz). Elle tekrar: `etsy_draft.py --readback <slug>`.
7a. **Dil çevirileri (D-053, 2026-12-25):** taslak geri okuması tamamlanınca, "yayına hazır" bildiriminden ÖNCE ilana 10 dil çevirisi eklenir (nl, fr, de, it, ja, pl, pt, ru, es, sv): `python automation/scripts/listing_translate.py plan <listing_id>` → TM'de eksik paragrafları + başlık + 13 yerel etiket `operations/translations/work/<listing_id>.json` dosyasına yaz (materyal kuralları her dilde: mikro altın asla gerçek altın değil; ölçü/teslim uydurma yok) → `push <id> --dry` (hata yok) → `push <id>`. Çeviri yazılamazsa ürün yine taslak kalır, raporda "çeviri eksik" yazılır. Altın ikiz taslaklar (ZIP-TASK-14) için de aynı adım uygulanır.
7b. **Görsel satış denetimi (D-038):** taslak geri okunduktan sonra her ürün için `automation/tasks/ZIP-TASK-12.md` (Tetik A) uygulanır: site görselleri + API ile rakip kapakları → kapak satmaz ise ChatGPT ile profesyonel AI kapak (sadakat kontrolü) → API ile 1. sıraya. Önceki koşularda oluşturulup TASK-12'si yapılmamış taslaklar da işlenir.
8. `PRODUCT_REGISTRY.json`: draft_id, draft_url, stage=ETSY_DRAFT, saatler. Sheet'e DOKUNMA.
9. Bitiş: `logs/runs/ZIP-TASK-01.jsonl` → `production_end` (ISO, +03:00). QC tetiklemesi: `zip-task-02-qc` her 30 dk (07:00–23:30) bu alanı kontrol eder ve production_end + 15 dk geçince başlar (zamanlı koşular kendileri yeni zamanlı görev açamaz — 2026-12-11 doğrulandı). Gerçek gecikme: 15–45 dk.

## Rapor alanları (reports/daily/<tarih>/ZIP-TASK-01.md)
Tarih · Hedef 3–4 · Hazırlanan · Etsy Draft sayısı · Eksik kaynak nedeniyle bekleyenler · ürün başına: ad, SKU, Draft ID, bağlantı, gümüş fiyatı, mikro altın fiyatı, görsel sayısı, video, SEO durumu, varyant kontrolü · üretim başlangıç/bitiş · hatalar · QC başlangıç saati.
Not: Aynı gün ikinci üretim koşusu açma (`logs/runs` bugünün koşusunu gösteriyorsa çık).

## Adım 0 — Yayın tespiti (D-020/D-021, her koşu başında)
Registry'de `ETSY_DRAFT` / `READY_FOR_APPROVAL` olan ürünlerin durumunu API ile salt oku: `etsy_api.py get /listings/<draft_id>` → `state`. Samet'in elle yayınladığı ürün → `PUBLISHED_VERIFIED` (listing ID, URL, tarih) → Sheet satırlarını sarıya boya (Sheets bağlayıcısı, `repeatCell` yalnız `userEnteredFormat.backgroundColor` {1,1,0}, A–Z, iki varyant satırı; önce C sütununda SKU'yu doğrula) → yeniden oku, doğrula → `SHEET_MARKED`. Yayınlanmamış ürün boyanmaz. Ayrıca (Samet 2026-12-12: "yüklediklerini boyamayı unutma"): registry'de `etsy.draft_id` / listing ID'si olan ve Sheet'te hâlâ boyanmamış her ürün (ek koşular ve kolye kopyaları dahil) kontrol edilir; Active ise aynı şekilde boyanır. Raporda "Boyanan: …" ve "Taslakta bekleyen (boyanmadı): …" listesi verilir.

**Boyama kontrolü (2026-12-15, Samet: "kontrol ettiğimde boyalı değil"):** registry'de ID'si olmayan ürünler atlanıyordu. Her koşu başında ve sonunda: `sheet_scan.py --download` → `sheet_mark_candidates.py` (Etsy ACTIVE SKU ↔ Sheet ürün adı eşleştirmesi) → çıkan `requests` Sheets bağlayıcısıyla `update_spreadsheet` → yeniden indir, doğrula. Taslaktaki ürün boyanmaz (D-020/Kural 7); raporda "Taslakta bekleyen" diye listelenir. ZIP-TASK-14 (14:00) da aynı kontrolü yapar.

## Görsel kalite kapısı (Samet 2026-12-11: "görsellere dikkat et, gerekirse mockup ile yenisi yap, profesyonel olsun")
- Her set temas sayfasıyla (`contact_sheet.py`) gözle kontrol edilir. Kapak (01) **kare, ürün net, koleksiyona uygun sahne** olmalı. Geniş (16:9) web render veya düz gri stüdyo kapak = **yetersiz**.
- **D-041 (2026-12-12, Samet): Her yeni ilanın SON görseli ambalaj fotoğrafıdır** (`brand/reference/PACKAGING_LAST_IMAGE.jpg`; `etsy_draft.py` otomatik ekler). Ürün görseli ≤19.
- **D-040 (2026-12-12, Samet): Her yeni üründe 1. görsel (kapak) HER ZAMAN ChatGPT ile sıfırdan üretilmiş profesyonel mockup'tır** — mevcut kapak iyi görünse de atlanmaz. Yöntem aşağıdaki AI_MOCKUP akışı + sadakat kontrolü; kabul edilmezse (3 deneme) ürün WAITING_VISUAL, taslak açılmaz.
- Bileklikler (D-039): `etsy_draft.py` kategori `bracelet` — Jewelry > Bracelets > Chain & Link (1196), varyant Bracelet Length 17–23 cm × Material & Finish (925 Sterling Silver / Micro Gold Plated), fiyat materyale göre; mağazada bileklik bölümü yok → bölümsüz taslak (listing.json `section` boş). Video yoksa D-023 gereği atla.
- Yetersizse 01 HERO = AI_MOCKUP (D-022): ChatGPT'ye ≥2 referans (web + gerçek foto) + `AI_MOCKUP_PROMPTS.md` §01 HERO (koleksiyon sahnesi, ürün %75, STRICT PRODUCT FIDELITY) → referansla yan yana + zoom (yazılar birebir) → KABUL/RED, en fazla 3 deneme. Yapıştırma kompozit kullanılmaz (Samet: amatör).
- Rakip kapak stilleri: `reports/market/COMPETITOR_VISUALS_2026-12-11.md` (elde makro, tematik sahne, dokulu makro, koyu stüdyo).
- 04/06/07 için gerekirse AI_MOCKUP (`AI_MOCKUP_PROMPTS.md`, ≥2 referans, en fazla 3, referansla yan yana RED/KABUL, 3 deneme).
- Promptlar `VISUAL_PRODUCTION/05_EMPTY_AI_SCENES/PROMPTS.md`'ye; medya git'e girmez.

## D-023 — tam görsel seti (adet D-029 ile 3–4) (2026-12-11)
Her ürün taslağında: web sitesi görselleri + Drive ham fotoğrafları (03 düzenlenmemiş gerçek) + gerçek video + ChatGPT AI_MOCKUP (01 HERO her üründe; en fazla 3 AI). Eksik kaynak → `WAITING_SOURCE`, kalite düşürülmez.

## Etsy erişimi (D-030/D-032, 2026-12-12): yalnız resmi API. Chrome ile Etsy sayfası açmak YASAK. API: ≤10 istek/sn sınırı, araç zaten yavaş; 429 → dur, KIRMIZI.

## Etsy bütçesi — ESKİ Chrome kuralı (D-028; API'de sayfa sayacı yok, kapsam aynı)
- Etsy'de otomasyonla yapılan TEK iş: yeni ürünü Draft olarak eklemek (+ D-053 dil çevirileri, API) (+ Adım 0'daki tek liste okuması). Mesaj, sipariş, kampanya, kupon, kargo, istatistik, SEO, canlı ilan düzenlemesi, Pinterest için Etsy okuması YOK.
- Günlük TOPLAM (tüm koşular, gün boyu): ≤25 Etsy sayfa açılışı, ≤12 kaydetme (D-029). Sayaç: `logs/runs/ETSY_BUDGET.json` ({date, pages, saves}); her sayfa/kaydetmeden önce artır; sınıra gelince o günün üretimi durur, kalan ürünler ertesi güne kalır.
- Etsy'de her işlem arası ≥45 sn (siteye düşük yük); ürünler arası ≥10 dk; tek koşu, tek sekme. (D-029)
- "Access is temporarily restricted" / CAPTCHA / unusual activity / 429 → hemen dur, Etsy sekmesini kapat, tekrar deneme YOK, rapor ilk satırı KIRMIZI.
- A-007 (Vestal Recipient) ve A-008 (Dragon CZ açıklaması) otomasyondan çıkarıldı → Samet elle yapar (APPROVAL_QUEUE).
