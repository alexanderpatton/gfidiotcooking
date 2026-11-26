from common import R, set_step as S
D = 'Dinner'
THERM = {"chicken": "165°F (74°C)", "beef": "160°F (71°C)", "pork": "145°F (63°C) for chops and tenderloin, then rest 3 minutes",
         "ground pork": "160°F (71°C)", "turkey": "165°F (74°C)", "sausage": "160°F (71°C)", "steak": "130°F (54°C) medium-rare to 150°F (66°C) medium-well"}

WING_SAUCES = [
    ("Honey garlic", "3 tbsp honey, 2 tbsp GF tamari, ½ tsp garlic powder"), ("Classic BBQ", "⅓ cup GF BBQ sauce"),
    ("Parmesan garlic", "3 tbsp melted butter, ½ tsp garlic powder, ¼ cup grated Parmesan"), ("Lemon pepper", "2 tbsp melted butter, zest of 1 lemon, ¼ tsp black pepper"),
    ("Salt and vinegar", "2 tbsp white vinegar, ½ tsp coarse salt (brush on after cooking)"), ("Teriyaki", "⅓ cup Mild teriyaki sauce"),
    ("Honey BBQ", "¼ cup GF BBQ sauce, 1 tbsp honey"), ("Maple bacon", "2 tbsp maple syrup, 2 slices cooked bacon, crumbled"),
    ("Hawaiian pineapple", "3 tbsp pineapple juice, 2 tbsp brown sugar, 1 tbsp GF tamari, 1 tsp cornstarch (microwave 45 seconds)"),
    ("Ranch dry rub", "1 tbsp GF ranch seasoning (toss before cooking)"), ("Garlic butter", "3 tbsp melted butter, ½ tsp garlic powder, pinch of parsley"),
    ("Honey mustard", "2 tbsp honey, 2 tbsp yellow mustard"), ("Sweet and sour", "⅓ cup Sweet and sour sauce"),
    ("Brown sugar garlic", "2 tbsp brown sugar, 1 tbsp melted butter, ½ tsp garlic powder"), ("Greek lemon oregano", "2 tbsp olive oil, juice of ½ lemon, ½ tsp dried oregano"),
]
for flav, sauce in WING_SAUCES:
    R(f"{flav} wings", D, 'Air Fry', 390, 24, ["2 lbs (900 g) chicken wings, split into flats and drums", "1 tbsp cornstarch", "1 tsp salt", "½ tsp garlic powder", sauce],
      ["Pat the wings very dry with paper towel (dry = crispy).", "Toss with cornstarch, salt and garlic powder in a big bowl.",
       "Split between both baskets in one layer. Press MATCH.", S('Air Fry', 390, 24, "Shake both baskets at 12 minutes."),
       "Check the biggest wing: at least 165°F (74°C); wings are best at 175–185°F.",
       "Mix the sauce in a clean big bowl and toss the hot wings in it." if 'toss before' not in sauce else "Serve as is: the rub is already on."],
      serves=2, intro="Crispy wings without a deep fryer, in a mild sauce.", level='Easy')

GLAZES = [("Sticky soy-free honey", "3 tbsp honey, 1 tbsp melted butter, pinch of salt"), ("Maple Dijon", "2 tbsp maple syrup, 1 tbsp Dijon mustard"),
          ("Apricot", "3 tbsp apricot jam, 1 tsp GF tamari"), ("Brown sugar BBQ", "3 tbsp GF BBQ sauce, 1 tbsp brown sugar"),
          ("Lemon herb", "1 tbsp olive oil, juice of ½ lemon, ½ tsp Italian seasoning"), ("Garlic Parmesan", "1 tbsp melted butter, ½ tsp garlic powder, 2 tbsp Parmesan"),
          ("Hawaiian", "3 tbsp pineapple juice, 1 tbsp brown sugar, 1 tbsp GF tamari"), ("Ranch", "1 tbsp oil, 2 tsp GF ranch seasoning"),
          ("Sweet orange", "3 tbsp orange marmalade, 1 tsp GF tamari"), ("Cranberry", "3 tbsp cranberry sauce, 1 tsp Dijon mustard")]
