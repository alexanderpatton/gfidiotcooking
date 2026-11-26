from common import R, set_step as S
SD, SN, DS, SA = 'Sides and veggies', 'Snacks', 'Desserts', 'Sauces, dips and seasoning blends'

VEG = [("Green beans", "12 oz (340 g) green beans, ends snapped off", 375, 9), ("Asparagus", "1 bunch asparagus, woody ends snapped off", 390, 7),
       ("Cauliflower", "3 cups cauliflower florets", 390, 14), ("Brussels sprouts", "12 oz (340 g) Brussels sprouts, halved", 380, 14),
       ("Baby carrots", "2 cups baby carrots", 380, 16), ("Butternut squash", "3 cups butternut squash cubes", 390, 18),
       ("Peppers and onions", "2 sweet peppers + 1 onion, sliced", 380, 10), ("Cherry tomatoes", "2 cups cherry tomatoes", 380, 6),
       ("Zucchini half-moons", "2 zucchini, sliced into half-moons", 390, 10), ("Broccolini", "1 bunch broccolini", 380, 8)]
SEAS = [("Garlic Parmesan", "½ tsp garlic powder + 2 tbsp Parmesan (add Parmesan in the last 2 minutes)"), ("Honey butter", "1 tbsp melted butter + 1 tbsp honey"),
        ("Ranch", "1 tsp GF ranch seasoning"), ("Lemon butter", "1 tbsp melted butter + squeeze of lemon at the end")]
i = 0
for v, ing, t, m in VEG:
    for s, sing in SEAS[(i % 4):] + SEAS[:(i % 4)]:
        if (VEG.index((v, ing, t, m)) + SEAS.index((s, sing))) % 2: continue
        R(f"{s} {v.lower()}", SD, 'Roast', t, m, [ing, "1 tbsp oil", "¼ tsp salt", sing],
          ["Rinse and dry the vegetables well (dry veg browns, wet veg steams).", "Toss with oil, salt and the seasoning in a bowl.",
           "Spread in one basket.", S('Roast', t, m, "Shake halfway."), "They're done when tender with browned edges."],
          serves=2, tags=['Try something new'] if v in ('Brussels sprouts', 'Asparagus', 'Butternut squash', 'Broccolini') else None)
    i += 1

