---
name: zip-qc-review
description: Bir ürün paketini K01–K31 bağımsız kalite kontrol listesine göre denetler ve KONTROL.md üretir. "Kalite kontrol yap", "QC", "kontrol et" isteklerinde kullan. Ürünü hazırlayan ajan/kişi bu skill'i aynı ürün için çalıştırmamalıdır.
---
# Bağımsız kalite kontrol (ZIP-05)
1. Registry history'den ürünü kimin hazırladığını kontrol et; sen hazırladıysan DUR, başka üyeye ata.
2. `templates/KONTROL.md` → `products/<slug>/08_QUALITY_CONTROL/KONTROL.md`.
3. Her maddeyi **kaynağa geri giderek** doğrula (dosyadaki iddiaya değil): Sheet satırı, web metni, Drive listesi, görseller yan yana.
4. Betikler: `listing_validator.py`, `price_match.py <slug>`.
5. Her madde: GEÇTİ / KALDI / UYGULANAMAZ / ONAY BEKLİYOR + kanıt (dosya yolu, satır no).
6. Kritik maddelerden biri KALDI → `REVISION_REQUIRED`, ilgili departman ve düzeltme listesi. Hepsi GEÇTİ (K30–K31 hariç) → `READY_FOR_DRAFT`.
