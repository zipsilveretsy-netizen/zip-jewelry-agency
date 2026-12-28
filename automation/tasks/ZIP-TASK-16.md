# ZIP-TASK-16 — Mevcut ilanlara 10 dil çevirisi (günlük, D-053)
Sorumlu: ZIP-04 (SEO/ilan metni) · Onay: Samet 2026-12-25 ("tüm ürünleri de güncellemeye başla", "bot algılamasın normal insan eklermiş gibi yap").
Diller: nl, fr, de, it, ja, pl, pt, ru, es, sv. Kanal: YALNIZ resmi API `listings/{id}/translations/{lang}` (İngilizce metin, fiyat, varyant, görsel DEĞİŞMEZ).

## Akış (her koşu)
1. `git pull`. ETSY_LIVE_LOCK kontrol (başkasında ise bekle/atla); kilit gerekmez çünkü canlı İngilizce ilan değişmiyor — yine de TASK-01 ile aynı anda koşma.
2. **Önce yenileme (2026-12-28):** `operations/solid_gold/TRANSLATE_PENDING.json` doluysa, bu koşunun 15 ilanlık bütçesinin ilk 10 tanesi oradan: `plan <id>` → eksik paragraf/başlık çevir → `push <id> --dry` → `push <id> --force` → listeden çıkar (güvenli yazım). Kalan bütçe normal sıraya.
2b. `python automation/scripts/listing_translate.py next 15` → sıradaki 15 ilan; önce Etsy aktif listesini API ile yenile, all_active.json'da olmayan YENİ aktif ilanlar önce gelir (öncelik: favori×20 + görüntülenme). `operations/translations/src/all_active.json` 7 günden eskiyse yeniden çek.
3. Her ilan için: `plan <id>` → `work/<id>.todo.json`'daki eksik paragrafları, başlığı ve etiketleri 10 dile çevir → `work/<id>.json` → `push <id> --dry` → `push <id>`.
4. Kayıt: `operations/translations/STATUS.json` (araç yazar), `logs/runs/ZIP-TASK-16.jsonl`, CHANGELOG satırı. commit + push.

## Kurallar
- **İnsan hızı:** günde en çok 15 ilan (Samet 2026-12-26); diller arası rastgele 20–60 sn (araç), ilanlar arası ≥2 dk; toplu/paralel istek yok. 429 → dur, KIRMIZI.
- **Çeviri kalitesi:** yerel dilde doğal, ürün sadakatine uygun. Etiketler o dilde gerçekten aranan ifadeler (≤20 karakter, 13 adet, tekrar yok, `,` `&` yok). Başlık ≤140.
- **Materyal:** "Micro Gold Plated" her dilde kaplama olarak çevrilir (Mikro-vergoldet, micro-plaqué or, micro baño de oro, micro placcato oro, micro-verguld, micro banhado a ouro, mikropozłacane, mikroförgylld, микропозолота, マイクロゴールドメッキ); gerçek altın yalnız "on request" paragrafında.
- Ölçü/ağırlık/teslim İngilizce metindekinin aynısı; ondalık ayırıcı dile göre (ja: nokta, diğerleri virgül).
- Ortak paragraflar TM'den gelir (`operations/translations/tm/<lang>.json`); TM girdisini değiştirmek tüm ilanları etkiler → yalnız hata düzeltmesi için.
- Satan ilanların İngilizce metni yeniden yazılmaz (ETSY_SPEED_RULES 12); çeviri eklemek serbest.
- İngilizce açıklamada `[X]` gibi yer tutucu varsa ilanı çevirme, raporla (Samet 2026-12-26: yer tutucular kaldırılır; 8 ilan temizlendi).
