# LESSONS_LEARNED
| Tarih | Ders | Kaynak | Uygulandığı yer |
|---|---|---|---|
| 2026-12-10 | Sheet'te başlık birimi ile hücre birimi farklı olabilir (D/F "cm" başlıklı ama "25mm" girilmiş). Birimi hücreden oku, başlığa körü körüne güvenme; çelişkiyi sor. | Sheet taraması | sheet_scan.py, ZIP-02, K08 |
| 2026-12-10 | SKU son eki varyantı göstermeyebilir (satır 5, 18). Eşleştirme H (Varyant) sütunu üzerinden yapılır. | Sheet taraması | price_match.py, ZIP-07, K24/K25 |
| 2026-12-10 | Bir ürünün iki varyant satırı arasında boş satır olabilir (53, 55). Gruplama satır komşuluğuna değil linke göre yapılır. | Sheet taraması | sheet_scan.py |
| 2026-12-10 | (Referans PDF) Toplu/paralel Etsy otomasyonu "Access is temporarily restricted" kısıtı getirir → tek sekme, ≥20 sn, oturum limiti. | PlushNestCraft | ETSY_SPEED_RULES.md |
| 2026-12-10 | (Referans PDF) "Save draft" sessizce kaydetmeyebilir → taslak tam başlıkla yeniden açılıp doğrulanır; tekrar denemeden önce gerçekten kaydedilmediği doğrulanır (çift taslak yaratma). | PlushNestCraft | ZIP-06, K30 |
| 2026-12-10 | (Referans PDF) Kopyalanan şablon ilanda eski ürünün etiketleri ve özel alanları (ör. Holiday) kalıyor → her taslakta temizlik. | PlushNestCraft | ZIP-06, K28 |
| 2026-12-10 | (Referans PDF) Satan canlı ilanları yeniden yazmak satışı %34 düşürdü → satan ilana dokunulmaz. | PlushNestCraft | ZIP-11, ETSY_SPEED_RULES #12 |
| 2026-12-10 | (Referans PDF) Önceki ürüne ait görseller yeni ilana karışabiliyor → görsel seti temas sayfasında topluca kontrol. | PlushNestCraft | ZIP-05 K28/K29 |
| 2026-12-11 | Şablon kopyalamada attribute kalıntısı tekrarladı (Stone source=Natural 5/5, kolyede Shape=Cross/Minimalist/Anniversary/Valentine's Day). TASK-01 doğrulaması başlık/etiket/fiyata baktı, attribute'lara bakmadı. | ZIP-TASK-02 QC | IB-004, ZIP-06 |
| 2026-12-11 | QC atlanıp yayınlanan partide kritik doğruluk bulgusu çıktı (Dragon taş beyanı) → yayından önce QC şart. | ZIP-TASK-02 QC | D-018 ZIP-TASK-02 |
| 2026-12-12 | Kopya-doldurma (--into) akışında inventory yazılamayınca fiyat ve SKU kopyalanan ilandan kalıyor; readback prices=false olduğu halde ürün 'dolduruldu' sayıldı. Şablon kalıntısı 2. gün üst üste (dün attribute). | ZIP-TASK-02 QC | IB-008, ZIP-06 K28 |
| 2026-12-13 | Parti QC'den önce yayınlandı (2. kez, ilki 11.12 test5). AI üretim metni hero görselden türeyince kaynakta olmayan ayrıntı ('twin dragon') ilana girebiliyor; AI kapakta ince detay (bordür kalınlığı) kayıyor. | ZIP-TASK-02 QC | IB-011, ZIP-04/ZIP-03 |
- 2026-12-13 · Etsy API: var olan görseli `listing_image_id` + `rank` ile yeniden POST etmek görseli silmeden o sıraya taşır (Memento taslağında doğrulandı). overwrite gerekmez.
| 2026-12-13 | AI kapakta ana motif geometrisi kayıyor ve hazırlayan KABUL veriyor: Roma bordürü (p2) → Pençe tırnak uzunluğu/kavisi (p3). Sayı/yön kontrol ediliyor, ölçek/kavis edilmiyor. | ZIP-TASK-02 QC | IB-012, ZIP-03 |
- 2026-12-14 · Etsy API: 3 varyantlı (zincir+uzunluk+malzeme) ilanlarda inventory PUT 409 'max 2 variations' — kolyelerde fiyat/SKU yalnız Etsy panelinden (Q-53).
| 2026-12-14 | Kolye kopya-doldurmada fiyat/SKU şablondan kaldı (2. kez; 12.12 Mühür/Vitruvius). Log 'price_manual: true' ve commit 'fiyat/SKU panelden' yapılmamış bir işi yapılmış gibi anlattı; elle girişten sonra readback yoktu. Ders: checks.prices=false olan taslak 'dolduruldu' sayılmaz; elle giriş ancak yeni readback ile kapanır. |
| 2026-12-15 | Kolye kopya fiyat/SKU kaynaktan kaldı (3. kez: Samurai, Ouroboros). Sheet'te bitişik ürünlerde aynı maliyet/ağırlık (2. kez: Maça Mühür ↔ Kuru Kafa & Güller; önce Maça Oymalı ↔ Akrep). Readback içerik güncellemesinden önce alınınca (Mistik 10 mm) QC metni doğrulayamıyor. | ZIP-TASK-02 QC | IB-014, IB-016, IB-017 |
| 2026-12-17 | Kolye kopya fiyat/SKU kaynaktan kaldı — 4. kez (Memento Mori, Kıpçak ← Samurai). Commit 'fiyat/SKU panelden' yine yapılmamış işi anlattı. Ayrıca 6 ilan QC'den önce yayınlandı: QC kapısı fiilen atlandı. | ZIP-TASK-02 QC | IB-014, IB-018 |
- 2026-12-22: Etsy mağaza kuponu mağaza indirimiyle üst üste binmez; kupon liste (üstü çizili) fiyattan hesaplanır, daha iyi olan uygulanır (Samet + topluluk kaynakları). Marj hesaplarında bunu kullan.
| 2026-12-23 | p6 QC: (1) taş adı başlıkta (Gotik 'Dark Blue Cubic Zirconia') — D-025'i listing_validator yakalamıyor; (2) site kaynaklı YZ görselinde Google Gemini filigranı ilana girdi (Stratium 02_studio); (3) Sheet bitişik ürünlerde aynı ölçü/maliyet 3. kez (Mason 204–205 = Gotik 202–203); (4) kaynakta olmayan çağrışım etiketleri 3. parti üst üste. | ZIP-TASK-02 | IB-021 |
