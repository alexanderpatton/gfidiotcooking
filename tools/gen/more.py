from common import R, set_step as S, OUT
import meals
from meals import MAINS, SIDES, PAIRS, cook_line
from pressure import P, NR, seal
from other import M, O, ST

# ---------- more full DualZone meals ----------
MAINS.update({
 'pchop2': ("Ranch pork chop", ["1 boneless pork chop (1 inch)", "½ tsp oil", "1 tsp GF ranch seasoning"], ["Rub the chop with oil and ranch seasoning."], ('Air Fry', 380, 12), "flip the chop", "Done at 145°F (63°C). Rest 3 minutes.", "pork"),
 'parmchick': ("Parmesan-crusted chicken", ["1 chicken breast, pounded to ¾ inch", "1 tbsp mayo", "3 tbsp Parmesan + 2 tbsp GF panko"], ["Spread mayo on top of the chicken and press on the Parmesan-panko."], ('Air Fry', 380, 16), "check the crust", "Done at 165°F (74°C).", "chicken"),
 'souv': ("Lemon oregano chicken skewers", ["6 oz (170 g) chicken, 1-inch cubes", "1 tbsp olive oil + 1 tsp lemon juice + ½ tsp oregano + pinch of salt", "2 skewers"], ["Toss chicken in the lemon-oregano oil and thread onto skewers."], ('Roast', 390, 14), "turn the skewers", "Done at 165°F (74°C).", "chicken"),
 'italsaus': ("Mild Italian sausage", ["2 mild GF Italian sausages"], ["Poke each sausage twice with a fork."], ('Air Fry', 370, 14), "roll the sausages", "Done at 160°F (71°C).", "pork"),
 'turkeyburger': ("Turkey burger", ["¼ lb (115 g) ground turkey", "Pinch of salt, garlic powder, onion powder", "1 slice Swiss", "1 GF bun"], ["Shape 1 patty with a thumb dent."], ('Air Fry', 370, 13), "flip the burger", "Done at 165°F (74°C).", "turkey"),
 'chxburger': ("Crispy chicken burger", ["1 small chicken breast, pounded thin", "Breading: 2 tbsp GF flour, 1 egg, ½ cup GF panko", "1 GF bun, pickles, mayo"], ["Bread the chicken: flour, egg, panko. Spray with oil."], ('Air Fry', 380, 12), "flip it", "Done at 165°F. Build on a toasted bun.", "chicken"),
 'tenders': ("Honey mustard tenders", ["3 chicken tenders", "1 tbsp honey + 1 tbsp mustard", "½ cup GF panko"], ["Brush tenders with honey mustard and press into panko. Spray with oil."], ('Air Fry', 400, 10), "flip them", "Done at 165°F (74°C).", "chicken"),
 'porkbites': ("Sticky pork bites", ["6 oz (170 g) pork tenderloin, 1-inch cubes", "1 tbsp cornstarch", "1 tbsp honey + 1 tbsp GF tamari"], ["Toss pork in cornstarch and spray with oil."], ('Air Fry', 400, 11), "shake the basket", "Check 145°F, then toss with honey-tamari.", "pork"),
 'beefbites': ("Teriyaki beef bites", ["6 oz (170 g) sirloin, 1-inch cubes", "2 tbsp Mild teriyaki sauce"], ["Toss beef with half the sauce."], ('Air Fry', 400, 8), "shake the basket", "Toss with the rest of the sauce.", "beef"),
 'flnug': ("Flamingo GF nuggets", ["6 frozen Flamingo Gluten-Free nuggets"], ["Straight from frozen; don't thaw."], ('Air Fry', 400, 10), "shake the basket", "Hot through, 165°F.", "chicken"),
 'pstrips': ("Pinty's GF chicken strips", ["3 frozen Pinty's Gluten Free strips"], ["Straight from frozen."], ('Air Fry', 400, 12), "flip them", "Hot through, 165°F.", "chicken"),
 'chxsaus': ("Chicken sausages", ["2 GF chicken sausages"], ["Poke each twice with a fork."], ('Air Fry', 370, 12), "roll them", "Done at 165°F (74°C).", "chicken"),
})
SIDES.update({
 'hashbrowns': ("hash brown patties", ["2 frozen hash brown patties (check label)"], ["Lay the patties flat in basket 2."], ('Max Crisp', 450, 14), "flip them"),
 'cauli': ("roasted cauliflower", ["1½ cups cauliflower florets", "1 tsp oil", "Pinch of salt and garlic powder"], ["Toss with oil and seasoning."], ('Roast', 390, 14), "shake"),
 'brussels': ("crispy Brussels sprouts", ["1 cup Brussels sprouts, halved", "1 tsp oil", "Pinch of salt", "1 tsp honey"], ["Toss with oil and salt (honey after)."], ('Roast', 380, 14), "shake"),
 'asparagus': ("lemon asparagus", ["8 asparagus spears", "1 tsp oil", "Pinch of salt", "Squeeze of lemon"], ["Snap off woody ends; toss with oil and salt."], ('Roast', 390, 7), "shake"),
 'squash': ("maple butternut squash", ["1½ cups butternut squash cubes", "1 tsp oil", "1 tsp maple syrup", "Pinch of salt"], ["Toss with oil and salt (maple at the shake)."], ('Roast', 390, 18), "shake and add maple"),
 'tater': ("crispy potato cubes", ["1 potato, ¾-inch cubes", "1 tsp oil", "Pinch each salt, garlic powder, paprika"], ["Toss everything together."], ('Air Fry', 400, 18), "shake"),
 'cheesybread': ("cheesy garlic toast", ["1 slice GF bread", "1 tsp garlic butter", "2 tbsp mozzarella"], ["Spread garlic butter and sprinkle cheese."], ('Air Fry', 350, 5), "check the cheese"),
 'pickles': ("fried pickle chips", ["½ cup dill pickle chips, patted dry", "2 tbsp GF flour", "1 egg", "¼ cup GF panko"], ["Coat in flour, egg, panko. Spray with oil."], ('Air Fry', 400, 9), "flip"),
})
ASIAN = {'sspork', 'orange', 'teriyaki', 'porkbites', 'beefbites', 'honeywings'}
POT = ['fries', 'sweetfries', 'tots', 'babypot', 'wedges', 'smashed', 'sweetcubes', 'hashbrowns', 'tater']
VEG = ['carrots', 'broccoli', 'greenbeans', 'corn', 'foilveg', 'zucchini', 'cauli', 'brussels', 'asparagus', 'squash', 'mushrooms', 'peppers']
BREAD = ['garlicbread', 'cheesybread', 'onionrings', 'pickles']
existing = {(m, s) for m, ss in PAIRS.items() for s in ss}
added = 0
for mk, main in MAINS.items():
    if mk in ASIAN: opts = ['rice', 'broccoli', 'greenbeans', 'peppers', 'asparagus', 'cauli']
    elif mk in ('burger', 'baconburger', 'turkeyburger', 'chxburger', 'hotdog', 'brats'): opts = ['fries', 'sweetfries', 'tots', 'onionrings', 'pickles', 'wedges', 'tater', 'corn']
    elif mk == 'parm' or mk == 'parmchick': opts = ['garlicbread', 'cheesybread', 'zucchini', 'broccoli', 'asparagus', 'greenbeans', 'babypot']
    else: opts = POT + VEG
    cnt = 0
    for sk in opts:
        if (mk, sk) in existing or sk not in SIDES: continue
        if cnt >= (2 if mk in PAIRS else 6): break
        mname, ming, mprep, mset, mmid, mdone, kind = main
        sname, sing, sprep, sset, smid = SIDES[sk]
        name = f"{mname} with {sname}"
        steps = (["Main: " + s for s in mprep] + ["Side: " + s for s in sprep] +
                 [f"Put the {mname.lower()} in basket 1 and the {sname} in basket 2, each in a single layer.",
                  cook_line(1, mset) + ". " + cook_line(2, sset) + ". Press SYNC, then Start.",
                  f"When the fryer beeps halfway: {mmid} in basket 1, then {smid} in basket 2.", mdone, "Plate it all up."])
        R(name, meals.M, mset[0], mset[2], max(mset[2], sset[2]), ming + [("Side: " + x) for x in sing], steps, serves=1,
          spec=f"Basket 1: {mset[0]}{'' if mset[0]=='Max Crisp' else f' {mset[1]}°F'} · Basket 2: {sset[0]}{'' if sset[0]=='Max Crisp' else f' {sset[1]}°F'} · {max(mset[2], sset[2])} min",
          intro=f"A whole meal for one: {mname.lower()} in one basket, {sname} in the other, done together.", tags=['DualZone meal'],
          level='Medium' if 'panko' in ' '.join(ming + sing) else 'Easy')
        cnt += 1; added += 1

