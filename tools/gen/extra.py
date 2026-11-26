from common import R, set_step as S
D, DS, B = 'Dinner', 'Desserts', 'Breakfast'
R("Crispy chicken tacos", D, 'Air Fry', 400, 10, ["4 crispy chicken fingers", "4 corn taco shells (check label)", "Shredded lettuce, cheddar, sour cream, mild salsa"],
  ["Cook the chicken fingers: " + S('Air Fry', 400, 8, "Flip at 4."), "Warm the taco shells in the basket for the last 2 minutes.", "Slice the chicken and fill the shells with chicken and toppings."], serves=2)
R("Classic hard-shell beef tacos", D, 'Bake', 375, 12, ["½ lb (225 g) ground beef", "1½ tbsp Mild taco seasoning", "3 tbsp water", "6 corn taco shells (check label)", "Lettuce, cheddar, tomato, sour cream"],
  ["Crumble the beef into a 6-inch pan.", S('Bake', 375, 9, "Break it up with a fork at 5."), "Pour off fat. Stir in seasoning and water.", S('Bake', 375, 2), "Warm shells: Air Fry at 350°F for 2 minutes. Fill and top."], serves=2)
R("Pulled BBQ chicken sliders", D, 'Air Fry', 380, 18, ["2 boneless chicken thighs", "½ tsp salt", "⅓ cup GF BBQ sauce", "4 GF slider buns", "Coleslaw (optional)"],
  ["Season the thighs.", S('Air Fry', 380, 16, "Flip at 8."), "Check 165°F. Shred with 2 forks and mix with BBQ sauce.", "Warm the buns 1 minute and fill."], serves=2)
R("Cheese-stuffed chicken breasts", D, 'Air Fry', 370, 20, ["2 chicken breasts", "2 slices mozzarella", "2 slices ham (optional)", "1 tsp All-purpose chicken seasoning", "1 tsp oil"],
  ["Cut a deep pocket into the side of each breast without cutting through.", "Tuck cheese (and ham) inside; close with toothpicks.", "Rub with oil and seasoning.", "One per basket; press MATCH.", S('Air Fry', 370, 20, "Flip at 10."), "Done at 165°F. Remove toothpicks."], serves=2, level='Medium')
R("Chicken cordon bleu", D, 'Air Fry', 370, 20, ["2 chicken breasts, pounded thin", "2 slices ham", "2 slices Swiss", "¼ cup GF flour", "1 egg", "1 cup GF panko"],
  ["Lay ham and Swiss on each flattened breast and roll up tightly. Pin with toothpicks.", "Coat in flour, egg, then panko.", "Spray with oil; one per basket, press MATCH.", S('Air Fry', 370, 20, "Turn at 10."), "Done at 165°F. Rest 5 minutes and slice."], serves=2, level='Challenge')
R("Shepherd's pie for two", D, 'Bake', 375, 20, ["½ lb ground beef", "1 cup frozen peas and carrots", "½ cup GF beef gravy", "2 cups mashed potatoes", "¼ cup shredded cheddar"],
  ["Cook the beef in a 6-inch pan: Bake at 375°F for 8 minutes, breaking it up halfway. Drain.", "Stir in peas, carrots and gravy.", "Spread mashed potatoes on top and sprinkle with cheese.", S('Bake', 375, 12, "Top should be golden.")], serves=2, level='Medium')
R("Chicken pot pie with biscuit top", D, 'Bake', 340, 18, ["1 cup cooked chicken, diced", "1 cup frozen mixed vegetables", "¾ cup GF chicken gravy or cream sauce", "½ batch Cheesy GF biscuit dough"],
  ["Mix chicken, vegetables and gravy in a 6-inch pan.", "Drop spoonfuls of biscuit dough on top.", S('Bake', 340, 18, "Biscuits should be golden and the filling bubbling.")], serves=2, level='Challenge')
