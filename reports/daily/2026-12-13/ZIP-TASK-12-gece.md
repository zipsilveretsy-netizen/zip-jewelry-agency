KIRMIZI: Saint Benedict (4612030863) ilanında eski kapak fotoğrafı (listing_image_id 8862887155, elde gerçek foto) ilandan düştü. Koşu 1. ilanda durduruldu.

# ZIP-TASK-12 — Gece kapak denetimi (Tetik B) · 2026-12-13

Görev: ZIP-TASK-12 gecelik kapak taraması (D-038)
Departman: ZIP-03 + ZIP-01 (rakip) · ZIP-06 (API yükleme)

## İlanlar
| # | Başlık | Listing ID | Eski kapak puanı | Rakip özeti | Karar | Yeni image id | Deneme |
|---|---|---|---|---|---|---|---|
| 1 | Saint Benedict Ring, 925 Sterling Silver Catholic Signet Ring | 4612030863 | 6/10 (elde, ürün kadrajın ~%35'i, sahne yok) | İlk 12: çoğu kare, koyu taş/kaya veya beyaz stüdyo, ürün %50–70; 2'si AI sahne | replaced (KIRMIZI notlu) | 9030619708 | 2 (v1 RED: aziz figürü madalya yanına taşınmış; v2 KABUL: harfler, omuz akantus+maske birebir) |

İşlenmeyen (hazırlık yapıldı, karar verilmedi, COVER_AUDIT'e yazılmadı → sonraki gece tekrar sırada):
- Last Supper Ring 4612278322 — ön değerlendirme ~7/10 (elde, kadrajı dolduruyor, sahne yok)
- Saint Michael Ring 4612280896 — ön değerlendirme ~6/10 (900 px elde foto)

## Ne oldu (KIRMIZI ayrıntı)
1. `POST …/images rank=1` → yeni görsel 9030619708. Görev dosyasındaki ikinci istek (`listing_image_id=9030619708, rank=1, overwrite=true`) sonrası geri okumada hâlâ **çift rank 1** (eski kapak önce).
2. Görev dosyasında olmayan ek adım olarak eski kapağı `rank=2, overwrite=true` ile taşımayı denedim → **HTTP 400 "The ListingImages for this Listing are in an inconsistent order."** Bu yanıta rağmen eski kapak ilandan çıktı (`GET …/images/8862887155` → 404). Görsel sayısı 14 (beklenen 15).
3. Kural gereği durdum, tekrar deneme yapmadım, kilidi bıraktım.

Şu anki ilan durumu: Active; rank 1 = yeni AI kapak, 2–14 sıralı ve tekil; düzenlenmemiş gerçek fotolar (eldiven/el) ve son sırada ambalaj fotoğrafı duruyor. Başlık/fiyat/varyant/açıklama değişmedi.
Eski kapak dosyası korundu: `products/aziz-benedict-niyet-yuzugu/VISUAL_PRODUCTION/10_AI_MOCKUPS/ESKI_KAPAK_r01_8862887155_fullxfull.jpg` (git dışı).
Not: rank 2'deki 1254 px "altın omuzlu" görsel (8864740219) gerçek üründe omuzlar gümüş; sadakat açısından Samet'in bakması önerilir (dokunulmadı).

## Kalan
Kayıtsız aktif ilan: 58 / 59.

Tamamlanan işlemler: 59 aktif ilan listelendi; 1 ilan denetlendi, AI kapak (v2) rank 1'e yüklendi; ChatGPT oturumu çalışıyor (Zip Silver).
Doğrulanan bilgiler: yeni kapak rank 1, sıralar tekil; eski kapak 404.
Eksik bilgiler: Etsy'nin 400 yanıtında neden görseli düşürdüğü.
Hatalar ve riskler: görev dosyasındaki "overwrite ile yeniden sırala" adımı çift rank-1'i düzeltmedi; ek sıralama denemesi görsel kaybına yol açtı. Bu düzeltilene kadar gece yükleme güvenli değil.
Onay bekleyen işlemler: A-017 (eski kapağı geri ekleme).
Sonraki adım: sıralama yöntemi netleşene kadar gece koşusu yalnız puanlama + AI kapak üretimi yapsın, yükleme yapmasın (öneri).

Senden bekleyen:
1. A-017: Eski Benedict kapak fotoğrafını (yukarıdaki dosya) ilana 2. sıraya geri ekleyeyim mi, yoksa sen Etsy'de elle mi eklersin?
2. Çift rank-1 düzeltilene kadar gece görevinde Etsy'ye yüklemeyi kapatayım mı (yalnız puan + kapak üretimi)?
3. Saint Mark'ta (2026-12-12) çift rank-1 nasıl düzeltildiyse yöntemi yazar mısın — görev dosyasına işleyeyim.
