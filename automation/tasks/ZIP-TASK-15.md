# ZIP-TASK-15 — Günlük SEO yenileme (her gün 11:00, günde 10 ilan)
Sorumlu: ZIP-04 (SEO). Karar: D-052. Araç: `automation/scripts/seo_refresh.py` (yalnız resmi Etsy API).

## Kapsam
- Aktif ilanlarda **yalnız başlık ve 13 etiket**. Açıklama, fiyat, varyant, görsel, bölüm, video DEĞİŞMEZ.
- Günde en çok **10 ilan**; ilanlar arası 60–120 sn (betik bekler). Etsy'ye Chrome ile girilmez.
- Sıra betikte: ≥14 gün yaşlı, satış almamış, en çok görüntülenen 15 dışında, en az görüntülenenden başlar; 30 gün içinde aynı ilan ikinci kez değişmez.

## Akış
1. `_COMMON.md` başlangıcı; `logs/runs/ZIP-TASK-15.jsonl` RUNNING.
2. `PYTHONUTF8=1 python automation/scripts/seo_refresh.py pick 10 > <scratch>/seo_pick.json`
3. Her ilan için yeni başlık/etiket önerisi yaz → `<scratch>/seo_plan.json` (`[{"listing_id","title"?,"tags":[13],"reason"}]`):
   - Ürünün gerçeğine uymayan kelime yok (Design Lock + uydurma yok). Materyal yalnız "925 Sterling Silver" / "Micro Gold Plated" / "Gold Plated"; 24K yalnız D-035 kapsamında.
   - **Yıl boyu geçerli** alıcı niyeti öncelikli: `gift for him`, `mens ring`, `gift for boyfriend`, `anniversary gift`, `birthday gift men`, `fathers day gift`, `groomsmen gift` vb. — yalnız ürüne uyuyorsa. Sezonluk (Valentine/Christmas) en çok 1 etiket ve yalnız sezon içinde (Valentine: 2 Ocak–14 Şubat).
   - Mevcut güçlü/özgül etiketler korunur (ürün adı, sembol, tema); zayıf/tekrarlayan/kesik (20 karakterde kesilmiş) etiketler değiştirilir. Bir ilanda en çok 5 etiket değişir.
   - Başlık yalnız gerekiyorsa değişir: ilk 40 karakter ürünün ne olduğunu söyler; ≤15 kelime, ≤140 karakter; mevcut ana ifade korunur.
   - Etiket ≤20 karakter, tam 13, mükerrer yok; harf/rakam/boşluk/'/&/- dışı karakter yok.
4. `PYTHONUTF8=1 python automation/scripts/seo_refresh.py apply <scratch>/seo_plan.json` — doğrulama hatası/geri okuma uyuşmazlığı → DUR, raporla. Yedekler `reports/seo/backup/<id>_<tarih>.json`, log `operations/seo/SEO_REFRESH_LOG.jsonl`.
5. Rapor `reports/daily/<tarih>/ZIP-TASK-15.md`: ilan, eski → yeni (değişen etiketler), gerekçe. Commit + push.

## Ölçüm ve geri alma
- 14 ve 30 gün sonra ZIP-API-ANALYTICS görüntülenme farkını karşılaştırır. Bir ilanda görüntülenme belirgin düşerse `seo_refresh.py rollback <ID>`.
- 429 / API hatası → DUR, `KIRMIZI:`; tekrar deneme yok.
