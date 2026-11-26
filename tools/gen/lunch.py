from common import R, set_step as S
L = 'Lunch'

# Quesadillas
for name, fill in [
    ("BBQ chicken quesadilla", ["½ cup shredded cooked chicken", "1 tbsp GF BBQ sauce"]),
    ("Steak and cheese quesadilla", ["½ cup thin-sliced cooked steak"]),
    ("Bacon ranch chicken quesadilla", ["½ cup shredded cooked chicken", "2 slices cooked bacon, crumbled", "1 tbsp GF ranch"]),
    ("Ground beef taco quesadilla", ["½ cup cooked ground beef with Mild taco seasoning"]),
    ("Ham and Swiss quesadilla", ["3 slices ham, chopped"]),
    ("Breakfast sausage quesadilla", ["2 cooked GF sausages, chopped", "1 scrambled egg"]),
    ("Pepperoni pizza quesadilla", ["10 slices GF pepperoni", "2 tbsp pizza sauce"]),
    ("Black bean and corn quesadilla", ["¼ cup canned black beans, rinsed", "¼ cup corn kernels"]),
]:
    cheese = "½ cup shredded mozzarella" if 'pizza' in name.lower() else ("½ cup shredded Swiss" if 'Swiss' in name else "½ cup shredded cheddar")
    R(name, L, 'Air Fry', 370, 6, ["2 small GF or corn tortillas", cheese] + fill,
      ["Lay one tortilla in the basket. Spread the fillings and cheese on it, then top with the second tortilla.",
       "Put a small trivet or upside-down ramekin on top so the fan can't blow the top tortilla off.",
       S('Air Fry', 370, 6, "Flip at 3 minutes."),
       "Cut into 4 triangles. Dip in sour cream or mild salsa."],
      serves=1, tags=['Try something new'] if 'bean' in name else None)

# Melts
for name, fill, cheese in [
    ("Ham and cheese melt", "3 slices ham", "2 slices cheddar"), ("Turkey and Swiss melt", "3 slices deli turkey (check label)", "2 slices Swiss"),
    ("Chicken bacon ranch melt", "½ cup sliced cooked chicken, 2 slices cooked bacon, 1 tbsp GF ranch", "2 slices mozzarella"),
    ("Pizza melt", "8 slices GF pepperoni, 2 tbsp pizza sauce", "2 slices mozzarella"),
    ("Roast beef and cheddar melt", "3 slices roast beef", "2 slices cheddar"),
    ("BLT on toasted GF bread", "3 slices cooked bacon, lettuce, tomato slices, 1 tbsp mayonnaise", None),
    ("Patty melt", "1 cooked burger patty, 2 tbsp cooked onions", "2 slices Swiss"),
    ("Grilled ham and pineapple", "2 slices ham, 2 pineapple rings", "2 slices mozzarella"),
]:
    if cheese:
        R(name, L, 'Air Fry', 360, 8, ["2 slices GF bread", "1 tbsp soft butter", fill, cheese],
          ["Butter one side of each slice of bread. Buttered sides go on the outside.",
           "Layer cheese and filling between the slices.", "Pin with a toothpick so the top can't blow off.",
           S('Air Fry', 360, 8, "Flip at 4 minutes."), "Take out the toothpick before eating."], serves=1)
    else:
        R(name, L, 'Air Fry', 360, 4, ["2 slices GF bread", fill],
          ["Air Fry the bread at 360°F for 4 minutes, flipping at 2, to toast it.",
           "Spread mayonnaise on the toast. Stack bacon, lettuce and tomato.", "Cut in half and eat right away."], serves=1)

# Wraps
for name, protein, extra in [
    ("BBQ chicken wrap", "4 crispy chicken fingers or ½ cup cooked chicken", "1 tbsp GF BBQ sauce, shredded cheddar, lettuce"),
    ("Turkey club wrap", "4 slices deli turkey", "2 slices cooked bacon, lettuce, tomato, 1 tbsp mayonnaise"),
    ("Steak and cheese wrap", "½ cup sliced cooked steak", "cooked peppers and onions, shredded mozzarella"),
    ("Honey mustard chicken wrap", "4 crispy chicken fingers", "Honey mustard dip, lettuce, shredded cheddar"),
    ("Chicken Caesar wrap", "½ cup sliced cooked chicken", "romaine lettuce, Parmesan, 1 tbsp GF Caesar dressing (check label)"),
    ("Popcorn chicken ranch wrap", "1 cup popcorn chicken", "GF ranch, lettuce, shredded cheddar"),
]:
    R(name, L, 'Air Fry', 380, 5, ["1 large GF tortilla", protein, extra],
      ["Reheat or cook the chicken or meat: " + S('Air Fry', 380, 5, "Shake once."),
       "Warm the tortilla in the microwave for 20 seconds.",
       "Line up the fillings down the middle, fold in the sides and roll tightly.",
       "For a toasted wrap: Air Fry seam-side down at 380°F for 2 more minutes."], serves=1)

