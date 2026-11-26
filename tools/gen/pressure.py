from common import R
PC = 'Pressure cooker'
NR = "natural release"
SAFE = ["Pressure cooker rules: always use at least 1 cup of thin liquid, never fill past the ⅔ line (½ for rice and beans), and only open the lid once the float valve has dropped.",
        "Thicken sauces AFTER cooking (cornstarch mixed with cold water, on Sauté). Thick sauces before cooking can trigger a BURN warning."]
def P(name, chapter, mins, release, ing, steps, serves=4, level='Easy', intro='', tags=None, extra=10, notes=None):
    rel = f"{release} 10 min" if release == NR else "quick release"
    total = mins + (10 if release == NR else 2) + extra + 5
    spec = f"Pressure cook High · {mins} min + {rel} · about {total} min total"
    R(name, chapter, 'Pressure cook', 0, total, ing, steps, serves=serves, spec=spec, level=level, intro=intro, tags=tags, notes=(notes or []) + SAFE[:1], appliance='Pressure cooker')
def seal(mins, release):
    r = ("Let the pressure come down on its own for 10 minutes (natural release), then carefully turn the valve to Venting to release the rest. Keep your hand and face away from the steam."
         if release == NR else "When it beeps, carefully turn the valve to Venting (quick release). Use a spoon to push it and keep your hand away from the steam.")
    return [f"Put the lid on and turn the valve to Sealing. Choose Pressure Cook (or Manual) on High for {mins} minutes. It takes about 10 minutes to come up to pressure before the countdown starts.", r]

P("Pressure cooker pot roast with potatoes and carrots", 'Dinner', 60, NR, ["2½ lb (1.1 kg) beef chuck roast", "1 tsp salt", "½ tsp garlic powder", "1 tbsp oil", "1½ cups GF beef broth", "1 tbsp GF Worcestershire (or GF tamari)", "1 lb (450 g) baby potatoes", "4 carrots, cut into 2-inch pieces", "1 onion, quartered", "2 tbsp cornstarch + 2 tbsp cold water"],
  ["Pat the roast dry and rub with salt and garlic powder.", "Press Sauté. Add oil. When hot, brown the roast 4 minutes per side. Press Cancel.",
   "Pour in the broth and Worcestershire and scrape the brown bits off the bottom with a wooden spoon (this prevents a BURN warning).", "Put the onion around the roast."] + seal(60, NR) +
  ["Add potatoes and carrots on top of the roast. Seal again and Pressure Cook on High for 4 more minutes, then quick release.", "Lift out the meat and veggies. Press Sauté, stir in the cornstarch mix, and simmer 1–2 minutes until it's gravy.", "Slice or pull apart the beef. Pour gravy over everything."],
  serves=6, level='Medium', intro="Tender, fall-apart roast beef with gravy. Leftovers make great sandwiches and nachos.", tags=['Freezer-friendly'], extra=20)
P("Beef stew", 'Dinner', 35, NR, ["2 lb (900 g) stewing beef, 1-inch cubes", "2 tbsp GF flour", "1 tsp salt", "1 tbsp oil", "1 onion, diced", "3 carrots, chopped", "3 potatoes, 1-inch cubes", "2 cups GF beef broth", "2 tbsp tomato paste", "1 tsp dried thyme", "1 bay leaf"],
  ["Toss the beef with GF flour and salt.", "Press Sauté, add oil, brown the beef in 2 batches (3–4 minutes each). Set aside.", "Add onion and cook 2 minutes. Pour in the broth and scrape the bottom clean.",
   "Add beef, tomato paste, thyme, bay leaf, carrots and potatoes. Stir."] + seal(35, NR) + ["Remove the bay leaf. Stir and serve. Thicken on Sauté with a cornstarch slurry if you want it thicker."],
  serves=4, intro="Ben's GF Cookbook has a slow cooker version; this one's done in under an hour.", tags=['Freezer-friendly'], extra=15)
P("Shredded chicken (for tacos, wraps, rice bowls)", 'Dinner', 10, NR, ["2 lb (900 g) boneless chicken breasts or thighs", "1 cup GF chicken broth", "1 tsp salt", "½ tsp garlic powder"],
  ["Put the chicken in the pot. Sprinkle with salt and garlic powder. Pour broth around it."] + seal(10, NR) + ["Check 165°F. Shred with 2 forks right in the pot and stir in some of the liquid.", "Use it in tacos, quesadillas, wraps or BBQ sandwiches. Freezes well in portions."],
  serves=6, intro="Cook once, eat all week: the base for quesadillas, taquitos, nachos and rice bowls in this app.", tags=['Freezer-friendly'])
