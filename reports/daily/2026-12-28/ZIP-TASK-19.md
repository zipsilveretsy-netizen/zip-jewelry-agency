# ZIP-TASK-19 — Görsel alt text (D-056) · 2026-12-28

Görev: 20 aktif ilanın görsellerine İngilizce alt text yazmak (resmi Etsy API, `alt_text.py`)
Departman: ZIP-04 + ZIP-03
Tamamlanan işlemler: 20/20 ilan, 293 görsel. Her ilanın kontakt sayfası açılıp görsellere bakılarak yazıldı. Koşu 17:39–19:31 arası, ilanlar arasında ≥2 dk beklendi. Yükleme, overwrite, silme ya da sıra değişikliği yapılmadı; kilit alındı, uzatıldı (17:52) ve bırakıldı.
Doğrulanan bilgiler: Geri okumada 20/20 TAMAM. Görsel sırası ve sayısı değişmedi. 429, CAPTCHA ya da unusual activity olmadı. Yasaklı ifade taraması (solid/real/pure gold, 14K/18K/24K) temiz. Gold Plated ilanlardaki gümüş fotoğraflar gümüş olarak yazıldı.
Eksik bilgiler: Kuyrukta 182 ilan / 2506 görsel kaldı (bugünkü kuyruk 203 ilan / 2801 görsel).
Hatalar ve riskler:
- Araç hatası (düzeltildi): Etsy, kesme işaretini (') geri okumada `&#39;` olarak döndürüyor. Bu yüzden ilk ilan (4630639250 #12) yanlışlıkla "farklı" sayıldı. Metin aslında doğru yazılmıştı. `alt_text.py` karşılaştırmasına `html.unescape` eklendi, ilan yeniden geri okundu: TAMAM.
- İlanlarda görülen içerik sorunları (dokunulmadı, Samet'e):
  1. Medusa Signet Ring 4628906603, görsel #12: Wolf Pack Ring'in bakım kartı (kurt yüzüğü fotoğraflı) yanlış ilana konmuş.
  2. Eagle Ring 4620119694, görsel #13: beden kartında US sütunu boş ("US conversions pending workshop approval"). Görsel #15: kart başlığı Türkçe ("GÖRKEMLİ KARTAL RING").
  3. Two Stone Pinky Ring 4644354421: başlıkta yalnız "925 Sterling Silver" yazıyor ama ilandaki ürün fotoğraflarının hepsi altın renkli. Gümüş fotoğraf yok.
- Gold Broken Throne 4649438186 dün tamamlanmıştı. ZIP-TASK-12 bu ilana yeni kapak yükledi ve şimdi 2 görselde alt text eksik. `next` komutu tamamlanmış ilanları atladığı için bu ilan kendiliğinden yeniden ele alınmayacak (IMPROVEMENT_BACKLOG'a eklendi).
Onay bekleyen işlemler: yok
Sonraki adım: Yarın sıradaki 20 ilan (`alt_text.py queue` → `next 20`).
Senden bekleyen:
1. Medusa ilanındaki yanlış (Wolf Pack) bakım kartı ve Eagle ilanındaki boş US beden kartı / Türkçe başlıklı kart düzeltilsin mi? (canlı görsel değişikliği = onay gerekir)
2. Two Stone Pinky ilanına gümüş fotoğraf eklensin mi, yoksa ilan altın olarak mı kalacak?

## Ek — Samet onaylı kart düzeltmesi (2026-12-28 akşam)
Samet: "evet düzeltilsin" / Two Stone Pinky için "evet varsa eklensin". Yöntem: resmi API, overwrite YOK. Yeni kart aynı sıraya yüklendi, eski görsel silindi ve geri okumada sıra doğrulandı. Önceki görsel listeleri `backups/listing-edits/<id>_2026-12-28_cardfix_before.json` altında.
- Medusa 4628906603: yanlış Wolf Pack bakım kartı (#12, id 8954242760) silindi. İlanda zaten Medusa'nın kendi bakım kartı var. 17 → 16 görsel, sıra TAMAM.
- Eagle 4620119694: #13 boş-US beden kartı (8881682208) yerine TR/US dönüşümlü beden kartı (9164386447) kondu. #15 Türkçe başlıklı kart (8929455685) yerine "CARE & SUPPORT · MAJESTIC EAGLE RING" kartı (9164389371) kondu. Kartlar `info_card.py` ile üretildi, alt text'leri yüklemeyle birlikte yazıldı. Sıra TAMAM, 16 görsel.
- Two Stone Pinky 4644354421: gümüş fotoğraf YOK. 7 web görseli ve Drive'daki 4 ham fotoğrafın hepsi altın renkli; ekleme yapılmadı. Açıklamada zaten "Pictured in Micro Gold Plated finish" yazıyor.
- 429 / hata yok; kilit alındı ve bırakıldı.

Yeni bulgu (dokunulmadı): Canlı ilanların beden kartlarında taslak ibaresi kalmış. Medusa #16 "SPIRIT OF MEDUSA · DRAFT / Workshop confirmation required"; Galloping Horses #16 "Workshop approval required before publication"; Wolf Pack #15 "DRAFT — workshop approval pending"; Crown of Thorns #14 ve Saint George #13 "DRAFT" notu. (Bugünkü 20 ilanda görülenler; diğer ilanlarda da olabilir.)

Senden bekleyen (güncel):
1. Beden kartlarında "DRAFT / workshop approval" ibaresi olan ilanlarda bu kartlar standart TR/US beden kartıyla değiştirilsin mi? (Önce tüm aktif ilanlarda tarama yapılır.)
2. Two Stone Pinky için gümüş fotoğraf çekilecek mi? Çekilirse Drive'a konunca eklerim.