for flav, glaze in GLAZES:
    R(f"{flav} chicken thighs", D, 'Air Fry', 380, 18, ["4 boneless skinless chicken thighs", "½ tsp salt", "½ tsp garlic powder", glaze],
      ["Pat the thighs dry and season with salt and garlic powder.", "Lay flat on a parchment liner in one basket.",
       S('Air Fry', 380, 14, "Flip at 7 minutes."), "Mix the glaze and brush it thickly on top.",
       S('Air Fry', 380, 4, "The glaze gets sticky."), f"Done at {THERM['chicken']} inside."], serves=2)

for prot, cut, temp, mins, tk in [("Chicken", "2 chicken breasts, sliced in half sideways into 4 thin cutlets", 380, 12, 'chicken'),
                                  ("Pork", "4 thin boneless pork chops (½ inch)", 380, 12, 'pork')]:
    for coat, crumbs in [("Parmesan-crusted", "1 cup GF panko + ¼ cup Parmesan"), ("Potato chip-crusted", "2 cups plain potato chips, crushed"),
                         ("Cornflake-crusted", "1½ cups GF-labelled cornflakes, crushed"), ("Ranch panko", "1 cup GF panko + 1 tbsp GF ranch seasoning")]:
        R(f"{coat} {prot.lower()} cutlets", D, 'Air Fry', temp, mins, [cut, "¼ cup GF flour", "1 egg, beaten", crumbs, "½ tsp salt"],
          ["Set out 3 shallow bowls: flour with salt, beaten egg, crumbs.", "Pat the meat dry. Coat in flour, then egg, then crumbs. Press the crumbs on.",
           "Lay 2 per basket and spray the tops with oil. Press MATCH.", S('Air Fry', temp, mins, "Flip at 6 minutes and spray again."),
           f"Done at {THERM[tk]} inside."], serves=2, level='Medium',
          intro="Note: regular cornflakes contain barley malt. Buy a box labelled gluten-free." if 'Cornflake' in coat else '')

for name, coat in [("Buttermilk-style chicken tenders", "Soak in ½ cup milk + 1 tsp lemon juice for 20 minutes first"), ("GF pretzel-crusted chicken tenders", "1½ cups crushed GF pretzels"),
                   ("Cheddar-crusted chicken tenders", "1 cup GF panko + ½ cup finely shredded cheddar"), ("Bacon-wrapped chicken tenders", "6 slices bacon (wrap each tender; no breading)"),
                   ("Honey mustard chicken tenders", "Brush with 2 tbsp honey + 2 tbsp mustard, then coat in 1 cup GF panko"), ("Coconut chicken tenders", "1 cup unsweetened shredded coconut + ½ cup GF panko")]:
    R(name, D, 'Air Fry', 400, 11, ["1 lb (450 g) chicken tenders", "1 egg, beaten", "½ tsp salt", coat],
      ["Pat the tenders dry and sprinkle with salt.", (coat + ".") if 'bacon' in name.lower() else ("Dip each tender in egg, then press it into the coating (" + coat[0].lower() + coat[1:] + ")."),
       "Lay in one layer across both baskets, spray with oil. Press MATCH.", S('Air Fry', 400, 11, "Flip at 6 minutes."),
       f"Done at {THERM['chicken']}."], serves=2, level='Medium', tags=['Try something new'] if 'Coconut' in name else None)

for flav, sauce in [("BBQ", "⅓ cup GF BBQ sauce"), ("Honey garlic", "Honey garlic sauce"), ("Lemon herb", "juice of 1 lemon, 1 tsp Italian seasoning, 1 tbsp oil"),
                    ("Parmesan", "¼ cup Parmesan, 1 tbsp melted butter"), ("Teriyaki", "⅓ cup Mild teriyaki sauce"), ("Maple Dijon", "2 tbsp maple syrup, 1 tbsp Dijon")]:
    R(f"{flav} drumsticks", D, 'Roast', 380, 25, ["6 chicken drumsticks", "1 tbsp oil", "1 tsp salt", "½ tsp garlic powder", sauce],
      ["Pat dry, rub with oil, salt and garlic powder.", "3 per basket; press MATCH.", S('Roast', 380, 20, "Turn at 10 minutes."),
       "Brush or toss with the sauce.", S('Roast', 380, 5), "Done at 165°F; best at 180°F (82°C), when the meat pulls from the bone."], serves=3)

