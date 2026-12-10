---
name: zip-dev-note
description: Samet'in yeni geliştirme notunu, kararını veya kural değişikliğini sisteme işler (departman tespiti, çelişki kontrolü, plan, uygulama, DECISIONS/CHANGELOG güncellemesi). "Yeni karar", "şunu değiştir", "kural ekle", "geliştirme notu" mesajlarında kullan.
---
# Geliştirme notu işleme (ZIP-00)
1. Notu Samet'in ifadesiyle `DEVELOPMENT_NOTES.md`'ye ALINDI olarak ekle.
2. İlgili departman(lar)ı belirle.
3. `memory/DECISIONS.md` ve `CLAUDE.md` ile çelişki kontrolü yap; çelişki varsa açıkça göster.
4. Etkilenen dosyaları listele, kısa plan sun.
5. Net onay varsa uygula; belirsizse sor (tahmin etme).
6. Onaylı kararı tarihli D-xxx olarak ekle; eski kararı `GEÇERSİZ (yerine D-xxx)` yap, silme.
7. `memory/CHANGELOG.md`, gerekirse `AGENCY_STATUS.md` ve `OPEN_QUESTIONS.md` güncelle (cevaplanan soruyu CEVAPLANDI → D-xxx).
8. Gerekirse test et (betik çalıştır), CLAUDE.md §8 formatında raporla.
