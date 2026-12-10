---
name: zip-daily-report
description: PRODUCT_REGISTRY, TASK_QUEUE, APPROVAL_QUEUE ve ERROR_LOG'dan günlük operasyon raporunu üretir. "Günlük rapor", "durum ne" isteklerinde kullan.
---
# Günlük operasyon raporu (ZIP-12)
`reports/daily/YYYY-MM-DD.md` üret. Bölümler: yeni ürün sayısı · durum bazlı ürün sayıları (registry status) · bugün değişenler (history tarih filtresi) · Etsy taslak/yayın/sarı · bekleyen ürünler ve engelleri · ekip görevleri (TASK_QUEUE locked_by/assigned_to) · eksik bilgiler (OPEN_QUESTIONS AÇIK) · hatalar (ERROR_LOG AÇIK) · onay bekleyenler. Veri yoksa "VERİ YOK" yaz; tahmin yazma. Kritik konu varsa ilk satır `KIRMIZI:`.