P("BBQ pulled pork", 'Dinner', 60, NR, ["3 lb (1.4 kg) pork shoulder (butt), cut into 4 chunks", "1 tbsp brown sugar", "1 tsp salt", "1 tsp sweet paprika", "1 cup GF chicken broth or apple juice", "1 cup GF BBQ sauce", "GF buns"],
  ["Rub the pork with sugar, salt and paprika.", "Put the pork in the pot and pour the broth around it (not over the rub)."] + seal(60, NR) +
  ["Lift out the pork and shred it with 2 forks, throwing away big fatty bits.", "Pour out most of the liquid, put the pork back and stir in BBQ sauce.", "Pile on GF buns. For crispy edges: spread on parchment and Air Fry at 400°F for 4 minutes."],
  serves=8, intro="Pressure cook it tender, then crisp it in the air fryer if you like.", tags=['Freezer-friendly'], extra=10)
P("Mild beef chili", 'Dinner', 15, NR, ["1 lb (450 g) lean ground beef", "1 onion, diced", "1 can (796 mL) diced tomatoes", "1 can (540 mL) kidney beans, drained", "1 cup GF beef broth", "2 tbsp Mild taco seasoning", "1 tsp brown sugar"],
  ["Press Sauté. Brown the beef and onion 6 minutes, breaking it up. Drain the fat.", "Pour in the broth and scrape the bottom clean.", "Add beans and seasoning. Pour tomatoes on TOP and don't stir (prevents BURN)."] + seal(15, NR) + ["Stir and serve with cheese, sour cream and corn chips."],
  serves=6, intro="All chili flavour, no chili heat. Great on baked potatoes and hot dogs too.", tags=['Freezer-friendly'])
P("Chicken and rice", 'Dinner', 8, NR, ["1 lb (450 g) chicken thighs, 1-inch pieces", "1½ cups long-grain white rice, rinsed", "1¾ cups GF chicken broth", "1 cup frozen peas and carrots", "1 tsp salt", "½ tsp garlic powder", "1 tbsp butter"],
  ["Press Sauté, melt butter and brown the chicken 3 minutes.", "Pour in broth and scrape the bottom.", "Add rice, salt and garlic powder. Push the rice down under the liquid. Don't stir."] + seal(8, NR) + ["Stir in frozen peas and carrots; put the lid back on for 5 minutes to warm them."],
  serves=4, intro="A one-pot dinner. Rice is naturally gluten-free.")
P("Perfect white rice", 'Sides and veggies', 4, NR, ["1 cup long-grain white rice", "1 cup water", "½ tsp salt", "1 tsp butter"],
  ["Rinse the rice in a strainer until the water runs clear.", "Put rice, water, salt and butter in the pot."] + seal(4, NR) + ["Fluff with a fork."], serves=3, extra=0)
P("Fluffy mashed potatoes", 'Sides and veggies', 8, 'quick', ["2 lb (900 g) yellow potatoes, peeled and cut into 2-inch chunks", "1 cup water", "3 tbsp butter", "⅓ cup milk, warm", "½ tsp salt"],
  ["Put potatoes and water in the pot."] + seal(8, 'quick') + ["Drain the water. Mash with butter, milk and salt.", "Most instant mashed potato mixes are gluten-free but check; this is better anyway."], serves=4, extra=5)
P("Easy-peel hard-boiled eggs", 'Breakfast', 5, NR, ["6 eggs", "1 cup water"],
  ["Put the metal rack (trivet) in the pot with the water. Set the eggs on it."] + seal(5, NR)[:1] + ["Let it sit 5 minutes, then quick release.", "Move eggs to a bowl of ice water for 5 minutes. The shells slip right off."],
  serves=6, extra=0)
P("Steel-cut oats", 'Breakfast', 10, NR, ["1 cup GF steel-cut oats", "3 cups water", "Pinch of salt", "Maple syrup, cinnamon, berries"],
  ["Spray the inside of the pot with oil (stops foaming).", "Add oats, water and salt."] + seal(10, NR) + ["Stir. Top with maple, cinnamon and fruit. Keeps 5 days in the fridge."], serves=4, intro="Use oats labelled gluten-free only.")
