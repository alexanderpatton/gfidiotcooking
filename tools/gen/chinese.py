from common import R, set_step as S
CN = 'Chinese takeout at home'
GFN = "Gluten hides in regular soy sauce, oyster sauce, hoisin and many batters. This version uses GF tamari, rice vinegar and a cornstarch coating."

COAT = ["½ cup cornstarch", "1 egg, beaten", "1 cup GF panko"]
def crispy(name, prot, ptime, tk, sauce, sauce_line, extra_ing=None, extra_step=None, level='Medium', serves=2, intro='', tags=None, veg=True):
    ing = [prot, "½ tsp salt"] + COAT + ([("1 sweet bell pepper and ½ onion, 1-inch pieces" if veg else None)] if veg else []) + [sauce] + (extra_ing or [])
    ing = [i for i in ing if i]
    steps = ["Pat the meat dry and sprinkle with salt.",
             "Set out 3 bowls: cornstarch, beaten egg, panko. Coat each piece in cornstarch, then egg, then panko.",
             "Spread the pieces in basket 1 in one layer and spray with oil." + (" Toss the peppers and onion with a little oil and put them in basket 2." if veg else ''),
             (f"Basket 1: Air Fry at 400°F for {ptime} minutes. Basket 2: Roast at 380°F for 8 minutes. Press SYNC, then Start." if veg else S('Air Fry', 400, ptime)),
             "Shake halfway.", f"Check: {tk}.", sauce_line]
    if extra_step: steps.append(extra_step)
    steps.append("Toss everything together right before eating so it stays crunchy. Serve with rice or fried rice.")
    R(name, CN, 'Air Fry', 400, ptime, ing, steps, serves=serves, level=level, intro=intro or GFN, tags=(tags or []) + (['DualZone meal'] if veg else []))

crispy("Sweet and sour pork", "1 lb (450 g) pork loin or tenderloin, 1-inch cubes", 12, "pork at 145°F (63°C) or higher",
       "¾ cup Sweet and sour sauce (Sauces chapter)", "Warm the sweet and sour sauce in the microwave for 30 seconds.",
       extra_ing=["½ cup pineapple chunks"], extra_step="Add the pineapple to the sauce.", intro="The takeout classic, crispy and sticky, with no wheat anywhere. " + GFN)
crispy("Sweet and sour chicken", "1 lb (450 g) chicken breast, 1-inch cubes", 12, "chicken at 165°F (74°C)", "¾ cup Sweet and sour sauce", "Warm the sauce in the microwave for 30 seconds.", extra_ing=["½ cup pineapple chunks"])
crispy("Canadian-style chicken balls", "1 lb (450 g) chicken breast, 1½-inch chunks", 14, "chicken at 165°F (74°C)", "½ cup Sweet and sour sauce for dipping", "Warm the dipping sauce.", veg=False, intro="The Canadian Chinese restaurant favourite: crispy chicken with red sweet and sour sauce. " + GFN)
crispy("Mild orange chicken", "1 lb (450 g) chicken thighs, 1-inch pieces", 13, "chicken at 165°F (74°C)", "Sauce: ⅓ cup orange juice, 2 tbsp brown sugar, 1 tbsp GF tamari, 1 tbsp rice vinegar, 1 tsp cornstarch, zest of 1 orange",
       "Microwave the sauce ingredients 60–90 seconds, stirring every 30, until thick and glossy.", veg=False)
crispy("Honey sesame chicken", "1 lb (450 g) chicken breast, 1-inch pieces", 12, "chicken at 165°F (74°C)", "Sauce: 3 tbsp honey, 2 tbsp GF tamari, 1 tsp sesame oil, 1 tsp cornstarch, 2 tbsp water + 1 tsp sesame seeds",
       "Microwave the sauce 60 seconds, stirring every 20, until glossy.", veg=False)
crispy("Mild General-style chicken", "1 lb (450 g) chicken thighs, 1-inch pieces", 13, "chicken at 165°F (74°C)", "Sauce: 3 tbsp GF tamari, 3 tbsp brown sugar, 1 tbsp rice vinegar, ½ tsp garlic powder, pinch of ginger, 1 tsp cornstarch, 3 tbsp water",
       "Microwave the sauce 60–90 seconds, stirring every 30, until thick.", veg=False, intro="All the sweet, sticky flavour with none of the chili heat. " + GFN)
