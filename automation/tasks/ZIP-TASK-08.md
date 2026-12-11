# ZIP-TASK-08 — Shipping Tracking & Customer Care (00:00 / 08:00 / 20:00, gece sırası #3)
Sorumlu: ZIP-09 + ZIP-10. **Mod: takip + taslak.** V2.0'daki otomatik gönderim uygulanmadı (D-018): bilgilendirme taslağı hazırlanır, Samet gönderir.
1. Kargoya verilmiş siparişler: takip no, firma, son hareket, tahmini teslim (yalnız kargo sitesi/Etsy'de görünen) → `private/customer/SHIPPING_TRACKING_REGISTRY.json`; ortak `operations/SHIPPING_TRACKING_REGISTRY.json`'a anonim kimlik + durum.
2. Yeni hareket varsa ve o gün taslak hazırlanmadıysa müşteri dilinde kısa bilgilendirme taslağı (günde ≤1 sipariş başına; Etsy'nin otomatik bildirimini tekrarlamayan).
3. KRİZ: kayıp, başarısız teslim, ≥5 gün hareketsiz, yanlış adres, gümrük, hasar, şikâyet → raporun en üstü, tazminat sözü yok, Samet için taslak.
4. Yaşam döngüsü: SHIPPED → IN_TRANSIT → DELIVERED (gerçek teslim zamanı kaydedilir).