# ---------- tacos, sliders, toasts ----------
for fill, ing, tm in [("Crispy chicken", "4 GF chicken nuggets or strips, chopped", 10), ("Ground beef", "¼ lb ground beef with 2 tsp Mild taco seasoning", 9), ("Steak", "4 oz sirloin, thin strips, with ½ tsp Mild taco seasoning", 8),
                      ("Pulled pork", "½ cup cooked pulled pork + 1 tbsp GF BBQ sauce", 5), ("Breakfast", "2 scrambled eggs + 2 slices crumbled bacon", 4), ("Fish stick", "4 GF fish sticks", 10),
                      ("Popcorn chicken", "½ cup GF popcorn chicken", 9), ("Sausage", "2 mild GF sausages, sliced", 10)]:
    for shell in ["soft corn", "crunchy"]:
        if shell == 'crunchy' and fill in ('Breakfast', 'Pulled pork', 'Fish stick', 'Sausage'): continue
        R(f"{fill} tacos ({shell})", 'Lunch', 'Air Fry', 380, tm, [ing, "3 " + ("corn tortillas" if shell == 'soft corn' else "corn taco shells (check label)"), "Shredded lettuce, cheese, sour cream, mild salsa"],
          ["Cook the filling in a basket (or a 6-inch pan for loose meat): " + S('Air Fry', 380, tm, "Shake or stir halfway."),
           "Warm the " + ("tortillas wrapped in a damp paper towel in the microwave for 30 seconds." if shell == 'soft corn' else "shells: Air Fry at 350°F for 2 minutes."),
           "Fill and add toppings. Check meat is cooked through (165°F chicken, 160°F ground beef)."], serves=1)
