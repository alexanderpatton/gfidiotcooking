import json, re, sys
sys.path.insert(0,'gen')
import common, breakfast, lunch, dinner, chinese, rest, extra, meals, readymade, cafe, bens, brazil, pressure, bullet, other, drinks, more
NEW = common.OUT
ORIG = json.load(open('data/base_recipes.json'))
BUTTONS=['Max Crisp','Air Fry','Roast','Bake','Reheat','Dehydrate']
def compute(r):
    sp=r['spec']=r['spec'].lstrip(' ·'); t=r['title']
    txt=' '.join(r['ing']+r['steps']+r['intro']+r['notes']).lower()
    r['buttons']=[b for b in BUTTONS if b in sp or (b in ' '.join(r['steps']) and b!='Reheat')] or (['Microwave'] if 'microwave' in txt else ['No cooking'])
    if r['buttons']!=['Microwave'] and r['buttons']!=['No cooking']: r['buttons']=[b for b in BUTTONS if b in r['buttons']]
    if r.get('appl'):
        r['buttons']=[r['appl']]
    else:
        r['appl']='Air fryer' if r['buttons'][0] in BUTTONS else r['buttons'][0]
    ap=[r['appl']]
    if r['appl']!='Air fryer' and re.search(r'Air Fry at|Air Fry the|air fryer',' '.join(r['steps'])): ap.append('Air fryer')
    if re.search(r'blender|Magic Bullet',' '.join(r['steps']).lower()+r['title'].lower()) and 'Magic Bullet' not in ap: ap.append('Magic Bullet')
    if r['appl']=='Air fryer' and re.search(r'\bmicrowave\b',' '.join(r['steps']).lower()): ap.append('Microwave')
    r['appls']=ap
    if 'hour' in sp:
        m=re.findall(r'([\d.]+)(?:–([\d.]+))?\s*hours',sp); cook=int(float(m[0][1] or m[0][0])*60)
    else:
        mins=[int(x) for part in sp.split('|') for pair in re.findall(r'(\d+)(?:–(\d+))?\s*min',part) for x in pair if x]
        cook=max(mins) if mins else (2 if 'microwave' in txt else 0)
    prep=5
    if 'panko' in txt or 'breadcrumb' in txt or 'cornstarch, then egg' in txt: prep+=10
    if 'skewer' in txt: prep+=10
    if re.search(r'\bcut\b|\bslice\b|chop|dice',txt): prep+=5
    if 'marinat' in txt: prep+=10
    if 'soak' in txt: prep+=10
    if 'rice paper' in txt: prep+=20
    if 'chill' in txt and r['chapter']=='Desserts': prep+=30
    if r['buttons'] in (['No cooking'],['Microwave']): prep=3
    if t.startswith('Leftover'): prep=1
    if 'jerky' in t.lower(): prep=75
    if 'mozzarella sticks' in t.lower(): prep+=60
    r['cook']=cook; r['prep']=prep; r['total']=cook+prep
    tags=set(r.get('tags',[]))|set(r.get('extra_tags',[]))
    if 'DualZone' in t or 'SYNC' in ' '.join(r['steps']): tags.add('DualZone meal')
    if t.startswith('Try something new'): tags.add('Try something new')
    if 'freez' in txt: tags.add('Freezer-friendly')
    r['tags']=[x for x in ['DualZone meal','Try something new','Freezer-friendly','Café-inspired',"From Ben's GF Cookbook",'Safeway find'] if x in tags]
    r.pop('extra_tags',None)
    r['name']=re.sub(r'^Try something new:\s*','',t)
    tools=[]
    meat=re.search(r'chicken|beef|pork|sausage|steak|wings|burger|meatball|drumstick|cod|tenderloin|patties|turkey|lamb|ribs|hen',txt)
    if meat and r['buttons'] not in (['Reheat'],['No cooking'],['Microwave']) and 'jerky' not in t.lower(): tools.append('Meat thermometer')
    for k,v in [('silicone','Silicone muffin cups'),('parchment','Parchment liner'),('6-inch pan','6-inch pan'),('ramekin','Ramekins'),('skewer','Skewers'),('foil','Aluminum foil'),('mandoline','Mandoline or sharp knife'),('toothpick','Toothpicks'),('microwave','Microwave'),('trivet','Small trivet'),('rice paper','Wide shallow dish for water')]:
        if k in txt and v not in tools: tools.append(v)
    if r['appl'] in ('Air fryer','Oven') and r['buttons'][0] not in ('No cooking','Microwave'): tools.append('Tongs')
    if r['appl'] in ('Pressure cooker','Magic Bullet'): tools.insert(0,r['appl'])
    if r['appl']=='Pressure cooker' and 'rack' in txt: tools.append('Metal rack (trivet)')
    if r['appl'] in ('Pressure cooker','Magic Bullet','Microwave','Oven','Stove') and 'Meat thermometer' in tools and not meat: tools.remove('Meat thermometer')
    r['tools']=tools
    m=re.search(r'(Serves|Makes) (\d+)',sp)
    r['base']=int(m.group(2)) if m else 1
    r['yield']='serves' if (m and m.group(1)=='Serves') else ('batch' if r['chapter'].startswith('Sauces') or (m and m.group(2)=='1' and r['buttons']==['Dehydrate']) else 'makes')
    if not m and r['chapter'].startswith('Sauces'): r['yield']='batch'
    both=bool(re.search(r'both baskets|press match|match\.|split between|per basket',txt))
    r['both']=both
    if 'level' not in r:
        n=len(r['steps']); hard=re.search(r'jerky|roast beef|lava|mozzarella sticks|spring roll|ribs|cornish|cheesecake',t.lower())
        r['level']='Challenge' if hard else ('Medium' if (n>=6 or 'panko' in txt or 'skewer' in txt or 'marinat' in txt) else 'Easy')
    return r
