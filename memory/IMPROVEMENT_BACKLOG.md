# IMPROVEMENT_BACKLOG
Kaynak: D-018 · Görev tanımları: automation/tasks/ · Yazım: en yeni kayıt üstte, tarihli (Europe/Istanbul).
Müşteri kişisel verisi bu dosyaya yazılmaz (yalnız anonim kimlik + sayı; ayrıntı private/).

- IB-004 · TASK-01: şablon kopyasından sonra 'Show all attributes' tam listesi kaydedilsin; ürüne göre beyaz liste (Primary color, Materials, ölçüler); Stone source / Shape / Style / Occasion / Holiday / Recipient varsayılan BOŞ, taşlı üründe yalnız teyitli taş. QC'de aynı liste karşılaştırılır. (ZIP-TASK-02 2026-12-11)
- IB-005 · listing_validator.py: taş/materyal kelimeleri (zircon, cubic zirconia, natural, gemstone) için 'kaynak teyidi var mı' kontrolü (product.json'da stone_verified alanı).

- IB-001 · Python'u Samet PC'ye kur (hat betikleri için zorunlu) — etki yüksek, risk düşük, maliyet 0 · Q-42
- IB-002 · Yeni draft QC'sine 'gerçek altın attribute yok' kontrolünü ekle (A-002 dersi) — ZIP-05 K-listesi
- price_match.py: registry yerine o günün Sheet snapshot'ından Y okusun; eski Y ile fark varsa DUR (2026-12-11 hatası).
- IB-006 · etsy_draft.py: build() aşamasında şablon varyasyon sayısı >2 ise taslak OLUŞTURMADAN dur (Q-53); readback varyantsız ilanda çökmesin.
- IB-007 · listing_validator.py D-035'e uyarlansın: "24K micro gold plating" / "24K Gold Plated" izinli (etsy_draft.py zaten izinli sayıyor).
- IB-008 · etsy_draft.py readback: varyant SKU'larını da okusun ve slug SKU'su ile karşılaştırsın; checks.prices=false iken registry/CHANGELOG'da 'dolduruldu' yerine 'FİYAT BEKLİYOR' yazsın (ZIP-TASK-02 2026-12-12).
- IB-009 · Görsel kapısı: web sitesindeki AI (gemini) görselleri kullanılmadan önce gerçek foto ile doku/çatlak karşılaştırması zorunlu (Mühür 04_web, 2026-12-12).
- IB-010 · listing_validator.py: is_ring'i listing.json'daki "is_ring" alanından otomatik okusun (bayrak unutulunca K20 yanlış KALDI veriyor; ZIP-TASK-02 2026-12-12).
- IB-011 · ZIP-04 metin kapısı: listing açıklamasındaki her yapısal iddia (figür sayısı, taş, kilit türü) kaynak metin veya gerçek fotoğrafla eşleşmeli; AI hero görselinden metin türetilmez. listing_validator.py çıktısına "kaynakta geçmeyen sayı/çoğul iddia" uyarısı (ZIP-TASK-02 2026-12-13, Ejderha "twin"). Ayrıca listing_validator.py Windows konsolunda cp1254 UnicodeEncodeError veriyor → stdout UTF-8 reconfigure.
- IB-012 · ZIP-03 AI kapak KABUL kapısı: sayı/yön yanında ana motifin oranı (uzunluk/kalınlık) ve kavisi gerçek foto ile aynı ölçekte yan yana kırpılarak karşılaştırılsın; KABUL notunda hangi gerçek foto ile karşılaştırıldığı ve oran kontrolü yazılsın (ZIP-TASK-02 2026-12-13 p3, Pençe).
- IB-013 · ZIP-06 taslak kapısı: aynı ürünün altın varyant ilanı ayrı oluşturuluyorsa başlık "Gold Plated" ile başlamalı; aynı bölümde birebir aynı başlıklı iki ilan → taslak durdurulsun (ZIP-API-ANALYTICS 2026-12-13/14: Dragon Ring, Seal Necklace).
- IB-014 · ZIP-06/TASK-01 kolye kopya kapısı: kopyalanan kolye taslağında checks.prices=false veya SKU slug ile uyuşmuyorsa registry durumu 'FİYAT/SKU BEKLİYOR' olsun, production log'a 'drafts_incomplete' yazılsın, commit mesajı 'dolduruldu' demesin; Samet panel girişinden sonra zorunlu readback (prices=true) ile kapansın. Ayrıca AI kapak KABUL'üne 'diş/taş oranı/renk doygunluğu/iç yüz deseni' maddesi (ZIP-TASK-02 2026-12-14).
- IB-0xx · etsy_stats_snapshot.py: Active ilanları APPROVAL_QUEUE açık KRİTİK kayıtlarıyla eşleştirip uyar; isteğe bağlı salt okuma fiyat/SKU özeti (inventory GET) eklenmesi değerlendirilsin (Samet onayı).
- IB-016 · sheet_scan.py / price_match.py: bitişik ürün satırlarında I/J/G (maliyet/ağırlık) birebir aynıysa ve site ağırlığı ±%20'den fazla farklıysa uyarı ver (2026-12-15 QC p5; ZIP-07/ZIP-02).
- IB-017 · ZIP-06: taslak içeriği readback'ten sonra değişirse (ör. açıklama/09 kart güncellemesi) yeni readback zorunlu + registry history kaydı; readback açıklamanın hash'ini de saklasın (2026-12-15 Mistik 10 mm).
- 2026-12-16 (ZIP-API-ANALYTICS): etsy_stats_snapshot.py'ye salt okuma fiyat/SKU alanı (inventory GET) eklenirse, Active olan ama readback'i başarısız ilanlar otomatik doğrulanabilir (A-033/A-039 vakası). Öneri; uygulanmadı.
- 2026-12-16 (ZIP-TASK-01): sheet_mark_candidates.py'ye registry draft_id → Sheet A sütunu URL eşleştirmesi ekle; ayrıca Active ilanların envanter fiyatını Sheet Y×2×kur ile karşılaştıran `price_audit` modu (salt okuma).

- IB-018 · ZIP-05/ZIP-06 (2026-12-17): Kolye kopyasında readback `prices=false` ise registry status `PANEL_PRICE_PENDING` olsun; panel girişinden sonra zorunlu readback (fiyat+SKU) olmadan ETSY_DRAFT/QC'ye geçmesin. Ayrıca ZIP-TASK-01 raporu 'QC bekleniyor — yayınlama' uyarısı versin ki QC yayından önce bitsin (Samet kararı).
- IB-019 · ZIP-06 (2026-12-18): sheet_mark_candidates.py'ye önek/kapsama eşleştirmesi (SKU Sheet adının başı ise) ve registry draft_id → API state kontrolü ekle; IB/2026-12-16 önerisiyle birleştir.
- 2026-12-19 (ZIP-TASK-01): sheet_scan.py argümansız/--help çağrısında IndexError; argparse ile kullanım mesajı eklenebilir (kozmetik).
- 2026-12-20 · ZIP-04 tag üreticisi/QC: 20 karakteri aşan tag'i kesmek yerine reddet ve kısa eşanlamlı öner (7 canlı ilanda kesik tag bulundu).
- 2026-12-21 (ZIP-TASK-01): `etsy_api.py get` çıktısı ~4000 karakterde kesiliyor ve Git Bash'te MSYS_NO_PATHCONV olmadan 404 veriyor → `--json`/tam çıktı seçeneği ve yol uyarısı eklensin.
- IB-020 · ZIP-03/ZIP-06/ZIP-00 (2026-12-23): ZIP-TASK-01 taslak sonrası registry `status`'u stage ile eşitle (4/4 VISUAL_HERO_PENDING kaldı); UPLOAD_ORDER.json `order`/`manifest` tek sıra; listing_validator kategoriyi product.json'dan otomatik okusun (--ring unutulunca yanlış KALDI); kaynakta olmayan çağrışım etiketi (viking/angel/dragon) için uyarı.
- IB-021 · ZIP-04/ZIP-03/ZIP-05 (2026-12-23 p6 QC): listing_validator'a (a) başlıkta taş adı yasağı (cubic zirconia/CZ/zircon/ruby…; D-025), (b) kaynak metinde geçmeyen etiket kelimesi uyarısı (memento mori, engraved, viking, for men…), (c) UTF-8 stdout (cp1254'te `≤` çöküyor); görsel hattına site görselinde filigran/logo köşe kontrolü (Gemini ✦ vb.); ZIP-02'ye bitişik Sheet satırlarında birebir aynı ölçü/maliyet uyarısı.
- IB-0xx (2026-12-24) · etsy_stats_snapshot sonrası otomatik kural taraması: aktif başlıklarda "zirconia/zircon/CZ" (D-025) ve gerçek altın ifadesi (Kural 2) → raporda uyarı. Kaynak: Gothic Royal Ring A-071.
- 2026-12-25 (ZIP-TASK-01): sheet_scan.py argümansız çağrıda IndexError; son snapshot'ı varsayılan almalı. TASK_QUEUE.json'daki 2026-12-10 dönemi eski açık kayıtlar (T-0001…T-0012) Samet onayıyla kapatılmalı.
