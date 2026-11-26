from common import R
MB = 'Magic Bullet'
RULES = "Magic Bullet rules: never blend anything hot (steam builds pressure in the sealed cup), stay under the MAX line, and blend in pulses of 10 seconds or less."
def B(name, chapter, ing, steps, serves=1, makes=None, intro='', tags=None, level='Easy', secs=30, cup='tall cup'):
    spec = f"Magic Bullet · {cup} · about {max(1, secs // 60) if secs >= 60 else 1} min"
    R(name, chapter, 'Blend', 0, 3, ing, steps, serves=None if makes else serves, makes=makes, spec=spec, intro=intro, tags=tags, level=level, notes=[RULES], appliance='Magic Bullet')
def blend(cup='tall cup', how="Twist the cross blade on tight, flip it onto the base and press down to blend about 30 seconds until smooth"):
    return [f"Put the ingredients in the {cup}, liquids first and frozen things last, below the MAX line.", how + ".", "Twist off the blade, put on a lid or sip ring, and enjoy."]

SMOOTHIES = [("Strawberry banana smoothie", ["1 cup frozen strawberries", "1 banana", "¾ cup milk", "2 tbsp vanilla yogurt"]),
             ("Mixed berry smoothie", ["1 cup frozen mixed berries", "½ banana", "¾ cup apple juice", "¼ cup yogurt"]),
             ("Tropical mango pineapple smoothie", ["½ cup frozen mango", "½ cup frozen pineapple", "¾ cup orange juice", "¼ cup yogurt"]),
             ("Peanut butter banana smoothie", ["1 frozen banana", "1 tbsp peanut butter", "¾ cup milk", "1 tsp honey"]),
             ("Chocolate peanut butter protein shake", ["1 frozen banana", "1 scoop GF chocolate protein powder (check label)", "1 tbsp peanut butter", "1 cup milk"]),
             ("Blueberry oat breakfast smoothie", ["¾ cup frozen blueberries", "2 tbsp GF quick oats", "½ banana", "¾ cup milk", "1 tsp maple syrup"]),
             ("Orange creamsicle smoothie", ["¾ cup orange juice", "½ cup vanilla yogurt", "½ frozen banana", "3 ice cubes"]),
             ("Green apple smoothie (try it!)", ["1 handful baby spinach", "½ green apple, chopped", "½ frozen banana", "¾ cup apple juice"]),
             ("Strawberry kiwi smoothie", ["¾ cup frozen strawberries", "1 kiwi, peeled", "¾ cup apple juice", "¼ cup yogurt"]),
             ("Cherry chocolate smoothie", ["¾ cup frozen cherries", "1 tbsp cocoa powder", "¾ cup milk", "1 tsp honey"])]
for n, ing in SMOOTHIES:
    B(n, 'Breakfast', ing, blend(), intro="Breakfast in 60 seconds, no cooking. Use the tall cup and drink it from the travel mug.", tags=['Try something new'] if 'spinach' in ' '.join(ing) or 'kiwi' in n else None)
for n, ing in [("Vanilla milkshake", ["2 scoops vanilla ice cream", "½ cup milk", "½ tsp vanilla"]), ("Chocolate milkshake", ["2 scoops chocolate ice cream", "½ cup milk", "1 tbsp chocolate syrup (check label)"]),
               ("Cookies and cream milkshake", ["2 scoops vanilla ice cream", "½ cup milk", "2 GF chocolate sandwich cookies"]), ("Iced coffee frappe", ["½ cup cold coffee", "½ cup milk", "1 tbsp sugar or caramel syrup", "6 ice cubes"])]:
    B(n, 'Desserts', ing, blend(how="Blend in three 10-second pulses, shaking the cup between pulses"), intro="Regular cookies have wheat; buy GF sandwich cookies." if 'cookies' in n else '')
B("Banana nice cream", 'Desserts', ["2 frozen bananas, in coins", "2–3 tbsp milk", "Optional: 1 tbsp peanut butter or cocoa"], blend('short cup', "Pulse 10 seconds at a time, shaking and scraping between pulses, until it looks like soft-serve"), serves=1, intro="One-ingredient 'ice cream'.", tags=['Try something new'])
B("Mild restaurant-style salsa", 'Sauces, dips and seasoning blends', ["1 can (398 mL) diced tomatoes, drained", "¼ onion", "1 tbsp lime juice", "¼ tsp garlic powder", "¼ tsp salt", "Small handful of cilantro (optional)"],
  blend('short cup', "Pulse 3–4 times, 1 second each, for chunky salsa. Don't hold it down or it turns to juice"), serves=4, intro="Restaurant salsa without the jalapeño.")
B("Classic hummus", 'Sauces, dips and seasoning blends', ["1 can (540 mL) chickpeas, drained (save the liquid)", "2 tbsp tahini", "2 tbsp lemon juice", "2 tbsp olive oil", "¼ tsp garlic powder", "½ tsp salt", "3–4 tbsp chickpea liquid"],
  blend('tall cup', "Pulse 10 seconds, shake, repeat 4–5 times. Add more chickpea liquid a spoon at a time if it's stuck"), serves=4, tags=['Try something new'], intro="Dip veggies, GF crackers or tortilla chips.")