for prot, cut, mins, tk in [("Chicken", "1 lb (450 g) chicken breast or thigh, 1-inch cubes", 15, 'chicken'), ("Steak", "1 lb (450 g) sirloin, 1-inch cubes", 9, 'steak'),
                            ("Pork", "1 lb (450 g) pork tenderloin, 1-inch cubes", 12, 'pork'), ("Sausage", "4 GF sausages, cut into 1-inch coins", 12, 'sausage')]:
    for mar, m in [("Honey garlic", "2 tbsp honey, 2 tbsp GF tamari, 1 tbsp oil, ½ tsp garlic powder"),
                   ("Lemon herb", "2 tbsp olive oil, juice of 1 lemon, 1 tsp Italian seasoning, ½ tsp salt"),
                   ("Hawaiian", "2 tbsp pineapple juice, 1 tbsp GF tamari, 1 tbsp brown sugar, 1 tbsp oil + 1 cup pineapple chunks on the skewers")]:
        R(f"{mar} {prot.lower()} kabobs", D, 'Roast', 390, mins, [cut, "1 sweet bell pepper, 1-inch pieces", "½ red onion, 1-inch pieces", "Marinade: " + m],
          ["Mix the marinade in a bowl. Add the meat and let it sit 15 minutes (or overnight in the fridge).",
           "Thread meat and veggies onto skewers, alternating. Trim skewers to fit (about 7 inches).",
           "Lay 3 skewers per basket. Press MATCH.", S('Roast', 390, mins, "Turn halfway."), f"Done at {THERM[tk]}."],
          serves=2, level='Medium', tags=['Try something new'] if mar == 'Hawaiian' and prot == 'Pork' else None)

BURGERS = [("Classic cheeseburger", "1 lb ground beef", "2 slices cheddar", 'beef', ''), ("Bacon cheddar burger", "1 lb ground beef", "2 slices cheddar + 4 slices cooked bacon", 'beef', ''),
           ("BBQ ranch burger", "1 lb ground beef", "GF BBQ sauce + GF ranch + cheddar", 'beef', ''), ("Mushroom Swiss burger", "1 lb ground beef", "Garlic butter mushrooms + 2 slices Swiss", 'beef', ''),
           ("Hawaiian teriyaki burger", "1 lb ground beef", "pineapple ring + 1 tbsp Mild teriyaki sauce each", 'beef', ''), ("Turkey burger", "1 lb ground turkey", "Swiss or cheddar", 'turkey', ''),
           ("Chicken burger", "1 lb ground chicken", "2 slices mozzarella + GF ranch", 'chicken', ''), ("Pizza burger", "1 lb ground beef", "pizza sauce + mozzarella + GF pepperoni", 'beef', ''),
           ("Cheese-stuffed burger", "1 lb ground beef", "2 slices cheddar folded inside each patty", 'beef', 'Medium'), ("Ranch onion burger", "1 lb ground beef + 1 tbsp GF ranch seasoning mixed in", "crispy onions + cheddar", 'beef', '')]
for name, meat, top, tk, lvl in BURGERS:
    R(name, D, 'Air Fry', 370, 12, [meat, "½ tsp salt", "½ tsp garlic powder", "½ tsp onion powder", top, "2 GF burger buns"],
      ["Gently mix the meat with the seasonings. Don't squeeze it hard; that makes tough burgers.",
       "Shape 2 patties ¾ inch thick." + (" Fold the cheese inside each one and seal the edges." if 'stuffed' in name else '') + " Press a thumb dent in the middle of each.",
       "Put both patties in basket 1.", S('Air Fry', 370, 12, "Flip at 6 minutes."),
       f"Check with your thermometer: {THERM[tk]}. Add sliced cheese for the last minute.",
       "Toast the buns in the basket for 1 minute, then build your burger."], serves=2, level=lvl or 'Easy')

