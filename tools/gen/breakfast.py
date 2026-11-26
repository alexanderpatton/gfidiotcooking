from common import R, set_step as S
B = 'Breakfast'

# Egg bites
for name, mix, lvl in [
    ("Ham and cheddar egg bites", ["¼ cup diced ham (check label)", "¼ cup shredded cheddar"], 'Easy'),
    ("Sausage and cheese egg bites", ["2 cooked GF breakfast sausages, chopped", "¼ cup shredded cheddar"], 'Easy'),
    ("Pepper and onion egg bites", ["2 tbsp diced sweet bell pepper", "1 tbsp diced green onion", "¼ cup shredded mozzarella"], 'Easy'),
    ("Broccoli cheddar egg bites", ["¼ cup finely chopped cooked broccoli", "¼ cup shredded cheddar"], 'Easy'),
    ("Bacon and Swiss egg bites", ["2 slices cooked bacon, crumbled", "¼ cup shredded Swiss cheese"], 'Easy'),
    ("Mushroom and mozzarella egg bites", ["3 mushrooms, finely chopped", "¼ cup shredded mozzarella"], 'Easy'),
    ("Pizza egg bites", ["8 slices GF pepperoni, chopped", "¼ cup shredded mozzarella", "1 tbsp pizza sauce"], 'Easy'),
    ("Spinach and feta egg bites", ["¼ cup chopped baby spinach", "2 tbsp crumbled feta"], 'Easy'),
]:
    R(name, B, 'Bake', 300, 13, ["4 eggs", "2 tbsp milk", "Pinch of salt"] + mix,
      ["Whisk eggs, milk and salt in a bowl with a fork until smooth.",
       "Spray 6 silicone muffin cups with oil and set 3 in each basket.",
       "Divide the fillings between the cups, then pour the egg on top until each is ¾ full.",
       S('Bake', 300, 13, "Press MATCH so both baskets cook."),
       "They're done when the centres don't jiggle. Cool 2 minutes, then pop them out."],
      makes=6, intro="Grab-and-go protein. Make on Sunday, eat all week.",
      notes=["Make-ahead: keeps 4 days in the fridge. Reheat at 300°F for 3–4 minutes."],
      tags=['Try something new'] if 'feta' in name else None)

# Breakfast burritos
for name, fill in [
    ("Sausage and egg breakfast burritos", "4 cooked GF breakfast sausages, chopped"),
    ("Ham and cheese breakfast burritos", "½ cup diced ham (check label)"),
    ("Chicken and cheese breakfast burritos", "½ cup shredded cooked chicken"),
    ("Potato and cheese breakfast burritos", "1 cup cooked diced potatoes (see Golden breakfast potatoes)"),
    ("Steak and egg breakfast burritos", "½ cup chopped cooked steak"),
]:
    R(name, B, 'Air Fry', 350, 8, ["2 large GF tortillas", "3 eggs, scrambled", fill, "½ cup shredded cheddar", "2 tbsp mild salsa (optional)"],
      ["Scramble the eggs: whisk them in a greased 6-inch pan, then Bake at 300°F for 8 minutes, stirring with a fork at 4.",
       "Warm the tortillas in the microwave for 20 seconds so they bend without cracking.",
       "Put egg, filling, cheese and salsa in a line down the middle of each tortilla.",
       "Fold in the two sides, then roll up tightly from the bottom. Spray the outside with oil.",
       S('Air Fry', 350, 8, "Put them seam-side down and flip at 4 minutes."),
       "Freeze extras wrapped in foil. From frozen (foil off): Air Fry at 350°F for 14 minutes."],
      serves=2, level='Medium', tags=['Freezer-friendly'])

# Baked oatmeal cups
for name, add, top in [
    ("Blueberry baked oatmeal cups", "½ cup blueberries", "blueberries"),
    ("Apple cinnamon baked oatmeal cups", "½ cup diced apple", "apple"),
    ("Chocolate chip banana oatmeal cups", "3 tbsp chocolate chips", "chocolate chips"),
    ("Peanut butter oatmeal cups", "2 tbsp peanut butter", "peanut butter"),
    ("Strawberry baked oatmeal cups", "½ cup chopped strawberries", "strawberries"),
    ("Maple pecan oatmeal cups", "3 tbsp chopped pecans", "pecans"),
]:
    R(name, B, 'Bake', 320, 15, ["1 cup GF rolled oats", "1 ripe banana, mashed", "1 egg", "½ cup milk", "2 tbsp maple syrup", "½ tsp cinnamon", "½ tsp baking powder", add],
      ["Mash the banana in a bowl with a fork.",
       f"Stir in the oats, egg, milk, maple syrup, cinnamon and baking powder, then fold in the {top}.",
       "Spoon into 6 sprayed silicone muffin cups, 3 per basket.",
       S('Bake', 320, 15, "Press MATCH."),
       "Done when the tops are firm. Keeps 5 days in the fridge."],
      makes=6, intro="Use oats labelled gluten-free only.", tags=['Freezer-friendly'])