R("Mild chicken enchiladas", D, 'Bake', 350, 15, ["6 corn tortillas", "1½ cups shredded cooked chicken", "1 cup shredded cheddar", "¾ cup mild enchilada or tomato sauce (check label)"],
  ["Warm tortillas 30 seconds in the microwave so they bend.", "Fill each with chicken and a little cheese; roll and lay seam-down in a 6-inch pan (squeeze them in).", "Pour sauce over and top with cheese. Cover with foil.", S('Bake', 350, 10), "Uncover.", S('Bake', 350, 5)], serves=2, level='Medium')
R("Philly cheesesteak stuffed peppers", D, 'Bake', 350, 15, ["2 sweet bell peppers, halved and seeded", "½ lb thin-sliced sirloin, cooked with onions", "4 slices provolone"],
  ["Line each pepper half with provolone.", "Fill with the steak and onions.", "Two halves per basket; press MATCH.", S('Bake', 350, 15)], serves=2, level='Medium')
R("Mild chicken shawarma-style bowls", D, 'Air Fry', 380, 16, ["1 lb chicken thighs", "Marinade: 2 tbsp olive oil, juice of ½ lemon, 1 tsp sweet paprika, ½ tsp cumin, ½ tsp garlic powder, ½ tsp salt", "Rice, cucumber, tomato, Tzatziki"],
  ["Marinate the chicken 30 minutes.", S('Air Fry', 380, 16, "Flip at 8."), "Check 165°F, then slice.", "Serve over rice with veggies and tzatziki."], serves=2, level='Medium', tags=['Try something new'])
R("Crispy chicken sandwich", D, 'Air Fry', 380, 14, ["2 chicken breasts, pounded to ½ inch", "Breading: ¼ cup GF flour, 1 egg, 1 cup GF panko", "2 GF buns", "Pickles, mayonnaise, lettuce"],
  ["Bread the chicken: flour, egg, panko.", "Spray with oil; one per basket, MATCH.", S('Air Fry', 380, 14, "Flip at 7."), "Check 165°F. Build on toasted buns with pickles and mayo."], serves=2, level='Medium')
R("Breakfast pizza", B, 'Air Fry', 350, 8, ["1 GF pizza crust or large GF tortilla", "2 eggs, scrambled", "3 slices cooked bacon, crumbled", "½ cup shredded cheddar"],
  ["Pre-bake the crust: Air Fry at 350°F for 3 minutes.", "Top with scrambled egg, bacon and cheese.", S('Air Fry', 350, 5)], serves=1)
R("Sausage gravy and GF biscuits", B, 'Bake', 330, 12, ["4 Cheesy GF biscuits (plain, no cheese)", "½ lb GF breakfast sausage meat", "1 cup milk", "1½ tbsp cornstarch", "¼ tsp black pepper"],
  ["Bake the biscuits: Bake at 330°F for 10 minutes.", "Crumble the sausage into a 6-inch pan. Bake at 375°F for 8 minutes, stirring once.", "Whisk milk, cornstarch and pepper; pour over the sausage and stir.", "Bake at 350°F for 4 minutes, stir, then 2 more until thick.", "Spoon over split biscuits."], serves=2, level='Challenge')
