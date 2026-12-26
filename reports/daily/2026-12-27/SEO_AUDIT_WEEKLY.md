# SEO_AUDIT_WEEKLY — 2026-12-27 (Pazar, ZIP-TASK-06 API kısmı)
Kaynak: operations/analytics/listings_2026-12-27.json (195 aktif ilan). Canlı değişiklik YAPILMADI.

## D sınıfı — teknik hatalar
- Başlık ≤140: 195/195 ✅ · 13 etiket: 195/195 ✅ · etiket ≤20: ✅ · mükerrer etiket yok ✅ · bölümsüz ilan yok ✅
- **Başlık >15 kelime: 73 ilan** (20.12'de 49); 69'u "Gold Plated" ile başlıyor. Şablon sorusu hâlâ açık: 15 kelime sınırı altın sürümlerde de geçerli mi?
- **Yeni: kesik etiket `gift for hi`** — 4626288576 Compass Rose Ring (20 karakter sınırına takılmadan kesilmiş) → A-080.
- 20 karakterde kesik etiket: 20.12'deki 7 ilan aynen duruyor (A-048, A-051). Diğer 20 karakterlik etiketler tam kelime (ör. `sterling silver ring`) — sorun değil.
- **Başlıkta HTML varlığı `&#39;`: 4 ilan** (20.12'de 2): 4638569443, 4642481974 (Explorer's Seal), **yeni** 4644442437, 4644696869 (Knight's Oath). Etsy sayfasında `'` düzgün görünüyor mu, Samet kontrol etmeli.
- Mükerrer başlık: 4637866971 = 4638268055 (Dragon Ring), 4638325368 = 4639546616 (Seal Necklace) → A-052 BEKLİYOR.
- Başlıkta taş adı: 4647060709 "Cubic Zirconia" → A-071 BEKLİYOR. **Sadakat: 4649008715 "Three Black Stones" (gerçek ürün 2 taş) → A-079 (3)**.

## C sınıfı — ≥30 günlük ilanlar (23) içinde görüntülenmesi düşük olanlar
| Onay | İlan | Görüntülenme/Favori | Tek değişken |
|---|---|---|---|
| A-081 | 4626238148 Creation of Adam Ring | 4 / 0 | etiket `oxidized silver` → `sistine chapel ring` |
| A-082 | 4620145290 Japanese Happiness Kanji Ring | 11 / 0 | etiket `happiness gift` → `mens kanji ring` |
| A-083 | 4623297799 Gothic Knight Ring | 16 / 0 | etiket `sterling silver ring` → `knight ring for men` |
Önceki haftalardaki A-014/015/016 ve A-048/049/050 hâlâ BEKLİYOR (etiketler değişmemiş). Bu hafta 3 öneri + 1 teknik düzeltme eklendi (sınır 5).
Not: ZIP-TASK-15 (D-052 günlük SEO yenilemesi) için çalışma kaydı yok (`logs/runs/ZIP-TASK-15.jsonl` bulunmuyor) → hiç çalışmamış görünüyor.
Yedekler: reports/seo/backup/<id>_2026-12-27.md
