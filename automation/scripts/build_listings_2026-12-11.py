#!/usr/bin/env python3
"""ZIP-04 — 2026-12-11 deneme üretimi (5 ürün) ilan içerikleri → products/<slug>/05_CHATGPT_LISTING/listing.json + listing.md
Kaynaklar: 00_SOURCE/website_original_tr.md (hikâye), 04_PRODUCT_DATA/product.json (ölçüler = YALNIZ Sheet), web görselleri (tasarım detayları).
Kolye RETURNS bölümü: Q-28a (uyarlama Samet onayı ister) → kopyalanan canlı kolye ilanının metni Etsy'de birebir korunur; burada yer tutucu.
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]

FINISH = ("CHOOSE YOUR FINISH\n"
          "• 925 Sterling Silver — {silver}\n"
          "• Micro Gold Plated — micro gold plating over 925 sterling silver.")
SOLID = ("SOLID GOLD ON REQUEST\n"
         "This design can be crafted in solid gold on request. Send us a message for a personal quote.")
PROD = ("PRODUCTION & SHIPPING\n"
        "Each piece is made to order. Production usually takes 1–3 business days. Express shipping is estimated at "
        "3–5 business days. Delivery times are estimates, not guarantees.")
RING_SIZE = ("RING SIZE GUIDE\n"
             "Choose your size from the ring size menu (US sizes, in quarter steps). If you know your Turkish (TR) size, "
             "approximate US equivalents are: TR 9 = US 4.75 · TR 12 = US 6 · TR 17 = US 8 · TR 22 = US 10 · TR 27 = US 12 · "
             "TR 32 = US 14 · TR 36 = US 15.5. Approximate conversions — confirm your fit before ordering, or message us if you are unsure.")
CHAIN = ("CHAIN LENGTH & STYLE\n"
         "Available chain lengths: 40 cm (15.7 in) · 45 cm (17.7 in) · 50 cm (19.7 in) · 55 cm (21.7 in) · 60 cm (23.6 in). "
         "Pendant position varies with neck size and body shape.\n"
         "Choose your chain: DOC Cable Chain (classic rounded links) or Wheat Chain (a refined woven, foxtail-style chain).")
RETURNS_RING = ("RETURNS & CANCELLATIONS\n"
                "Each Zip Jewelry ring is prepared to order according to the selected specifications.\n\n"
                "We do not generally accept order cancellations or returns for a change of mind or an incorrectly selected ring size, where permitted by applicable law.\n\n"
                "If your order arrives with a manufacturing defect, you receive an incorrect item, or we produce a size different from the size ordered, please contact us through Etsy Messages.\n\n"
                "We will review the issue and work toward an appropriate resolution.\n\n"
                "These conditions do not limit any rights available under applicable consumer protection laws or Etsy's applicable buyer protection policies.\n\n"
                "We encourage all customers to confirm their ring size before ordering.")
RETURNS_NECK = "RETURNS & CANCELLATIONS\n[[KEEP_FROM_COPIED_LIVE_NECKLACE]]"
CARE = ("CARE INSTRUCTIONS\n"
        "Avoid direct contact with perfumes and chemicals. Remove before swimming or showering. Clean gently with a soft cloth. Store in a dry place.")
ABOUT = ("ABOUT ZIP JEWELRY\n"
         "Founded in 2024, Zip Jewelry creates jewelry inspired by history, mythology, art and symbolism, handcrafted in our workshop in Balat, Istanbul.")

P = {
 "valkyrie-yuzuk": dict(ring=True, section="Mythology Rings", template="4612280896",
  title="Valkyrie Ring, 925 Sterling Silver Norse Warrior Signet Ring, Viking Mythology Jewelry, Gift for Him",
  tags=["valkyrie ring","norse warrior ring","viking ring","valkyrie jewelry","norse mythology","viking jewelry",
        "celtic knot ring","mens signet ring","oxidized silver ring","sterling silver ring","statement ring",
        "viking gift for him","warrior goddess"],
  intro="The Valkyrie Ring brings a Norse warrior maiden to life in 925 sterling silver. Her winged helmet, spear and wing are sculpted in deep relief with an oxidized antique finish, handcrafted to order in our Balat workshop in Istanbul.",
  story="This is not just a ring — it is a symbol of making your own choices. In Norse legend, the Valkyries do more than fight on the battlefield: they decide who stays and who falls. This design was made for those who do not leave their fate to others. Not to follow, but to decide. Fate is not written — it is chosen.",
  details=["Width: 12 mm","Weight: approx. 12 g",
           "Design details: Valkyrie portrait with winged helmet and headband, spear, feathered wing and bird head on the face; Celtic knot work on both sides of the shank",
           "Surface: oxidized antique finish"],
  silver="oxidized antique finish that highlights the relief details.",
  attrs={"Primary color":"Silver","Material":"Sterling silver (Micro Gold Plated as variant)","Gemstone":"None","Recipient":"Men (şablondan)"}),
 "saintmark-aslani-yuzugu": dict(ring=True, section="Religious Rings", template="4612280896",
  title="Saint Mark Lion Ring, 925 Sterling Silver Winged Lion Signet, Christian Evangelist Jewelry for Men",
  tags=["saint mark ring","winged lion ring","lion of st mark","evangelist ring","christian ring","catholic jewelry",
        "religious ring","lion signet ring","mens signet ring","oxidized silver ring","sterling silver ring",
        "catholic gift men","pax tibi marce"],
  intro="The Saint Mark Lion Ring carries one of the strongest symbols of Christian iconography in 925 sterling silver: the winged lion of Saint Mark, framed by a cross and ornate side engravings, handcrafted to order in our Balat workshop in Istanbul.",
  story="In Christian iconography, the winged lion represents Mark, the author of the Gospel of Mark. It symbolizes strength that protects the weak and carries the divine message. The lion often holds the inscription “PAX TIBI MARCE EVANGELISTA MEUS” — “Peace to you, Mark, my Evangelist.” A meaningful piece for the faithful and for those who appreciate refined detail.",
  details=["Width: 18 mm","Weight: approx. 18 g",
           "Design details: winged lion of Saint Mark holding an open book inscribed “PAX TIBI MARCE EVANGELISTA MEUS”, “ST. MARK” banner above, cross-shaped frame and scrolled floral side ornaments",
           "Surface: oxidized antique finish"],
  silver="oxidized antique finish that highlights the lion and the inscription.",
  attrs={"Primary color":"Silver","Material":"Sterling silver (Micro Gold Plated as variant)","Gemstone":"None","Recipient":"Men (şablondan)"}),
 "ejderhasi-gumus-yuzuk": dict(ring=True, section="Mythology Rings", template="4612280896",
  title="Dragon Ring, 925 Sterling Silver Japanese Ryu Dragon Band, Red Stone Mythology Ring for Men",
  tags=["dragon ring","japanese dragon ring","ryu dragon","dragon band ring","red stone ring","mythology ring",
        "asian dragon ring","mens dragon ring","oxidized silver ring","sterling silver ring","wide band ring",
        "dragon jewelry","gift for him"],
  intro="The Dragon Ring wraps a Japanese Ryū dragon around a wide band of oxidized 925 sterling silver, its coiled body set around a red zircon stone. Handcrafted to order in our Balat workshop in Istanbul.",
  story="Inspired by Japanese mythology, Ryū (龍) — one of its most powerful beings — is a symbol of wisdom, protection and boundless strength. On this ring the dragon's coiling body comes to life around the central stone; every scale, every curve and every detail carries the mystical aesthetic and warrior spirit of the East.",
  details=["Width: 10 mm","Weight: approx. 11 g",
           "Design details: dragon head and scaled body wrapping the band, flowing whiskers, a red zircon stone set beside the head",
           "Surface: oxidized antique finish"],
  silver="oxidized finish that deepens the scales and the dragon's features.",
  attrs={"Primary color":"Silver","Secondary color":"Red (taş — fotoğrafta açık)","Material":"Sterling silver (Micro Gold Plated as variant)","Gemstone":"BOŞ — 'zirkon' web kaynağı; tür (zircon / cubic zirconia) firma teyidi bekliyor","Recipient":"Men (şablondan)"}),
 "mucizevi-madalyon": dict(ring=False, section="Religious Necklaces", template="4620815387",
  title="Miraculous Medal Necklace, 925 Sterling Silver Virgin Mary Pendant, Catholic Jewelry, Religious Gift",
  tags=["miraculous medal","virgin mary pendant","catholic necklace","religious necklace","mary medal necklace",
        "catholic jewelry","christian pendant","miraculous necklace","oval medal pendant","sterling medal",
        "faith necklace","catholic gift","confirmation gift"],
  intro="This oval pendant reinterprets the Miraculous Medal, one of the most powerful symbols of Catholic tradition, in 925 sterling silver. Finely detailed on both sides, it is both a graceful accessory and a quiet expression of faith — handcrafted to order in our Balat workshop in Istanbul.",
  story="The Miraculous Medal is inspired by the visions of St. Catherine Labouré in 1830 and symbolizes the protective presence of the Virgin Mary. On the back, the twelve stars represent the apostles, the central “M” stands for Mary, and the cross above symbolizes Christ.",
  details=["Height: 30 mm","Weight: approx. 12 g",
           "Design details: front — the Virgin Mary with rays of light, surrounded by the inscription “O Mary conceived without sin, pray for us who have recourse to thee”; back — the “M” with a cross, twelve stars and two hearts",
           "Surface: oxidized antique finish"],
  silver="oxidized finish that brings out the inscription and the figure.",
  attrs={"Primary color":"Silver","Material":"Sterling silver (Micro Gold Plated as variant)","Gemstone":"None","Recipient":"şablondan (Men) — Unisex önerilir, Samet"}),
 "ortulu-vestal-kolye": dict(ring=False, section="Mythology Necklaces", template="4620815387",
  title="Veiled Vestal Necklace, 925 Sterling Silver Veiled Lady Pendant, Ancient Sculpture Inspired Jewelry for Her",
  tags=["veiled lady necklace","veiled woman pendant","vestal necklace","veiled bust pendant","sculpture necklace",
        "art pendant","mystical necklace","statement pendant","oxidized silver","sterling pendant","gift for her",
        "woman bust necklace","ancient art jewelry"],
  intro="The Veiled Vestal Necklace portrays a mystical figure whose face is hidden behind delicate veils, sculpted in 925 sterling silver with a draped effect. Elegant yet powerful, it is handcrafted to order in our Balat workshop in Istanbul.",
  story="A design that holds meaning in every line. Drawing inspiration from the enigmatic veiled sculptures and artworks of ancient times, this piece is the meeting point of art and design — a veiled figure brought to life with a draped effect, a narrative that reveals the unseen. Not just a necklace, but a piece that captures a state of mind.",
  details=["Width: 21 mm","Height: 25 mm","Weight: approx. 11 g",
           "Design details: veiled female bust with a floral crown, flowing draped veil, decorated bail",
           "Surface: oxidized antique finish"],
  silver="oxidized finish that deepens the folds of the veil.",
  attrs={"Primary color":"Silver","Material":"Sterling silver (Micro Gold Plated as variant)","Gemstone":"None","Recipient":"Women (şablon Men → değiştirilecek)"}),
}

def build(slug, c):
    det = "DETAILS\n• Material: 925 Sterling Silver\n• Finish options: 925 Sterling Silver / Micro Gold Plated\n" + \
          "\n".join("• " + x for x in c["details"]) + "\n• Handmade to order in our Balat workshop, Istanbul"
    parts = [c["intro"], "THE STORY\n" + c["story"], det, FINISH.format(silver=c["silver"]), SOLID, PROD,
             RING_SIZE if c["ring"] else CHAIN, RETURNS_RING if c["ring"] else RETURNS_NECK, CARE, ABOUT]
    return "\n\n".join(parts)

if __name__ == "__main__":
    for slug, c in P.items():
        d = ROOT / "products" / slug / "05_CHATGPT_LISTING"; d.mkdir(parents=True, exist_ok=True)
        out = {"title": c["title"], "tags": c["tags"], "attributes": c["attrs"], "description": build(slug, c),
               "section": c["section"], "etsy_copy_template": c["template"], "is_ring": c["ring"],
               "sources": {"story": "00_SOURCE/website_original_tr.md (TR/EN site metni)",
                           "measures": "04_PRODUCT_DATA/product.json (Sheet) — site ölçüleri kullanılmadı",
                           "design_details": "01_WEBSITE_IMAGES görsel inceleme 2026-12-11"}}
        (d / "listing.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (d / "listing.md").write_text(f"# {c['title']}\n\nTAGS: {', '.join(c['tags'])}\n\nSECTION: {c['section']}\n\n{out['description']}\n", encoding="utf-8")
        print(slug, len(c["title"]), len(c["title"].split()))
