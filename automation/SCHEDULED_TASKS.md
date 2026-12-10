# Zamanlı görev önerileri — HEPSİ KAPALI (D-002)
Altyapı: Claude Code bulut "scheduled tasks" mevcut. Etkinleştirme Samet onayı ister; önce hangi hesap/makine/izinle çalışacağı belirlenir (Q-18).
Saatler İstanbul (Europe/Istanbul). Etsy erişimi gerektirenler erişim yöntemi (Q-04) çözülmeden çalışamaz.

| # | Zaman | Görev | Departman | Gerekli erişim | Mod | Durum |
|---|---|---|---|---|---|---|
| S01 | Her gün 09:00 | Yeni ürün (sheet) + genel durum | ZIP-02/00 | Sheet (✅) | Salt okuma | KAPALI — ilk etkinleştirme adayı |
| S02 | 3 saatte bir | Müşteri mesajı kontrolü + taslak | ZIP-10 | Etsy ❌ | Taslak | KAPALI |
| S03 | Her gün 10:00 | Yeni sipariş | ZIP-08 | Etsy ❌ | Salt okuma | KAPALI |
| S04 | Her gün 14:00 | Üretim durumu | ZIP-08 | Atölye süreci ❌ | Salt okuma | KAPALI |
| S05 | Her gün 17:00 | Kargo/takip | ZIP-09 | Etsy ❌ | Salt okuma | KAPALI |
| S06 | 12 saatte bir | Müşteri yorumları | ZIP-10 | Etsy ❌ | Taslak | KAPALI |
| S07 | Her gün 21:00 | Günlük operasyon raporu | ZIP-12 | Yerel dosyalar (✅) | Rapor | KAPALI — ilk etkinleştirme adayı |
| S08 | Pazartesi | Haftalık performans | ZIP-12 | Etsy stats ❌ | Rapor | KAPALI |
| S09 | Çarşamba | Rakip + SEO araştırması | ZIP-01 | Web | Rapor | KAPALI |
| S10 | Ayın 1'i | Finans/kârlılık + Etsy politika kontrolü | ZIP-07/00 | Sheet + Etsy help | Rapor | KAPALI |
| S11 | Ayın 15'i | Koleksiyon/büyüme değerlendirmesi | ZIP-12/11 | | Rapor | KAPALI |

Not: Bulut görevleri yeni oturumda çalışır; kalıcı sonuç için depo git'e bağlı olmalıdır (Q-01).
