# ZIP-TASK-18 — Som altın varyantı (14K / 18K / 24K), günde 20 yüzük (D-055)
Sorumlu: ZIP-06 (Etsy operasyon) + ZIP-07 (fiyat) + ZIP-04 (çeviri). Onay: Samet 2026-12-27 ("evet onaylıyorum").
Kanal: YALNIZ resmi Etsy API (`automation/scripts/solid_gold.py`). Chrome ile Etsy'ye girilmez (D-028).

## Fiyat (değiştirmek Samet kararı gerektirir)
Fiyat (TL) = gümüş ağırlık × yoğunluk × gram fiyatı × 1,30 ÷ 0,50 ÷ 0,85, tam TL.
- yoğunluk: 14K 1,26 · 18K 1,50 · 24K 1,86 — gram: 24K 8.000 TL (Samet), 18K 6.000, 14K 4.680.
- Ağırlık ilan açıklamasındaki "Weight: approx. N g" satırından (Sheet değeri). Yoksa ilan ATLANIR, raporlanır — ağırlık uydurulmaz.
- Her koşuda piyasa gram altın (24K) fiyatına WebSearch ile bak; 8.000 TL'yi geçtiyse raporun ilk satırı `KIRMIZI:` ve o gün yeni ilan EKLEME (yeniden hesap Samet kararı).

## Akış (her koşu)
1. `git pull`. ETSY_LIVE_LOCK boşsa al (`task_lock.py etsy-lock --owner ZIP-TASK-18 --reason "som altın"`), commit + push (push olmadan kilit senin değil). Doluysa bekleme, atla ve raporla. TASK-01 / TASK-14 / TASK-16 koşarken başlama.
2. `python solid_gold.py queue` (kuyruğu tazeler; ürün başına 1 ilan: aktif Gold Plated ikizi varsa o, yoksa gümüş ilan; en çok görüntülenen önce).
3. `python solid_gold.py next 20` → her ilan için:
   - `python solid_gold.py apply <id> --dry` → ağırlık, ürün sayısı (45 ölçü × 5 = 225), fiyatlar mantıklı mı bak.
   - `python solid_gold.py apply <id>` → varyant + açıklama bloğu ("SOLID GOLD OPTIONS"; eski "SOLID GOLD ON REQUEST" ve "Would you like … custom quotation" bölümü kaldırılır). Araç geri okur: eski gümüş/kaplama fiyatları aynı, 3 yeni fiyat doğru, ürün sayısı doğru. Hata → STATUS.json `skip`, raporla, sonrakine geç.
   - Satış almış ilanın İngilizce metnine dokunulmaz (araç otomatik; yalnız varyant eklenir).
   - İlanlar arası ≥2 dk bekle; 429 / CAPTCHA / unusual activity → DUR, KIRMIZI.
4. Çeviri: ilan `operations/translations/STATUS.json` → `done` içindeyse ve metin güncellendiyse, o gün en çok 5 ilan için `listing_translate.py plan <id>` → eksik paragraf 0 ise `push <id> --force` (diller arası araç bekler; --force ŞART: STATUS "done" olan ilanı araç aksi halde sessizce atlar — 2026-12-28 hatası). Yeni başlık varyantı (ör. "✦ SOLID GOLD OPTIONS") TM'de yoksa 10 dile çevir, TM'ye ekle (`operations/translations/tm/<lang>.json`, .bak → .tmp → taşı). Kalan ilanlar `operations/solid_gold/TRANSLATE_PENDING.json` listesine yazılır; sonraki koşular önce bunları bitirir. ZIP-TASK-16 ile aynı anda koşma.
5. Kilidi bırak (`etsy-unlock --owner ZIP-TASK-18`), `logs/runs/ZIP-TASK-18.jsonl` satırı, `reports/daily/<tarih>/ZIP-TASK-18.md`, CHANGELOG satırı, commit + push.

## Kapsam dışı (ayrı karar gelene kadar)
Kolyeler (3 varyasyon → API fiyat yazamaz; zincir altın ağırlığı bilinmiyor), bileklikler, taslak ilanlar. Kuyruk bitince raporda "Yüzük kuyruğu tamamlandı" yaz.

## Rapor (kısa, Türkçe)
Bugün eklenen ilan sayısı ve ID'leri · atlananlar ve nedeni · gram altın kontrolü · çeviri durumu · kalan kuyruk · `Senden bekleyen:`