for n, ing in [("BBQ chicken sliders", "½ cup shredded chicken + 2 tbsp GF BBQ sauce"), ("Ham and Swiss sliders", "4 slices ham + 2 slices Swiss"), ("Meatball sliders", "4 GF meatballs + pizza sauce + mozzarella"),
               ("Crispy chicken sliders", "3 GF chicken strips, halved, + pickles"), ("Breakfast sliders", "2 scrambled eggs + 2 slices bacon + cheddar"), ("Turkey cranberry sliders", "4 slices deli turkey + 2 tbsp cranberry sauce + Swiss"),
               ("Philly cheesesteak sliders", "4 oz thin steak + peppers + provolone"), ("Ranch chicken sliders", "½ cup shredded chicken + 1 tbsp GF ranch + cheddar")]:
    R(n, 'Lunch', 'Air Fry', 350, 6, ["4 GF slider buns", ing, "1 tsp melted butter"],
      ["Split the buns. Layer the fillings on the bottoms; add the tops.", "Brush tops with butter. Put in one basket.", S('Air Fry', 350, 6, "Cheese should melt and the tops toast."), "Make sure any meat is hot through."], serves=2)
for n, top in [("Avocado toast with egg", "½ mashed avocado, 1 fried egg, salt"), ("Peanut butter banana toast", "peanut butter, banana slices, honey"), ("Cinnamon sugar toast", "butter + cinnamon sugar"),
               ("Cheesy tomato toast", "tomato slices + mozzarella"), ("Ham and cheese toast", "1 slice ham + cheddar"), ("Strawberry cream cheese toast", "cream cheese + sliced strawberries"),
               ("Bacon and egg toast", "2 slices bacon + 1 egg"), ("Pizza toast", "pizza sauce, mozzarella, GF pepperoni"), ("Apple cinnamon toast", "butter, thin apple slices, cinnamon sugar"), ("Nutella-style banana toast", "chocolate hazelnut spread (check label) + banana")]:
    cooked = any(w in top for w in ['mozzarella', 'cheddar', 'cinnamon sugar', 'egg', 'apple'])
    R(n, 'Breakfast', 'Air Fry', 360, 6 if cooked else 4, ["2 slices GF bread", top],
      ["Toast the bread: " + S('Air Fry', 360, 3, "Flip at 2.")] + (["Add the toppings and Air Fry at 360°F for 3 more minutes until melted/warm."] if cooked else ["Add the toppings and eat."]), serves=1)

# ---------- glazed proteins ----------
GL = [("Honey garlic", "2 tbsp honey, 1 tbsp GF tamari, ¼ tsp garlic powder"), ("Maple Dijon", "2 tbsp maple syrup, 1 tbsp Dijon"), ("BBQ", "3 tbsp GF BBQ sauce"), ("Apricot", "3 tbsp apricot jam"),
      ("Teriyaki", "3 tbsp Mild teriyaki sauce"), ("Brown sugar", "2 tbsp brown sugar, 1 tbsp butter"), ("Cranberry", "3 tbsp cranberry sauce"), ("Orange", "3 tbsp orange marmalade, 1 tsp GF tamari"),
      ("Apple butter", "3 tbsp apple butter"), ("Honey mustard", "2 tbsp honey, 1 tbsp mustard")]
for g, gl in GL:
    R(f"{g} pork medallions", 'Dinner', 'Air Fry', 380, 10, ["½ pork tenderloin, cut into 1-inch medallions", "¼ tsp salt", "Glaze: " + gl],
      ["Season medallions with salt and lay flat on a parchment liner.", S('Air Fry', 380, 7, "Flip at 4."), "Brush with glaze.", S('Air Fry', 380, 3), "Done at 145°F (63°C)."], serves=2)
    R(f"{g} chicken bites", 'Dinner', 'Air Fry', 400, 12, ["1 chicken breast, 1-inch cubes", "1 tbsp cornstarch", "¼ tsp salt", "Glaze: " + gl],
      ["Toss chicken with cornstarch and salt; spray with oil.", S('Air Fry', 400, 12, "Shake at 6."), "Check 165°F. Warm the glaze 20 seconds in the microwave and toss."], serves=2)

for n, fill in [("Spinach and cheese stuffed chicken", "¼ cup thawed spinach + 2 tbsp cream cheese + 2 tbsp mozzarella"), ("Broccoli cheddar stuffed chicken", "¼ cup chopped cooked broccoli + ¼ cup cheddar"),
                ("Pizza stuffed chicken", "2 tbsp pizza sauce + mozzarella + GF pepperoni"), ("Bacon ranch stuffed chicken", "2 slices cooked bacon + 1 tbsp GF ranch + cheddar"), ("Ham and Swiss stuffed chicken", "1 slice ham + 1 slice Swiss")]:
    R(n, 'Dinner', 'Air Fry', 370, 20, ["2 chicken breasts", "1 tsp oil", "½ tsp All-purpose chicken seasoning", "Filling: " + fill],
      ["Cut a deep pocket into the side of each breast (don't cut through).", "Stuff with the filling; close with toothpicks.", "Rub with oil and seasoning. One per basket; press MATCH.",
       S('Air Fry', 370, 20, "Flip at 10."), "Done at 165°F in the meat (not the filling). Remove toothpicks."], serves=2, level='Medium')

