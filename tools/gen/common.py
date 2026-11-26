OUT = []
C = lambda f: int(round((f - 32) * 5 / 9 / 5) * 5)

def R(name, chapter, button, temp, mins, ing, steps, serves=None, makes=None, intro='', notes=None,
      level='Easy', tags=None, hours=False, spec=None, appliance=None):
    """button: str or list of (basket label, button, temp, mins)"""
    if spec is None:
        t = f"{mins} hours" if hours else f"{mins} min"
        tp = '' if button == 'Max Crisp' else f" · {temp}°F ({C(temp)}°C)"
        spec = f"{button}{tp} · {t}"
    y = f"Serves {serves}" if serves else (f"Makes {makes}" if makes else '')
    if y:
        spec += f" · {y}"
    OUT.append(dict(title=name, chapter=chapter, spec=spec, intro=[intro] if intro else [],
                    ing=ing, steps=steps, notes=notes or [], level=level, extra_tags=tags or [], **({'appl': appliance} if appliance else {})))

def set_step(button, temp, mins, extra='', hours=False):
    t = f"{mins} hours" if hours else f"{mins} minutes"
    if button == 'Max Crisp':
        return f"Press Max Crisp, set {t}, press Start.{(' ' + extra) if extra else ''}"
    return f"{button} at {temp}°F for {t}.{(' ' + extra) if extra else ''}"
