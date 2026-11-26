from common import R
def M(name, ch, mins, ing, steps, serves=1, level='Easy', intro='', tags=None):
    R(name, ch, 'Microwave', 0, mins, ing, steps, serves=serves, spec=f"Microwave · about {mins} min", level=level, intro=intro, tags=tags, appliance='Microwave',
      notes=["Microwaves vary: these times are for about 1000 W. Use microwave-safe dishes only, never metal or foil."])
def O(name, ch, temp, mins, ing, steps, serves=2, level='Easy', intro='', tags=None):
    R(name, ch, 'Oven', temp, mins, ing, steps, serves=serves, spec=f"Oven · {temp}°F ({int(round((temp-32)*5/9/5)*5)}°C) · {mins} min", level=level, intro=intro, tags=tags, appliance='Oven')
def ST(name, ch, mins, ing, steps, serves=2, level='Easy', intro='', tags=None):
    R(name, ch, 'Stove', 0, mins, ing, steps, serves=serves, spec=f"Stove · about {mins} min", level=level, intro=intro, tags=tags, appliance='Stove')

# --- Microwave ---
M("Fluffy microwave scrambled eggs", 'Breakfast', 2, ["2 eggs", "2 tbsp milk", "Pinch of salt", "1 tbsp shredded cheese (optional)"],
  ["Whisk eggs, milk and salt in a greased mug or bowl.", "Microwave 45 seconds. Stir.", "Microwave 30 more seconds, stir, then 15-second bursts until just set (they keep cooking).", "Stir in cheese."])
M("Microwave baked potato", 'Sides and veggies', 8, ["1 russet potato", "Butter, sour cream, cheese, bacon bits"],
  ["Scrub and poke the potato 6 times with a fork.", "Microwave on a plate 5 minutes. Flip it over.", "Microwave 3–4 more minutes until a knife slides in.", "Want crispy skin? Air Fry at 400°F for 5 minutes after."])
M("Steamed broccoli in 3 minutes", 'Sides and veggies', 3, ["2 cups broccoli florets", "2 tbsp water", "1 tsp butter", "Pinch of salt"],
  ["Put broccoli and water in a microwave bowl. Cover with a plate.", "Microwave 2½–3 minutes until bright green and tender.", "Careful: hot steam. Drain and toss with butter and salt."])
M("Steamed carrots with honey butter", 'Sides and veggies', 5, ["2 cups baby carrots", "2 tbsp water", "1 tsp butter", "1 tsp honey"],
  ["Carrots and water in a covered bowl.", "Microwave 4–5 minutes, stirring halfway.", "Drain and toss with butter and honey."])
M("Mug mac and cheese", 'Lunch', 5, ["⅓ cup GF elbow macaroni", "½ cup water", "Pinch of salt", "2 tbsp milk", "¼ cup shredded cheddar"],
  ["Put pasta, water and salt in a large mug (it bubbles up).", "Microwave 2 minutes, stir, then 1-minute bursts until the pasta is tender (4–5 minutes total). Add a splash of water if dry.", "Stir in milk and cheese until melted."], intro="GF pasta can take a little longer; keep checking.")
M("Microwave rice (perfect every time)", 'Sides and veggies', 15, ["1 cup long-grain white rice, rinsed", "2 cups water", "½ tsp salt"],
  ["Put rice, water and salt in a large microwave bowl (it foams).", "Microwave uncovered 10 minutes.", "Cover and microwave 4 more minutes at 50% power.", "Let it sit covered 5 minutes, then fluff."], serves=3)
M("Microwave nachos", 'Snacks', 2, ["Handful of plain corn tortilla chips", "½ cup shredded cheddar", "Mild salsa, sour cream"],
  ["Spread chips on a plate in a single layer. Cover with cheese.", "Microwave 45–60 seconds until melted.", "Add toppings. (The air fryer version is crunchier!)"])