# Pizzas
for name, top in [
    ("Hawaiian tortilla pizza", "2 slices ham, chopped, ¼ cup pineapple bits"), ("BBQ chicken pizza", "¼ cup cooked chicken, 1 tbsp GF BBQ sauce (instead of pizza sauce), red onion slices"),
    ("Meat lovers pizza", "GF pepperoni, cooked sausage crumbles, cooked bacon bits"), ("Three-cheese pizza", "2 tbsp cheddar, 1 tbsp Parmesan"),
    ("Pepperoni pizza", "12 slices GF pepperoni"), ("Veggie supreme pizza", "sliced mushrooms, sweet peppers, onion"),
    ("Bacon cheeseburger pizza", "¼ cup cooked ground beef, 1 slice cooked bacon, pickle slices"), ("Chicken bacon ranch pizza", "¼ cup cooked chicken, cooked bacon, GF ranch drizzle"),
]:
    R(name, L, 'Air Fry', 350, 6, ["1 GF pizza crust or large GF tortilla (sized to fit the basket)", "3 tbsp pizza sauce (check label)", "½ cup shredded mozzarella", top],
      ["If using a frozen GF crust, pre-bake it: Air Fry at 350°F for 3 minutes.",
       "Spread sauce on the crust, leaving a thin edge. Add cheese, then toppings.",
       "Slide it into the basket.", S('Air Fry', 350, 6), "Rest 1 minute, then cut."], serves=1)

# Stuffed potatoes
for name, fill in [
    ("Broccoli cheddar stuffed potato", "½ cup steamed broccoli, ½ cup shredded cheddar"), ("Mild beef chili stuffed potato", "½ cup mild chili (no chili powder; see Mild taco seasoning)"),
    ("BBQ chicken stuffed potato", "½ cup shredded chicken tossed in 2 tbsp GF BBQ sauce"), ("Taco beef stuffed potato", "½ cup taco-seasoned ground beef, sour cream"),
    ("Ham and cheese stuffed potato", "¼ cup diced ham, ½ cup shredded cheddar"), ("Bacon ranch stuffed potato", "2 slices cooked bacon, 1 tbsp GF ranch, ¼ cup cheddar"),
]:
    R(name, L, 'Roast', 400, 42, ["1 large russet potato", "1 tsp oil", "Pinch of coarse salt", fill],
      ["Scrub the potato and poke it 6 times with a fork.", "Rub with oil and salt.", S('Roast', 400, 40, "Turn it once halfway."),
       "Cut open and fluff the inside with a fork. Pile on the filling.", "Put back in for 2 minutes to melt the cheese."], serves=1)

# Rice bowls
for name, prot, sauce, ptime in [
    ("Teriyaki chicken rice bowl", "1 chicken breast, cut into 1-inch pieces", "Mild teriyaki sauce", 12),
    ("BBQ chicken rice bowl", "1 chicken breast, cut into 1-inch pieces", "GF BBQ sauce", 12),
    ("Steak bite rice bowl", "8 oz (225 g) sirloin, cut into 1-inch cubes", "Garlic butter", 8),
    ("Sweet and sour chicken bowl", "1 chicken breast, cut into 1-inch pieces", "Sweet and sour sauce", 12),
    ("Honey garlic pork bowl", "8 oz (225 g) pork tenderloin, cut into 1-inch cubes", "Honey garlic sauce", 12),
    ("Chicken burrito bowl", "1 chicken breast, cut into 1-inch pieces", "Mild taco seasoning, sour cream and mild salsa", 12),
    ("Sausage and veggie rice bowl", "2 GF sausages, sliced", "GF honey mustard", 12),
    ("Mild bulgogi-style beef bowl", "8 oz (225 g) thin-sliced sirloin", "2 tbsp GF tamari mixed with 1 tbsp brown sugar", 8),
]:
    R(name, L, 'Air Fry', 400, ptime, [prot, "1 tsp oil", "½ tsp salt", "1 cup broccoli florets or mixed veggies", "1 cup cooked rice (microwave pouch is fine)", "3 tbsp " + sauce],
      ["Toss the meat with oil and salt. Put it in basket 1. Toss the veggies with a little oil and put them in basket 2.",
       f"Basket 1: Air Fry at 400°F for {ptime} minutes. Basket 2: Roast at 380°F for 10 minutes. Press SYNC, then Start.",
       "Shake both baskets halfway.", "Warm the rice. Toss the cooked meat with the sauce.",
       "Build the bowl: rice, veggies, meat. Check chicken or pork reached safe temperature (165°F chicken, 145°F pork)."],
      serves=1, tags=['DualZone meal'])