POT = [("Crispy smashed potatoes", ["1 lb baby potatoes", "1 tbsp oil", "½ tsp salt", "½ tsp garlic powder"], 'Medium',
        ["Microwave the potatoes in a covered bowl with 2 tbsp water for 6–8 minutes until a fork slides in.", "Put on a board and press each one flat with the bottom of a glass.",
         "Brush with oil and sprinkle with salt and garlic powder.", S('Air Fry', 400, 15), "Done when the edges are crispy and golden."], 400, 15),
       ("Mini hasselback potatoes", ["8 baby potatoes", "2 tbsp melted butter", "½ tsp salt"], 'Medium',
        ["Lay a potato between 2 chopsticks and cut thin slices across, stopping at the chopsticks so it stays joined.", "Brush with butter, getting it between the slices. Sprinkle salt.", S('Roast', 390, 25)], 390, 25),
       ("Loaded potato skins", ["3 russet potatoes", "1 cup shredded cheddar", "4 slices cooked bacon", "Sour cream, green onion"], 'Medium',
        ["Microwave potatoes 8–10 minutes until soft. Cool, halve and scoop out most of the inside.", "Spray the skins with oil. Air Fry at 400°F for 6 minutes until crisp.",
         "Fill with cheese and bacon.", S('Air Fry', 380, 4), "Top with sour cream and green onion."], 400, 10),
       ("Crispy potato cubes", ["2 russet potatoes, ¾-inch cubes", "1 tbsp oil", "½ tsp each salt, garlic powder, sweet paprika"], 'Easy',
        ["Toss everything in a bowl.", "Spread in both baskets; press MATCH.", S('Air Fry', 400, 18, "Shake every 6 minutes.")], 400, 18),
       ("Garlic Parmesan wedges", ["2 russet potatoes, cut into wedges", "1 tbsp oil", "½ tsp garlic powder", "3 tbsp Parmesan"], 'Easy',
        ["Toss wedges with oil and garlic powder.", S('Air Fry', 400, 18, "Shake twice."), "Toss with Parmesan.", S('Air Fry', 400, 2)], 400, 20),
       ("Ranch roasted potatoes", ["1 lb baby potatoes, halved", "1 tbsp oil", "2 tsp GF ranch seasoning"], 'Easy',
        ["Toss everything together.", S('Roast', 400, 18, "Shake at 9 minutes.")], 400, 18),
       ("Diner-style home fries", ["2 potatoes, diced", "½ onion, diced", "1 tbsp oil", "½ tsp salt", "½ tsp sweet paprika"], 'Easy',
        ["Toss everything together.", S('Roast', 400, 20, "Shake every 7 minutes.")], 400, 20),
       ("Maple sweet potato cubes", ["2 sweet potatoes, ¾-inch cubes", "1 tbsp oil", "1 tbsp maple syrup", "Pinch of salt and cinnamon"], 'Easy',
        ["Toss with oil and salt.", S('Roast', 390, 16, "Shake halfway."), "Toss with maple syrup and cinnamon.", S('Roast', 390, 2)], 390, 18),
       ("Cheesy scalloped potatoes", ["2 potatoes, sliced very thin", "½ cup cream", "½ cup shredded cheddar", "1 tsp cornstarch", "½ tsp salt"], 'Challenge',
        ["Whisk cream, cornstarch and salt.", "Layer potato slices in a greased 6-inch pan, sprinkling cheese between layers.", "Pour cream over. Cover with foil.",
         S('Bake', 350, 25), "Remove foil.", S('Bake', 350, 10, "Done when a knife slides through easily.")], 350, 35),
       ("Twice-baked potatoes", ["2 russet potatoes", "2 tbsp butter", "¼ cup sour cream", "½ cup shredded cheddar", "Salt"], 'Challenge',
        ["Poke the potatoes. Roast at 400°F for 40 minutes until soft.", "Halve them and scoop the insides into a bowl, leaving a thin shell.", "Mash with butter, sour cream, half the cheese and salt.",
         "Spoon back into the shells, top with remaining cheese.", S('Air Fry', 370, 6)], 400, 46)]
for name, ing, lvl, steps, t, m in POT:
    R(name, SD, 'Air Fry' if 'Air Fry' in ' '.join(steps) else ('Bake' if 'Bake' in ' '.join(steps) else 'Roast'), t, m, ing, steps, serves=2, level=lvl)

for name, ing, steps, btn, t, m, lvl in [
    ("GF onion rings", ["1 large sweet onion, cut into ½-inch rings", "½ cup GF flour", "1 egg + 2 tbsp milk", "1 cup GF panko", "½ tsp salt"],
     ["Separate the rings. Set up flour, egg-milk, panko bowls.", "Coat each ring in flour, egg, then panko.", "Lay in single layers, spray with oil. Press MATCH.", S('Air Fry', 390, 10, "Flip at 5.")], 'Air Fry', 390, 10, 'Medium'),
    ("Zucchini fries", ["2 zucchini, cut into fry sticks", "¼ cup GF flour", "1 egg", "¾ cup GF panko + 2 tbsp Parmesan"],
     ["Pat zucchini dry.", "Coat in flour, egg, then panko-Parmesan.", "Single layer, spray with oil.", S('Air Fry', 400, 10, "Flip at 5.")], 'Air Fry', 400, 10, 'Medium'),
    ("Cheesy GF biscuits", ["1 cup GF biscuit or baking mix", "⅓ cup milk", "½ cup shredded cheddar", "1 tbsp melted butter"],
     ["Stir mix, milk and cheese into a soft dough.", "Drop 6 spoonfuls onto parchment, 3 per basket.", S('Bake', 330, 10, "Press MATCH."), "Brush with melted butter."], 'Bake', 330, 10, 'Easy'),
    ("GF cornbread squares", ["1 box GF cornbread mix plus what the box asks for"],
     ["Make the batter following the box.", "Pour into a greased 6-inch pan.", S('Bake', 320, 18), "A toothpick should come out clean."], 'Bake', 320, 18, 'Easy'),
    ("Garlic knots from GF pizza dough", ["8 oz GF pizza dough", "2 tbsp melted butter", "½ tsp garlic powder", "1 tbsp Parmesan"],
     ["Cut the dough into 8 strips and tie each in a loose knot.", "Put on parchment, 4 per basket.", S('Bake', 340, 10, "Press MATCH."), "Brush with butter mixed with garlic powder and Parmesan."], 'Bake', 340, 10, 'Medium'),
    ("Crispy pickle spears", ["8 dill pickle spears, patted very dry", "¼ cup GF flour", "1 egg", "¾ cup GF panko"],
     ["Coat each spear in flour, egg, then panko.", "Spray with oil.", S('Air Fry', 400, 9, "Flip at 5.")], 'Air Fry', 400, 9, 'Easy'),
]:
    R(name, SD, btn, t, m, ing, steps, serves=2, level=lvl)

