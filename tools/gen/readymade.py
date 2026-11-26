from common import R
RM = 'Ready-made GF (frozen)'
PKG = "Package directions win: if the box gives air fryer times, use those. Products change, so check the gluten-free label every time you buy."
WARN_FL = "Buy the box that says Gluten Free. Flamingo also sells regular nuggets (like the Fantasy shapes) that contain oat and may contain wheat."

PRODUCTS = [
 # key, name, amount for 1, button,temp,mins, mid, note
 ('flnug', "Flamingo Gluten-Free Chicken Nuggets", "6 frozen nuggets", 'Air Fry', 400, 10, "shake the basket", WARN_FL),
 ('flstrip', "Flamingo Gluten-Free Chicken Strips", "3 frozen strips", 'Air Fry', 400, 12, "flip the strips", WARN_FL),
 ('flburger', "Flamingo Gluten-Free Chicken Burger", "1 frozen chicken burger patty + 1 GF bun", 'Air Fry', 380, 13, "flip the patty", WARN_FL),
 ('flbbq', "Flamingo Gluten-Free BBQ Chicken Wings", "½ box frozen wings (about 275 g)", 'Air Fry', 390, 20, "shake the basket", "Check the thickest wing reaches 165°F (74°C). The Buffalo flavour is spicy; the BBQ one is mild."),
 ('pcnug', "PC Gluten Free Chicken Nuggets", "6 frozen nuggets", 'Air Fry', 400, 10, "shake the basket", "Look for the Gluten Free label on the President's Choice box."),
 ('gffish', "Frozen GF fish sticks", "5 frozen GF-labelled fish sticks", 'Air Fry', 400, 10, "flip them", "Only buy boxes labelled gluten-free; most fish sticks are wheat-breaded."),
 ('gfpizza', "Frozen GF pizza", "1 small frozen GF pizza (fits the basket) or half a large one", 'Air Fry', 360, 9, "check the cheese", "Trim to fit if needed. Cook on a parchment liner."),
 ('gfwaffle', "Frozen GF waffles", "2 frozen GF waffles", 'Air Fry', 360, 4, "flip them", "Crispier than a toaster."),
 ('gfperogy', "Frozen GF perogies", "8 frozen GF perogies, tossed in 1 tsp oil", 'Air Fry', 390, 12, "shake the basket", "Several brands make gluten-free perogies; check the label."),
 ('gfcorndog', "Frozen GF corn dogs", "2 frozen GF corn dogs", 'Air Fry', 370, 10, "turn them", "Regular corn dogs contain wheat. Look for gluten-free ones."),
 ('gfspring', "Frozen GF spring rolls", "4 frozen GF spring rolls, brushed with oil", 'Air Fry', 390, 10, "turn them", "Rice paper ones are usually gluten-free; check the label."),
 ('meatballs', "Frozen GF meatballs", "8 frozen GF meatballs", 'Air Fry', 380, 11, "shake the basket", "Many frozen meatballs contain breadcrumbs; buy GF-labelled."),
]
SIDES = [
 ('fries', "fries", "1 cup frozen GF fries (check the label: just potatoes, oil, salt)", 'Max Crisp', 450, 18),
 ('tots', "tater tots", "1 cup frozen tater tots (check label)", 'Max Crisp', 450, 15),
 ('sweet', "sweet potato fries", "1 cup frozen sweet potato fries (check label)", 'Air Fry', 400, 14),
 ('carrots', "honey carrots", "1 cup baby carrots + 1 tsp honey + 1 tsp butter", 'Roast', 380, 16),
 ('broc', "roasted broccoli", "1½ cups broccoli florets + 1 tsp oil + pinch of salt", 'Roast', 375, 9),
 ('veg', "frozen mixed veggies (foil packet)", "1 cup frozen mixed veg + 1 tsp butter, sealed in foil", 'Bake', 375, 15),
 ('corn', "corn on the cob", "1 frozen mini cob + 1 tsp butter", 'Roast', 390, 15),
 ('hashbrown', "hash brown patties", "2 frozen hash brown patties (check label)", 'Max Crisp', 450, 14),
]
PAIR = {'flnug': ['fries', 'tots', 'sweet', 'carrots', 'broc', 'corn'], 'flstrip': ['fries', 'sweet', 'carrots', 'veg', 'tots'], 'flburger': ['fries', 'sweet', 'tots'],
        'flbbq': ['fries', 'corn', 'carrots', 'tots'], 'pcnug': ['fries', 'tots', 'carrots'], 'gffish': ['fries', 'sweet', 'carrots'], 'gfpizza': ['broc'],
        'gfwaffle': ['hashbrown'], 'gfperogy': ['veg', 'carrots'], 'gfcorndog': ['fries', 'tots'], 'gfspring': ['broc', 'veg'], 'meatballs': ['fries', 'carrots', 'veg']}