# Muffins
for name, add, lvl in [
    ("Blueberry muffins", "½ cup blueberries", 'Medium'), ("Chocolate chip muffins", "½ cup chocolate chips", 'Medium'),
    ("Lemon sugar muffins", "zest of 1 lemon", 'Medium'), ("Cinnamon sugar muffins", "1 tsp cinnamon", 'Medium'),
    ("Apple cinnamon muffins", "½ cup diced apple", 'Medium'), ("Pumpkin muffins", "½ cup canned pumpkin purée", 'Medium'),
    ("Double chocolate muffins", "3 tbsp cocoa powder", 'Medium'), ("Raspberry muffins", "½ cup raspberries", 'Medium'),
]:
    R(name, B, 'Bake', 310, 15, ["1 cup GF all-purpose flour (with xanthan gum)", "⅓ cup sugar", "1 tsp baking powder", "Pinch of salt", "1 egg", "⅓ cup milk", "3 tbsp melted butter", add],
      ["Mix flour, sugar, baking powder and salt in a bowl.",
       "In a second bowl, whisk egg, milk and melted butter.",
       f"Pour the wet into the dry and stir just until no dry flour shows. Fold in the {add.split(' ', 2)[-1] if add[0].isdigit() or add[0] in '½⅓¼' else add}.",
       "Fill 6 sprayed silicone muffin cups ¾ full, 3 per basket.",
       S('Bake', 310, 15, "Press MATCH."),
       "Test with a toothpick in the middle: clean = done. Cool 10 minutes."],
      makes=6, level=lvl, tags=['Freezer-friendly'])

# French toast
for name, extra, st in [
    ("Cream cheese stuffed French toast", "2 tbsp cream cheese", "Spread cream cheese on 2 slices and top with the other 2 to make sandwiches."),
    ("French toast bites", None, "Cut the bread into 1-inch cubes."),
    ("Banana French toast", "1 banana, sliced", "Make 2 sandwiches with banana slices inside."),
    ("Maple pecan French toast", "2 tbsp chopped pecans", "Leave the slices whole."),
]:
    ing = ["4 slices GF bread", "2 eggs", "¼ cup milk", "1 tsp sugar", "½ tsp cinnamon", "Maple syrup for serving"] + ([extra] if extra else [])
    R(name, B, 'Air Fry', 370, 8, ing,
      [st, "Whisk eggs, milk, sugar and cinnamon in a shallow bowl.",
       "Dip the bread quickly, 2 seconds per side; GF bread soaks up liquid fast.",
       "Lay on a sprayed parchment liner in one layer." + (" Sprinkle pecans on top." if 'pecan' in name else ''),
       S('Air Fry', 370, 8, "Flip at 4 minutes."), "Serve with maple syrup."],
      serves=2, level='Medium' if 'stuffed' in name.lower() else 'Easy')

# Hash
for name, meat, mtime in [
    ("Ham and potato breakfast hash", "1 cup diced ham (check label)", 6),
    ("Bacon and pepper hash", "4 slices bacon, cut into pieces", 10),
    ("Steak and potato hash", "1 cup diced cooked steak", 5),
    ("Sweet potato and sausage hash", "3 GF breakfast sausages, sliced", 10),
    ("Veggie breakfast hash", "1 cup diced zucchini and mushrooms", 10),
]:
    pot = "2 cups diced sweet potato" if 'Sweet potato' in name else "2 medium potatoes, cut into ½-inch cubes"
    R(name, B, 'Roast', 400, 20, [pot, meat, "½ sweet bell pepper, diced", "¼ onion, diced", "1 tbsp oil", "½ tsp salt", "½ tsp garlic powder"],
      ["Toss potatoes, pepper and onion with the oil, salt and garlic powder.",
       "Spread in basket 1. Put the meat in basket 2.",
       f"Basket 1: Roast at 400°F for 20 minutes. Basket 2: Roast at 380°F for {mtime} minutes. Press SYNC, then Start.",
       "Shake both baskets halfway.", "Mix together on the plate. Add a fried or scrambled egg if you like."],
      serves=2, tags=['DualZone meal'])

# Frittatas
for name, mix in [
    ("Ham and cheese frittata", ["½ cup diced ham", "½ cup shredded cheddar"]),
    ("Bacon and potato frittata", ["3 slices cooked bacon, crumbled", "½ cup cooked diced potato", "¼ cup shredded cheddar"]),
    ("Broccoli cheddar frittata", ["½ cup chopped cooked broccoli", "½ cup shredded cheddar"]),
    ("Sausage and pepper frittata", ["2 cooked GF sausages, sliced", "¼ cup diced sweet bell pepper", "¼ cup mozzarella"]),
    ("Spinach and mozzarella frittata", ["½ cup baby spinach, chopped", "½ cup shredded mozzarella"]),
    ("Denver frittata", ["¼ cup diced ham", "2 tbsp diced green pepper", "2 tbsp diced onion", "¼ cup shredded cheddar"]),
]:
    R(name, B, 'Bake', 320, 14, ["5 eggs", "¼ cup milk", "¼ tsp salt"] + mix,
      ["Grease a 6-inch pan well with butter.", "Whisk eggs, milk and salt in a bowl.",
       "Spread the fillings in the pan, then pour the eggs over.", S('Bake', 320, 14),
       "Done when puffed and the middle doesn't jiggle. Cool 3 minutes, then cut into wedges."],
      serves=2, level='Medium', intro="An oven-style egg bake, sized for the basket.")

