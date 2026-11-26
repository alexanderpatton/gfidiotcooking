from common import R
M = 'Full DualZone meals'

# Mains: name, ing, prep steps, (button,temp,mins), mid-step, done
MAINS = {
 'wings': ("Crispy wings", ["½ lb (225 g) chicken wings, split", "1½ tsp cornstarch", "¼ tsp salt", "¼ tsp garlic powder"], ["Pat the wings very dry. Toss with cornstarch, salt and garlic powder."], ('Air Fry', 390, 24), "flip the wings", "Wings are done at 165°F (74°C) or higher.", "chicken"),
 'honeywings': ("Honey garlic wings", ["½ lb (225 g) chicken wings, split", "1½ tsp cornstarch", "¼ tsp salt", "1½ tbsp Honey garlic sauce"], ["Pat the wings dry and toss with cornstarch and salt."], ('Air Fry', 390, 24), "flip the wings", "Check 165°F, then toss the wings in the honey garlic sauce.", "chicken"),
 'bbqwings': ("BBQ wings", ["½ lb (225 g) chicken wings, split", "1½ tsp cornstarch", "¼ tsp salt", "2 tbsp GF BBQ sauce"], ["Pat dry and toss with cornstarch and salt."], ('Air Fry', 390, 24), "flip the wings", "Check 165°F, then toss in BBQ sauce.", "chicken"),
 'fingers': ("Chicken fingers", ["1 chicken breast, cut into strips", "2 tbsp GF flour", "1 egg, beaten", "½ cup GF panko", "¼ tsp salt"], ["Coat the strips in flour, then egg, then panko. Spray with oil."], ('Air Fry', 400, 10), "flip the fingers", "Done at 165°F (74°C).", "chicken"),
 'nuggets': ("Homemade nuggets", ["1 chicken breast, 1-inch cubes", "2 tbsp GF flour", "1 egg, beaten", "½ cup GF panko", "¼ tsp salt"], ["Coat the cubes in flour, egg, then panko. Spray with oil."], ('Air Fry', 400, 9), "shake the nuggets", "Done at 165°F (74°C).", "chicken"),
 'thighs': ("Honey garlic chicken thighs", ["2 boneless chicken thighs", "¼ tsp salt", "1 tbsp honey", "1 tbsp GF tamari", "¼ tsp garlic powder"], ["Mix honey, tamari and garlic powder. Season thighs with salt and coat them. Put a parchment liner in basket 1."], ('Air Fry', 380, 18), "flip the thighs", "Done at 165°F (74°C).", "chicken"),
 'bbqthighs': ("BBQ chicken thighs", ["2 boneless chicken thighs", "¼ tsp salt", "¼ tsp sweet paprika", "2 tbsp GF BBQ sauce"], ["Season the thighs with salt and paprika."], ('Air Fry', 380, 18), "flip and brush with BBQ sauce", "Done at 165°F (74°C).", "chicken"),
 'breast': ("Lemon herb chicken breast", ["1 chicken breast, pounded to 1 inch", "1 tsp oil", "¼ tsp salt", "½ tsp Italian seasoning", "Squeeze of lemon"], ["Rub the chicken with oil, salt and Italian seasoning."], ('Air Fry', 375, 17), "flip the chicken", "Done at 165°F (74°C). Squeeze lemon over it.", "chicken"),
 'drums': ("Golden drumsticks", ["3 chicken drumsticks", "1 tsp oil", "½ tsp salt", "½ tsp garlic powder", "½ tsp sweet paprika"], ["Pat dry and rub with oil and seasoning."], ('Roast', 380, 25), "turn the drumsticks", "Done at 165°F; best at 180°F (82°C).", "chicken"),
 'parm': ("Chicken Parmesan", ["1 chicken breast, sliced into 2 thin cutlets", "Breading: 2 tbsp GF flour, 1 egg, ½ cup GF panko + 2 tbsp Parmesan", "¼ cup pizza sauce", "¼ cup mozzarella"], ["Bread the cutlets: flour, egg, Parmesan panko. Spray with oil."], ('Air Fry', 380, 14), "flip, then spoon on sauce and cheese for the last 3 minutes", "Done at 165°F (74°C).", "chicken"),
 'burger': ("Cheeseburger", ["¼ lb (115 g) ground beef", "Pinch each salt, garlic powder, onion powder", "1 slice cheddar", "1 GF bun", "Toppings you like"], ["Mix beef and seasoning gently. Shape 1 patty ¾ inch thick with a thumb dent in the middle."], ('Air Fry', 370, 12), "flip the burger", "Done at 160°F (71°C). Add cheese for the last minute; toast the bun 1 minute.", "beef"),
 'baconburger': ("Bacon cheeseburger", ["¼ lb (115 g) ground beef", "Pinch of salt and garlic powder", "1 slice cheddar", "2 slices bacon", "1 GF bun"], ["Shape 1 patty. Lay the bacon beside it in the basket (it cooks in the same time)."], ('Air Fry', 370, 12), "flip the burger and bacon", "Done at 160°F (71°C). Cheese on for the last minute.", "beef"),
 'steak': ("Garlic butter steak", ["1 sirloin or strip steak (1 inch)", "½ tsp oil", "½ tsp coarse salt", "¼ tsp garlic powder", "1 tsp butter"], ["Pat the steak dry, rub with oil, salt and garlic powder."], ('Air Fry', 400, 11), "flip the steak", "130°F medium-rare to 150°F medium-well. Rest 5 minutes with the butter on top.", "beef"),
 'steakbites': ("Steak bites", ["6 oz (170 g) sirloin, 1-inch cubes", "½ tsp oil", "¼ tsp salt", "¼ tsp garlic powder", "1 tsp butter"], ["Toss the steak with oil, salt and garlic powder."], ('Air Fry', 400, 8), "shake the basket", "Toss with butter.", "beef"),
 'meatballs': ("BBQ meatballs", ["¼ lb (115 g) ground beef", "1 tbsp GF breadcrumbs", "1 tbsp beaten egg", "Pinch of salt", "2 tbsp GF BBQ sauce"], ["Mix the beef, crumbs, egg and salt. Roll 5 balls."], ('Air Fry', 380, 11), "shake the basket", "Done at 160°F. Toss in warm BBQ sauce.", "beef"),
 'meatloaf': ("Mini meatloaf", ["¼ lb (115 g) ground beef", "1 tbsp GF breadcrumbs", "1 tbsp milk", "Pinch of salt and onion powder", "1 tbsp ketchup + 1 tsp brown sugar"], ["Mix beef, crumbs, milk and seasoning. Shape a small loaf on parchment and spread ketchup mixed with brown sugar on top."], ('Bake', 350, 20), "check it is browning", "Done at 160°F (71°C). Rest 3 minutes.", "beef"),
 'chop': ("Brown sugar pork chop", ["1 boneless pork chop (1 inch)", "½ tsp oil", "½ tbsp brown sugar", "¼ tsp salt", "¼ tsp garlic powder"], ["Rub the chop with oil, then the sugar, salt and garlic powder."], ('Air Fry', 380, 12), "flip the chop", "Done at 145°F (63°C). Rest 3 minutes.", "pork"),
 'tenderloin': ("Maple pork tenderloin", ["½ pork tenderloin (about 8 oz)", "¼ tsp salt", "1 tbsp maple syrup + 1 tsp mustard"], ["Trim the silver skin. Season with salt and brush with maple-mustard."], ('Roast', 390, 18), "turn and brush again", "Done at 145°F (63°C). Rest 5 minutes and slice.", "pork"),
 'sausage': ("GF sausages", ["2 GF sausages (check label)"], ["Poke each sausage twice with a fork."], ('Roast', 380, 14), "roll the sausages", "Done at 160°F (71°C).", "pork"),
 'brats': ("Bratwurst", ["2 GF bratwurst", "1 GF bun"], ["Poke each brat twice with a fork."], ('Air Fry', 370, 14), "roll the brats", "Done at 160°F (71°C). Warm the bun 1 minute.", "pork"),
 'hotdog': ("Hot dogs", ["2 GF hot dogs", "2 GF hot dog buns"], ["Poke each hot dog twice."], ('Air Fry', 380, 6), "roll them", "Warm the buns in for the last minute.", "pork"),
 'kabob': ("Chicken kabobs", ["6 oz (170 g) chicken, 1-inch cubes", "½ sweet pepper, chunks", "1 tbsp Honey garlic sauce", "2 skewers, trimmed to fit"], ["Toss chicken with the sauce. Thread chicken and pepper onto skewers."], ('Roast', 390, 15), "turn the skewers", "Done at 165°F (74°C).", "chicken"),
 'beefkabob': ("Steak kabobs", ["6 oz (170 g) sirloin, 1-inch cubes", "4 mushrooms", "1 tbsp oil + pinch salt and garlic powder", "2 skewers"], ["Toss and thread onto skewers."], ('Roast', 400, 9), "turn the skewers", "Done when browned; medium is 140°F.", "beef"),
 'sspork': ("Sweet and sour pork", ["6 oz (170 g) pork loin, 1-inch cubes", "2 tbsp cornstarch", "1 egg, beaten", "½ cup GF panko", "¼ cup Sweet and sour sauce"], ["Coat the pork in cornstarch, egg, then panko. Spray with oil."], ('Air Fry', 400, 12), "shake the basket", "Check 145°F. Toss with warm sweet and sour sauce.", "pork"),
 'orange': ("Mild orange chicken", ["6 oz (170 g) chicken thigh, 1-inch pieces", "2 tbsp cornstarch", "¼ cup GF orange sauce (see Mild orange chicken)"], ["Toss chicken in cornstarch and spray with oil."], ('Air Fry', 400, 13), "shake the basket", "Check 165°F. Toss with warm orange sauce.", "chicken"),
 'teriyaki': ("Teriyaki chicken", ["6 oz (170 g) chicken thigh, 1-inch pieces", "2 tbsp Mild teriyaki sauce"], ["Toss the chicken with half the sauce."], ('Air Fry', 390, 13), "shake the basket", "Check 165°F. Toss with the rest of the sauce.", "chicken"),
 'fishsticks': ("Crispy GF fish sticks", ["5 oz (140 g) cod, cut into sticks", "2 tbsp GF flour", "1 egg", "½ cup GF panko"], ["Coat the cod in flour, egg, then panko. Spray with oil."], ('Air Fry', 400, 10), "flip gently", "Done when it flakes (145°F).", "fish"),
 'ribs': ("Honey garlic ribs", ["½ lb pork side ribs, cut into single ribs", "¼ tsp salt", "2 tbsp Honey garlic sauce"], ["Season the ribs with salt."], ('Air Fry', 370, 25), "flip and brush with sauce", "Done when tender and sticky.", "pork"),
}
SIDES = {
 'fries': ("fries", ["1 cup frozen GF fries (check label)"], ["Put the frozen fries in basket 2."], ('Max Crisp', 450, 18), "shake"),
 'sweetfries': ("sweet potato fries", ["½ sweet potato, cut into sticks", "1 tsp oil", "½ tsp cornstarch", "Pinch of salt"], ["Toss sweet potato with oil, cornstarch and salt."], ('Air Fry', 390, 15), "shake"),
 'tots': ("tater tots", ["1 cup frozen tater tots (check label)"], ["Put the tots in basket 2."], ('Max Crisp', 450, 15), "shake"),
 'babypot': ("Parmesan baby potatoes", ["6 baby potatoes, halved", "1 tsp oil", "Pinch of salt", "1 tbsp Parmesan"], ["Toss potatoes with oil and salt (add Parmesan when you shake them)."], ('Roast', 400, 20), "shake and sprinkle Parmesan"),
 'wedges': ("potato wedges", ["1 russet potato, 8 wedges", "1 tsp oil", "Pinch each salt, garlic powder, paprika"], ["Toss wedges with oil and seasoning."], ('Air Fry', 400, 20), "shake"),
 'smashed': ("smashed potatoes", ["5 baby potatoes, microwaved soft (5 minutes)", "1 tsp oil", "Pinch of salt"], ["Press each cooked potato flat with a glass. Brush with oil and salt."], ('Air Fry', 400, 15), "check the edges"),
 'carrots': ("honey-glazed carrots", ["1 cup carrot sticks or baby carrots", "1 tsp melted butter", "1 tsp honey", "Pinch of salt"], ["Toss carrots with butter, honey and salt."], ('Roast', 380, 16), "shake"),
 'broccoli': ("Parmesan broccoli", ["1½ cups broccoli florets", "1 tsp oil", "Pinch of salt", "1 tbsp Parmesan"], ["Toss broccoli with oil and salt."], ('Roast', 375, 9), "shake and add Parmesan"),
 'greenbeans': ("garlic green beans", ["1 cup green beans", "1 tsp oil", "Pinch of salt and garlic powder"], ["Toss beans with oil and seasoning."], ('Roast', 375, 9), "shake"),
 'corn': ("buttery corn on the cob", ["1 cob of corn, halved", "1 tsp melted butter", "Pinch of salt"], ["Brush the corn with butter and salt."], ('Roast', 390, 12), "turn the corn"),
 'foilveg': ("foil-packet veggies", ["1 cup mixed veggies (fresh or frozen)", "1 tsp butter", "Pinch of salt", "1 tbsp water"], ["Put veggies, butter, salt and water on foil and seal into a packet."], ('Bake', 375, 14), "leave it closed"),
 'peppers': ("roasted peppers and onions", ["1 sweet pepper + ½ onion, sliced", "1 tsp oil", "Pinch of salt"], ["Toss with oil and salt."], ('Roast', 380, 10), "shake"),
 'mushrooms': ("garlic butter mushrooms", ["6 mushrooms, halved", "1 tsp melted butter", "Pinch of garlic powder and salt"], ["Toss with butter and seasoning."], ('Roast', 380, 10), "shake"),
 'zucchini': ("Parmesan zucchini", ["1 small zucchini, ½-inch rounds", "1 tsp oil", "Pinch of salt", "1 tbsp Parmesan"], ["Toss with oil and salt."], ('Roast', 390, 10), "shake and add Parmesan"),
 'rice': ("crispy-edged fried rice", ["1 cup cold cooked rice", "1 tsp oil", "2 tbsp peas and carrots", "1 tsp GF tamari"], ["Mix everything in a greased small pan or foil boat."], ('Bake', 350, 12), "stir"),
 'onionrings': ("GF onion rings", ["½ sweet onion in rings", "2 tbsp GF flour", "1 egg", "½ cup GF panko"], ["Coat rings in flour, egg, then panko. Spray with oil."], ('Air Fry', 390, 10), "flip"),
 'sweetcubes': ("maple sweet potato cubes", ["1 small sweet potato, ¾-inch cubes", "1 tsp oil", "1 tsp maple syrup", "Pinch of salt"], ["Toss with oil and salt (maple goes on at the shake)."], ('Roast', 390, 18), "shake and drizzle maple"),
 'garlicbread': ("GF garlic bread", ["2 slices GF bread", "1 tbsp garlic butter"], ["Spread garlic butter on the bread."], ('Air Fry', 350, 5), "check browning"),
}
PAIRS = {
 'wings': ['fries', 'sweetfries', 'tots', 'carrots', 'wedges', 'onionrings', 'broccoli'], 'honeywings': ['rice', 'fries', 'broccoli', 'greenbeans'], 'bbqwings': ['fries', 'corn', 'sweetfries', 'tots'],
 'fingers': ['fries', 'sweetfries', 'carrots', 'tots', 'corn', 'broccoli'], 'nuggets': ['fries', 'tots', 'carrots', 'sweetfries', 'corn'],
 'thighs': ['rice', 'broccoli', 'greenbeans', 'carrots', 'babypot'], 'bbqthighs': ['corn', 'sweetcubes', 'wedges', 'carrots'], 'breast': ['babypot', 'greenbeans', 'zucchini', 'broccoli', 'carrots'],
 'drums': ['babypot', 'corn', 'carrots', 'wedges'], 'parm': ['garlicbread', 'zucchini', 'broccoli', 'greenbeans'],
 'burger': ['fries', 'sweetfries', 'onionrings', 'tots', 'wedges'], 'baconburger': ['fries', 'onionrings', 'sweetfries'],
 'steak': ['babypot', 'mushrooms', 'smashed', 'greenbeans', 'corn', 'wedges'], 'steakbites': ['babypot', 'smashed', 'mushrooms', 'broccoli'],
 'meatballs': ['smashed', 'greenbeans', 'corn', 'carrots'], 'meatloaf': ['babypot', 'carrots', 'greenbeans', 'corn'],
 'chop': ['babypot', 'sweetcubes', 'greenbeans', 'carrots', 'smashed'], 'tenderloin': ['sweetcubes', 'carrots', 'babypot', 'greenbeans'],
 'sausage': ['peppers', 'babypot', 'sweetcubes', 'zucchini', 'wedges'], 'brats': ['peppers', 'fries', 'wedges'], 'hotdog': ['fries', 'tots', 'corn'],
 'kabob': ['rice', 'zucchini', 'corn', 'babypot'], 'beefkabob': ['babypot', 'rice', 'corn'],
 'sspork': ['rice', 'broccoli', 'greenbeans'], 'orange': ['rice', 'broccoli', 'greenbeans'], 'teriyaki': ['rice', 'broccoli', 'peppers'],
 'fishsticks': ['fries', 'sweetfries', 'tots', 'carrots'], 'ribs': ['corn', 'fries', 'babypot', 'rice'],
}