P("Mac and cheese in 4 minutes", 'Lunch', 4, 'quick', ["2 cups GF elbow macaroni", "2 cups water", "½ tsp salt", "1 tbsp butter", "½ cup milk", "1½ cups shredded cheddar"],
  ["Put pasta, water, salt and butter in the pot. Push the pasta under the water."] + seal(4, 'quick') + ["Stir in milk, then cheese, a handful at a time, until creamy."],
  serves=3, intro="GF pasta can go mushy; 4 minutes and a quick release keeps it right.", extra=0)
P("Chicken noodle soup", 'Lunch', 8, NR, ["1 lb (450 g) chicken thighs", "2 carrots + 2 celery stalks, sliced", "1 onion, diced", "6 cups GF chicken broth", "1 tsp salt", "1 tsp dried thyme", "2 cups GF pasta, cooked separately"],
  ["Put everything except pasta in the pot."] + seal(8, NR) + ["Lift out the chicken, shred it and put it back.", "Add cooked GF pasta to each bowl and ladle soup over (pasta stored separately stays firm)."],
  serves=6, tags=['Freezer-friendly'])
P("Creamy potato and bacon soup", 'Lunch', 8, NR, ["4 slices bacon, chopped", "1 onion, diced", "3 lb (1.4 kg) potatoes, peeled and cubed", "4 cups GF chicken broth", "1 cup milk", "1 cup shredded cheddar", "½ tsp salt"],
  ["Press Sauté and cook bacon until crisp; remove and save.", "Cook onion 2 minutes. Add broth and scrape the bottom.", "Add potatoes and salt."] + seal(8, NR) +
  ["Mash some potatoes in the pot for a thick soup. Stir in milk and cheese.", "Top with the bacon."], serves=6)
P("Butter chicken (mild)", 'Dinner', 8, NR, ["1½ lb (680 g) chicken thighs, 1-inch pieces", "1 can (796 mL) crushed tomatoes", "2 tbsp butter", "1 tsp garam masala (mild, no chili)", "1 tsp sweet paprika", "½ tsp garlic powder", "1 tsp salt", "½ cup whipping cream", "Rice to serve"],
  ["Put chicken and spices in the pot. Pour tomatoes on TOP; don't stir.", "Add butter on top."] + seal(8, NR) + ["Stir in cream. Press Sauté 3 minutes to thicken a bit.", "Serve over rice."],
  serves=4, tags=['Try something new'], intro="Creamy and mild. Check that your garam masala has no chili in it.")
P("Pressure cooker honey garlic chicken", 'Dinner', 10, NR, ["2 lb (900 g) boneless chicken thighs", "⅓ cup honey", "⅓ cup GF tamari", "½ cup water", "1 tsp garlic powder", "2 tbsp cornstarch + 2 tbsp cold water"],
  ["Mix honey, tamari, water and garlic powder in the pot. Add chicken and coat."] + seal(10, NR) + ["Remove chicken. Press Sauté, stir in cornstarch mix and simmer 2 minutes until thick.", "Pour sauce over chicken. Optional: Air Fry the thighs at 400°F for 4 minutes for sticky edges."],
  serves=4)
P("Pressure cooker ribs, air fryer finish", 'Dinner', 25, NR, ["1 rack baby back ribs, cut into 4 pieces", "1 tsp salt", "1 cup water or apple juice", "½ cup GF BBQ sauce"],
  ["Remove the membrane from the bone side. Season with salt.", "Put the rack in the pot with the water; stand the ribs up on their edges."] + seal(25, NR) +
  ["Brush ribs with BBQ sauce.", "Air Fry at 400°F for 6–8 minutes, until sticky and caramelized."], serves=2, level='Medium', intro="Fall-off-the-bone in half the time; the air fryer gives the glaze.", extra=10)
P("Mild chicken tortilla soup", 'Lunch', 10, NR, ["1 lb (450 g) chicken breasts", "1 can (796 mL) diced tomatoes", "1 can (540 mL) black beans, drained", "1 cup corn", "4 cups GF chicken broth", "2 tbsp Mild taco seasoning", "Corn tortilla chips, cheese, sour cream"],
  ["Put chicken, broth, beans, corn and seasoning in the pot. Tomatoes on top."] + seal(10, NR) + ["Shred the chicken in the pot.", "Serve topped with crushed chips, cheese and sour cream."], serves=6, tags=['Try something new'])
