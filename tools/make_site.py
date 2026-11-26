"""Rebuild ../index.html from template.html + scale.js. Run build.py first to regenerate ../recipes.json."""
s = open('scale.js').read().replace("if(typeof module!=='undefined')module.exports={scale,plan,adaptStep,nice};", "")
open('../index.html', 'w').write(open('template.html').read().replace('__SCALE__', s))
print('index.html written')
