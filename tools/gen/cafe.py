from common import R, set_step as S
CAFE = "Inspired by a local gluten-free café menu. A home version for the air fryer."
GRAVY = "½ cup GF beef or chicken gravy (homemade: see GF beef gravy in Sauces)"
T = ['Café-inspired']

R("Classic GF poutine", 'Lunch', 'Max Crisp', 450, 18, ["2 cups frozen GF fries (check label) or Real fries from scratch", "½ cup cheese curds", GRAVY],
  ["Cook the fries: " + S('Max Crisp', 0, 18, "Shake twice."), "While they cook, heat the gravy in the microwave until very hot, stirring every 30 seconds.",
   "Pile hot fries in a bowl, scatter the cheese curds, then pour the hot gravy over so the curds start to melt.", "Eat right away, while the fries are still crispy."],
  serves=1, intro=CAFE + " Cheese curds should squeak; Alberta grocery stores carry them in the deli.", tags=T)
R("GF breakfast poutine", 'Breakfast', 'Max Crisp', 450, 15, ["4 frozen hash brown patties (check label)", "2 slices bacon", "1 egg", "¼ cup cheese curds", GRAVY + " (or hollandaise)"],
  ["Put hash browns in basket 1 and bacon in basket 2.", "Basket 1: Max Crisp, 15 minutes. Basket 2: Air Fry at 370°F for 9 minutes. Press SYNC, then Start.",
   "Meanwhile fry or scramble the egg: crack it into a greased ramekin and Air Fry it at 330°F for 6 minutes after the baskets finish (or microwave scramble 1 minute).",
   "Break the hash browns into a bowl, add crumbled bacon, curds, the egg and hot gravy on top."], serves=1, intro=CAFE, tags=T + ['DualZone meal'], level='Medium')
R("Mild donair poutine", 'Lunch', 'Air Fry', 380, 18, ["¼ lb (115 g) lean ground beef", "¼ tsp each dried oregano, garlic powder, onion powder, salt", "1 tbsp GF breadcrumbs",
   "Donair sauce: 3 tbsp sweetened condensed milk + 1 tbsp white vinegar + pinch of garlic powder", "2 cups frozen GF fries", "¼ cup cheese curds", "¼ cup GF gravy", "Diced tomato and onion (optional)"],
  ["Make donair meat: knead beef, seasonings and crumbs for 1 minute until sticky (this gives the classic dense texture). Press into a thin flat oval on parchment.",
   "Put the meat in basket 1 and fries in basket 2.", "Basket 1: Air Fry at 380°F for 12 minutes. Basket 2: Max Crisp, 18 minutes. Press SYNC, then Start.",
   "Make the sauce: stir condensed milk and garlic powder, then stir in vinegar slowly. It thickens as you stir.",
   "Check the meat reaches 160°F, then slice it into thin strips.", "Pile fries, curds, hot gravy, donair meat, then drizzle the sweet sauce on top."],
  serves=1, intro=CAFE + " Donair is Halifax's sweet-and-garlicky classic. This version skips the cayenne.", tags=T + ['DualZone meal', 'Try something new'], level='Medium')
R("BBQ brisket poutine", 'Lunch', 'Max Crisp', 450, 18, ["2 cups frozen GF fries", "4 oz (115 g) cooked smoked brisket (store-bought, check label)", "2 tbsp GF BBQ sauce", "¼ cup cheese curds", "¼ cup GF gravy"],
  ["Fries in basket 1. Chop the brisket, toss with 1 tbsp BBQ sauce and put it in a foil packet in basket 2.", "Basket 1: Max Crisp, 18 minutes. Basket 2: Bake at 350°F for 10 minutes. Press SYNC, then Start.",
   "Heat the gravy until very hot.", "Layer fries, curds, gravy and brisket. Drizzle the rest of the BBQ sauce."], serves=1, intro=CAFE, tags=T + ['DualZone meal'])