for flav, mar in [("Teriyaki", "⅓ cup GF tamari, 2 tbsp brown sugar, 1 tbsp honey, ½ tsp garlic powder"), ("Honey BBQ", "⅓ cup GF BBQ sauce, 2 tbsp honey, 2 tbsp GF tamari"),
                  ("Maple", "¼ cup GF tamari, 3 tbsp maple syrup, ½ tsp onion powder"), ("Garlic pepper", "⅓ cup GF tamari, 1 tsp garlic powder, ½ tsp black pepper"),
                  ("Sweet brown sugar", "¼ cup GF tamari, 3 tbsp brown sugar, ½ tsp garlic powder")]:
    R(f"{flav} beef jerky", SN, 'Dehydrate', 160, 6, ["1 lb (450 g) eye of round, fat trimmed", "Marinade: " + mar],
      ["Freeze the beef 1 hour so it's firm, then slice ⅛–¼ inch thick.", "Marinate in a zip bag in the fridge 6–24 hours.",
       "Pat dry. Lay flat in both baskets, not overlapping. Press MATCH.", S('Dehydrate', 160, 6, hours=True), "It should bend and crack but not snap.",
       "Safety step: switch to Bake at 275°F for 10 minutes to finish.", "Cool completely and store sealed up to 2 weeks."],
      makes=1, level='Challenge', hours=True, intro="Store-bought jerky often has wheat-based soy sauce. Homemade with tamari solves it.")
for fruit, prep, h in [("Strawberry chips", "1 lb strawberries, hulled and sliced ¼ inch", 7), ("Mango chips", "2 mangoes, peeled and sliced ¼ inch", 8), ("Pineapple chips", "½ pineapple, sliced thin", 8),
                       ("Pear chips", "2 pears, sliced ⅛ inch", 7), ("Dried peach slices", "3 peaches, sliced ¼ inch", 8), ("Cinnamon apple rings", "2 apples, cored and sliced into ⅛-inch rings + cinnamon", 6)]:
    R(fruit, SN, 'Dehydrate', 135, h, [prep], ["Slice everything the same thickness so it dries evenly.", "Lay flat in both baskets with no overlap. Press MATCH.",
                                                 S('Dehydrate', 135, h, hours=True), "Done when leathery with no wet spots. Cool and store sealed."], makes=1, hours=True)
for flav, s in [("Honey cinnamon", "1 tbsp honey + ½ tsp cinnamon (after cooking)"), ("Salt and vinegar", "1 tsp white vinegar + ½ tsp salt"), ("BBQ", "1 tsp sweet paprika, ½ tsp brown sugar, ½ tsp salt, ¼ tsp garlic powder"), ("Parmesan garlic", "2 tbsp Parmesan + ½ tsp garlic powder")]:
    R(f"{flav} roasted chickpeas", SN, 'Air Fry', 390, 15, ["1 can (540 mL) chickpeas, drained and rinsed", "1 tbsp oil", s],
      ["Pat the chickpeas very dry and let air-dry 10 minutes.", "Toss with oil (and the seasoning, unless it's honey).", S('Air Fry', 390, 15, "Shake every 5."), "Toss with any after-cooking seasoning. They crunch more as they cool."], serves=2, tags=['Try something new'])