# Nachos
for name, top in [
    ("Chicken nachos", "½ cup shredded cooked chicken"), ("BBQ pulled chicken nachos", "½ cup chicken tossed in GF BBQ sauce"),
    ("Bacon cheeseburger nachos", "½ cup cooked ground beef, 2 slices bacon, pickles"), ("Steak nachos", "½ cup chopped cooked steak"),
    ("Breakfast nachos", "1 scrambled egg, 2 slices cooked bacon"),
]:
    R(name, L, 'Bake', 350, 6, ["2 handfuls plain corn tortilla chips (check label)", "1 cup shredded cheddar", top, "Sour cream and mild salsa to serve"],
      ["Line a 6-inch pan or a foil boat with a layer of chips. Add half the cheese and topping.",
       "Add a second layer of chips and the rest of the cheese and topping.",
       S('Bake', 350, 6, "Cheese should be melted and bubbly."), "Add cold toppings and eat right away."], serves=1)

# Taquitos
for name, fill in [("Beef taquitos", "1 cup cooked ground beef, ½ cup shredded cheese"), ("Chicken ranch taquitos", "1 cup shredded chicken, 2 tbsp GF ranch, ½ cup cheese"),
                   ("Potato and cheese taquitos", "1 cup mashed potato, ½ cup shredded cheese"), ("BBQ chicken taquitos", "1 cup shredded chicken, 2 tbsp GF BBQ sauce, ½ cup cheese")]:
    R(name, L, 'Air Fry', 400, 9, ["8 corn tortillas", fill],
      ["Mix the filling in a bowl.", "Wrap tortillas in a damp paper towel and microwave 30 seconds so they bend.",
       "Put 2 tbsp filling on each tortilla, roll tightly and lay seam-side down.", "Spray with oil. 4 per basket; press MATCH.",
       S('Air Fry', 400, 9), "Dip in sour cream or mild salsa."], makes=8, level='Medium', tags=['Freezer-friendly'])

# Hot dogs
for name, extra, st in [("Chili cheese dogs", "½ cup mild chili, ¼ cup shredded cheddar", "Spoon warm mild chili and cheese over the dogs in the buns and Air Fry 2 more minutes."),
                        ("Bacon-wrapped hot dogs", "4 slices bacon", "Wrap each hot dog in bacon before cooking; cook 10 minutes instead."),
                        ("Cheese-stuffed hot dogs", "4 strips cheddar", "Cut a slit in each dog, push in a strip of cheese, then cook."),
                        ("Sauerkraut and mustard dogs", "½ cup sauerkraut, yellow mustard", "Top with warm sauerkraut and mustard.")]:
    R(name, L, 'Air Fry', 380, 6, ["4 GF hot dogs", "4 GF hot dog buns", extra],
      ["Poke each hot dog twice with a fork.", st if 'Wrap' in st or 'slit' in st else "Put hot dogs in the basket in one layer.",
       S('Air Fry', 380, 6), "Add the opened buns for the last 1 minute to warm.", st if not ('Wrap' in st or 'slit' in st) else "Add mustard and ketchup."],
      serves=2, tags=['Try something new'] if 'Sauerkraut' in name else None)

# Crispy chicken salads
for name, add in [("Crispy chicken Cobb salad", "chopped egg, bacon, tomato, cheddar"), ("Honey mustard chicken salad", "cucumber, carrots, Honey mustard dip"), ("BBQ ranch chicken salad", "corn, cheddar, GF ranch and BBQ drizzle")]:
    R(name, L, 'Air Fry', 400, 10, ["4 crispy chicken fingers (fresh or frozen GF)", "3 cups chopped romaine", add],
      ["Cook the chicken fingers: " + S('Air Fry', 400, 10, "Flip at 5 minutes."), "Slice the chicken.",
       "Pile lettuce in a bowl, add toppings and chicken, then the dressing."], serves=1, tags=['Try something new'])