# ---------- snacks, sides, desserts ----------
for n, s in [("Garlic Parmesan almonds", "1 tbsp melted butter, ¼ cup Parmesan, ½ tsp garlic powder"), ("Maple cinnamon walnuts", "2 tbsp maple syrup, ½ tsp cinnamon"), ("Honey mustard pretzels (GF)", "2 tbsp honey mustard, 2 cups GF pretzels instead of nuts"),
             ("Ranch pumpkin seeds", "1 tsp oil, 2 tsp GF ranch seasoning, 2 cups pepitas"), ("Brown sugar pecans", "1 tbsp butter, 2 tbsp brown sugar, pinch of salt"), ("Salted dark chocolate trail mix", "roast plain nuts, then mix with dark chocolate chips and raisins once cool")]:
    R(n, 'Snacks', 'Bake', 300, 10, ["2 cups nuts (or as listed)", s], ["Toss everything except chocolate.", "Spread on a parchment liner.", S('Bake', 300, 10, "Stir every 4 minutes."), "Cool completely; they crisp as they cool."], makes=2)
for n, s in [("Ranch roasted chickpeas", "2 tsp GF ranch seasoning"), ("Cinnamon sugar chickpeas", "1 tbsp cinnamon sugar (after cooking)"), ("Garlic herb chickpeas", "½ tsp garlic powder + ½ tsp Italian seasoning"), ("Maple roasted chickpeas", "1 tbsp maple syrup (last 3 minutes)")]:
    R(n, 'Snacks', 'Air Fry', 390, 15, ["1 can (540 mL) chickpeas, drained, rinsed and very dry", "1 tbsp oil", s], ["Toss chickpeas with oil.", S('Air Fry', 390, 15, "Shake every 5."), "Add the seasoning and toss. They crunch more as they cool."], serves=2)
for n, top in [("Pepperoni pizza bites", "GF pepperoni"), ("Hawaiian pizza bites", "ham + pineapple bits"), ("Cheese pizza bites", "extra mozzarella"), ("BBQ chicken pizza bites", "chicken + BBQ sauce"), ("Veggie pizza bites", "peppers + mushrooms"), ("Bacon cheeseburger pizza bites", "ground beef + bacon")]:
    R(n, 'Snacks', 'Bake', 350, 7, ["2 small GF tortillas, cut into 3-inch rounds", "3 tbsp pizza sauce", "½ cup mozzarella", top],
      ["Press tortilla rounds into sprayed silicone mini-muffin cups.", "Add sauce, cheese and toppings.", S('Bake', 350, 7, "Cheese melted, edges crisp.")], makes=12)
for n, top in [("Broccoli cheddar potato skins", "steamed broccoli + cheddar"), ("Taco potato skins", "taco beef + cheddar"), ("Pizza potato skins", "pizza sauce + mozzarella + GF pepperoni"), ("BBQ pulled pork potato skins", "pulled pork + BBQ sauce + cheddar")]:
    R(n, 'Snacks', 'Air Fry', 380, 10, ["3 russet potatoes, microwaved soft (8–10 min)", top],
      ["Halve the cooked potatoes; scoop out most of the inside.", "Spray skins with oil. Air Fry at 400°F for 6 minutes until crisp.", "Fill with toppings.", S('Air Fry', 380, 4)], serves=2)
import rest
for v, ing, t, m in rest.VEG:
    for s, sing in rest.SEAS:
        if (rest.VEG.index((v, ing, t, m)) + rest.SEAS.index((s, sing))) % 2 == 0: continue
        R(f"{s} {v.lower()}", 'Sides and veggies', 'Roast', t, m, [ing, "1 tbsp oil", "¼ tsp salt", sing],
          ["Rinse and dry the vegetables well.", "Toss with oil, salt and the seasoning.", "Spread in one basket.", S('Roast', t, m, "Shake halfway."), "Done when tender with browned edges."], serves=2)