crispy("Lemon chicken", "2 chicken breasts, sliced in half sideways into cutlets", 12, "chicken at 165°F (74°C)", "Sauce: ⅓ cup lemon juice, 3 tbsp sugar, ⅓ cup water, 1 tbsp cornstarch, pinch of salt",
       "Microwave the sauce 90 seconds, stirring every 30, until thick and clear.", veg=False, extra_step="Slice the chicken into strips and pour the lemon sauce over.")
crispy("Mild ginger beef", "12 oz (340 g) flank steak, sliced into thin strips", 10, "beef browned and crispy at the edges", "Sauce: 3 tbsp brown sugar, 2 tbsp GF tamari, 2 tbsp rice vinegar, ½ tsp ground ginger, ½ tsp garlic powder, 1 tsp cornstarch, 3 tbsp water",
       "Microwave the sauce 60–90 seconds, stirring every 30.", intro="Calgary's famous Chinese-Canadian dish, made mild and gluten-free. " + GFN, level='Challenge')
crispy("Sweet and sour meatballs", "1 lb (450 g) ground pork mixed with 1 egg, 2 tbsp cornstarch, ½ tsp salt; rolled into 16 balls", 11, "meatballs at 160°F (71°C)", "¾ cup Sweet and sour sauce",
       "Warm the sauce. (Skip the panko coating for meatballs: cook them plain.)", extra_ing=["½ cup pineapple chunks"])

def stirfry(name, prot, ptime, tk, sauce, veg, level='Easy', tags=None, intro=''):
    R(name, CN, 'Air Fry', 400, ptime, [prot, "1 tbsp cornstarch", "1 tbsp GF tamari", veg, "1 tsp oil", "Sauce: " + sauce, "1 cup cooked rice per person"],
      ["Toss the meat with cornstarch and tamari. (The cornstarch gives it that silky takeout texture.)", "Put the meat in basket 1. Toss the veggies with oil and put them in basket 2.",
       f"Basket 1: Air Fry at 400°F for {ptime} minutes. Basket 2: Roast at 380°F for 8 minutes. Press SYNC, then Start.", "Shake both at the halfway beep.",
       "Microwave the sauce ingredients 45–60 seconds, stirring every 20, until thick.", f"Check: {tk}. Toss meat, veggies and sauce together and serve over rice."],
      serves=2, level=level, tags=(tags or []) + ['DualZone meal'], intro=intro or GFN)
stirfry("Mild Mongolian beef", "12 oz (340 g) flank steak, thin strips", 8, "beef cooked through", "3 tbsp GF tamari, 3 tbsp brown sugar, ½ tsp garlic powder, pinch of ginger, 1 tsp cornstarch, 3 tbsp water", "4 green onions, cut into 2-inch pieces")
stirfry("Cashew chicken", "1 lb (450 g) chicken breast, 1-inch pieces", 12, "chicken at 165°F (74°C)", "2 tbsp GF tamari, 1 tbsp honey, 1 tbsp rice vinegar, 1 tsp cornstarch, 2 tbsp water + ½ cup cashews", "1 cup celery and sweet pepper pieces", tags=['Try something new'])
stirfry("Pineapple chicken", "1 lb (450 g) chicken breast, 1-inch pieces", 12, "chicken at 165°F (74°C)", "¼ cup pineapple juice, 2 tbsp GF tamari, 1 tbsp brown sugar, 1 tsp cornstarch", "1 cup pineapple chunks and sweet peppers")
stirfry("Chicken and broccoli", "1 lb (450 g) chicken breast, 1-inch pieces", 12, "chicken at 165°F (74°C)", "3 tbsp GF tamari, 1 tbsp brown sugar, ½ tsp garlic powder, 1 tsp cornstarch, 3 tbsp water", "3 cups broccoli florets")
stirfry("Honey garlic pork", "1 lb (450 g) pork tenderloin, 1-inch pieces", 12, "pork at 145°F (63°C)", "3 tbsp honey, 2 tbsp GF tamari, ½ tsp garlic powder, 1 tsp cornstarch, 2 tbsp water", "1 cup snap peas and carrots")
stirfry("Mild Kung Pao-style chicken (no chili)", "1 lb (450 g) chicken thighs, 1-inch pieces", 13, "chicken at 165°F (74°C)", "2 tbsp GF tamari, 1 tbsp brown sugar, 1 tbsp rice vinegar, 1 tsp cornstarch, 2 tbsp water + ⅓ cup peanuts", "1 cup zucchini and sweet pepper pieces",
        intro="The peanuts and sweet-salty sauce, without the dried chilies. " + GFN)

