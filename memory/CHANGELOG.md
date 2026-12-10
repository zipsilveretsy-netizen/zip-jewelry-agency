# CHANGELOG
## 2026-12-10 — V1.0 kurulum
- Ajans klasör yapısı, CLAUDE.md, 13 departman ajanı, skill'ler, politikalar, hafıza dosyaları, ürün kaydı ve görev kuyruğu oluşturuldu.
- `automation/scripts/sheet_scan.py` (salt okuma tarayıcı), `task_lock.py`, `listing_validator.py`, `price_match.py` eklendi.
- Pilot ürün klasörü: `products/valkyrie-yuzuk/` (kaynak verisi toplandı, görsel/SEO bekliyor).
- Ortam: zipjewelrydesign.com, docs.google.com, drive.google.com, doc-00-1k-sheets.googleusercontent.com ağ izinlerine eklendi (salt okuma amaçlı).

## 2026-12-10 — Samet kararları + referans PDF
- D-003 fiyat = Y×2 (yuvarlama yok): price_match.py yeniden yazıldı, registry'ye `price_etsy_usd` eklendi, Valkyrie 411.98 / 504.28.
- D-004 Etsy erişimi Claude in Chrome; D-005 GitHub; D-006 referans PDF kuralları.
- Yeni: policies/ETSY_SPEED_RULES.md, research/REFERENCE_PLUSHNESTCRAFT.md, operations/MAC_SETUP.md, logs/ETSY_OPS_LOG.md.
- task_lock.py: 2 saatlik kilit + bayat kilit devralma kaydı + güvenli JSON yazma.
- Referans PDF `brand/reference/` altına arşivlendi.