for n, ing, st in [("Parmesan potato rounds", ["2 potatoes, ¼-inch rounds", "1 tbsp oil", "3 tbsp Parmesan"], ["Toss rounds with oil and salt.", S('Air Fry', 390, 15, "Flip at 8 and sprinkle Parmesan.")]),
                   ("Ranch tater tots", ["3 cups frozen tater tots", "1 tsp GF ranch seasoning"], ["Cook tots: Press Max Crisp, set 15 minutes, press Start. Shake twice.", "Toss with ranch seasoning."]),
                   ("Loaded mashed potato bites", ["2 cups leftover mashed potatoes", "½ cup cheddar", "2 slices bacon, crumbled", "½ cup GF panko"], ["Mix potatoes, cheese and bacon; roll into 12 balls; coat in panko.", "Spray with oil.", S('Air Fry', 400, 10, "Turn at 5.")]),
                   ("Duchess-style potato puffs", ["2 cups mashed potatoes", "1 egg yolk", "2 tbsp Parmesan"], ["Mix and spoon 8 mounds onto parchment.", S('Air Fry', 370, 12, "Golden tips.")]),
                   ("Seasoned fries", ["1 lb frozen GF fries", "½ tsp sweet paprika, ½ tsp garlic powder, ½ tsp salt"], ["Cook fries: Press Max Crisp, set 18 minutes, press Start. Shake twice.", "Toss with the mild seasoning."]),
                   ("Sweet potato wedges with maple butter", ["1 sweet potato, wedges", "1 tsp oil", "1 tbsp butter + 1 tbsp maple"], ["Toss wedges with oil.", S('Air Fry', 390, 16, "Shake halfway."), "Toss with melted maple butter."])]:
    R(n, 'Sides and veggies', 'Air Fry', 390, 15, ing, st, serves=2)
for flav, add in [("Strawberry shortcake", "2 tbsp chopped strawberries"), ("S'mores", "chocolate chips + mini marshmallows on top"), ("Banana bread", "¼ mashed banana + pinch of cinnamon"), ("Funfetti", "1 tbsp sprinkles"),
                  ("Blueberry", "2 tbsp blueberries"), ("Cookies and cream", "1 crushed GF sandwich cookie"), ("Caramel apple", "2 tbsp diced apple + caramel drizzle"), ("Mocha", "1 tsp instant coffee + 1 tsp cocoa")]:
    R(f"{flav} ramekin cake", 'Desserts', 'Bake', 330, 10, ["4 tbsp GF flour", "2 tbsp sugar", "¼ tsp baking powder", "3 tbsp milk", "1 tbsp oil", add],
      ["Stir everything in a greased ramekin until smooth.", S('Bake', 330, 10), "A toothpick should come out with a few moist crumbs."], serves=1)
for fruit, f in [("Strawberry rhubarb", "1 cup strawberries + 1 cup rhubarb"), ("Blueberry peach", "1 cup blueberries + 1 cup peaches"), ("Apple caramel", "2 apples + 2 tbsp caramel"), ("Raspberry pear", "1 cup raspberries + 1 pear")]:
    R(f"{fruit} crisp", 'Desserts', 'Bake', 330, 18, [f, "1 tbsp sugar", "1 tsp cornstarch", "Topping: ½ cup GF oats, 3 tbsp GF flour, 3 tbsp brown sugar, 3 tbsp cold butter"],
      ["Toss fruit with sugar and cornstarch in a 6-inch pan.", "Rub the topping together and scatter on.", S('Bake', 330, 18), "Serve warm with ice cream."], serves=2)
for n, add in [("White chocolate macadamia cookies", "½ cup white chocolate chips + ⅓ cup macadamias"), ("Peanut butter chocolate chip cookies", "¼ cup peanut butter in the dough + ½ cup chocolate chips"),
               ("Cranberry oat cookies", "½ cup dried cranberries + ½ cup GF oats"), ("Lemon sugar cookies", "zest of 1 lemon; roll in sugar"), ("Cinnamon spice cookies", "1 tsp cinnamon + ¼ tsp nutmeg"), ("Triple chocolate cookies", "2 tbsp cocoa + white and dark chips")]:
    R(n, 'Desserts', 'Bake', 300, 9, ["½ cup soft butter", "½ cup brown sugar", "1 egg", "1¼ cups GF flour", "½ tsp baking soda", add],
      ["Beat butter and sugar; add egg; stir in flour and soda, then the add-ins. Chill 30 minutes.", "4 balls per basket on parchment; press MATCH.", S('Bake', 300, 9), "Cool 5 minutes in the basket."], makes=16, level='Medium')

# ---------- more pressure cooker ----------
P("Italian wedding soup (GF)", 'Lunch', 5, 'quick', ["16 small GF meatballs (frozen)", "6 cups GF chicken broth", "2 carrots, diced", "2 cups baby spinach", "½ cup small GF pasta, cooked separately", "Parmesan"],
  ["Put meatballs, broth and carrots in the pot."] + seal(5, 'quick') + ["Stir in spinach until wilted. Add cooked pasta to bowls; ladle soup over."], serves=6)
P("Split pea soup with ham", 'Lunch', 15, NR, ["1 lb (450 g) dried split peas, rinsed", "1 cup diced ham", "1 onion, 2 carrots, 2 celery, diced", "6 cups GF chicken broth", "1 bay leaf"],
  ["Put everything in the pot (don't fill past the ½ line; it foams)."] + seal(15, NR) + ["Stir well; it thickens as it stands."], serves=6, tags=['Try something new'])
P("Chicken and corn chowder", 'Lunch', 8, NR, ["1 lb chicken thighs", "3 potatoes, cubed", "2 cups corn", "4 cups GF chicken broth", "1 cup milk", "2 tbsp cornstarch + 2 tbsp water", "4 slices cooked bacon"],
  ["Put chicken, potatoes, corn and broth in the pot."] + seal(8, NR) + ["Shred the chicken. Press Sauté, stir in milk and cornstarch mix until thick.", "Top with bacon."], serves=6)
