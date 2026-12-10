# Samet'in bilgisayarında çalışma kurulumu (Claude in Chrome için)
Claude in Chrome, Samet'in kendi Chrome'unda çalışır; bulut oturumu bu tarayıcıyı göremez. Bu yüzden Etsy'ye dokunan işler (ZIP-06, ileride ZIP-08/09/10) Samet'in bilgisayarındaki Claude oturumunda yürür.

## Bir kez
1. Chrome'a Claude in Chrome eklentisini kur ve Claude hesabına bağla.
2. Claude masaüstü uygulamasını veya Claude Code'u kur.
3. Etsy'ye Chrome'da **kendin** giriş yap (şifreyi Claude girmez).
4. Ajans deposunu bilgisayara klonla (GitHub bağlandıktan sonra): `git clone <depo> ~/ZIP-JEWELRY-AGENCY`
5. Claude'u bu klasörde başlat → `CLAUDE.md` otomatik yüklenir.

## Her oturum
- `git pull` → `python3 automation/scripts/task_lock.py list` → işe başla.
- Etsy işi: `task_lock.py etsy-lock` → commit + push → işlem → `etsy-unlock` → commit + push.

## Görev bölüşümü (öneri, referans PDF'ten)
- Mac/ana oturum: Etsy canlı işleri (kilitle), ileride zamanlı görevler.
- Bulut/ekip oturumları: kaynak toplama, SEO, görsel hazırlık, kalite kontrol, araştırma (Etsy'ye dokunmaz).
