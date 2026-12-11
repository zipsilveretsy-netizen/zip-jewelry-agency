# Koşu düzeni (D-018 §12) — Etsy'de aynı anda tek işlem
Zamanlı sistemde aynı saatte başlayan oturumlar Etsy'de çakışmasın diye görevler **koşu paketleri** halinde, tek oturumda sırayla çalışır:

| Paket (zamanlı görev) | Saat | Sıra |
|---|---|---|
| zip-night-0000 | Her gün 00:00 | 05 mesajlar → 07 teşekkür → 03 kampanya → 08 kargo → 09 memnuniyet → 10 hediye → 04 performans + rakip → (Pazar) 06 SEO + haftalık değerlendirme → günlük öğrenme |
| zip-day-0800 | Her gün 08:00 | 05 → 07 → 08 → 09 → 10 |
| zip-day-2000 | Her gün 20:00 | 05 → 07 → 08 → 09 → 10 |
| zip-task-01-production | Her gün 06:00 | 01 |
| zip-task-02-qc | Her 30 dk, 07:00–23:30 (iş yoksa hemen çıkar) | 02 (üretim bitişi + ≥15 dk) |

Paket içindeki bir görev başarısız olursa kaydedilir, sonrakine geçilir. Etsy sayfa bütçesi paket başına ≤60.
06:00 üretim koşusu 00:00 paketi bitmeden başlarsa kilidi bekler (WAITING_LOCK) ve Etsy dışı adımlarla devam eder.
