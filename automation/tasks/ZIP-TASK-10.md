# ZIP-TASK-10 — Personalized Gift Coupon (00:00 / 08:00 / 20:00, gece sırası #5)
Sorumlu: ZIP-11 + ZIP-07. **Mod: uygunluk + öneri** (D-018). Kupon oluşturma YOK; Samet her kupon için onay verir.
Parametreler (D-023/4): **%50, 30 gün geçerli**, sipariş başına bir kez. KÂRLILIK UYARISI: Etsy kupon indirimi satış fiyatına uygulanır; mağazada %45 satış varken %50 kupon → fiyat ≈ 0,55 × Y (Sheet taban fiyatının altında, zarar). Samet bu durumu bilerek kabul etti (D-024): kupon %50 olarak hazırlanır, zarar riski nedeniyle durdurulmaz; raporda yalnız tahmini net sonuç bilgi olarak yazılır. Ön koşullar: Etsy'nin müşteriye özel / tek kullanımlık kupon desteği Help Center'dan doğrulanmalı; geçerlilik süresi onaylanmalı; %50'nin kalıcı %45 indirimle birleşip birleşmediği ve kârlılık (Sheet Y) kontrol edilmeli.
1. Teslimden ≥48 saat geçmiş, iade/iptal/açık sorunu olmayan, daha önce hediye önerisi olmayan siparişler.
2. Kârlılık hesabı; zarar varsa önerme.
3. Öneri: kod `ZIPGIFT50-<6 rastgele karakter>` (kişisel bilgi yok), koşullar, mesaj taslağı (yorum karşılığı değil) → APPROVAL_QUEUE + `private/customer/CUSTOMER_GIFT_REGISTRY.json`; ortak `operations/CUSTOMER_GIFT_REGISTRY.json`'a anonim.
4. Aynı müşteri / sipariş için mükerrer öneri yok.
