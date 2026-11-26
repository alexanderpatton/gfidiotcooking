import re
FR={'½':.5,'⅓':1/3,'⅔':2/3,'¼':.25,'¾':.75,'⅛':.125}
def num(s):
    m=re.match(r'\s*(\d+(?:\.\d+)?)?\s*([½⅓⅔¼¾⅛])?',s)
    v=(float(m.group(1)) if m.group(1) else 0)+(FR.get(m.group(2),0) if m.group(2) else 0)
    return v or 1
def lbs(s):
    m=re.search(r'(\d+(?:\.\d+)?\s*[½⅓⅔¼¾⅛]?|[½⅓⅔¼¾⅛])\s*(lbs?|oz|kg|g)\b',s)
    if not m: return None
    v=num(m.group(1)); u=m.group(2)
    return v if u.startswith('lb') else v/16 if u=='oz' else v*2.2 if u=='kg' else v/454
# (regex, $/lb, $/unit)  — rough Alberta grocery prices, CAD
MEAT=[(r'ribeye|strip loin|strip steak',16,14),(r'flat iron',12,7),(r'flank',11,6),(r'sirloin',10,7),(r'brisket',14,4),(r'lamb',18,4),
 (r'chuck|eye of round|top round|beef roast|stewing beef',9,None),(r'ground beef',6,None),(r'ground turkey|ground chicken',7,None),(r'ground pork|sausage meat',5,None),
 (r'pork belly',7,None),(r'pork shoulder|pork butt',4,None),(r'ribs',6,None),(r'cornish hen',None,9),(r'whole chicken',None,14),(r'turkey breast',8,None),
 (r'wings',5,None),(r'tenders',8,1.2),(r'drumstick',3,0.9),(r'thigh',5,1.3),(r'chicken breast|chicken breasts|breasts?\b|cutlet|tenders',7,2.5),(r'cooked chicken|shredded chicken|chicken',6,2.5),
 (r'tenderloin',6,None),(r'pork chop|chops?\b',5,2.5),(r'pork loin|pork',5,None),(r'cod|haddock',12,None),(r'steak',12,6)]
FLAT=[(r'flamingo|pinty|pc gluten|president|brazi',4.5),(r'frozen gf pizza|small frozen gf pizza',6),(r'gf (fish sticks)|fish sticks',3),(r'meatballs \(frozen|frozen gf meatballs|gf meatballs',3),
 (r'puff pastry',7),(r'pie crust|tart shells?',5),(r'perogies|corn dogs|spring rolls|waffles',3),(r'lasagna',14),
 (r'brownie mix|cake mix|cornbread mix|pancake mix|biscuit|baking mix',3),(r'gf pizza crust|pizza dough',3),(r'protein powder',1.5),(r'cheese curds',3),(r'halloumi',6),(r'mascarpone',3),
 (r'almonds|pecans|cashews|walnuts|macadamia|mixed nuts|pepitas',4),(r'peanuts',2),(r'avocado',1.5),(r'ice cream',1.5),(r'gnocchi|tortellini',4),(r'gf .*(pasta|macaroni|penne|spaghetti|noodles|fettuccine|rotini)|rice noodles',2.5),
 (r'cheddar|mozzarella|cheese|swiss|provolone|monterey|feta',1.3),(r'parmesan',0.8),(r'cream cheese|sour cream|cream\b|whipping cream',1),
 (r'strawberr|blueberr|raspberr|cherr|mango|pineapple|peach|mixed berr|kiwi|berries|rhubarb',1.5),(r'asparagus|brussels|broccolini|butternut|mushroom',2),
 (r'broccoli|carrot|pepper|zucchini|onion|green beans|corn|cauliflower|spinach|lettuce|romaine|kale|tomato|coleslaw|cabbage|celery|cucumber|peas',0.8),
 (r'sweet potato',1),(r'potato|hash brown|tots|fries',0.9),(r'chickpeas|beans',1.5),(r'banana|apple|pear|orange|lemon|lime',0.5),
 (r'marinara|pizza sauce|bbq sauce|tomato sauce|crushed tomatoes|diced tomatoes|enchilada',1),(r'broth',1),(r'rice\b',0.4),(r'oats',0.5),(r'panko|breadcrumbs|pretzels|cereal|cornflakes|graham|cookies',1.2),
 (r'milk|yogurt|juice|lemonade|coffee',0.5),(r'honey|maple|tamari|jam|marmalade|syrup|caramel|chocolate|cocoa',0.4),(r'gf flour|tapioca',0.8)]
UNIT=[(r'(gf )?(burger |slider |hot dog )?buns?\b|rolls?\b',1.3),(r'gf bread|slices gf bread|english muffin|bagel|ciabatta|baguette',0.9),(r'gf (flour )?tortillas?|large gf tortilla',0.8),
 (r'corn tortillas?|taco shells?',0.25),(r'rice paper',0.25),(r'eggs?\b',0.4),(r'bacon',0.45),(r'ham\b',0.6),(r'hot dogs?',0.8),(r'sausages?|bratwurst|kielbasa|smokies',1.3),(r'pepperoni',0.08)]
def line_cost(l):
    s=l.lower()
    if re.match(r'\s*(pinch|salt|black pepper|oil spray)',s) or s.startswith('side:') and False: pass
    s=re.sub(r'^side:\s*','',s)
    for rx,plb,pu in MEAT:
        if re.search(rx,s):
            w=lbs(s)
            if w and plb: return w*plb
            if pu: return num(s)*pu
            if plb: return 0.5*plb
    for rx,pu in UNIT:
        if re.search(rx,s):
            n=num(s); 
            if re.search(r'slices? (of )?bacon|bacon',s) and n<1: n=1
            return n*pu
    for rx,c in FLAT:
        if re.search(rx,s): return c
    return 0.15
def cost(r):
    tot=sum(line_cost(l) for l in r['ing'])
    nm=r['name'].lower()
    if r['chapter'].startswith('Ready-made') and re.search(r'flamingo|pinty|pc gluten|brazi|compliments',nm): tot+=4 if 'waffle' not in nm else 1.5
    elif r['chapter'].startswith('Ready-made') and tot<1: tot+=3
    if r['yield']=='serves': sv=r['base']
    elif r['yield']=='batch': sv=4
    else: sv=max(1,r['base']/2) if r['base']>1 else 1
    if r['chapter']=='Sauces, dips and seasoning blends': sv=max(sv,4)
    if 'Dehydrate' in r['buttons']: sv=max(sv,4)
    if r['chapter'] in ('Drinks and smoothies',) : sv=max(sv,1)
    per=tot/sv
    return round(per,2)
def tier(per):
    return '$' if per<3.5 else ('$$' if per<7.5 else '$$$')