M("Chocolate mug cake", 'Desserts', 2, ["4 tbsp GF flour", "3 tbsp sugar", "2 tbsp cocoa", "¼ tsp baking powder", "3 tbsp milk", "2 tbsp oil", "1 tbsp chocolate chips"],
  ["Stir everything in a large mug until smooth.", "Microwave 70–90 seconds; the top should look set.", "Cool 1 minute. Top with ice cream."])
M("Mug omelette", 'Breakfast', 2, ["2 eggs", "2 tbsp milk", "2 tbsp diced ham", "2 tbsp shredded cheese", "1 tbsp diced pepper"],
  ["Whisk everything in a greased mug.", "Microwave 1 minute, stir, then 30-second bursts until set (about 2 minutes total)."])
M("Quick oatmeal", 'Breakfast', 3, ["½ cup GF quick oats", "1 cup milk or water", "Pinch of salt", "Maple, brown sugar, cinnamon, berries"],
  ["Mix oats, milk and salt in a big bowl (it bubbles up).", "Microwave 1½–2 minutes, stirring halfway.", "Rest 1 minute; add toppings."])
M("Reheat leftovers properly", 'Lunch', 3, ["Leftovers"],
  ["Spread food out on a plate, thicker parts to the outside.", "Cover loosely with a damp paper towel.", "Heat 1 minute, stir or turn, then 30-second bursts until steaming hot all through (165°F / 74°C).", "Crispy things (wings, fries, pizza) are better reheated in the air fryer."])
M("Microwave corn on the cob", 'Sides and veggies', 4, ["1 cob of corn, husk on", "Butter and salt"],
  ["Microwave the cob in its husk 4 minutes.", "Let it cool 1 minute. Cut off the stem end and squeeze from the top: it slides out clean, silk and all.", "Butter and salt."], tags=['Try something new'])
M("Microwave sweet potato", 'Sides and veggies', 7, ["1 sweet potato", "Butter, cinnamon, maple syrup"], ["Poke 6 times with a fork.", "Microwave 4 minutes, flip, then 2–3 more until soft.", "Split and add butter, cinnamon and maple."])
M("S'mores dip (microwave)", 'Desserts', 2, ["½ cup chocolate chips", "1 cup mini marshmallows", "GF graham crackers"], ["Put chips in a small bowl, marshmallows on top.", "Microwave 45–60 seconds until puffed.", "Dip GF graham crackers."])

# --- Oven ---
O("Sheet pan sausage and veggies", 'Dinner', 425, 25, ["4 GF sausages, sliced", "1 lb baby potatoes, halved", "2 cups broccoli", "1 sweet pepper, chunks", "2 tbsp oil", "1 tsp salt", "1 tsp Italian seasoning"],
  ["Heat the oven to 425°F. Line a baking sheet with parchment.", "Toss potatoes with half the oil and seasoning; spread on the sheet and bake 10 minutes.", "Add sausage and veggies tossed with the rest of the oil.", "Bake 15 more minutes until sausage hits 160°F and potatoes are crispy."], serves=3)
O("Sheet pan chicken fajitas (mild)", 'Dinner', 425, 20, ["1 lb chicken breast, thin strips", "2 sweet peppers + 1 onion, sliced", "2 tbsp oil", "2 tbsp Mild taco seasoning", "Corn tortillas and toppings"],
  ["Oven to 425°F. Line a sheet with parchment.", "Toss everything with oil and seasoning and spread out.", "Bake 18–20 minutes, stirring once. Chicken done at 165°F.", "Serve in warm tortillas."], serves=3)
O("Oven roast beef (eye of round)", 'Dinner', 375, 75, ["3 lb (1.4 kg) eye of round roast", "1 tbsp oil", "1½ tsp salt", "1 tsp garlic powder"],
  ["Take the roast out 1 hour before. Oven to 375°F.", "Rub with oil, salt and garlic. Put on a rack in a roasting pan.", "Roast about 20 minutes per lb, until 135°F inside for medium-rare (about 1 hour).", "Rest 15 minutes, then slice very thin across the grain."], serves=6, level='Medium', intro="Your roast beef dinners and sandwiches.")