for name, nut, s in [("Cinnamon sugar almonds", "2 cups almonds", "1 egg white whisked foamy, ¼ cup sugar, 1 tsp cinnamon"), ("Maple pecans", "2 cups pecan halves", "2 tbsp maple syrup, pinch of salt"),
                     ("Ranch cashews", "2 cups cashews", "1 tbsp melted butter, 2 tsp GF ranch seasoning"), ("Honey roasted mixed nuts", "2 cups mixed nuts", "2 tbsp honey, 1 tsp butter, ½ tsp salt")]:
    R(name, SN, 'Bake', 300, 12, [nut, s], ["Toss the nuts with the coating.", "Spread on a parchment liner.", S('Bake', 300, 12, "Stir every 4 minutes."), "Cool on parchment, then break apart."], makes=2)
for name, ing, st, lvl in [("Sweet potato chips", ["1 sweet potato, sliced paper-thin", "1 tsp oil", "½ tsp salt"], ["Soak slices 20 minutes in cold water, dry well.", "Toss with oil and salt.", S('Air Fry', 350, 16, "Shake every 4 minutes; remove chips as they brown.")], 'Medium'),
                           ("Kale chips", ["1 bunch kale, stems removed, torn", "1 tsp oil", "¼ tsp salt", "1 tbsp Parmesan"], ["Massage kale with oil and salt.", "Spread loosely.", S('Air Fry', 300, 6, "Shake at 3."), "Sprinkle with Parmesan."], 'Easy'),
                           ("Cheddar cheese crisps", ["1 cup shredded cheddar"], ["Make 1-tbsp piles on parchment, 2 inches apart.", S('Bake', 350, 6), "Cool 2 minutes to crisp."], 'Easy'),
                           ("Crispy halloumi bites", ["8 oz halloumi, 1-inch cubes", "1 tbsp honey"], ["Pat dry.", S('Air Fry', 390, 7, "Flip at 4."), "Drizzle with honey."], 'Easy'),
                           ("Loaded tater tots", ["3 cups frozen tater tots (check label)", "1 cup shredded cheddar", "4 slices cooked bacon", "Sour cream, green onion"], ["Cook tots: " + S('Max Crisp', 0, 14, "Shake twice."), "Pile in a 6-inch pan with cheese and bacon.", S('Bake', 350, 3), "Top with sour cream."], 'Easy'),
                           ("Tater tot nachos", ["3 cups frozen tater tots", "½ cup cooked taco beef", "1 cup cheddar", "Mild salsa, sour cream"], ["Cook tots: " + S('Max Crisp', 0, 14, "Shake twice."), "Top with beef and cheese in a 6-inch pan.", S('Bake', 350, 4)], 'Easy'),
                           ("Popcorn chicken bites", ["1 chicken breast, ½-inch cubes", "¼ cup GF flour", "1 egg", "1 cup GF panko", "½ tsp salt"], ["Coat cubes in flour, egg, panko.", "Spray with oil.", S('Air Fry', 400, 9, "Shake twice."), "Done at 165°F."], 'Medium'),
                           ("Honey BBQ popcorn chicken", ["1 chicken breast, ½-inch cubes", "Coating: flour, egg, GF panko", "3 tbsp GF BBQ sauce + 1 tbsp honey"], ["Coat and cook as Popcorn chicken bites: " + S('Air Fry', 400, 9), "Toss with BBQ-honey."], 'Medium'),
                           ("Stuffed mushrooms", ["12 mushroom caps, stems removed", "4 oz cream cheese", "¼ cup Parmesan", "2 slices cooked bacon, crumbled"], ["Mix cream cheese, Parmesan and bacon.", "Fill the caps.", S('Air Fry', 360, 8)], 'Medium'),
                           ("Bacon-wrapped pineapple bites", ["12 pineapple chunks", "6 slices bacon, halved", "1 tbsp brown sugar"], ["Wrap each chunk in bacon, pin with a toothpick.", "Sprinkle sugar.", S('Air Fry', 380, 11)], 'Easy'),
                           ("Bacon-wrapped cheese sticks", ["4 mozzarella sticks, halved, frozen", "8 slices thin bacon"], ["Wrap each frozen piece tightly in bacon.", S('Air Fry', 390, 8), "Eat when the bacon is crisp, before cheese leaks."], 'Medium'),
                           ("GF pretzel bites with cheese dip", ["2 cups GF pretzel bites or twists", "Cheese sauce (Sauces chapter)"], ["Warm pretzels: " + S('Air Fry', 320, 3), "Dip in warm cheese sauce."], 'Easy'),
                           ("Mini meatball sliders", ["8 cooked meatballs", "4 GF slider buns", "4 slices mozzarella", "¼ cup pizza sauce"], ["Warm meatballs in sauce: " + S('Bake', 350, 6), "Put 2 in each bun with cheese.", S('Air Fry', 350, 2)], 'Easy'),
                           ("Pizza pinwheels on GF tortillas", ["2 GF tortillas", "4 tbsp pizza sauce", "½ cup mozzarella", "GF pepperoni"], ["Spread sauce and toppings, roll tightly, cut into 1-inch rounds, pin with toothpicks.", S('Air Fry', 350, 6)], 'Easy'),
                           ("Mini corn dogs in cups", ["1 box GF cornbread mix (half batch)", "4 GF hot dogs, sliced into 1-inch pieces"], ["Spoon batter into 12 mini silicone cups. Push in a hot dog piece.", S('Bake', 320, 11)], 'Easy')]:
    btn = 'Max Crisp' if 'tots' in name.lower() else ('Bake' if st and 'Bake' in st[-1] and 'Air Fry' not in ' '.join(st) else ('Dehydrate' if 'Dehydrate' in ' '.join(st) else 'Air Fry'))
    m = sum(int(x) for x in __import__('re').findall(r'(\d+) minutes', ' '.join(st)))
    R(name, SN, btn, 400, m or 8, ing, st, serves=2, level=lvl, spec=None if btn != 'Max Crisp' else f"Max Crisp + Bake · {m} min",
      tags=['Try something new'] if name in ('Kale chips', 'Crispy halloumi bites', 'Stuffed mushrooms') else None)