FR = ["2 cups cold cooked rice (day-old works best)", "1 tbsp oil", "2 eggs, beaten", "½ cup frozen peas and carrots", "2 green onions, sliced", "2 tbsp GF tamari", "½ tsp sesame oil (optional)"]
for name, prot, mins in [("Pork fried rice", "1 cup diced cooked pork (leftover chops or tenderloin, or Chinese BBQ pork)", 14),
                         ("Chicken fried rice", "1 cup diced cooked chicken", 14), ("Egg fried rice", None, 12), ("Ham fried rice", "1 cup diced ham", 14),
                         ("Bacon fried rice", "4 slices bacon, chopped and cooked", 14), ("Beef fried rice", "1 cup diced cooked steak or ground beef", 14)]:
    R(name, CN, 'Bake', 350, mins, FR[:2] + ([prot] if prot else []) + FR[2:],
      ["Use cold rice from the fridge. Freshly cooked rice turns mushy.", "Grease a 6-inch pan. Stir together rice, oil, peas and carrots" + (", and the meat" if prot else "") + ".",
       "Put the pan in one basket. Bake at 350°F for 6 minutes, stirring once.", "Push the rice to the sides, pour the beaten eggs into the middle.",
       "Bake at 350°F for 3 minutes, then stir the egg through the rice, breaking it into bits.", "Stir in the tamari.",
       f"Bake at 350°F for {mins-9} more minutes until hot and a little crispy. Stir in green onions and sesame oil."],
      serves=2, level='Medium' if name.startswith('Pork') else 'Easy',
      intro=("Takeout fried rice is almost always made with regular soy sauce. GF tamari tastes the same. " if name.startswith('Pork') else '') + "Tip: double it and freeze portions.", tags=['Freezer-friendly'])

SR = "8 round rice paper wrappers (the clear Vietnamese kind; naturally gluten-free)"
for name, fill, lvl in [("Pork spring rolls", "½ lb (225 g) ground pork, cooked and crumbled", 'Challenge'), ("Chicken spring rolls", "1 cup finely chopped cooked chicken", 'Challenge'),
                        ("Veggie spring rolls", "½ cup extra shredded cabbage + ½ cup sliced mushrooms", 'Challenge'), ("Pork and cabbage egg rolls", "½ lb (225 g) ground pork + 1 cup extra coleslaw mix", 'Challenge')]:
    R(name, CN, 'Air Fry', 390, 12, [SR, fill, "2 cups coleslaw mix (shredded cabbage and carrots)", "2 green onions, sliced", "1 tbsp GF tamari", "½ tsp garlic powder", "1 tbsp oil for brushing", "Sweet and sour sauce or GF plum sauce for dipping"],
      ["Make the filling: cook raw pork first (Air Fry the crumbled pork in a 6-inch pan at 380°F for 8 minutes, stirring once) and drain the fat.",
       "Mix the meat with coleslaw mix, green onions, tamari and garlic powder. Microwave 1 minute to soften the cabbage. Let it cool.",
       "Fill a wide shallow dish with warm water. Dip one rice paper for 5 seconds until just bendy, then lay it on a damp cutting board.",
       "Put 3 tbsp filling near the bottom. Fold the bottom up, fold in both sides, then roll up tightly like a burrito.",
       "Repeat. Don't let finished rolls touch each other; they stick.", "Brush every roll all over with oil (this is what makes them crispy and blistered).",
       "Lay on parchment liners, 4 per basket, not touching. Press MATCH.", S('Air Fry', 390, 12, "Flip carefully at 7 minutes."),
       "Cool 3 minutes; they crisp up more. Dip in sweet and sour sauce."],
      makes=8, level=lvl, intro="Rice paper wrappers blister into a crackly shell in the air fryer. Regular spring roll and egg roll wrappers are wheat; these are not.",
      notes=["Freezer tip: freeze rolled, uncooked rolls on a tray (not touching), then bag them. Cook from frozen 15–16 minutes."], tags=['Freezer-friendly'])