def cook_line(b, setting):
    btn, t, m = setting
    return f"Basket {b}: " + (f"Max Crisp, {m} minutes" if btn == 'Max Crisp' else f"{btn} at {t}°F for {m} minutes")

for mk, sides in PAIRS.items():
    mname, ming, mprep, mset, mmid, mdone, kind = MAINS[mk]
    for sk in sides:
        sname, sing, sprep, sset, smid = SIDES[sk]
        name = f"{mname} with {sname}"
        steps = (["Main: " + s for s in mprep] + ["Side: " + s for s in sprep] +
                 [f"Put the {mname.lower()} in basket 1 and the {sname} in basket 2, each in a single layer.",
                  cook_line(1, mset) + ". " + cook_line(2, sset) + ". Press SYNC, then Start.",
                  f"When the fryer beeps halfway: {mmid} in basket 1, then {smid} in basket 2. Slide both baskets back in.",
                  mdone, "Plate it all up. Dinner's done, one appliance, no stove."])
        lvl = 'Medium' if ('panko' in ' '.join(ming + sing) or 'skewer' in ' '.join(ming).lower()) else 'Easy'
        tags = ['DualZone meal'] + (['Try something new'] if mk == 'fishsticks' else [])
        R(name, M, mset[0], mset[2], max(mset[2], sset[2]), ming + [("Side: " + x) for x in sing], steps, serves=1,
          spec=f"Basket 1: {mset[0]}{'' if mset[0]=='Max Crisp' else f' {mset[1]}°F'} · Basket 2: {sset[0]}{'' if sset[0]=='Max Crisp' else f' {sset[1]}°F'} · {max(mset[2], sset[2])} min",
          intro=f"A whole meal for one, finished together: {mname.lower()} in one basket, {sname} in the other.", level=lvl, tags=tags)
