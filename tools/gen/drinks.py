from bullet import B, blend
BR = 'Breakfast'; DS = 'Desserts'; DR = 'Drinks and smoothies'

FRUITS = {
 'strawberry': "¾ cup frozen strawberries", 'blueberry': "¾ cup frozen blueberries", 'raspberry': "¾ cup frozen raspberries", 'mango': "¾ cup frozen mango",
 'pineapple': "¾ cup frozen pineapple", 'peach': "¾ cup frozen peaches", 'cherry': "¾ cup frozen pitted cherries", 'banana': "1 frozen banana",
 'mixed berry': "¾ cup frozen mixed berries", 'kiwi': "1 kiwi, peeled", 'apple': "½ apple, cored and chopped", 'orange': "1 orange, peeled",
}
BASES = [("milk", "¾ cup milk"), ("yogurt", "½ cup vanilla yogurt + ½ cup milk"), ("juice", "¾ cup orange or apple juice"), ("coconut", "¾ cup coconut milk beverage")]
PAIRS = [('strawberry', 'mango'), ('strawberry', 'peach'), ('strawberry', 'pineapple'), ('strawberry', 'kiwi'), ('blueberry', 'banana'), ('blueberry', 'peach'), ('blueberry', 'mango'),
         ('raspberry', 'banana'), ('raspberry', 'peach'), ('raspberry', 'mango'), ('mango', 'pineapple'), ('mango', 'banana'), ('mango', 'orange'), ('pineapple', 'banana'),
         ('pineapple', 'orange'), ('peach', 'banana'), ('peach', 'mango'), ('cherry', 'banana'), ('cherry', 'blueberry'), ('mixed berry', 'banana'), ('mixed berry', 'peach'),
         ('kiwi', 'banana'), ('kiwi', 'pineapple'), ('apple', 'banana'), ('orange', 'banana'), ('strawberry', 'raspberry'), ('blueberry', 'raspberry'), ('cherry', 'peach')]
seen = set()
for i, (a, b) in enumerate(PAIRS):
    for j, (bn, bl) in enumerate(BASES):
        if (i + j) % 2: continue
        name = f"{a.title()} {b} smoothie" + ("" if bn == 'milk' else f" with {bn}")
        if name in seen: continue
        seen.add(name)
        ing = [FRUITS[a], FRUITS[b].replace('¾ cup', '½ cup'), bl, "1 tsp honey (optional)"]
        B(name, DR, ing, blend(), intro="A breakfast smoothie for one. Frozen fruit makes it thick and cold without ice.",
          tags=['Try something new'] if 'kiwi' in name.lower() or bn == 'coconut' else None)

for n, ing in [("Chocolate banana protein shake", ["1 frozen banana", "1 scoop GF chocolate protein powder", "1 cup milk"]),
               ("Vanilla berry protein shake", ["¾ cup frozen mixed berries", "1 scoop GF vanilla protein powder", "1 cup milk"]),
               ("Strawberry protein shake", ["¾ cup frozen strawberries", "1 scoop GF vanilla protein powder", "¾ cup milk", "¼ cup Greek yogurt"]),
               ("Mocha protein shake", ["½ cup cold coffee", "1 scoop GF chocolate protein powder", "½ cup milk", "4 ice cubes"]),
               ("Peanut butter cup protein shake", ["1 frozen banana", "1 scoop GF chocolate protein powder", "1 tbsp peanut butter", "1 cup milk"]),
               ("Cinnamon roll protein shake", ["1 frozen banana", "1 scoop GF vanilla protein powder", "½ tsp cinnamon", "2 tbsp GF oats", "1 cup milk"]),
               ("Cookies and cream protein shake", ["1 scoop GF vanilla protein powder", "1 GF chocolate sandwich cookie", "1 cup milk", "4 ice cubes"]),
               ("Tropical protein shake", ["½ cup frozen mango", "½ cup frozen pineapple", "1 scoop GF vanilla protein powder", "1 cup coconut milk beverage"]),
               ("Blueberry muffin protein shake", ["¾ cup frozen blueberries", "1 scoop GF vanilla protein powder", "2 tbsp GF oats", "1 cup milk"]),
               ("Pumpkin pie protein shake", ["⅓ cup pumpkin purée", "1 scoop GF vanilla protein powder", "½ tsp pumpkin pie spice", "1 cup milk", "4 ice cubes"])]:
    B(n, DR, ing, blend(), intro="Check your protein powder says gluten-free; many flavoured ones contain malt or cookie bits.")

