# ETSY_POLICY — Etsy fotoğraf, yapay zekâ görseli ve video kuralları

| Alan | Değer |
|---|---|
| Durum | ✅ **DOĞRULANDI** (resmî Etsy Help makaleleri) — Creativity Standards sayfası (www.etsy.com) bot koruması nedeniyle okunamadı |
| Son kontrol | 2026-12-10 |
| Kontrol eden | ZIP-00 / ZIP-03 (Claude) |
| Sonraki kontrol | Ayın 1'i (automation/SCHEDULED_TASKS.md S10) veya Samet yeni değişiklik bildirdiğinde |

## 1. Resmî kaynaklar (okundu)
| Kaynak | Bağlantı | Etsy güncelleme |
|---|---|---|
| Requirements and Best Practices for Images in Your Etsy Shop | https://help.etsy.com/hc/en-us/articles/115015663347 | 2026-12-09 |
| How Do Etsy's Listing Image Requirements Apply to My Listings? | https://help.etsy.com/hc/en-us/articles/44297885802647 | 2026-12-09 |
| How to Add Listing Videos | https://help.etsy.com/hc/en-us/articles/360053206073 | 2026-12-09 |
| Creativity Standards | https://www.etsy.com/legal/creativity/ | ❌ okunamadı (bot koruması — aşılmaz) |

## 2. Resmî kurallar (alıntı/özet)
**Görsel doğruluk**
- "All images must accurately reflect the item's true appearance, including color, condition, scale, and materials."
- "Your listing must include at least one unedited photo of the actual item against a real background." Kırpma, yeniden boyutlandırma, filigran, format değişikliği serbest. **Işık ayarı bile yapılamaz.** Çok varyantlı ilanda bile **tek** düzenlenmemiş foto yeterli.
- "Real background" ışık kutusu veya beyaz fon dahil.
- Bunun dışındaki görsellerde YZ dahil araçlarla ışık/renk ayarı, kırpma, **arka plan değiştirme** serbest — ürün farklı görünmediği sürece.
- Kusur gizlemek, hasarı saklamak, ürünü alıcının alacağından farklı göstermek, yanlış beklenti yaratmak YASAK.
- **Unedited video bu şartı karşılamaz** (foto şart).
- İlk görselin düzenlenmemiş foto olması gerekmez; ama "the clearest, most realistic representation" olmalı.
- **Made-to-order:** daha önce yapılmış gerçek, bitmiş ürünlerin fotoğrafları kullanılır; en az biri düzenlenmemiş.
- Best practice: YZ ile düzenlenen görseller varsa ilan açıklamasında belirtilmesi.
- Etsy, ilan oluştururken YZ görsel tespit ettiğinde uyarı gösterir; alıcılar YZ kötüye kullanımı için ilanı raporlayabilir.

**Teknik**
- Dosya: .jpg .gif .png .svg .heic. Şeffaf PNG'nin şeffaf alanı Etsy'de **siyah** görünür → nihai görseller JPG.
- Önerilen ≥2000 px genişlik/yükseklik; ilk foto ≥635 px. **1 MB üstü dosyalar yüklemede takılabilir.** sRGB önerilir.
- İlk foto yatay veya kare; küçük resimler kırpılır → ürün merkezde, kenarlarda boşluk.

**Video**
- İlan başına en fazla **2 video**; **3–15 sn**; **≤100 MB**; MP4, MOV vb.; **ses kaldırılır**; min 500 px, ideal ≥1080 px; en-boy oranı Etsy'ye göre **2:1 veya 1:2** (makalede böyle yazıyor — yükleme ekranında doğrulanacak).

## 3. Zip Jewelry UYGULAMA KURALLARI
1. Her ilanda en az **1 UNEDITED_REAL_PHOTO**: Drive'daki gerçek fotoğraf, yalnız kırpma/boyutlandırma/format; **ışık, renk, toz temizliği dahil hiçbir düzenleme yok**. `VISUAL_MANIFEST.json` → `etsy_unedited: true`.
2. HERO (01) kompozit olabilir, ama ürünün en net ve gerçekçi temsili olmalı; Design Lock tam uygulanır.
3. Kompozit (gerçek ürün pikseli + YZ boş sahne) Etsy'nin "change backgrounds" iznine girer → ürün pikselleri değişmez.
4. Altın kaplama simülasyonu: gerçek kaplama fotoğrafı yoksa Etsy'nin "accurately reflect color/materials" şartı nedeniyle **yalnız Samet onayı + açık etiket** ("Finish preview") ile. Gerçek altın kaplama fotoğrafı tercih edilir.
5. Açıklamaya YZ beyan satırı eklenir (ZIP-04). Varsayılan metin (D-012 ile, Samet değiştirebilir):
   - Yalnız kompozit/arka plan: *"Some listing images use digitally created backgrounds; the jewelry is photographed from the actual piece. At least one photo is an unedited photo of the real item."*
   - AI_MOCKUP varsa: *"Some images are digital mockups created from photos of the actual piece to show how it looks when worn. Please refer to the unedited photo for the real item."*
6. V4 standardı (D-009): 03 slotu her zaman düzenlenmemiş Drive fotoğrafı; AI_MOCKUP ≤3 ve referansla doğrulanmış.
6. Nihai JPG ≤ ~1 MB hedeflenir (2000×2000, kalite ayarıyla); `validate_images.py` uyarır.
7. Video: Drive'daki gerçek video; yalnız süre kısaltma (3–15 sn), kadraj, format/çözünürlük; ürün görünümü değiştirilmez.
8. www.etsy.com sayfaları bot korumasıyla yanıt verirse aşılmaz; Samet'in tarayıcısından (Claude in Chrome) okunur.
