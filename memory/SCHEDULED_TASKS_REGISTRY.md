# SCHEDULED_TASKS_REGISTRY (D-018) — doğrulama 2026-12-11 16:3x (Europe/Istanbul)
Altyapı: Claude masaüstü uygulaması "Scheduled tasks" (yerel, bu PC). Dosyalar: `C:\Users\Administrator\.claude\scheduled-tasks\<id>\SKILL.md`. Mod: **Auto** (bu oturumdan kaydedildi; Samet uygulamada görevi düzenleyerek değiştirebilir).
Saat: PC saat dilimi "Turkey Standard Time" = UTC+3 = Europe/Istanbul ✅. Yinelenen görevlere uygulama ≤15 dk dağıtım gecikmesi ekler.

## Çalışma koşulları (doğrulandı — araç belgesi)
- Görevler yalnız **uygulama açıkken ve bilgisayar uyanık + çevrimiçiyken** çalışır.
- Uygulama kapalıyken kaçan koşu, uygulama açıldığında çalışır (7 günden eski kaçaklar atlanır). Bilgisayar yeniden başlarsa uygulama açılana kadar hiçbir şey çalışmaz → uygulamanın Windows açılışında başlaması önerilir.
- Etsy adımları için Chrome açık + Claude in Chrome bağlı + Etsy oturumu açık olmalı; değilse koşu BLOCKED_NO_ETSY kaydeder.
- Zamanlı koşu, yanında kimse yokken yeni zamanlı görev açamaz/değiştiremez → TASK-02 dinamik tetik yerine 30 dk'lık kontrol.

| Görev kodu | Zamanlı görev id | Zamanlama (cron, yerel) | İlk/sonraki koşu | Mod | Durum |
|---|---|---|---|---|---|
| ZIP-TASK-01 | zip-task-01-production | `0 6 * * *` (≈06:12) | 2026-12-12 06:12 | Etsy Draft (yayın yok) | AKTİF 2026-12-12 — Etsy yalnız API (etsy_draft.py, D-033), 3–4 Draft |
| ZIP-TASK-02 | zip-task-02-qc | `*/30 7-23 * * *` | 2026-12-11 16:30 | Salt okuma QC | AKTİF 2026-12-12 — Etsy'siz yerel QC (DRAFT_READBACK.json) |
| ZIP-TASK-05,07,03,08,09,10,04 (+Pazar 06) | zip-night-0000 | `0 0 * * *` (≈00:05) | 2026-12-12 00:05 | Okuma + taslak + öneri | KAPALI (D-028) |
| ZIP-TASK-05,07,08,09,10 | zip-day-0800-2000 | `0 8,20 * * *` | 2026-12-11 20:00 | Okuma + taslak + öneri | KAPALI (D-028) |
| ZIP-TASK-06 | zip-night-0000 içinde (Pazar) | Pazar 00:00 | 2026-12-13 00:05 | Analiz + öneri | KAPALI (D-028) |

Mükerrer kontrol: kurulumdan önce zamanlı görev listesi boştu (0 görev) → mükerrer yok. Eski öneri tablosu `automation/SCHEDULED_TASKS.md` (S01–S11) bu kayıtla değiştirildi.
| ZIP-TASK-11 | zip-task-11-pinterest | `0 23 * * *` | 2026-12-11 23:00 | Etsy API okuma + Pinterest pin oluşturma (D-026, D-036) | AKTİF 2026-12-12 |
| ZIP-API-ANALYTICS | zip-api-analytics | `30 0 * * *` | 2026-12-13 00:30 | Etsy API ilan performansı + WebSearch rakip + Pazar SEO önerisi (D-037) | AKTİF 2026-12-12 |

## zip-extra-2026-12-12 — tek seferlik ek üretim (2026-12-12 17:25)
Samet: "2 saat sonra ürün girişi için check et, ürün linki geldiyse drive 5 adet ürün ekle sadece bugüne özel". Drive linki gelen yeni ürün varsa 5 ürün Etsy Draft (API). Kolyeler yerel hazırlanır, kopya ID beklenir. Çalıştıktan sonra kendiliğinden kapanır. Normal günlük hedef (3–4) değişmedi.
- GÜNCELLEME 2026-12-12 16:22: Samet "8 ürün eklendi 4 şimdi 4 gece 00:00 da başlasın". zip-extra-2026-12-12 → 1. parti, 4 ürün, 16:25. Yeni: zip-extra-2026-12-13-0000 → 2. parti, 4 ürün, 13.12 00:00 (tek seferlik). İkisi de bitince kapanır; 06:12 normal koşu etkilenmez.

- 2026-12-12 23:05 — `zip-task-12-cover-audit` kuruldu: her gün 02:00 (cron `0 2 * * *`, ~02:10), Auto mod. ZIP-TASK-12 Tetik B gecelik: ≤15 aktif ilan/gece, kapak <8/10 ise ChatGPT AI kapak rank 1. Samet onayı: "Evet, başlat".

| zip-task-13-weekly | ZIP-TASK-13 Haftalık gidişat ve yönlendirme | Pazartesi 09:00 (cron 0 9 * * 1) | AÇIK, Auto | D-045, salt okuma |
| zip-task-14-gold-twins | ZIP-TASK-14 altın ikiz | 0 14 * * * | Auto | 2026-12-15 Samet: "Evet, kur" |
| zip-task-17-ads-weekly | ZIP-TASK-17 Haftalık Etsy Ads ilan kontrolü | Pazartesi 10:13 (cron 13 10 * * 1, ≈10:24) | KAPALI 2026-12-26 — Samet her pazartesi elle isteyecek ("reklamlara bak") | D-054; Claude in Chrome yalnız Ads paneli |