for name, ing, st, lvl, mk in [
    ("Peanut butter cookies (3 ingredients)", ["1 cup peanut butter", "½ cup sugar", "1 egg"], ["Mix everything until smooth.", "Roll 12 balls and press a fork crisscross on each.", "Parchment in each basket, 6 per basket, press MATCH.", S('Bake', 300, 8), "Cool 10 minutes; they firm up."], 'Easy', 12),
    ("Double chocolate cookies", ["½ cup soft butter", "¾ cup brown sugar", "1 egg", "1 cup GF flour", "¼ cup cocoa", "½ tsp baking soda", "¾ cup chocolate chips"], ["Beat butter and sugar, add egg.", "Stir in flour, cocoa, soda, chips. Chill 30 minutes.", "4 per basket on parchment; press MATCH.", S('Bake', 300, 8)], 'Medium', 16),
    ("Oatmeal raisin cookies", ["½ cup soft butter", "½ cup brown sugar", "1 egg", "½ cup GF flour", "1 cup GF oats", "½ tsp cinnamon", "½ tsp baking soda", "½ cup raisins"], ["Beat butter and sugar, add egg.", "Stir in the rest. Chill 30 minutes.", "4 per basket on parchment.", S('Bake', 300, 9)], 'Medium', 16),
    ("Candy-coated chocolate cookies", ["½ cup soft butter", "½ cup brown sugar", "1 egg", "1¼ cups GF flour", "½ tsp baking soda", "¾ cup candy-coated chocolates (check label)"], ["Make the dough, fold in candies, chill 30 minutes.", "4 per basket on parchment.", S('Bake', 300, 8)], 'Medium', 16),
    ("Snickerdoodles", ["½ cup soft butter", "½ cup sugar", "1 egg", "1¼ cups GF flour", "½ tsp baking soda", "Cinnamon sugar for rolling"], ["Make the dough and chill 30 minutes.", "Roll balls in cinnamon sugar.", "4 per basket on parchment.", S('Bake', 300, 8)], 'Medium', 16),
    ("Brown sugar shortbread", ["½ cup soft butter", "¼ cup brown sugar", "1 cup GF flour"], ["Mix into a dough and press into a greased 6-inch pan. Poke all over with a fork.", S('Bake', 300, 18), "Cut into wedges while warm."], 'Easy', 8),
]:
    R(name, DS, 'Bake', 300, 9, ing, st, makes=mk, level=lvl)