O("Baked chicken thighs with potatoes", 'Dinner', 425, 40, ["6 bone-in chicken thighs", "1½ lb potatoes, cubed", "2 tbsp oil", "2 tsp All-purpose chicken seasoning"],
  ["Oven to 425°F.", "Toss potatoes with half the oil and seasoning in a big baking dish.", "Rub thighs with the rest; nestle skin-up on the potatoes.", "Bake 40 minutes until thighs reach 175°F and skin is crisp."], serves=4)
O("GF lasagna (store-bought, Compliments)", 'Dinner', 375, 70, ["1 Compliments Gluten-Free frozen lasagna (1 kg)"],
  ["Follow the box: usually oven at 375°F, covered, from frozen.", "Uncover for the last 15 minutes.", "Rest 10 minutes before cutting. Freeze extra portions; reheat in the microwave."], serves=4, intro="Safeway's house-brand gluten-free lasagna is too big for the air fryer, so this one's for the oven.", tags=['Safeway find'])
O("Big batch chocolate chip cookies", 'Desserts', 350, 11, ["1 cup soft butter", "1½ cups brown sugar", "2 eggs", "2½ cups GF flour (with xanthan gum)", "1 tsp baking soda", "½ tsp salt", "2 cups chocolate chips"],
  ["Oven to 350°F; line sheets with parchment.", "Beat butter and sugar; add eggs; stir in flour, soda, salt, then chips. Chill 30 minutes.", "Scoop 2-tbsp balls, 2 inches apart.", "Bake 10–11 minutes. Cool on the sheet 10 minutes."], serves=3, tags=['Freezer-friendly'])
O("Oven-baked GF pizza", 'Lunch', 450, 12, ["1 GF pizza crust", "½ cup pizza sauce", "1½ cups mozzarella", "Toppings"], ["Oven to 450°F.", "Top the crust.", "Bake on a sheet or pizza stone 10–12 minutes until bubbly."], serves=2)
O("Oven baked mac and cheese", 'Dinner', 375, 25, ["3 cups GF macaroni, cooked 2 minutes short", "2 cups milk", "3 cups shredded cheddar", "2 tbsp cornstarch", "Topping: ½ cup GF panko + 2 tbsp butter"],
  ["Oven to 375°F.", "Whisk milk and cornstarch in a pot on medium until thick; stir in 2½ cups cheese.", "Mix with pasta in a baking dish; top with remaining cheese and buttery panko.", "Bake 20–25 minutes until bubbling."], serves=6, level='Medium')
O("Roast chicken (whole)", 'Dinner', 425, 75, ["1 whole chicken (4 lb)", "2 tbsp melted butter", "2 tsp salt", "1 tsp garlic powder", "1 lemon, halved"],
  ["Oven to 425°F. Pat the chicken very dry.", "Put lemon inside. Brush with butter; season all over.", "Roast breast-up in a pan about 70–80 minutes, until the thigh reads 175°F.", "Rest 15 minutes before carving."], serves=4, level='Challenge', tags=['Try something new'])

# --- Stove ---
ST("Pan-fried crispy chicken cutlets", 'Dinner', 15, ["2 chicken breasts, sliced into thin cutlets", "Breading: GF flour, 1 egg, GF panko", "3 tbsp oil"],
   ["Bread the cutlets: flour, egg, panko.", "Heat oil in a large frying pan on medium-high until it shimmers.", "Fry 3–4 minutes per side until golden and 165°F inside.", "Drain on paper towel. (Air fryer version uses far less oil.)"], level='Medium')
ST("Stovetop pork fried rice", 'Chinese takeout at home', 12, ["2 cups cold cooked rice", "1 cup diced cooked pork", "2 eggs, beaten", "½ cup peas and carrots", "2 green onions", "2 tbsp GF tamari", "1 tbsp oil", "1 tsp sesame oil"],
   ["Heat oil in a large pan or wok on high.", "Scramble the eggs 1 minute; push to the side.", "Add pork, peas and carrots; stir 2 minutes.", "Add rice; press flat and let it crisp 1 minute, then stir. Repeat twice.", "Stir in tamari, sesame oil and green onions."], intro="The classic wok-style method, for when you want it fast and smoky.")