for flav, sauce in [("Swedish-style", "1 cup GF beef gravy (see Sauces)"), ("BBQ", "½ cup GF BBQ sauce"),
                    ("Honey garlic", "½ cup Honey garlic sauce"), ("Teriyaki", "½ cup Mild teriyaki sauce"), ("Maple", "3 tbsp maple syrup + 2 tbsp ketchup"),
                    ("Turkey", "½ cup tomato sauce"), ("Chicken Parmesan", "½ cup pizza sauce + ½ cup mozzarella")]:
    meat = "1 lb ground turkey" if flav == 'Turkey' else ("1 lb ground chicken" if 'Chicken' in flav else "1 lb ground beef")
    tk = 'turkey' if 'Turkey' in flav else ('chicken' if 'Chicken' in flav else 'beef')
    R(f"{flav} meatballs", D, 'Air Fry', 380, 11, [meat, "1 egg", "⅓ cup GF breadcrumbs", "½ tsp salt", "½ tsp garlic powder", sauce],
      ["Mix meat, egg, crumbs and seasonings with your hands just until combined.", "Roll into 16 balls about 1½ inches wide.",
       "Split between both baskets; press MATCH.", S('Air Fry', 380, 11, "Shake at 6 minutes."), f"Done at {THERM[tk]}.",
       "Warm the sauce in the microwave and toss the meatballs in it. Serve with rice, GF pasta or mashed potatoes."],
      serves=3, tags=['Freezer-friendly'])

for name, cut, mins, lvl in [("Sirloin steak with garlic butter", "2 sirloin steaks (1 inch)", 11, 'Medium'), ("Ribeye steak", "1 large ribeye (1 inch)", 11, 'Medium'),
                             ("Flat iron steak", "1 lb flat iron steak", 10, 'Medium'), ("Steak and mushrooms", "2 strip loin steaks + 8 oz mushrooms", 11, 'Medium')]:
    R(name, D, 'Air Fry', 400, mins, [cut, "1 tsp oil", "1 tsp coarse salt", "½ tsp garlic powder", "1 tbsp butter"],
      ["Take the steak out of the fridge 30 minutes before cooking. Pat very dry.", "Rub with oil, then salt and garlic powder on both sides.",
       "Put one steak per basket (mushrooms in the other basket if using). Press MATCH.", S('Air Fry', 400, mins, "Flip at 5 minutes."),
       f"Check: {THERM['steak']}.", "Rest 5 minutes on a plate with the butter melting on top. Slice across the grain."], serves=2, level=lvl)

for flav, top in [("Apple cinnamon", "1 apple sliced + 1 tbsp brown sugar + ½ tsp cinnamon on top"), ("Honey mustard", "2 tbsp honey + 2 tbsp mustard"),
                  ("Ranch", "1 tbsp GF ranch seasoning"), ("Parmesan-crusted", "½ cup GF panko + ¼ cup Parmesan, pressed on"), ("BBQ", "¼ cup GF BBQ sauce"), ("Maple garlic", "2 tbsp maple syrup + ½ tsp garlic powder")]:
    R(f"{flav} pork chops", D, 'Air Fry', 380, 12, ["2 boneless pork chops (1 inch thick)", "1 tsp oil", "½ tsp salt", top],
      ["Pat the chops dry, rub with oil and salt.", ("Press the coating firmly onto both sides." if 'panko' in top or 'apple' in top else "Brush on half the sauce."), "One chop per basket; press MATCH.",
       S('Air Fry', 380, 12, "Flip at 6 minutes." + ("" if ('panko' in top or 'apple' in top) else " Brush with the rest of the sauce.")), f"Done at {THERM['pork']}."], serves=2)