P("Beef stroganoff with GF noodles", 'Dinner', 12, NR, ["1½ lb (680 g) beef sirloin, thin strips", "8 oz mushrooms, sliced", "1 onion, diced", "1½ cups GF beef broth", "1 tbsp GF Worcestershire", "½ cup sour cream", "2 tbsp cornstarch + 2 tbsp cold water", "GF egg noodles, cooked"],
  ["Press Sauté and brown the beef in batches. Add onion and mushrooms for 2 minutes.", "Pour in broth and Worcestershire; scrape the bottom."] + seal(12, NR) +
  ["Press Sauté, stir in cornstarch mix until thick. Turn off and stir in sour cream.", "Serve over GF noodles."], serves=4, level='Medium')
P("Chinese-style pork for fried rice (char siu-style)", 'Chinese takeout at home', 25, NR, ["2 lb (900 g) pork shoulder, 2-inch chunks", "½ cup GF hoisin-style sauce", "3 tbsp honey", "3 tbsp GF tamari", "½ cup water"],
  ["Mix sauces and water in the pot. Add pork and coat."] + seal(25, NR) + ["Lift out the pork. Brush with sauce from the pot.", "Air Fry at 400°F for 6 minutes for caramelized edges. Dice for Pork fried rice."],
  serves=6, level='Medium')
P("Sweet and sour meatballs (pressure cooker)", 'Chinese takeout at home', 6, 'quick', ["1 lb frozen GF meatballs (or homemade, uncooked)", "1 cup Sweet and sour sauce", "½ cup water", "1 cup pineapple chunks", "1 sweet pepper, chunks", "1 tbsp cornstarch + 1 tbsp water"],
  ["Pour water in the pot, add meatballs. Pour sauce over the top; don't stir."] + seal(6, 'quick') + ["Add pineapple and pepper. Press Sauté, stir in cornstarch mix, simmer 2 minutes.", "Serve over rice."], serves=4)
P("Broccoli cheddar soup", 'Lunch', 5, 'quick', ["4 cups broccoli florets", "1 carrot, grated", "½ onion, diced", "3 cups GF chicken broth", "1 cup milk", "2 cups shredded cheddar", "2 tbsp cornstarch + 2 tbsp water"],
  ["Put broccoli, carrot, onion and broth in the pot."] + seal(5, 'quick') + ["Press Sauté. Stir in cornstarch mix until thick, then milk and cheese until melted.", "Blend part of it smooth if you like (let it cool first)."], serves=4)
P("Corn on the cob (pressure cooker)", 'Sides and veggies', 2, 'quick', ["4 cobs of corn", "1 cup water", "Butter and salt"], ["Put the rack in with the water. Stand or stack the corn on it."] + seal(2, 'quick') + ["Butter and salt."], serves=4, extra=0)
P("Baked potatoes in 15 minutes", 'Sides and veggies', 15, NR, ["4 russet potatoes", "1 cup water"], ["Poke potatoes with a fork. Put the rack and water in the pot, potatoes on top."] + seal(15, NR) + ["For crispy skins: rub with oil and salt and Air Fry at 400°F for 6 minutes."], serves=4)
P("Ham and potato breakfast casserole", 'Breakfast', 20, NR, ["6 eggs", "½ cup milk", "2 cups frozen hash brown cubes", "1 cup diced ham", "1 cup shredded cheddar", "½ tsp salt", "1 cup water (for the pot)"],
  ["Grease a 7-inch round pan or dish that fits in your pot.", "Whisk eggs, milk and salt; stir in hash browns, ham and cheese. Pour into the pan and cover with foil.",
   "Put the rack and 1 cup water in the pot. Lower the pan onto the rack (a foil sling helps)."] + seal(20, NR) + ["Lift out carefully and cut into wedges."], serves=4, level='Medium')
P("Applesauce (no sugar needed)", 'Snacks', 5, NR, ["6 apples, peeled, cored and quartered", "½ cup water", "½ tsp cinnamon"], ["Put everything in the pot."] + seal(5, NR) + ["Mash or blend (let it cool first if using the Magic Bullet)."], serves=6, extra=5)
P("Cheesecake in the pressure cooker", 'Desserts', 30, NR, ["Crust: 1 cup GF graham crumbs + 3 tbsp melted butter", "16 oz (450 g) cream cheese, soft", "½ cup sugar", "2 eggs", "¼ cup sour cream", "1 tsp vanilla", "1½ cups water (for the pot)"],
  ["Press crust into a greased 7-inch springform pan.", "Beat cream cheese and sugar, then eggs one at a time, sour cream and vanilla. Pour over crust. Cover with foil.",
   "Rack and water in the pot; lower the pan in with a foil sling."] + seal(30, NR) + ["Cool on the counter 1 hour, then chill at least 4 hours."], serves=8, level='Challenge', extra=10)