R("Toaster-style GF waffles, crispy", B, 'Air Fry', 360, 4, ["2 frozen GF waffles", "Butter and maple syrup"], ["Put waffles in one layer.", S('Air Fry', 360, 4, "Flip at 2."), "Crispier than a toaster. Add butter and syrup."], serves=1)
for name, ing, st, lvl in [
    ("Apple hand pies with GF pie dough", ["1 GF pie crust (store-bought)", "1 apple, finely diced", "1 tbsp sugar", "½ tsp cinnamon", "1 egg, beaten"], ["Cut the crust into 4 rounds. Mix apple, sugar and cinnamon.", "Fill half of each round, fold and press edges with a fork.", "Brush with egg.", S('Bake', 330, 12)], 'Challenge'),
    ("Strawberry shortcake cups", ["1 cup sliced strawberries", "1 tbsp sugar", "2 Cheesy GF biscuits (plain, with 1 tbsp sugar added)", "Whipped cream"], ["Bake biscuits: Bake at 330°F for 10 minutes.", "Toss berries with sugar.", "Split biscuits and fill with berries and whipped cream."], 'Easy'),
    ("Rice crispy squares, warmed", ["3 cups GF crisp rice cereal (check label)", "2 cups mini marshmallows", "1 tbsp butter"], ["Melt butter and marshmallows in a 6-inch pan: Bake at 300°F for 3 minutes.", "Stir in cereal quickly and press flat.", "Cool 30 minutes, then cut."], 'Easy'),
    ("Baked chocolate donut holes", ["1 box GF chocolate cake mix (half batch)", "Powdered sugar"], ["Make half the batter per the box.", "Fill 12 silicone mini cups half full.", S('Bake', 320, 9), "Roll in powdered sugar."], 'Easy'),
    ("Cinnamon sugar pecans", ["2 cups pecans", "1 egg white", "¼ cup sugar", "1 tsp cinnamon"], ["Whisk egg white until foamy; toss pecans.", "Toss with sugar and cinnamon.", S('Bake', 300, 12, "Stir every 4 minutes.")], 'Easy'),
    ("Mini peach cobblers", ["2 cups sliced peaches", "1 tbsp sugar", "½ cup GF baking mix", "¼ cup milk", "1 tbsp butter"], ["Put peaches and sugar in 2 ramekins.", "Stir mix and milk; spoon on top. Dot with butter.", "One per basket; MATCH.", S('Bake', 330, 15)], 'Easy'),
    ("Chocolate-dipped strawberries, air-fried warm", ["8 strawberries", "¼ cup chocolate chips"], ["Melt chips in a ramekin: Bake at 300°F for 3 minutes, stir.", "Dip strawberries and chill 15 minutes."], 'Easy'),
    ("Banana bread loaf (mini)", ["2 ripe bananas", "1 egg", "3 tbsp melted butter", "⅓ cup brown sugar", "1 cup GF flour", "½ tsp baking soda", "½ tsp cinnamon"], ["Mash bananas; stir in egg, butter, sugar.", "Stir in flour, soda, cinnamon.", "Pour into a greased 6-inch pan.", S('Bake', 310, 28), "Toothpick clean = done. Cool 15 minutes."], 'Medium'),
]:
    btn = 'Bake'
    import re
    m = sum(int(x) for x in re.findall(r'(\d+) minutes', ' '.join(st)) if int(x) < 40) or 10
    R(name, DS, btn, 330, m, ing, st, makes=4 if 'donut' not in name.lower() else 12, level=lvl)
from common import R as _R
for name, ing, st in [
    ("GF chicken lo mein-style rice noodles", ["4 oz rice noodles, soaked", "1 cup cooked chicken", "1 cup sliced peppers and carrots", "GF stir-fry sauce"], ["Toss everything in a greased 6-inch pan.", S('Bake', 360, 10, "Stir every 3 minutes.")]),
    ("Sticky sesame pork bites", ["1 lb pork tenderloin, 1-inch cubes", "2 tbsp cornstarch", "3 tbsp honey", "2 tbsp GF tamari", "1 tsp sesame seeds"], ["Toss pork with cornstarch, spray with oil.", S('Air Fry', 400, 11, "Shake at 6."), "Check 145°F. Toss with honey and tamari, sprinkle sesame."]),
    ("Takeout-style garlic green beans", ["12 oz green beans", "1 tbsp oil", "1 tbsp GF tamari", "½ tsp garlic powder"], ["Toss beans with oil.", S('Air Fry', 390, 9, "Shake at 5."), "Toss with tamari and garlic powder."]),
]:
    _R(name, 'Chinese takeout at home', 'Bake' if 'Bake' in st[-1] else 'Air Fry', 400, int(re.findall(r'(\d+) minutes', ' '.join(st))[0]), ing, st, serves=2, level='Easy')
