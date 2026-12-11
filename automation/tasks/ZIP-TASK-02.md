# ZIP-TASK-02 — Independent Daily Product QC
Sorumlu: ZIP-05 (`.claude/agents/zip-05-quality-control.md`, skill `zip-qc-review`). Hazırlayan ajan/oturum QC yapamaz.
Tetikleme: zamanlı görev `zip-task-02-qc` her 30 dk (07:00–23:30) kontrol eder; `logs/runs/ZIP-TASK-01.jsonl`'de bugünün `production_end`'i var, `now ≥ production_end+15dk` ve o partinin QC'si yoksa çalışır; yoksa "yapılacak QC yok" deyip dosya değiştirmeden biter.

## Kontrol (D-028: QC Etsy'ye GİRMEZ — yerel ürün paketi + TASK-01'in `08_QUALITY_CONTROL/DRAFT_READBACK.json` kaydı üzerinden; readback yoksa 'taslak kaydı doğrulanamadı' = REVISION)
Doğru ürün · mükerrer değil · gerçek görseller · AI_MOCKUP sadakati (geometri, gravür, sembol, taş) · görsel sırası · gerçek video · ürün adı · başlık ≤15 kelime ve ≤140 karakter · tam 13 tag, her biri ≤20 karakter, ilgili · açıklama şablonu (`templates/LISTING_PROMPT.md`) · ölçü/ağırlık/materyal Sheet ile aynı · attributes (gerçek altın beyanı YOK — A-002 dersi) · section · gümüş ve mikro altın fiyatı = Y×2 · varyant kilidi · önceki üründen kalıntı · taslak gerçekten kayıtlı · Etsy politikası.

## Puan (100)
Görsel/sadakat 30 · SEO/içerik 25 · teknik 15 · fiyat/varyant 20 · taslak/politika 10. ≥90 ve kritik hata yok → `READY_FOR_APPROVAL` (APPROVAL_QUEUE'ya yayın onayı satırı). <90 → `REVISION` (TASK_QUEUE). Kritik (sadakat, fiyat, varyant, politika) → puandan bağımsız FAIL.

## Rapor: reports/daily/<tarih>/ZIP-TASK-02.md + memory/DAILY_QUALITY_CONTROL.md özeti
Kontrol edilen · başarılı · revizyon · ortalama · ürün puanları · hatalar · düzeltme önerileri · yayına hazır · Samet kararı bekleyen · tekrar eden hatalar → `memory/LESSONS_LEARNED.md` + önleyici kontrol önerisi `IMPROVEMENT_BACKLOG.md`.

Not (D-021): ≥90 ve kritik hata yok → APPROVAL_QUEUE'ya "YAYINA HAZIR — Samet elle yayınlar" satırı + günlük raporda Draft bağlantısı. QC hiçbir zaman Publish'e basmaz.