def cl(b, btn, t, m): return f"Basket {b}: " + (f"Max Crisp, {m} minutes" if btn == 'Max Crisp' else f"{btn} at {t}°F for {m} minutes")
for key, name, amt, btn, t, m, mid, note in PRODUCTS:
    R(name, RM, btn, t, m, [amt],
      ["Don't thaw it. Cook straight from frozen.", "Spread in one basket in a single layer.", (f"Max Crisp, {m} minutes" if btn == 'Max Crisp' else f"{btn} at {t}°F for {m} minutes") + f". Halfway through, {mid}.",
       "Check it's hot all the way through (meat products: 165°F / 74°C in the middle)."], serves=1, intro=note, notes=[PKG])
    for sk in PAIR[key]:
        s = next(x for x in SIDES if x[0] == sk)
        R(f"{name} with {s[1]}", RM, btn, t, max(m, s[5]), [amt, "Side: " + s[2]],
          ["Don't thaw anything. Everything cooks from frozen (or fresh for the veggies).", f"Put the {name.split(' (')[0]} in basket 1 and the {s[1]} in basket 2, single layers.",
           cl(1, btn, t, m) + ". " + cl(2, s[3], s[4], s[5]) + ". Press SYNC, then Start.",
           f"At the halfway beep: {mid} in basket 1 and shake basket 2.", "Check the main is hot through (165°F / 74°C for chicken), then plate up."],
          serves=1, intro=note, notes=[PKG], tags=['DualZone meal'],
          spec=f"Basket 1: {btn}{'' if btn=='Max Crisp' else f' {t}°F'} · Basket 2: {s[3]}{'' if s[3]=='Max Crisp' else f' {s[4]}°F'} · {max(m, s[5])} min")

# --- Safeway (Canada) finds ---
SW = "A Safeway find. Look in the frozen aisle for the Gluten Free label; check it every time, since products change."
SAFEWAY = [
 ('pnug', "Pinty's Eatwell Gluten Free Chicken Nuggets", "6 frozen nuggets", 'Air Fry', 400, 10, "shake the basket", SW),
 ('pstrip', "Pinty's Gluten Free Chicken Strips", "3 frozen strips (warm the plum sauce pouch in warm water while they cook)", 'Air Fry', 400, 12, "flip the strips", SW + " Pinty's own air fryer guide is 12 minutes, turned halfway."),
 ('pchunk', "Pinty's Gluten Free Chicken Breast Chunks", "8 frozen chunks", 'Air Fry', 400, 12, "shake the basket", SW + " Make sure they reach 165°F (74°C) in the middle."),
 ('pfillet', "Pinty's Seasoned Gluten Free Chicken Breast Fillets (raw)", "2 frozen seasoned fillets", 'Air Fry', 380, 20, "flip the fillets", SW + " These are UNCOOKED: they must reach 165°F (74°C) inside. Use your thermometer."),
 ('cwaffle', "Compliments Gluten-Free Waffles", "2 frozen waffles", 'Air Fry', 360, 4, "flip them", SW + " Compliments is Safeway's house brand; its gluten-free line is certified."),
 ('brazi', "Brazi Bites Brazilian cheese bread (frozen)", "8 frozen Brazi Bites", 'Air Fry', 340, 12, "shake the basket gently", "Certified gluten-free frozen pão de queijo. Sold in Canada at Costco and some grocers; ask your grocery store if they can stock it."),
]
for key, name, amt, btn, t, m, mid, note in SAFEWAY:
    R(name, RM, btn, t, m, [amt],
      ["Don't thaw it. Cook straight from frozen.", "Spread in one basket in a single layer, not touching.",
       f"{btn} at {t}°F for {m} minutes. Halfway through, {mid}.", "Check it's hot all the way through (chicken: 165°F / 74°C in the middle)." if key not in ('cwaffle','brazi') else "Done when golden and puffed (cheese bread) or crisp (waffles)."],
      serves=1, intro=note, notes=[PKG], tags=['Safeway find'])
    for sk in {'pnug': ['fries', 'tots', 'carrots', 'sweet'], 'pstrip': ['fries', 'sweet', 'broc', 'corn'], 'pchunk': ['fries', 'veg'], 'pfillet': ['veg', 'carrots', 'broc', 'sweet'], 'cwaffle': ['hashbrown'], 'brazi': []}[key]:
        s = next(x for x in SIDES if x[0] == sk)
        R(f"{name.split(' (')[0]} with {s[1]}", RM, btn, t, max(m, s[5]), [amt, "Side: " + s[2]],
          ["Don't thaw anything.", f"Main in basket 1, {s[1]} in basket 2, single layers.",
           cl(1, btn, t, m) + ". " + cl(2, s[3], s[4], s[5]) + ". Press SYNC, then Start.",
           f"At the halfway beep: {mid} in basket 1 and shake basket 2.", "Check the chicken is 165°F (74°C) in the middle, then plate up."],
          serves=1, intro=note, notes=[PKG], tags=['DualZone meal', 'Safeway find'],
          spec=f"Basket 1: {btn} {t}°F · Basket 2: {s[3]}{'' if s[3]=='Max Crisp' else f' {s[4]}°F'} · {max(m, s[5])} min")