R("GF beef croquettes (Dutch kroketten)", 'Snacks', 'Air Fry', 400, 12, ["½ lb (225 g) ground beef", "1 cup GF beef broth", "3 tbsp cornstarch", "1 tbsp butter", "¼ tsp each salt, nutmeg, onion powder",
   "Coating: ¼ cup GF flour, 2 eggs beaten, 1½ cups GF panko", "Mustard for dipping"],
  ["Cook the beef in a 6-inch pan: Bake at 375°F for 8 minutes, breaking it up halfway. Drain the fat.",
   "Whisk broth and cornstarch, add butter and seasonings, and microwave 2–3 minutes, stirring every 30 seconds, until very thick like paste. Stir in the beef.",
   "Spread on a plate, cover and chill at least 3 hours (overnight is best). It must be firm to shape.", "With wet hands, roll into 8 logs about 3 inches long.",
   "Coat each in flour, egg, panko, then egg and panko again (double coat stops bursting). Freeze 30 minutes.",
   "Spray with oil. 4 per basket; press MATCH. Air Fry at 400°F for 12 minutes, turning at 6.", "Serve with mustard. Inside is very hot."],
  makes=8, intro=CAFE + " A Dutch snack bar classic: creamy beef ragout in a crunchy shell.", tags=T + ['Try something new', 'Freezer-friendly'], level='Challenge')
for flav, rub in [("Dill pickle", "1 tsp dried dill, ½ tsp garlic powder, ½ tsp salt, 1 tbsp pickle juice brushed on after"), ("Lemon basil", "zest of 1 lemon, 1 tsp dried basil, ½ tsp salt, ¼ tsp garlic powder"),
                  ("Cheddar", "2 tbsp cheddar cheese powder (check label), ½ tsp garlic powder, ½ tsp salt"), ("Salt and pepper (café-style)", "1 tsp coarse salt, ½ tsp black pepper")]:
    R(f"{flav} dry rub wings", 'Dinner', 'Air Fry', 390, 24, ["1 lb (450 g) chicken wings, split", "1 tbsp cornstarch", "Rub: " + rub],
      ["Pat the wings very dry.", "Toss with cornstarch and the rub.", "Single layer in one basket.", S('Air Fry', 390, 24, "Shake at 12."), "Check 165°F or higher."],
      serves=1, intro=CAFE + " Dry rubs, no sauce, all crunch.", tags=T)
R("Carrot muffins", 'Breakfast', 'Bake', 310, 16, ["1 cup GF flour (with xanthan gum)", "⅓ cup brown sugar", "1 tsp baking powder", "½ tsp cinnamon", "1 egg", "⅓ cup milk", "3 tbsp oil", "¾ cup grated carrot", "2 tbsp raisins (optional)"],
  ["Mix the dry ingredients.", "Whisk egg, milk and oil, then stir into the dry with the carrot and raisins.", "Fill 6 sprayed silicone muffin cups ¾ full, 3 per basket.", S('Bake', 310, 16, "Press MATCH."), "A toothpick should come out clean."],
  makes=6, intro=CAFE, tags=T + ['Freezer-friendly'], level='Medium')