P("Cheeseburger soup", 'Lunch', 5, 'quick', ["1 lb ground beef", "1 onion, diced", "3 potatoes, cubed", "2 carrots, diced", "3 cups GF beef broth", "1 cup milk", "2 cups cheddar", "2 tbsp cornstarch + 2 tbsp water"],
  ["Sauté beef and onion until browned; drain. Add broth and scrape the bottom.", "Add potatoes and carrots."] + seal(5, 'quick') + ["Press Sauté, stir in cornstarch mix, then milk and cheese until melted."], serves=6)
P("Mild chicken chili (white)", 'Dinner', 10, NR, ["1½ lb chicken breasts", "2 cans (540 mL) white beans, drained", "1 cup corn", "3 cups GF chicken broth", "1 tsp cumin", "½ tsp garlic powder", "4 oz cream cheese"],
  ["Put everything except cream cheese in the pot."] + seal(10, NR) + ["Shred the chicken; stir in cream cheese until creamy."], serves=6)
P("Hamburger stroganoff", 'Dinner', 5, 'quick', ["1 lb ground beef", "8 oz mushrooms, sliced", "2 cups GF beef broth", "8 oz GF pasta (rotini)", "½ cup sour cream"],
  ["Sauté beef and mushrooms; drain fat. Add broth and scrape the bottom.", "Add pasta and push it under the liquid."] + seal(5, 'quick') + ["Stir in sour cream."], serves=4)
P("Pulled BBQ chicken", 'Dinner', 12, NR, ["2 lb chicken thighs", "1 cup GF BBQ sauce", "½ cup water"], ["Water in the pot, chicken in, sauce on top."] + seal(12, NR) + ["Shred and stir. Serve on GF buns."], serves=6, tags=['Freezer-friendly'])
P("Lemon garlic chicken drumsticks", 'Dinner', 15, NR, ["8 drumsticks", "1 cup GF chicken broth", "Juice of 1 lemon", "1 tsp garlic powder", "1 tsp salt"],
  ["Season drumsticks; put on the rack with broth and lemon underneath."] + seal(15, NR) + ["For crispy skin: Air Fry at 400°F for 6 minutes."], serves=4)
P("Brown rice (pressure cooker)", 'Sides and veggies', 22, NR, ["1 cup brown rice", "1¼ cups water", "½ tsp salt"], ["Rinse rice; add to pot with water and salt."] + seal(22, NR) + ["Fluff with a fork."], serves=3, extra=0)
P("Quinoa (pressure cooker)", 'Sides and veggies', 1, NR, ["1 cup quinoa, rinsed well", "1¼ cups water", "Pinch of salt"], ["Add everything."] + seal(1, NR) + ["Fluff. Naturally gluten-free."], serves=3, extra=0, tags=['Try something new'])
P("Mexican-style rice (mild)", 'Sides and veggies', 8, NR, ["1½ cups long-grain rice, rinsed", "1¾ cups GF chicken broth", "½ cup tomato sauce", "½ tsp cumin", "½ tsp garlic powder"], ["Stir everything in the pot."] + seal(8, NR) + ["Fluff."], serves=4)
P("Pork carnitas (mild)", 'Dinner', 50, NR, ["3 lb pork shoulder, 2-inch chunks", "1 tsp salt", "1 tsp cumin", "½ tsp oregano", "Juice of 1 orange", "½ cup water"],
  ["Rub pork with salt and spices. Add to pot with orange juice and water."] + seal(50, NR) + ["Shred. For crispy bits: Air Fry at 400°F for 5 minutes.", "Serve in corn tortillas."], serves=8, tags=['Freezer-friendly'])
P("Sloppy joes (GF)", 'Lunch', 5, 'quick', ["1 lb ground beef", "½ onion, diced", "½ cup water", "1 cup tomato sauce", "2 tbsp ketchup", "1 tbsp brown sugar", "1 tsp GF Worcestershire", "GF buns"],
  ["Sauté beef and onion; drain. Add water and scrape.", "Add the rest on top; don't stir."] + seal(5, 'quick') + ["Stir and simmer on Sauté 3 minutes to thicken. Pile on GF buns."], serves=4)
P("Rice pudding", 'Desserts', 12, NR, ["1 cup white rice", "1½ cups water", "2 cups milk", "½ cup sugar", "1 egg", "½ tsp vanilla", "Cinnamon"],
  ["Pot: rice and water with a pinch of salt."] + seal(12, NR) + ["Press Sauté. Stir in milk and sugar, then whisked egg with a splash of hot milk. Stir until thick. Add vanilla and cinnamon."], serves=6)
P("Chicken pot pie soup", 'Lunch', 8, NR, ["1 lb chicken thighs", "2 potatoes, cubed", "2 carrots, diced", "1 cup frozen peas", "4 cups GF chicken broth", "1 cup milk", "3 tbsp cornstarch + 3 tbsp water"],
  ["Chicken, potatoes, carrots and broth in the pot."] + seal(8, NR) + ["Shred chicken. Press Sauté, add peas, milk and cornstarch mix until thick.", "Top with a Cheesy GF biscuit."], serves=6)

