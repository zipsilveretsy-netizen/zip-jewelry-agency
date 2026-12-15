# ZIP-TASK-02 — Bağımsız QC · 2026-12-15 · parti 2026-12-15-extra-p5
KIRMIZI: 2 kolye kopyası taslağında (Samurai Moon, Ouroboros) fiyat ve SKU kaynak ilan "Kuru Kafa Zırhlı"dan kalmış (19.745 / 23.796 TL, Y×2 değil) — yayınlanmamalı; Samet panelden düzeltmeli (A-039).

Departman: ZIP-05 · Koşu: 20:31–20:36 (Europe/Istanbul) · Mod: D-028 (Etsy'ye ve Chrome'a girilmedi; yerel paket + DRAFT_READBACK.json) · Üretim sonu 19:55 → QC eşiği 20:10. Bağımsızlık: 3 ayrı zip-05 alt-ajanı (3+2+2 ürün), hazırlayan oturumdan ayrı. 7 ilan da Draft.

## Özet
| Ürün | Draft | Puan | Sonuç |
|---|---|---|---|
| Mystic Garden Ring (mistik-bahce-yuzuk) | [4640975496](https://www.etsy.com/your/shops/me/listing-editor/edit/4640975496) | 90 | YAYINA HAZIR (A-034, sınırda; önce 10 mm satırına göz at) |
| Ace of Spades Banner Ring (maca-asi-muhur-yuzuk) | [4640986175](https://www.etsy.com/your/shops/me/listing-editor/edit/4640986175) | 93 | YAYINA HAZIR (A-035) |
| Skull and Roses Signet Ring (kuru-kafa-guller-yuzuk) | [4640978178](https://www.etsy.com/your/shops/me/listing-editor/edit/4640978178) | 91 | YAYINA HAZIR (A-036; ağırlık teyidi önerilir) |
| Baroque Scroll Ring (barok-desenli-erkek-gumus-yuzuk-vintage) | [4640988879](https://www.etsy.com/your/shops/me/listing-editor/edit/4640988879) | 93 | YAYINA HAZIR (A-037) |
| Viking Skull Ring (viking-kurukafa-yuzugu) | [4640980752](https://www.etsy.com/your/shops/me/listing-editor/edit/4640980752) | 96 | YAYINA HAZIR (A-038) |
| Samurai Moon Necklace | [4640966272](https://www.etsy.com/your/shops/me/listing-editor/edit/4640966272) | 76 | KRİTİK FAIL → REVISION (A-039, T-0010) |
| Ouroboros Dragon Necklace | [4640975647](https://www.etsy.com/your/shops/me/listing-editor/edit/4640975647) | 74 | KRİTİK FAIL → REVISION (A-039, T-0010) |

Kontrol edilen 7 · başarılı 5 · revizyon 2 · kritik 2 · ortalama **87,6** (5 başarılının ort. 92,6). Ayrıntı: her ürünün `08_QUALITY_CONTROL/KONTROL.md`.

## Doğrulananlar
- 5 yüzük: fiyat = Sheet Y × 2 × 51,25 (`backups/sheet-snapshots/urunler_2026-12-15.xlsx`, H sütunu), readback ile kuruşu kuruşuna; price_match + listing_validator 5/5 GEÇTİ; başlık + 13 etiket readback ile birebir; varyant 90; state=draft, all_ok.
- Attribute: Gold solidity=Gold plated; Solid/14k yok (7/7).
- AI kapaklar 7/7 ana motif geometrisini koruyor ("ACE OF SPADES" harf harf; Viking rün/balta birebir). Gerçek foto + gerçek video + ambalaj son sırada (7/7).
- Maça Ası Mühür ↔ mevcut Maça Ası Oymalı (4640080319): farklı tasarım, mükerrer değil (görsel + Sheet satırı + Drive klasörü).
- Barok ↔ Viking aynı fiyat: satır kopyası değil, ikisi de 13 g → I=37 (aynı ağırlık aynı maliyet).
- Kolyeler: başlık/13 tag/bölüm/görsel (13+ambalaj)/video/20 varyant doğru; Armored Skull metin/görsel kalıntısı yok.

## Bulgular
1. **KRİTİK — 2 kolye fiyat + SKU (K24/K25/K28/K30):** Readback 925 = 19.745,00 / gold = 23.796,00 TL (kaynak Kuru Kafa Zırhlı). Doğru: Samurai 19.085,50 / 22.464,93 (Y 186,20 / 219,17); Ouroboros 20.437,48 / 24.830,63 (Y 199,39 / 242,25). SKU "Kuru Kafa Zırhlı Kolye" kalmış. API inventory 409 (Q-53); readback sonrası elle giriş kaydı yok.
2. Ouroboros registry (ZJ-066) tutarsız: status READY_FOR_DRAFT ↔ stage ETSY_DRAFT, doldurma history kaydı yok, `copy_id_pending_fill` duruyor. (Not: registry değişikliği ve Ouroboros DRAFT_READBACK.json başka bir oturumdan commit edilmemiş halde duruyor; QC bunlara dokunmadı, commit'e katmadı.)
3. Mistik Bahçe: readback 19:42, 10 mm güncellemesi 20:19 (afb3289) — açıklamadaki genişlik satırı ve yeni 09 kartı Etsy'de doğrulanamadı; registry history'de güncelleme kaydı yok. Site görselleri 02/04/05 "gemini-generated/cinematic" adlı (YZ olabilir), manifestte WEBSITE_IMAGE. Açıklamada "openwork" yanlış (kabartma). Başlık "Skull and Roses Band" Kuru Kafa & Güller ile iç rekabet.
4. Sheet maliyet/ağırlık kopyası şüphesi: Maça Ası Mühür (126–127) ile Kuru Kafa & Güller (128–129) I/J/G birebir (20 g); site Maça 18–19 g, Kuru Kafa ~13 g (%54 fark). İlanlar kurala uygun olarak Sheet'i kullanıyor; fiyat şüpheli maliyete dayanıyor.
5. Diğer site ↔ Sheet ağırlık farkları: Viking ~10 g/~8 mm ↔ 13 g/9,5 mm · Barok ~14 ↔ 13 g · Samurai ~10 g ↔ 7 g · Mistik ~10 ↔ 11 g.
6. Maça Ası Mühür açıklamasındaki "ayrı tam oymalı Ace of Spades yüzüğü" atfı eski ilanın yayında olmasına bağlı (registry'de ETSY_DRAFT, Sheet'te sarı — tutarsız).
7. Küçükler: Barok başlığında "Filigree" (döküm açık oyma) ve "gothic ring"/"acanthus ring" etiketleri; Ouroboros kulp AI kapakta gerçekteki kadar ince değil; "Norse Mythology Gift" dar konum.
8. Readback açıklama/SKU okumuyor (IB-008 açık).

## Yayına hazır (Samet elle yayınlar, D-021)
A-034 … A-038 (5 taslak). A-034 önce editörde 10 mm satırı + 09 kart; A-036 önce ağırlık teyidi önerilir.

## Samet kararı bekleyen
A-039 (2 kolye: panelden fiyat + SKU → readback → yeniden QC) · T-0010 · firma sahibine toplu ağırlık/maliyet sorusu (Kuru Kafa & Güller, Maça Ası Mühür, Viking, Samurai) · A-033 (14.12 kolyeleri) hâlâ açık.

## Tekrar eden hata
Kolye kopya-doldurmada fiyat/SKU kaynaktan kalıyor (3. kez: 12.12, 14.12 p4b, 15.12 p5) → LESSONS_LEARNED; IB-014 önceliği yükseltilmeli. Yeni: Sheet'te bitişik ürünlerde aynı maliyet/ağırlık (2. kez) → IB-016.