# Breakfast sandwiches
for name, meat in [
    ("Bacon egg and cheese English muffin", "2 slices cooked bacon"),
    ("Sausage egg and cheese sandwich", "1 cooked GF sausage patty"),
    ("Ham egg and cheese bagel", "1 slice ham"),
    ("Peameal bacon breakfast sandwich", "2 slices cooked peameal (back) bacon"),
    ("Turkey bacon and egg sandwich", "2 slices cooked turkey bacon"),
]:
    bread = "1 GF bagel, split" if 'bagel' in name else "1 GF English muffin, split"
    R(name, B, 'Air Fry', 330, 8, [bread, "1 egg", "1 slice cheddar", meat],
      ["Spray a ramekin or silicone cup, crack in the egg and poke the yolk with a fork.",
       S('Air Fry', 330, 7, "This gives a firm yolk."),
       "Add the split bread to the basket for the last 2 minutes to toast.",
       "Stack bread, egg, cheese and meat. Put back in for 1 minute to melt the cheese."],
      serves=1)

# Hash brown cups
for name, top in [("Hash brown cheese cups", "½ cup shredded cheddar"), ("Hash brown bacon cups", "3 slices cooked bacon, crumbled"), ("Hash brown ham cups", "¼ cup diced ham")]:
    R(name, B, 'Bake', 350, 18, ["2 cups frozen shredded hash browns, thawed and squeezed dry", "1 tbsp melted butter", "Pinch of salt", "4 eggs", top],
      ["Mix hash browns, butter and salt. Press into 6 sprayed silicone muffin cups, up the sides.",
       "Bake at 350°F for 10 minutes until the edges are golden.",
       "Whisk the eggs and pour into the cups. Add the topping.",
       "Bake at 300°F for 8 minutes until the egg is set."], makes=6, level='Medium')

# Bacon variants
for name, extra, st in [
    ("Maple candied bacon", "1 tbsp maple syrup", "Brush the bacon with maple syrup."),
    ("Brown sugar bacon", "1 tbsp brown sugar", "Sprinkle brown sugar over the bacon."),
    ("Turkey bacon", None, "Lay the turkey bacon flat."),
    ("Peameal (back) bacon", None, "Lay the slices flat; they won't shrink much."),
]:
    meat = "6 slices turkey bacon" if 'Turkey' in name else ("6 slices peameal bacon" if 'Peameal' in name else "6 slices bacon")
    mins = 8 if 'Turkey' in name else (8 if 'Peameal' in name else 9)
    R(name, B, 'Air Fry', 370, mins, [meat] + ([extra] if extra else []),
      ((["Line the basket with a parchment liner (sugar sticks)."] if extra else []) + [st + " Single layer only.",
       S('Air Fry', 370, mins), "Move to a paper towel." + (" Sugared bacon crisps more as it cools." if extra else "")]), serves=2)

# Sausage patties
for name, meat, flav in [
    ("Turkey breakfast sausage patties", "1 lb ground turkey", "½ tsp dried sage, 1 tbsp maple syrup"),
    ("Apple chicken sausage patties", "1 lb ground chicken", "½ cup grated apple, ½ tsp dried sage"),
    ("Brown sugar pork patties", "1 lb ground pork", "1 tbsp brown sugar, ½ tsp dried sage"),
]:
    R(name, B, 'Air Fry', 370, 11, [meat, "1 tsp salt", "¼ tsp black pepper", flav],
      ["Mix everything with your hands.", "Shape 8 thin patties about 3 inches wide.",
       "Lay 4 patties per basket. Press MATCH.", S('Air Fry', 370, 11, "Flip at 6 minutes."),
       "Check with your thermometer: 165°F (74°C) for chicken or turkey, 160°F (71°C) for pork."],
      makes=8, tags=['Freezer-friendly'])

# Fruit
for name, fruit, btn, tmp, mn in [
    ("Cinnamon baked pears", "2 pears, halved and cored", 'Bake', 350, 14),
    ("Honey roasted peaches", "2 peaches, halved and pitted", 'Bake', 350, 10),
    ("Brown sugar pineapple rings", "6 pineapple rings (fresh or canned, drained)", 'Air Fry', 390, 10),
    ("Cinnamon baked apples", "2 apples, cored", 'Bake', 350, 16),
]:
    R(name, B, btn, tmp, mn, [fruit, "1 tbsp melted butter", "1 tbsp brown sugar or honey", "½ tsp cinnamon"],
      ["Brush the fruit with melted butter.", "Sprinkle with brown sugar (or drizzle honey) and cinnamon.",
       "Put cut-side up on a parchment liner.", S(btn, tmp, mn), "Serve warm with yogurt or GF granola."],
      serves=2)