B("Creamy ranch dressing", 'Sauces, dips and seasoning blends', ["½ cup mayonnaise", "⅓ cup sour cream", "¼ cup milk", "½ tsp dried dill", "½ tsp dried parsley", "¼ tsp garlic powder", "¼ tsp onion powder", "Pinch of salt"],
  blend('short cup', "Blend 10 seconds"), serves=6, intro="Smoother than stirring, and you can store it right in the cup with a solid lid.")
B("Caesar dressing (GF)", 'Sauces, dips and seasoning blends', ["½ cup mayonnaise", "¼ cup grated Parmesan", "1 tbsp lemon juice", "1 tsp Dijon", "1 tsp GF Worcestershire", "¼ tsp garlic powder"], blend('short cup', "Blend 10 seconds"), serves=6,
  intro="Many bottled Caesars are gluten-free but some aren't. Homemade is safe.")
B("Honey mustard (blended)", 'Sauces, dips and seasoning blends', ["¼ cup Dijon", "¼ cup honey", "¼ cup mayonnaise", "1 tsp lemon juice"], blend('short cup', "Blend 5 seconds"), serves=6)
B("Cheese sauce mix (blend, then microwave)", 'Sauces, dips and seasoning blends', ["1 cup milk", "1½ cups shredded cheddar", "1 tbsp cornstarch", "Pinch of salt"],
  ["Blend milk, cornstarch and salt COLD for 5 seconds.", "Pour into a microwave bowl with the cheese.", "Microwave in 30-second bursts, stirring each time, until smooth and thick (about 2 minutes)."], serves=4, intro="Nacho cheese for chips, fries and broccoli.")
B("Fresh GF breadcrumbs", 'Sauces, dips and seasoning blends', ["2 slices GF bread (day-old is best), torn"], blend('short cup', "Pulse 5–6 times until crumbs form"),
  makes=1, intro="Use leftover GF bread instead of buying GF breadcrumbs. Toast them for 'panko': Air Fry at 300°F for 4 minutes, shaking once.", tags=['Freezer-friendly'])
B("GF pancake batter", 'Breakfast', ["1 cup GF all-purpose flour", "1 egg", "¾ cup milk", "1 tbsp sugar", "1 tsp baking powder", "1 tbsp melted butter", "Pinch of salt"],
  ["Put milk, egg and butter in the tall cup, then the dry ingredients.", "Blend 10 seconds. Scrape the sides and blend 5 more.", "Cook in a greased non-stick pan on medium heat (pour ¼ cup, flip when bubbles pop), or pour into silicone cups and Bake in the air fryer at 320°F for 9 minutes for pancake bites."],
  serves=2)
B("Mild guacamole (chunky)", 'Sauces, dips and seasoning blends', ["2 ripe avocados", "1 tbsp lime juice", "¼ tsp salt", "1 tbsp chopped onion"], blend('short cup', "Pulse 2–3 times only, so it stays chunky"), serves=4)
B("Basil pesto (no pine nuts needed)", 'Sauces, dips and seasoning blends', ["1 cup fresh basil leaves", "¼ cup Parmesan", "¼ cup olive oil", "2 tbsp sunflower seeds or walnuts", "½ garlic clove", "Pinch of salt"],
  blend('short cup', "Pulse 10 seconds, scrape, repeat until smooth"), serves=4, tags=['Try something new'], intro="Toss with GF pasta or spread on chicken before air frying.")
B("Strawberry chia jam", 'Breakfast', ["1 cup strawberries (fresh or thawed)", "1 tbsp maple syrup", "1 tbsp chia seeds"], ["Blend strawberries and maple 10 seconds.", "Stir in chia seeds and refrigerate 2 hours; it thickens like jam."], serves=6)
B("Whipped cream", 'Desserts', ["½ cup cold whipping cream", "1 tbsp icing sugar", "¼ tsp vanilla"], blend('short cup', "Blend in 5-second pulses (about 20 seconds total) until thick. Stop as soon as it holds a shape or it turns to butter"), serves=2)
B("Chopped veggies in seconds", 'Sides and veggies', ["1 onion, or 1 pepper, or 2 carrots, cut into chunks"], blend('short cup', "Pulse 1 second at a time, 3–5 times, for a fine chop"), serves=2,
  intro="Use this for any recipe that says diced onion or grated carrot.")
B("Grated Parmesan", 'Sauces, dips and seasoning blends', ["2 oz (60 g) Parmesan wedge, cut into 1-inch cubes"], blend('short cup', "Pulse 5 seconds at a time until it looks like sand"), makes=1)
B("Tomato soup (blend cooled, then heat)", 'Lunch', ["1 can (796 mL) whole tomatoes", "½ cup GF chicken or vegetable broth", "2 tbsp cream", "1 tsp sugar", "¼ tsp garlic powder", "Salt"],
  ["Blend tomatoes (COLD, straight from the can), garlic powder and sugar until smooth, in two batches if needed.", "Pour into a microwave bowl with broth. Microwave 3–4 minutes, stirring halfway, until hot.", "Stir in cream and salt. Perfect with a Grilled cheese on GF bread."], serves=2)