for n, ing in [("Strawberry milkshake", ["2 scoops vanilla ice cream", "½ cup frozen strawberries", "½ cup milk"]), ("Banana milkshake", ["2 scoops vanilla ice cream", "1 banana", "½ cup milk"]),
               ("Peanut butter milkshake", ["2 scoops vanilla ice cream", "2 tbsp peanut butter", "½ cup milk"]), ("Mint chocolate chip milkshake", ["2 scoops mint chocolate chip ice cream", "½ cup milk"]),
               ("Caramel milkshake", ["2 scoops vanilla ice cream", "2 tbsp caramel sauce", "½ cup milk"]), ("Coffee milkshake", ["2 scoops coffee or vanilla ice cream", "¼ cup cold coffee", "¼ cup milk"]),
               ("Blueberry cheesecake milkshake", ["2 scoops vanilla ice cream", "½ cup frozen blueberries", "1 tbsp cream cheese", "½ cup milk"]), ("Mango lassi-style shake", ["¾ cup frozen mango", "½ cup plain yogurt", "½ cup milk", "1 tbsp sugar"]),
               ("Orange creamsicle shake", ["2 scoops vanilla ice cream", "½ cup orange juice"]), ("Chocolate peanut butter banana shake", ["2 scoops chocolate ice cream", "½ banana", "1 tbsp peanut butter", "½ cup milk"]),
               ("Birthday cake milkshake", ["2 scoops vanilla ice cream", "½ cup milk", "1 tbsp sprinkles (check label)"]), ("Cherry vanilla milkshake", ["2 scoops vanilla ice cream", "½ cup frozen cherries", "½ cup milk"])]:
    B(n, DR, ing, blend(how="Blend in three 10-second pulses, shaking the cup between"), intro="Ice cream is usually gluten-free, but flavours with cookie dough, brownie or cake pieces are not. Check the label.")

for n, top in [("Acai-style berry smoothie bowl", "sliced banana, GF granola, coconut"), ("Mango smoothie bowl", "kiwi, coconut, chia seeds"), ("Peanut butter banana smoothie bowl", "banana slices, chocolate chips, peanuts"),
               ("Strawberry smoothie bowl", "sliced strawberries, GF granola, honey"), ("Chocolate cherry smoothie bowl", "cherries, cacao nibs or chocolate chips"), ("Tropical smoothie bowl", "pineapple, mango, coconut"),
               ("Blueberry crumble smoothie bowl", "blueberries, crushed GF graham cracker, maple"), ("Green smoothie bowl", "apple slices, GF granola, hemp hearts")]:
    B(n, BR, ["1½ cups frozen fruit (to match the name)", "1 frozen banana", "¼ cup milk or yogurt", "Toppings: " + top],
      ["Put milk in the short cup, then the frozen fruit and banana.", "Pulse 10 seconds at a time, shaking and scraping between, until thick like soft-serve. Add milk a spoon at a time only if it's stuck.",
       "Scoop into a bowl and add the toppings."], intro="Thicker than a smoothie, eaten with a spoon. Granola must say gluten-free (oats).", tags=['Try something new'])

