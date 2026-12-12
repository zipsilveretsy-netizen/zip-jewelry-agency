KIRMIZI: İki kolye taslağında da fiyatlar kopyalanan şablondan kalma (21.050,33 / 25.767,70 TL) — Y×2×kur değil. Yayından önce elle düzeltilmeli.

# ZIP-TASK-02 — Bağımsız QC · 2026-12-12 · parti 2026-12-12-0600
Departman: ZIP-05 · Koşu: 07:01 (Europe/Istanbul) · Mod: D-028 (Etsy'ye girilmedi; yerel paket + DRAFT_READBACK.json)

## Özet
| Ürün | Etsy | Puan | Sonuç | Kritik |
|---|---|---|---|---|
| Mühür Kolye (muhur-kolye) | 4638325368 (inactive) | 66 | REVISION (FAIL) | fiyat, görsel sadakat (04_web), mükerrer taslak |
| Vitruvius Kolye (vitruvius-kolye) | 4638328062 (draft) | 73 | REVISION (FAIL) | fiyat |

Kontrol edilen 2 · başarılı 0 · revizyon 2 · ortalama **69,5** · yayına hazır **0**.
Vitruvius partide WAITING_SOURCE idi; parti sonrası ZIP-00 taslağa aldığı için QC'ye dahil edildi.

## Hatalar
1. **Fiyat (kritik, ikisi):** readback fiyatı 21.050,33 / 25.767,70 TL = şablon envanteri (`operations/etsy_api/templates/necklace_inventory.json`). Beklenen (price_match.py, kur 51,207 ECB 2026-12-11):
   - Mühür: 19.745,42 / 23.796,92 TL
   - Vitruvius: 19.069,49 / 22.446,08 TL
   Sebep: kopya doldurmada inventory PUT HTTP 409 (Q-53), fiyat "Samet elle girecek" olarak bırakıldı. Readback 06:32/06:37 — sonrasında elle girildiyse QC bunu göremez (yeni readback gerekli).
2. **SKU kalıntı riski (ikisi):** inventory yazılamadığı için varyant SKU'ları kopyalanan ilandan kalmış olabilir; readback SKU okumuyor → doğrulanamadı.
3. **Mühür 04_web.jpg (kritik, sadakat):** web sitesindeki gemini AI arka yüz görseli. Gerçek arka yüz (13_real, IMG_3347) köşeli geometrik faset dokulu; AI görselde dalgalı kazıma doku, farklı çatlak izi. Design Lock → çıkarılmalı. 01 HERO AI_MOCKUP ise sadık (4 zımba, çatlak, alt çukur).
4. **Mühür mükerrer taslak (kritik):** eski varyantsız taslak 4638321370 duruyor (API 403). Samet elle silmeli.
5. Mühür kopyası kısa süre **aktif** açılmış, şimdi inactive (CHANGELOG). Vestal içeriğiyle mükerrer canlı ilan olarak kısa süre görünmüş olabilir — bilgi.
6. Vitruvius SEO: "golden ratio pendant" kaynakta yok (kaynak: "perfect proportion"); "sterling silver man" zayıf.
7. Vitruvius ölçü: Sheet 25 mm / 7 g, site 30 mm / 10 g → Sheet kullanıldı; firma teyidi önerilir. Mühür: site ~7 g, Sheet 9 g.
8. Kayıt: Vitruvius registry status hâlâ WAITING_SOURCE; A-009 eski taslak id'sini (4638321370) gösteriyor — güncel Mühür taslağı 4638325368.

## Geçenler
Başlık ≤15 kelime/≤140 karakter, 13 etiket ≤20 karakter, açıklama şablonu, materyal dili (Micro Gold Plated; gerçek altın yalnız "on request"), attribute D-034 uyumu, bölüm 61559495, 20 varyant yapısı, gerçek foto + gerçek video, görsel sırası, Vitruvius'ta AI görsel yok.

## Düzeltme önerileri (TASK_QUEUE T-0006)
1. Samet (Etsy editörü, elle): 4 fiyat alanı + SKU kontrolü (yukarıdaki değerler).
2. Samet: 4638321370 taslağını sil.
3. ZIP-03 + Samet: Mühür 04_web.jpg'yi taslaktan kaldır (arka yüzü 13_real zaten gösteriyor).
4. ZIP-06: `etsy_draft.py --readback` yeniden → ZIP-TASK-02 tekrar QC.

## Yayına hazır
Yok. APPROVAL_QUEUE'ya yayın satırı eklenmedi.

## Tekrar eden hata
Şablon kopyasından kalıntı (dün attribute, bugün fiyat/SKU) — LESSONS_LEARNED + IB-008.