for flav, add in [("Vanilla", "½ tsp vanilla + 1 tbsp sprinkles"), ("Chocolate", "1 tbsp cocoa + 1 tbsp chocolate chips"), ("Peanut butter", "1 tbsp peanut butter"),
                  ("Cinnamon roll", "½ tsp cinnamon swirled with 1 tsp brown sugar; drizzle icing after"), ("Red velvet", "1 tsp cocoa + a few drops red food colouring"), ("Lemon", "zest of ½ lemon")]:
    R(f"{flav} ramekin cake", DS, 'Bake', 330, 10, ["4 tbsp GF flour", "2 tbsp sugar", "¼ tsp baking powder", "3 tbsp milk", "1 tbsp oil", add],
      ["Stir everything in a greased ramekin until smooth.", S('Bake', 330, 10), "A toothpick should come out with a few moist crumbs. Eat warm."], serves=1)
for fruit, f in [("Peach", "2 cups sliced peaches"), ("Mixed berry", "2 cups mixed berries"), ("Pear", "2 pears, chopped"), ("Apple cranberry", "2 apples, chopped + ¼ cup dried cranberries"), ("Cherry", "2 cups pitted cherries (frozen is fine)")]:
    R(f"{fruit} crisp", DS, 'Bake', 330, 18, [f, "1 tbsp sugar", "1 tsp cornstarch", "Topping: ½ cup GF oats, 3 tbsp GF flour, 3 tbsp brown sugar, 3 tbsp cold butter"],
      ["Toss fruit with sugar and cornstarch in a 6-inch pan.", "Rub the topping together with your fingers until crumbly. Scatter on top.", S('Bake', 330, 18), "Serve warm with ice cream."], serves=2)
for name, ing, st, lvl, sv in [
    ("Blondies", ["¼ cup melted butter", "½ cup brown sugar", "1 egg", "½ cup GF flour", "¼ tsp baking powder", "¼ cup white chocolate chips"], ["Mix, pour in a greased 6-inch pan.", S('Bake', 320, 18)], 'Easy', 4),
    ("Peanut butter brownies", ["½ box GF brownie mix batter", "3 tbsp peanut butter"], ["Pour batter into a greased 6-inch pan. Drop peanut butter on top and swirl with a knife.", S('Bake', 320, 22)], 'Easy', 4),
    ("Mini cheesecakes", ["4 oz cream cheese", "2 tbsp sugar", "1 egg", "½ tsp vanilla", "4 GF graham crackers, crushed + 1 tbsp butter"], ["Press crumbs into 4 silicone cups.", "Beat cheese, sugar, egg, vanilla; pour over.", S('Bake', 300, 12), "Chill 2 hours."], 'Challenge', 4),
    ("Nutella-style banana boats", ["2 bananas", "2 tbsp chocolate hazelnut spread (check label)"], ["Slit bananas through the top peel, spread inside.", "Wrap in foil.", S('Bake', 350, 7)], 'Easy', 2),
    ("Peanut butter banana boats", ["2 bananas", "2 tbsp peanut butter", "1 tbsp chocolate chips"], ["Slit bananas, fill.", "Wrap in foil.", S('Bake', 350, 7)], 'Easy', 2),
    ("Caramel apple slices", ["2 apples, sliced", "1 tbsp butter", "2 tbsp caramel sauce"], ["Toss apples with butter.", S('Bake', 350, 10), "Drizzle with caramel."], 'Easy', 2),
    ("Brown sugar grilled pineapple", ["6 pineapple spears", "2 tbsp brown sugar", "½ tsp cinnamon"], ["Sprinkle spears with sugar and cinnamon.", S('Air Fry', 400, 10, "Flip at 5.")], 'Easy', 2),
    ("Mini lava cakes with raspberries", ["Molten chocolate lava cake batter", "8 raspberries"], ["Make the lava cake batter. Pour in ramekins and push raspberries in.", S('Bake', 350, 9)], 'Medium', 2),
    ("Churro tortilla twists", ["2 GF tortillas", "1 tbsp melted butter", "2 tbsp cinnamon sugar"], ["Cut into strips, twist, brush with butter.", S('Air Fry', 350, 5), "Roll in cinnamon sugar."], 'Easy', 2),
]:
    btn = 'Air Fry' if 'Air Fry' in ' '.join(st) else 'Bake'
    m = int(__import__('re').findall(r'(\d+) minutes', ' '.join(st))[0])
    R(name, DS, btn, 350, m, ing, st, serves=sv if sv <= 2 else None, makes=sv if sv > 2 else None, level=lvl)