R("Cream cheese rangoon bites", CN, 'Air Fry', 380, 7, ["8 rice paper wrappers, cut in half", "4 oz (115 g) cream cheese, soft", "1 green onion, finely sliced", "1 tsp sugar", "1 tbsp oil for brushing"],
  ["Mix cream cheese, green onion and sugar.", "Dip a rice paper half in warm water for 3 seconds.", "Put 1 tsp filling in the middle and fold into a small triangle or bundle.",
   "Brush with oil and lay on parchment, not touching.", S('Air Fry', 380, 7), "Cool 2 minutes and dip in sweet and sour sauce."],
  makes=16, level='Challenge', intro="Takeout rangoon usually has imitation crab (contains wheat) inside a wheat wrapper. This cream cheese version is fully gluten-free.")
R("Chinese BBQ pork (char siu-style)", CN, 'Roast', 380, 25, ["1 lb pork tenderloin", "Marinade: 3 tbsp GF hoisin-style sauce (Sauces chapter), 2 tbsp honey, 1 tbsp GF tamari, ½ tsp garlic powder, pinch of five-spice (optional)"],
  ["Mix the marinade. Coat the pork and marinate in the fridge at least 2 hours (overnight is best).", "Put the pork on a parchment liner in one basket. Keep the leftover marinade.",
   S('Roast', 380, 12), "Turn and brush with leftover marinade.", S('Roast', 380, 13), "Done at 145°F (63°C). Rest 5 minutes and slice thin. Use leftovers in Pork fried rice."],
  serves=3, level='Medium', intro="Sweet, sticky, red-edged pork. Regular hoisin contains wheat; use the homemade GF version.")
R("Honey garlic spareribs", CN, 'Air Fry', 370, 28, ["2 lb pork side ribs, cut into single ribs", "1 tsp salt", "½ cup Honey garlic sauce"],
  ["Season ribs with salt.", "Split between baskets; press MATCH.", S('Air Fry', 370, 22, "Flip at 11 minutes."), "Toss in honey garlic sauce.", S('Air Fry', 370, 6), "Done when tender and sticky."], serves=3, level='Medium')
R("Salt and pepper chicken wings (mild)", CN, 'Air Fry', 390, 24, ["2 lb chicken wings", "2 tbsp cornstarch", "1 tsp salt", "½ tsp black pepper", "2 green onions, sliced"],
  ["Pat wings dry. Toss with cornstarch, salt and pepper.", "Split between baskets; press MATCH.", S('Air Fry', 390, 24, "Shake at 12."), "Sprinkle with green onions. Done at 165°F or higher."], serves=2)
R("Rice noodle chow mein", CN, 'Bake', 360, 10, ["4 oz (115 g) rice noodles (vermicelli or pad thai), soaked per package", "1 cup cooked chicken or pork, sliced", "1 cup coleslaw mix", "2 green onions", "3 tbsp GF tamari", "1 tbsp brown sugar", "1 tbsp oil"],
  ["Soak the rice noodles in hot water until soft, then drain.", "Toss everything in a greased 6-inch pan.", S('Bake', 360, 10, "Stir every 3 minutes."), "Add a splash more tamari if you like it saltier."],
  serves=2, level='Medium', intro="Takeout chow mein noodles are wheat. Rice noodles make a great gluten-free swap.")
R("Egg foo young with GF gravy", CN, 'Bake', 330, 10, ["4 eggs", "½ cup bean sprouts or coleslaw mix", "¼ cup diced cooked ham or chicken", "2 green onions, sliced", "Gravy: ½ cup chicken broth (GF), 1 tbsp GF tamari, 2 tsp cornstarch"],
  ["Whisk the eggs, then stir in the veggies and meat.", "Pour into 2 greased ramekins or a greased 6-inch pan.", S('Bake', 330, 10), "Microwave the gravy 60 seconds, stirring every 20, until thick.", "Pour gravy over the egg foo young."],
  serves=2, level='Medium', tags=['Try something new'])
R("Takeout-style crispy beef strips", CN, 'Air Fry', 400, 9, ["12 oz (340 g) flank steak, thin strips", "3 tbsp cornstarch", "½ tsp salt", "⅓ cup Honey garlic sauce"],
  ["Toss beef with cornstarch and salt until coated.", "Spread in both baskets, spray with oil. Press MATCH.", S('Air Fry', 400, 9, "Shake at 5."), "Toss with warm sauce."], serves=2, level='Medium')