# ---------- microwave ----------
for n, ing, st, ch in [
 ("Microwave poached egg", ["1 egg", "½ cup water", "Pinch of salt"], ["Pour water into a mug; crack in the egg; cover with a saucer.", "Microwave 45–60 seconds until the white is set.", "Lift out with a slotted spoon."], 'Breakfast'),
 ("Microwave hash brown egg bowl", ["½ cup frozen hash brown shreds", "2 eggs", "2 tbsp cheese"], ["Microwave hash browns in a bowl 1 minute.", "Whisk in eggs; microwave 1 minute, stir, 30 more seconds.", "Top with cheese."], 'Breakfast'),
 ("Microwave peanut butter mug cake", ["4 tbsp GF flour", "2 tbsp sugar", "1 tbsp peanut butter", "¼ tsp baking powder", "3 tbsp milk", "1 tbsp oil"], ["Stir in a mug.", "Microwave 70–80 seconds."], 'Desserts'),
 ("Microwave brownie in a mug", ["3 tbsp GF flour", "3 tbsp sugar", "2 tbsp cocoa", "3 tbsp milk", "2 tbsp oil", "Pinch of salt"], ["Stir in a mug.", "Microwave 60–75 seconds; centre slightly gooey."], 'Desserts'),
 ("Microwave cinnamon roll mug cake", ["4 tbsp GF flour", "1 tbsp sugar", "¼ tsp baking powder", "3 tbsp milk", "1 tbsp oil", "1 tsp brown sugar + ½ tsp cinnamon", "Icing"], ["Stir the batter in a mug; swirl in brown sugar-cinnamon.", "Microwave 70 seconds. Drizzle icing."], 'Desserts'),
 ("Microwave chicken quesadilla", ["1 GF tortilla", "¼ cup cooked chicken", "¼ cup cheese"], ["Fill half, fold.", "Microwave 45 seconds. (Air fryer makes it crispy!)"], 'Lunch'),
 ("Microwave steamed green beans", ["2 cups green beans", "2 tbsp water", "Butter, salt"], ["Covered bowl with water.", "Microwave 3–4 minutes.", "Drain; butter and salt."], 'Sides and veggies'),
 ("Microwave buttered corn", ["1 cup frozen corn", "1 tsp butter", "Salt"], ["Microwave corn covered 2 minutes, stir, 1 more.", "Butter and salt."], 'Sides and veggies'),
 ("Microwave mashed sweet potato", ["1 sweet potato", "1 tbsp butter", "1 tsp maple"], ["Poke and microwave 6–8 minutes until soft.", "Scoop out and mash with butter and maple."], 'Sides and veggies'),
 ("Microwave potato chips", ["1 potato, sliced paper-thin", "Spray oil", "Salt"], ["Lay slices on parchment on a plate, spray and salt.", "Microwave 3–4 minutes until crisp (watch closely; times vary).", "Cool to crisp more."], 'Snacks'),
 ("Microwave caramel corn (GF)", ["4 cups popped plain popcorn", "¼ cup brown sugar", "2 tbsp butter", "1 tbsp corn syrup", "Pinch of baking soda"], ["Microwave sugar, butter and syrup in a big bowl 1½ minutes, stirring halfway.", "Stir in soda; toss with popcorn.", "Spread on parchment to cool."], 'Snacks'),
 ("Microwave queso dip", ["1 cup shredded cheddar", "½ cup milk", "1 tsp cornstarch", "2 tbsp mild salsa"], ["Toss cheese with cornstarch.", "Microwave with milk in 30-second bursts, stirring, until smooth.", "Stir in salsa. Serve with corn chips."], 'Snacks'),
]:
    M(n, ch, 4, ing, st)

