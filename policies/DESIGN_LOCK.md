# DESIGN_LOCK — Değiştirilemez ürün sadakati kuralı
Kaynak: brand/prompts/ZIP-03_VISUAL_MASTER_PROMPT_V1.0.md §4–5 (D-007). Geçerli: bütün departmanlar.

**Müşterinin Etsy görselinde gördüğü ürün = teslim alacağı fiziksel ürün.** Estetik ile doğruluk çatışırsa **doğruluk** kazanır.

## Korunacaklar
Geometri · genel form · dış hatlar · bant kalınlığı · genişlik/yükseklik · oranlar · kabartmalar · gravürler · figürler · semboller · yazılar · taş sayısı/yeri/rengi · metal dokusu · oksitli/karartılmış alanlar · yüzey işçiliği · mevcut damgalar · iç yüzey · gerçek yan profil.

## KESİNLİKLE YASAK
YZ ile yeniden tasarım · gravürü yeniden çizmek · görünmeyen yüzeyi hayal etmek · yazı değiştirmek · olmayan 925 damgası · yeni taş/sembol · kalınlık/boyut değiştirmek · oksiti silmek · gümüşü plastik/krom göstermek · gerçekte olmayan altın kaplama özelliği · estetik amaçlı şekil değişikliği · ürünün eksik kısmını YZ ile tamamlamak · gerçek fotoğrafta olmayan yeni kamera açısı üretmek · YZ ile detay uydurarak çözünürlük artırmak · okunamayan yazıyı YZ ile tamamlamak.

## Piksel koruma (V3 yöntemi)
1. Orijinal foto değişmeden arşiv (`chmod 444`, sha256).
2. Dekupe → şeffaf PNG (ince boşluklar ve dış hatlar korunarak; elle kontrol).
3. ChatGPT **yalnız ürünsüz boş sahne** üretir.
4. Kompozit deterministik (Python/Pillow): `automation/scripts/visual/composite.py`. Ürün yalnız **ölçeklenir** (Lanczos, ≤1,5×) ve konumlanır; **perspektif bozma/deformasyon yok** — sahne ürüne uydurulur.
5. Temas gölgesi ayrı katman.
6. Revizyonda her zaman **orijinal fotoğrafa** dönülür; hatalı görsel tekrar YZ'den geçirilmez.