for flav, glaze in [("Garlic herb", "1 tbsp oil, ½ tsp garlic powder, 1 tsp Italian seasoning"), ("Honey garlic", "Honey garlic sauce"), ("BBQ", "¼ cup GF BBQ sauce"), ("Apple butter", "3 tbsp apple butter")]:
    R(f"{flav} pork tenderloin", D, 'Roast', 390, 20, ["1 pork tenderloin (about 1 lb)", "½ tsp salt", glaze],
      ["Trim off the shiny silver skin with a sharp knife.", "Season with salt and brush with half the glaze.",
       S('Roast', 390, 12), "Turn it, brush with the rest.", S('Roast', 390, 8), f"Done at {THERM['pork']}. Slice into rounds."], serves=3, level='Medium')

for name, saus, veg in [("Bratwurst with peppers and onions", "4 GF bratwurst", "2 sweet peppers and 1 onion, sliced"), ("Kielbasa and potatoes", "1 GF kielbasa ring, sliced", "1 lb baby potatoes, halved"),
                        ("Italian sausage and zucchini", "4 mild GF Italian sausages", "2 zucchini, sliced"), ("Chicken sausage and sweet potato", "4 GF chicken sausages", "1 large sweet potato, cubed"),
                        ("Sausage and apples", "4 GF pork sausages", "2 apples, sliced + 1 onion"), ("Smoked sausage and broccoli", "1 GF smoked sausage, sliced", "3 cups broccoli florets")]:
    R(name, D, 'Roast', 390, 18, [saus, veg, "1 tbsp oil", "½ tsp salt", "½ tsp garlic powder"],
      ["Toss the veggies with oil, salt and garlic powder. Put them in basket 1.", "Poke whole sausages with a fork, or slice them. Put in basket 2.",
       "Basket 1: Roast at 390°F for 18 minutes. Basket 2: Roast at 380°F for 14 minutes. Press SYNC, then Start.", "Shake both halfway.",
       f"Sausages are done at {THERM['sausage']}."], serves=2, tags=['DualZone meal'])

for name, ing in [("Mild chicken fajita foil packets", ["1 chicken breast, sliced thin", "1 sweet pepper + ½ onion, sliced", "1 tbsp oil", "1½ tsp Mild taco seasoning"]),
                  ("Steak and potato foil packets", ["8 oz sirloin, 1-inch cubes", "1 cup baby potatoes, quartered", "1 tbsp butter", "½ tsp salt, ½ tsp garlic powder"]),
                  ("Sausage and veggie foil packets", ["2 GF sausages, sliced", "1 cup zucchini and peppers", "1 tbsp oil", "½ tsp Italian seasoning"]),
                  ("Ranch chicken and potato foil packets", ["1 chicken breast, 1-inch cubes", "1 cup baby potatoes, quartered", "1 tbsp oil", "2 tsp GF ranch seasoning"]),
                  ("Hamburger hobo packets", ["8 oz ground beef in 2 thin patties", "1 cup sliced potatoes and carrots", "¼ onion, sliced", "½ tsp salt"]),
                  ("Honey garlic chicken and veggie packets", ["1 chicken breast, 1-inch cubes", "1 cup broccoli and carrots", "3 tbsp Honey garlic sauce"])]:
    R(name, D, 'Bake', 380, 22, ing,
      ["Tear off 2 large squares of foil.", "Toss everything together and divide between the squares.",
       "Fold each into a sealed packet, crimping the edges tightly.", "One packet per basket; press MATCH.", S('Bake', 380, 22),
       "Open carefully (hot steam). Check meat is cooked through: 165°F chicken, 160°F ground beef."], serves=2)

for name, fill in [("Chicken and rice stuffed peppers", "1 cup cooked chicken, ½ cup rice, ½ cup salsa, ½ cup cheese"), ("Italian sausage stuffed peppers", "2 cooked GF sausages crumbled, ½ cup rice, ½ cup tomato sauce, mozzarella"),
                   ("Taco beef stuffed peppers", "½ lb cooked taco-seasoned beef, ½ cup rice, ½ cup cheddar"), ("Pizza stuffed zucchini boats", "2 zucchini halved and scooped, pizza sauce, mozzarella, GF pepperoni"),
                   ("Cheeseburger stuffed peppers", "½ lb cooked ground beef, ½ cup rice, ketchup + mustard, cheddar")]:
    R(name, D, 'Bake', 350, 16, ["2 large sweet bell peppers, tops off and seeded" if 'zucchini' not in name else "2 zucchini", fill],
      ["Mix the filling (keep a little cheese for the top).", "Stuff the peppers or zucchini.", "One per basket; press MATCH.",
       S('Bake', 350, 13), "Add the last of the cheese.", S('Bake', 350, 3)], serves=2, level='Medium')