SAUCES = [("GF hoisin-style sauce", ["¼ cup GF tamari", "2 tbsp peanut butter", "1 tbsp honey", "1 tbsp molasses or brown sugar", "2 tsp rice vinegar", "½ tsp garlic powder", "Pinch of Chinese five-spice (optional)"], "Whisk until smooth. Store hoisin is usually made with wheat; this one isn't."),
          ("GF plum sauce", ["½ cup plum jam", "1 tbsp rice vinegar", "1 tbsp GF tamari", "½ tsp garlic powder"], "Microwave 30 seconds and stir. Great with spring rolls."),
          ("GF stir-fry sauce", ["¼ cup GF tamari", "2 tbsp brown sugar", "1 tbsp rice vinegar", "1 tsp sesame oil", "½ tsp garlic powder", "1 tbsp cornstarch", "¼ cup water"], "Microwave 60–90 seconds, stirring every 30, until thick."),
          ("GF duck sauce", ["½ cup apricot jam", "1 tbsp rice vinegar", "1 tsp GF tamari"], "Stir together. The sweet orange dip from takeout bags, without the mystery ingredients."),
          ("GF beef gravy", ["1 cup GF beef broth", "1 tbsp butter", "1½ tbsp cornstarch mixed with 2 tbsp cold water", "Salt"], "Microwave broth and butter 60 seconds. Stir in the cornstarch mix. Microwave 60 more seconds, stirring every 20, until thick."),
          ("Cheese sauce", ["1 cup shredded cheddar", "½ cup milk", "1 tsp cornstarch"], "Toss cheese with cornstarch. Microwave with milk in 30-second bursts, stirring, until smooth."),
          ("Honey BBQ sauce", ["½ cup ketchup", "2 tbsp honey", "1 tbsp brown sugar", "1 tbsp white vinegar", "½ tsp sweet paprika", "¼ tsp garlic powder"], "Stir and microwave 60 seconds."),
          ("Maple Dijon dip", ["2 tbsp maple syrup", "2 tbsp Dijon mustard", "1 tbsp mayonnaise"], "Stir together."),
          ("Garlic aioli", ["½ cup mayonnaise", "½ tsp garlic powder", "1 tsp lemon juice"], "Stir; rest 10 minutes."),
          ("Tzatziki", ["½ cup plain Greek yogurt", "¼ cucumber, grated and squeezed dry", "½ tsp dried dill", "Pinch of garlic powder and salt"], "Stir; chill 20 minutes."),
          ("Hawaiian pineapple sauce", ["½ cup pineapple juice", "2 tbsp brown sugar", "1 tbsp GF tamari", "2 tsp cornstarch"], "Microwave 60–90 seconds, stirring every 30."),
          ("Simple guacamole", ["2 ripe avocados", "Juice of ½ lime", "¼ tsp salt", "2 tbsp diced tomato"], "Mash avocados with a fork; stir in the rest.")]
for name, ing, how in SAUCES:
    steps = [s.strip() + ('.' if not s.strip().endswith('.') else '') for s in how.split('. ') if s.strip()]
    R(name, SA, 'Microwave' if 'icrowave' in how else 'No cooking', 0, 2, ing, steps, makes=1, spec='', tags=['Try something new'] if name == 'Tzatziki' else None)