def fixtemp(r):
    if '|' in r['spec']: return r
    m=re.search(r'(Air Fry|Roast|Bake|Dehydrate|Reheat)\D{0,40}?(\d{3})°F',' '.join(r['steps']))
    if m and '°F' in r['spec']:
        f=int(m.group(2)); c=int(round((f-32)*5/9/5)*5)
        r['spec']=re.sub(r'^(\S+(?: \S+)?) · \d+°F \(\d+°C\)',lambda x:f"{m.group(1)} · {f}°F ({c}°C)",r['spec'])
    return r
ALL=[compute(r) for r in ORIG]+[compute(fixtemp(r)) for r in NEW]
# ids unique
seen={}
for r in ALL:
    b=re.sub(r'[^a-z0-9]+','-',r['name'].lower()).strip('-')[:44]; i=b; n=2
    while i in seen: i=f"{b}-{n}"; n+=1
    seen[i]=1; r['id']=i
_seen=set();_keep=[]
for r in ALL:
    k=r['name'].lower()
    if k in _seen: continue
    _seen.add(k); _keep.append(r)
ALL=_keep
# dedupe names
names={}
for r in ALL: names.setdefault(r['name'].lower(),[]).append(r['chapter'])
dups={k:v for k,v in names.items() if len(v)>1}
print('DUPS',dups)
from collections import Counter
print(len(ALL), Counter(r['chapter'] for r in ALL), Counter(r['level'] for r in ALL))
seen={}
for r in ALL:
    bb=re.sub(r'[^a-z0-9]+','-',r['name'].lower()).strip('-')[:44]; i=bb; n=2
    while i in seen: i=f"{bb}-{n}"; n+=1
    seen[i]=1; r['id']=i
from cost import cost as _cost, tier as _tier
for r in ALL:
    p=_cost(r); r['cpp']=round(p,2); r['price']=_tier(p)
json.dump(ALL,open('../recipes.json','w'),ensure_ascii=False,separators=(',',':'))
import os; print(os.path.getsize('../recipes.json'))