for name, extra in [("BBQ meatloaf", "glaze with ¼ cup GF BBQ sauce"), ("Turkey meatloaf", "use ground turkey; glaze with ketchup"), ("Bacon-wrapped meatloaf", "wrap with 4 slices bacon")]:
    R(name, D, 'Bake', 350, 25, ["1 lb ground beef (or turkey)", "1 egg", "½ cup GF breadcrumbs", "¼ cup milk", "½ tsp salt", "½ tsp onion powder", "Topping: " + extra],
      ["Mix everything except the topping with your hands.", "Shape into a small loaf about 6 inches long in a greased 6-inch pan or on parchment.",
       "Add the topping.", S('Bake', 350, 25), "Done at 160°F (71°C), or 165°F for turkey. Rest 5 minutes and slice."], serves=3, level='Medium')

R("Bone-in chicken breasts", D, 'Roast', 370, 30, ["2 bone-in skin-on chicken breasts", "1 tbsp oil", "1 tsp All-purpose chicken seasoning"],
  ["Pat dry. Rub with oil and seasoning.", "One per basket, skin side up. Press MATCH.", S('Roast', 370, 30), "Done at 165°F at the thickest part, not touching bone. Rest 5 minutes."], serves=2, level='Medium')
R("Cornish hen", D, 'Roast', 370, 40, ["1 Cornish hen (about 1½ lb), thawed", "1 tbsp melted butter", "½ tsp salt", "½ tsp garlic powder", "½ tsp sweet paprika"],
  ["Pat the hen dry inside and out.", "Brush with butter and sprinkle with seasonings.", "Put breast-side down in one basket.", S('Roast', 370, 20),
   "Flip breast-side up.", S('Roast', 370, 20), "Done at 165°F in the thickest part of the thigh. Rest 10 minutes."], serves=2, level='Challenge', tags=['Try something new'])
R("Lemon herb Cornish hen", D, 'Roast', 370, 40, ["1 Cornish hen", "1 tbsp olive oil", "½ lemon", "1 tsp Italian seasoning", "½ tsp salt"],
  ["Pat dry. Put the lemon half inside.", "Rub with oil, salt and Italian seasoning.", "Breast-side down in one basket.", S('Roast', 370, 20), "Flip.", S('Roast', 370, 20), "Done at 165°F. Rest 10 minutes."], serves=2, level='Challenge')

for flav, sauce in [("BBQ", "½ cup GF BBQ sauce"), ("Honey garlic", "½ cup Honey garlic sauce"), ("Dry rub", "Rub: 1 tbsp brown sugar, 1 tsp sweet paprika, 1 tsp salt, ½ tsp garlic powder")]:
    R(f"{flav} baby back ribs", D, 'Air Fry', 370, 30, ["1 rack baby back ribs (about 2 lb), cut into 4-bone pieces", "1 tsp salt", "½ tsp garlic powder", sauce],
      ["Pull off the thin skin (membrane) on the bone side: lift a corner with a butter knife and peel with a paper towel.", "Season with salt and garlic powder (or the rub).",
       "Split between both baskets, meat side down. Press MATCH.", S('Air Fry', 370, 15), "Flip, brush with sauce.", S('Air Fry', 370, 15),
       "Ribs are ready when the meat pulls back from the bone ends and a fork twists in easily (at least 145°F, best around 195°F)."],
      serves=2, level='Challenge')
R("Country-style pork ribs", D, 'Air Fry', 380, 22, ["1½ lb boneless country-style pork ribs", "1 tsp salt", "½ tsp garlic powder", "½ cup GF BBQ sauce"],
  ["Season ribs with salt and garlic powder.", "Split between baskets; press MATCH.", S('Air Fry', 380, 16, "Flip at 8 minutes."), "Brush with BBQ sauce.", S('Air Fry', 380, 6), "Done at 145°F or higher."], serves=3, level='Medium')