# ---------- stove ----------
for n, ing, st, ch, sv in [
 ("Stovetop GF mac and cheese", ["8 oz GF macaroni", "2 tbsp butter", "1 tbsp cornstarch", "1½ cups milk", "2 cups cheddar"], ["Boil pasta per package; drain.", "Melt butter, whisk in cornstarch, then milk; stir until thick.", "Stir in cheese, then pasta."], 'Lunch', 3),
 ("Fried egg sandwich", ["2 slices GF bread", "1 egg", "1 slice cheese", "Butter"], ["Toast bread.", "Fry egg in butter 2–3 minutes.", "Stack with cheese."], 'Breakfast', 1),
 ("French toast (stovetop)", ["4 slices GF bread", "2 eggs", "¼ cup milk", "½ tsp cinnamon", "Butter, maple syrup"], ["Whisk eggs, milk, cinnamon.", "Dip bread quickly.", "Cook in buttered pan 2–3 minutes per side."], 'Breakfast', 2),
 ("Chicken stir-fry with rice noodles", ["4 oz rice noodles", "1 chicken breast, sliced", "2 cups stir-fry veggies", "GF stir-fry sauce"], ["Soak noodles in hot water; drain.", "Stir-fry chicken in oil 5–6 min to 165°F.", "Add veggies 3 min, then noodles and sauce."], 'Chinese takeout at home', 2),
 ("Beef and broccoli stir-fry (stovetop)", ["12 oz flank steak, thin strips", "1 tbsp cornstarch", "3 cups broccoli", "GF stir-fry sauce", "Rice"], ["Toss beef with cornstarch.", "Sear in hot oil 2 minutes; remove.", "Stir-fry broccoli 3 minutes with a splash of water.", "Return beef, add sauce, toss 1 minute."], 'Chinese takeout at home', 2),
 ("Sausage and pepper skillet", ["4 GF sausages, sliced", "2 sweet peppers + 1 onion, sliced", "1 tbsp oil"], ["Brown sausage 6 minutes.", "Add peppers and onion; cook 6–8 minutes until soft.", "Sausage done at 160°F."], 'Dinner', 2),
 ("Ground beef taco skillet", ["1 lb ground beef", "2 tbsp Mild taco seasoning", "½ cup water", "1 cup cheddar"], ["Brown beef; drain.", "Add seasoning and water; simmer 5 minutes.", "Top with cheese; cover until melted."], 'Dinner', 4),
 ("Creamy tomato GF pasta", ["8 oz GF penne", "1 cup marinara", "½ cup cream", "Parmesan"], ["Cook pasta; drain.", "Warm marinara and cream together.", "Toss with pasta and Parmesan."], 'Dinner', 2),
 ("Grilled ham and cheese (stovetop)", ["2 slices GF bread", "2 slices ham", "2 slices cheddar", "Butter"], ["Butter outsides; fill.", "Cook on medium-low 3–4 minutes per side."], 'Lunch', 1),
 ("Hot chocolate (stovetop)", ["1 cup milk", "1 tbsp cocoa", "1 tbsp sugar", "Pinch of salt"], ["Whisk everything in a small pot over medium until steaming (don't boil)."], 'Drinks and smoothies', 1),
]:
    ST(n, ch, 15, ing, st, serves=sv)

# ---------- oven ----------
for n, ing, st, temp, mins, ch, sv in [
 ("Sheet pan honey garlic chicken and veggies", ["1½ lb chicken thighs", "3 cups broccoli + carrots", "Honey garlic sauce"], ["Oven 425°F. Toss everything on a lined sheet.", "Bake 25 minutes, stirring once; chicken to 165°F."], 425, 25, 'Dinner', 4),
 ("Sheet pan nachos", ["1 bag corn tortilla chips", "2 cups cheddar", "1 cup taco beef", "Toppings"], ["Oven 400°F. Layer chips, beef, cheese on a lined sheet.", "Bake 8–10 minutes."], 400, 10, 'Snacks', 4),
 ("Sheet pan pancakes (GF)", ["2 cups GF pancake batter", "Berries or chocolate chips"], ["Oven 425°F. Pour batter onto a greased lined sheet; scatter toppings.", "Bake 12–15 minutes. Cut into squares."], 425, 14, 'Breakfast', 4),
 ("Baked meatballs (big batch)", ["2 lb ground beef", "2 eggs", "⅔ cup GF breadcrumbs", "1 tsp salt", "1 tsp garlic powder"], ["Oven 400°F. Mix and roll 40 meatballs onto lined sheets.", "Bake 18–20 minutes to 160°F. Freeze extras."], 400, 20, 'Dinner', 8),
 ("Oven BBQ ribs", ["2 racks baby back ribs", "Rub: brown sugar, paprika, salt", "1 cup GF BBQ sauce"], ["Oven 300°F. Rub ribs, wrap in foil.", "Bake 2½ hours.", "Unwrap, brush sauce, bake 15 minutes at 425°F."], 300, 165, 'Dinner', 4),
 ("Baked potato bar", ["6 russet potatoes", "Toppings bar: cheese, bacon, sour cream, chili, broccoli"], ["Oven 425°F. Poke and oil potatoes.", "Bake 50–60 minutes directly on the rack."], 425, 55, 'Dinner', 6),
 ("Oven fries (big batch)", ["4 russet potatoes, cut into fries", "2 tbsp oil", "1 tsp salt"], ["Soak 30 minutes; dry well.", "Oven 425°F. Toss with oil; spread on 2 lined sheets.", "Bake 30–35 minutes, flipping halfway."], 425, 35, 'Sides and veggies', 4),
 ("GF brownies (9x9 pan)", ["1 box GF brownie mix + what the box asks for"], ["Oven to the box temperature.", "Bake in a greased 9x9 pan as directed."], 350, 30, 'Desserts', 9),
 ("Roasted root vegetables", ["4 carrots, 2 parsnips, 1 sweet potato, cubed", "2 tbsp oil", "1 tsp salt", "1 tbsp maple"], ["Oven 425°F. Toss on a lined sheet.", "Roast 30 minutes, stirring once; drizzle maple."], 425, 30, 'Sides and veggies', 4),
 ("Baked chicken drumsticks (big batch)", ["12 drumsticks", "2 tbsp oil", "2 tsp All-purpose chicken seasoning"], ["Oven 425°F. Rub drumsticks; lay on a rack over a sheet.", "Bake 40–45 minutes to 180°F."], 425, 45, 'Dinner', 6),
]:
    O(n, ch, temp, mins, ing, st, serves=sv)