BAKE = [
 ("Brownie cookies", ["½ box GF brownie mix", "1 egg", "2 tbsp oil"], ["Stir into a thick dough. Chill 20 minutes.", "Scoop 8 balls, 4 per basket on parchment.", S('Bake', 310, 9), "Cool in the basket 10 minutes; crackly tops, fudgy middles."], 8, 'Easy'),
 ("Sprinkle sugar cookies", ["½ cup soft butter", "½ cup sugar", "1 egg", "1¼ cups GF flour", "½ tsp baking powder", "3 tbsp sprinkles"], ["Beat butter and sugar, add egg, then flour and baking powder.", "Roll balls in sprinkles; chill 30 minutes.", "4 per basket on parchment.", S('Bake', 300, 8)], 16, 'Medium'),
 ("Molasses crinkle cookies", ["½ cup soft butter", "½ cup brown sugar", "1 egg", "3 tbsp molasses", "1½ cups GF flour", "1 tsp baking soda", "1 tsp cinnamon", "½ tsp ground ginger", "Sugar for rolling"], ["Make the dough and chill 1 hour.", "Roll balls in sugar, 4 per basket on parchment.", S('Bake', 300, 9)], 16, 'Medium'),
 ("GF cinnamon buns", ["1 cup GF baking mix + ⅓ cup milk + 1 tbsp sugar (soft dough)", "2 tbsp soft butter", "3 tbsp brown sugar", "1 tsp cinnamon", "Icing: ½ cup icing sugar + 2 tsp milk"],
  ["Pat the dough on parchment into a rectangle about ¼ inch thick.", "Spread butter, sprinkle brown sugar and cinnamon.", "Roll up from the long side; cut into 6 rounds.", "Put them cut-side up, touching, in a greased 6-inch pan.", S('Bake', 320, 16), "Cool 5 minutes and drizzle with icing."], 6, 'Challenge'),
 ("GF sticky buns", ["Cinnamon bun dough and filling (see GF cinnamon buns)", "Topping: 2 tbsp butter, 3 tbsp brown sugar, 2 tbsp chopped pecans"], ["Melt topping in the 6-inch pan in the microwave; spread across the bottom.", "Set the rolled buns on top.", S('Bake', 320, 17), "Flip onto a plate right away so the caramel runs over."], 6, 'Challenge'),
 ("Pizza rolls", ["1 GF pizza dough ball (8 oz)", "¼ cup pizza sauce", "½ cup mozzarella", "GF pepperoni, chopped"], ["Roll dough into a rectangle on parchment. Spread sauce, cheese and pepperoni.", "Roll up and cut into 6 rounds.", "3 per basket; press MATCH.", S('Bake', 340, 12)], 6, 'Medium'),
 ("Cinnamon coffee cake", ["¾ cup GF flour", "⅓ cup sugar", "1 tsp baking powder", "1 egg", "⅓ cup sour cream", "3 tbsp melted butter", "Streusel: 3 tbsp brown sugar, 2 tbsp GF flour, 1 tsp cinnamon, 2 tbsp butter"], ["Mix batter and spread in a greased 6-inch pan.", "Rub the streusel together and scatter on top.", S('Bake', 310, 25), "Toothpick clean = done."], 6, 'Medium'),
 ("Mini black forest cakes", ["Chocolate ramekin cake batter (x2)", "¼ cup cherry pie filling", "Whipped cream"], ["Bake 2 chocolate ramekin cakes: Bake at 330°F for 10 minutes.", "Cool, then top with cherries and whipped cream."], 2, 'Easy'),
 ("Mini lemon bundt cakes", ["¾ cup GF flour", "⅓ cup sugar", "1 tsp baking powder", "1 egg", "⅓ cup milk", "3 tbsp melted butter", "Zest of 1 lemon", "Glaze: ⅓ cup icing sugar + 2 tsp lemon juice"], ["Mix the batter.", "Fill greased silicone mini bundt moulds (or muffin cups) ¾ full.", S('Bake', 310, 14), "Cool, then drizzle with lemon glaze."], 6, 'Medium'),
 ("Pink lemonade cupcakes", ["Batter from Mini lemon bundt cakes", "2 drops red food colouring", "Frosting: ¼ cup butter, 1 cup icing sugar, 1 tbsp lemonade"], ["Make the batter and tint it pink.", "Fill 6 silicone cups.", S('Bake', 310, 14), "Cool completely and frost."], 6, 'Medium'),
 ("Carrot cake loaf", ["Batter from Carrot muffins", "Cream cheese frosting: 2 oz cream cheese + ½ cup icing sugar"], ["Pour batter into a greased 6-inch pan.", S('Bake', 310, 28), "Cool and spread with frosting."], 6, 'Medium'),
 ("Lemon poppy seed loaf", ["1 cup GF flour", "⅓ cup sugar", "1 tsp baking powder", "1 egg", "⅓ cup yogurt", "3 tbsp oil", "Zest of 1 lemon", "1 tbsp poppy seeds"], ["Mix and pour into a greased 6-inch pan.", S('Bake', 310, 26), "Toothpick clean = done."], 6, 'Medium'),
 ("Pumpkin spice loaf", ["1 cup GF flour", "½ cup brown sugar", "1 tsp baking powder", "1 tsp pumpkin pie spice", "½ cup pumpkin purée", "1 egg", "3 tbsp oil"], ["Mix and pour into a greased 6-inch pan.", S('Bake', 310, 28), "Toothpick clean = done."], 6, 'Medium'),
 ("Mini pumpkin tarts", ["6 GF tart shells (frozen)", "½ cup pumpkin purée", "¼ cup sweetened condensed milk", "1 egg", "½ tsp pumpkin pie spice"], ["Whisk the filling.", "Fill tart shells ¾ full. 3 per basket; press MATCH.", S('Bake', 320, 16), "Cool before eating; they set as they cool."], 6, 'Medium'),
 ("Mini pecan tarts", ["6 GF tart shells (frozen)", "⅓ cup corn syrup or maple syrup", "¼ cup brown sugar", "1 egg", "1 tbsp melted butter", "⅓ cup pecans"], ["Whisk syrup, sugar, egg and butter.", "Put pecans in the shells, pour filling over. 3 per basket.", S('Bake', 320, 15), "Cool 20 minutes."], 6, 'Medium'),
 ("Turtle mini cheesecakes", ["Mini cheesecakes (see recipe)", "Caramel sauce", "Chopped pecans", "Chocolate chips"], ["Bake the mini cheesecakes: Bake at 300°F for 12 minutes, then chill.", "Top with caramel, pecans and a few chocolate chips."], 4, 'Challenge'),
 ("Peanut butter mini cheesecakes", ["Mini cheesecake batter (see recipe)", "2 tbsp peanut butter", "Chopped peanut butter cups"], ["Beat peanut butter into the batter.", "Bake at 300°F for 13 minutes, then chill 2 hours.", "Top with chopped peanut butter cups."], 4, 'Challenge'),
 ("Strawberry mini cheesecakes", ["Mini cheesecake batter (see recipe)", "½ cup strawberries, sliced", "1 tbsp strawberry jam"], ["Bake at 300°F for 12 minutes, then chill 2 hours.", "Toss strawberries with jam and spoon on top."], 4, 'Challenge'),
 ("New York-style mini cheesecakes", ["8 oz cream cheese", "⅓ cup sugar", "1 egg", "2 tbsp sour cream", "½ tsp vanilla", "Crust: 6 GF graham crackers + 2 tbsp butter"], ["Press the crust into 6 silicone cups.", "Beat cheese, sugar, egg, sour cream and vanilla; pour over.", S('Bake', 290, 15), "Cool, then chill at least 3 hours."], 6, 'Challenge'),
 ("Tiramisu cups (no bake)", ["6 GF ladyfingers or GF vanilla cookies", "½ cup strong coffee, cooled", "½ cup mascarpone", "½ cup whipping cream", "2 tbsp sugar", "Cocoa for dusting"], ["Whip cream, sugar and mascarpone until thick.", "Dip cookies in coffee quickly and layer in 2 cups with the cream.", "Dust with cocoa and chill 4 hours."], 2, 'Medium'),
]
for name, ing, st, mk, lvl in BAKE:
    import re
    btn = 'Bake' if 'Bake' in ' '.join(st) else 'No cooking'
    m = int((re.findall(r'(\d+) minutes', ' '.join(st)) or ['0'])[0]) if btn == 'Bake' else 0
    R(name, 'Desserts' if 'loaf' not in name.lower() and 'coffee' not in name.lower() else 'Breakfast', btn, 310, m or 1, ing, st, makes=mk, level=lvl, intro=CAFE, tags=T,
      spec=None if btn == 'Bake' else '')