R("Crispy pork belly bites", D, 'Air Fry', 400, 20, ["1 lb pork belly, cut into 1-inch cubes", "1 tsp salt", "1 tbsp brown sugar", "1 tbsp GF tamari"],
  ["Pat the cubes very dry and toss with salt.", "Spread in both baskets; press MATCH.", S('Air Fry', 400, 18, "Shake every 6 minutes."), "Toss with brown sugar and tamari.", S('Air Fry', 400, 2)], serves=2, level='Challenge', tags=['Try something new'])

for name, pasta, sauce in [("Baked mac and cheese", "2 cups cooked GF macaroni", "1 cup milk + 1½ cups shredded cheddar + 1 tbsp cornstarch"),
                           ("Pizza pasta bake", "2 cups cooked GF penne", "1 cup pizza sauce, GF pepperoni, 1 cup mozzarella"),
                           ("Chicken alfredo bake", "2 cups cooked GF penne", "1 cup cooked chicken, ¾ cup cream, ½ cup Parmesan, 1 tsp cornstarch"),
                           ("Cheesy beef pasta bake", "2 cups cooked GF penne", "½ lb cooked ground beef, 1 cup tomato sauce, 1 cup mozzarella")]:
    R(name, D, 'Bake', 350, 15, [pasta, sauce, "¼ cup extra shredded cheese for the top"],
      ["Cook the GF pasta on the stove or microwave 2 minutes less than the package says (it finishes in the air fryer).",
       "Mix pasta with the sauce ingredients in a greased 6-inch pan.", "Top with the extra cheese. Cover with foil.",
       S('Bake', 350, 10), "Take off the foil.", S('Bake', 350, 5, "The top should be golden and bubbly.")], serves=2, level='Medium')

R("Turkey breast tenderloin", D, 'Roast', 370, 25, ["1 turkey breast tenderloin (about 1 lb)", "1 tbsp melted butter", "1 tsp All-purpose chicken seasoning"],
  ["Pat dry, brush with butter and season.", "Put in one basket.", S('Roast', 370, 25, "Flip at 12 minutes."), "Done at 165°F. Rest 5 minutes and slice."], serves=3, level='Medium')
R("Maple Dijon turkey tenderloin", D, 'Roast', 370, 25, ["1 turkey breast tenderloin", "2 tbsp maple syrup", "1 tbsp Dijon mustard", "½ tsp salt"],
  ["Season with salt. Mix maple and Dijon.", "Brush half on the turkey.", S('Roast', 370, 25, "Flip at 12 minutes and brush the rest."), "Done at 165°F. Rest 5 minutes."], serves=3, level='Medium')
R("Garlic herb lamb chops", D, 'Air Fry', 400, 9, ["4 lamb loin chops", "1 tbsp olive oil", "½ tsp salt", "½ tsp garlic powder", "½ tsp dried rosemary"],
  ["Rub the chops with oil and seasoning.", "Two per basket; press MATCH.", S('Air Fry', 400, 9, "Flip at 5 minutes."), "Medium is 145°F (63°C). Rest 3 minutes."], serves=2, level='Medium', tags=['Try something new'])
for name, prot in [("Mild chicken fajita bowl", "1 chicken breast, sliced thin"), ("Mild steak fajita bowl", "8 oz sirloin, sliced thin")]:
    R(name, D, 'Air Fry', 400, 10, [prot, "1 sweet pepper + ½ onion, sliced", "1 tbsp oil", "1½ tsp Mild taco seasoning", "1 cup cooked rice", "Sour cream, cheddar, guacamole"],
      ["Toss meat and veggies with oil and seasoning.", "Spread across both baskets; press MATCH.", S('Air Fry', 400, 10, "Shake at 5 minutes."),
       "Check chicken reaches 165°F.", "Serve over rice with toppings, or in warm corn tortillas."], serves=2)
