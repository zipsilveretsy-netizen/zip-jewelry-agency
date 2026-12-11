# ERROR_LOG
Şablon: `### E-XXX — tarih — departman` · Ne oldu · Etki · Kök neden · Düzeltme · Önleyici kontrol · Durum

### E-001 — 2026-12-10 — ZIP-00 (kurulum)
- Ne oldu: Etsy resmi politika sayfalarına erişilemedi (ağ izni yok).
- Etki: ETSY_POLICY.md "DOĞRULANMADI" durumunda; K15 pilotta ONAY BEKLİYOR kalır.
- Önleyici kontrol: Politika kuralı uygulanmadan önce kaynak durumunun `DOĞRULANDI` olması şartı.
- Durum: KAPANDI (2026-12-10 — help.etsy.com resmî makaleleri okundu, ETSY_POLICY DOĞRULANDI)

## 2026-12-11 — Eski Y değeriyle fiyat (ZIP-07)
price_match.py fiyatı PRODUCT_REGISTRY'deki price_suggested_usd'den aldı (205,99); Sheet'in güncel Y'si 205,98. 4 canlı ilanda gümüş fiyatı +1,02 TL. Önlem: fiyat girmeden hemen önce sheet_scan --download ile taze Y okunacak ve price_match bu snapshot'ı kullanacak (IMPROVEMENT_BACKLOG). Düzeltme A-004.
