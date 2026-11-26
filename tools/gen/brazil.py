from common import R, set_step as S
SN = 'Snacks'
INTRO = "Pão de queijo: Brazil's chewy, cheesy little buns. They're made with tapioca flour (also called tapioca starch), so they're naturally gluten-free. Crisp outside, stretchy inside."
TIP = ["Freezer tip: freeze the raw dough balls on a tray, then bag them. Cook from frozen at 340°F for 14–16 minutes. Instant cheese buns any time.",
       "Tapioca flour is in Safeway's baking or gluten-free aisle (Bob's Red Mill makes one). Check it's labelled gluten-free."]
R("Brazilian cheese buns (pão de queijo)", SN, 'Air Fry', 340, 13,
  ["1 cup tapioca flour (tapioca starch)", "½ cup milk", "¼ cup oil", "½ tsp salt", "1 egg", "½ cup finely grated Parmesan", "½ cup shredded mozzarella or cheddar"],
  ["Put the milk, oil and salt in a large microwave-safe bowl. Microwave 60–90 seconds until it just starts to bubble.",
   "Dump in all the tapioca flour and stir hard with a spoon. It turns into a sticky, stretchy, gluey dough. That's right.",
   "Let it cool 10 minutes so it won't cook the egg.", "Add the egg and mix until smooth. It's messy at first; keep going (your hands work best).",
   "Mix in both cheeses. The dough should be soft and sticky but hold a shape.",
   "Oil your hands and roll into 12 balls about the size of a golf ball.",
   "Put a parchment liner in each basket and 6 balls per basket, 1 inch apart. Press MATCH.",
   S('Air Fry', 340, 13, "Don't open it for the first 8 minutes or they can deflate."),
   "They're done when puffed and lightly golden. Cool 3 minutes; the inside is very hot and stretchy."],
  makes=12, level='Medium', intro=INTRO, notes=TIP, tags=['Freezer-friendly'])
R("Easy blender cheese buns", SN, 'Bake', 330, 15,
  ["1 egg", "⅓ cup oil", "⅔ cup milk", "1½ cups tapioca flour", "½ tsp salt", "⅔ cup grated Parmesan"],
  ["Put everything in a blender and blend 30 seconds until smooth. It's a runny batter.",
   "Spray 12 silicone mini-muffin cups (or 6 regular ones) well with oil.", "Fill each cup ¾ full. Half the cups in each basket; press MATCH.",
   S('Bake', 330, 15, "Mini cups: 12–13 minutes. Regular cups: 16–18 minutes."), "Done when puffed and golden. Cool 3 minutes, then pop them out."],
  makes=12, level='Easy', intro="The no-knead shortcut: blend, pour, bake. Same chewy-cheesy result, almost no mess. " + INTRO, notes=TIP[1:])
for name, add, extra in [("Bacon cheddar cheese buns", ["3 slices cooked bacon, finely chopped", "½ cup sharp cheddar (instead of mozzarella)"], "Mix the bacon in with the cheese."),
                         ("Garlic Parmesan cheese buns", ["½ tsp garlic powder", "1 tbsp dried parsley", "Extra Parmesan for sprinkling"], "Mix garlic and parsley in with the cheese; sprinkle extra Parmesan on top before cooking."),
                         ("Ham and cheese stuffed cheese buns", ["½ cup finely diced ham", "12 small cubes of mozzarella"], "Flatten each ball, put a cube of mozzarella and a little ham in the middle, and roll it closed.")]:
    R(name, SN, 'Air Fry', 340, 14, ["1 batch Brazilian cheese bun dough (see Brazilian cheese buns)"] + add,
      ["Make the cheese bun dough up to the step where you add the cheese.", extra, "Roll into 12 balls with oiled hands.",
       "6 per basket on parchment liners; press MATCH.", S('Air Fry', 340, 14, "Don't open for the first 8 minutes."), "Cool 3 minutes before eating."],
      makes=12, level='Medium', intro=INTRO, notes=TIP[:1], tags=['Freezer-friendly'] + (['Try something new'] if 'Ham' in name else []))