for n, ing in [("Iced caramel latte", ["½ cup cold coffee", "½ cup milk", "1 tbsp caramel sauce", "6 ice cubes"]), ("Mocha frappe", ["½ cup cold coffee", "½ cup milk", "1 tbsp chocolate syrup", "6 ice cubes"]),
               ("Vanilla frappe", ["½ cup cold coffee", "½ cup milk", "1 tbsp vanilla syrup or 1 tsp sugar + ¼ tsp vanilla", "6 ice cubes"]), ("Iced chai latte (mild)", ["½ cup cold brewed chai tea", "½ cup milk", "1 tsp honey", "4 ice cubes"]),
               ("Hot chocolate mix (blend, then heat milk)", ["¼ cup cocoa", "⅓ cup sugar", "¼ cup powdered milk", "Pinch of salt"]), ("Strawberry lemonade slush", ["¾ cup frozen strawberries", "¾ cup lemonade", "4 ice cubes"]),
               ("Frozen lemonade", ["1 cup lemonade", "8 ice cubes"]), ("Watermelon slush", ["1½ cups frozen watermelon cubes", "2 tbsp lime juice", "1 tsp honey"]),
               ("Orange julius-style drink", ["½ cup orange juice concentrate (thawed)", "½ cup milk", "1 tsp vanilla", "1 tbsp sugar", "6 ice cubes"]), ("Pina colada mocktail", ["¾ cup frozen pineapple", "½ cup coconut milk beverage", "¼ cup pineapple juice"])]:
    B(n, DR, ing, blend(how="Blend in 10-second pulses until slushy") if 'mix' not in n else ["Blend everything 10 seconds in the short cup to a fine powder.", "Store in a jar.", "For a mug: stir 3 tbsp mix into 1 cup hot milk (heat the milk in the microwave, not the Magic Bullet)."])

for n, ing in [("Ranch-dill veggie dip", ["½ cup sour cream", "¼ cup mayo", "1 tsp dried dill", "½ tsp garlic powder", "Pinch of salt"]), ("Honey garlic dipping sauce (blended)", ["¼ cup honey", "2 tbsp GF tamari", "½ tsp garlic powder", "1 tsp rice vinegar"]),
               ("Creamy avocado dressing", ["½ avocado", "¼ cup Greek yogurt", "1 tbsp lime juice", "2 tbsp water", "Pinch of salt and garlic powder"]), ("Maple balsamic dressing", ["¼ cup olive oil", "2 tbsp balsamic vinegar", "1 tbsp maple syrup", "1 tsp Dijon"]),
               ("Greek dressing", ["¼ cup olive oil", "2 tbsp red wine vinegar", "1 tsp dried oregano", "Pinch of garlic powder and salt"]), ("Sweet poppyseed dressing", ["¼ cup mayo", "2 tbsp sugar", "1 tbsp white vinegar", "1 tsp poppy seeds"]),
               ("Spinach artichoke dip (blend, then bake)", ["4 oz cream cheese", "½ cup thawed spinach, squeezed", "½ cup canned artichokes", "¼ cup Parmesan", "¼ cup mozzarella"]),
               ("Roasted red pepper hummus", ["1 can (540 mL) chickpeas, drained", "½ cup jarred roasted red peppers", "2 tbsp tahini", "1 tbsp lemon juice", "½ tsp salt"]),
               ("Smooth applesauce dip for pork", ["1 cup applesauce", "1 tbsp maple syrup", "Pinch of cinnamon"]), ("Peanut dipping sauce", ["3 tbsp peanut butter", "2 tbsp GF tamari", "1 tbsp honey", "1 tbsp lime juice", "3 tbsp warm (not hot) water"]),
               ("Burger sauce (blended)", ["¼ cup mayo", "2 tbsp ketchup", "1 tbsp mustard", "1 dill pickle spear"]), ("Tartar sauce", ["½ cup mayo", "1 dill pickle", "1 tsp lemon juice", "1 tsp dried dill"])]:
    steps = blend('short cup', "Blend in 5-second pulses until smooth (pulse only once or twice for chunky)")
    if 'bake' in n: steps += ["Spread in a 6-inch pan and Air Fry at 350°F for 10 minutes until bubbly."]
    B(n, 'Sauces, dips and seasoning blends', ing, steps, serves=4, intro="Homemade means you know there's no hidden wheat.")
