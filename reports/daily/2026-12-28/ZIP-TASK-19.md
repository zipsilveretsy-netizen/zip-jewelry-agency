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