ST("Spaghetti with meat sauce (GF)", 'Dinner', 25, ["8 oz GF spaghetti", "½ lb ground beef", "1 jar (650 mL) marinara (check label)", "½ tsp Italian seasoning", "Parmesan"],
   ["Boil a big pot of salted water. Cook GF spaghetti as the package says, stirring often (GF pasta sticks). Drain.", "Meanwhile brown the beef in a pan 6–7 minutes; drain the fat.", "Add sauce and seasoning; simmer 10 minutes.", "Serve over pasta with Parmesan."], serves=3)
ST("Classic grilled cheese (stovetop)", 'Lunch', 8, ["2 slices GF bread", "1 tbsp soft butter", "2 slices cheddar"], ["Butter one side of each slice.", "Pan on medium-low. Bread butter-side down, cheese in the middle, top slice butter-side up.", "Cook 3–4 minutes per side, pressing gently, until golden and melted."], serves=1)
ST("Fluffy GF pancakes (stovetop)", 'Breakfast', 15, ["GF pancake batter (see Magic Bullet recipe)", "Butter for the pan", "Maple syrup"], ["Heat a non-stick pan on medium. Rub with butter.", "Pour ¼ cup batter per pancake.", "Flip when bubbles pop on top (2 minutes); cook 1 more minute.", "Keep warm on a plate under foil."], serves=2)
ST("Bacon and eggs (stovetop)", 'Breakfast', 12, ["4 slices bacon", "2 eggs", "Pinch of salt"], ["Lay bacon in a cold pan; turn to medium. Cook 8–10 minutes, flipping, until crisp. Drain.", "Pour off most of the fat. Crack in the eggs; cook 2–3 minutes (cover for set yolks)."], serves=1)
ST("Steak in a pan with garlic butter", 'Dinner', 12, ["1 strip steak (1 inch)", "1 tsp oil", "Salt", "1 tbsp butter", "¼ tsp garlic powder"],
   ["Pat dry and salt well. Heat oil in a heavy pan on high until smoking.", "Sear 3–4 minutes per side.", "Add butter and garlic; spoon over the steak for 1 minute.", "130°F medium-rare to 150°F medium-well. Rest 5 minutes."], serves=1, level='Medium')
ST("Stovetop GF chicken alfredo", 'Dinner', 20, ["8 oz GF fettuccine or penne", "1 cooked chicken breast, sliced", "1 cup cream", "2 tbsp butter", "¾ cup grated Parmesan", "¼ tsp garlic powder"],
   ["Cook pasta; save ½ cup pasta water.", "Melt butter in a pan; add cream and garlic; simmer 3 minutes.", "Stir in Parmesan until smooth. Add pasta, chicken and splashes of pasta water until silky."], serves=2, level='Medium')
ST("Quesadilla in a pan", 'Lunch', 8, ["2 GF tortillas", "½ cup shredded cheese", "Fillings: cooked chicken, ham or beans"], ["Pan on medium. Tortilla in, cheese and fillings on half, fold over.", "Cook 2–3 minutes per side until golden and melted."], serves=1)
ST("Stovetop sweet and sour chicken", 'Chinese takeout at home', 20, ["1 lb chicken breast, cubes", "½ cup cornstarch", "1 egg", "3 tbsp oil", "¾ cup Sweet and sour sauce", "1 sweet pepper + ½ cup pineapple"],
   ["Dip chicken in egg, then cornstarch.", "Heat oil in a large pan on medium-high; fry chicken in batches 5–6 minutes until golden and 165°F.", "Add pepper and pineapple 2 minutes, then the sauce; toss to coat."], serves=3, level='Medium')
