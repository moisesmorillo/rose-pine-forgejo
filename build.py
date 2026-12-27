"""Build the Forgejo themes with Python 3 and the standard library."""
import json
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'


def mix(first, percent, second='transparent'):
    return f'color-mix(in srgb, {first} {percent}%, {second})'


def scales(p, dark):
    values = {}
    for step in range(100, 901, 50):
        values[f'steel-{step}'] = mix(p['text'] if dark else p['base'], (900-step)//8,
                                      p['base'] if dark else p['text'])
    if not dark:
        for step in range(50, 901, 50):
            values[f'zinc-{step}'] = mix(p['text'], (step-50)//9, p['surface'])

    for name, role, darker, lighter in [('primary', 'iris', 4, 7), ('secondary', 'rose', 13, 4)]:
        accent = p[role] if role == 'iris' else p['secondary']
        for step in range(1, darker + 1):
            values[f'color-{name}-dark-{step}'] = mix(p['text'], step * 75 // darker, accent)
        for step in range(1, lighter + 1):
            values[f'color-{name}-light-{step}'] = mix(p['base'], step * 90 // lighter, accent)
        for alpha in range(10, 100, 10):
            values[f'color-{name}-alpha-{alpha}'] = mix(accent, alpha)

    roles = dict(red='love', orange='gold', yellow='gold', olive='pine', green='pine',
                 teal='foam', blue='foam', violet='iris', purple='iris', pink='rose',
                 brown='rose', grey='muted', black='ink')
    for name, role in roles.items():
        color = p[role]
        if name == 'red':
            # Forgejo uses white text on red buttons.
            color = mix(color, 60 if dark else 40, p['ink'])
        key = 'color-' + name
        values[key] = color
        values[key + '-light'] = mix(color, 75, p['paper'])
        for step in (1, 2):
            values[f'{key}-dark-{step}'] = mix(color, 100 - step * 15, p['ink'])
        if name in ('red', 'green', 'yellow', 'orange'):
            values[key + '-badge'] = p['fg_' + role]
            values[key + '-badge-bg'] = mix(color, 12)
            values[key + '-badge-hover-bg'] = mix(color, 22)

    for name, role in dict(black='muted', red='love', green='pine', yellow='gold',
                           blue='foam', magenta='iris', cyan='foam', white='text').items():
        color = p.get('fg_' + role, p[role])
        values['color-ansi-' + name] = color
        values['color-ansi-bright-' + name] = mix(color, 70, p['text'])

    for name, role in dict(error='love', success='pine', warning='gold', info='foam').items():
        values[f'color-{name}-border'] = mix(p[role], 60, p['base'])
        values[f'color-{name}-bg'] = mix(p[role], 14, p['base'])
        values[f'color-{name}-text'] = mix(p[role], 25, p['text'])
    return '\n'.join(f'  --{key}: {value};' for key, value in values.items())


def main():
    palettes = json.loads((ROOT / 'palette.json').read_text())
    template = Template((ROOT / 'theme.css.in').read_text())
    DIST.mkdir(exist_ok=True)
    for name, palette in palettes.items():
        dark = name != 'rose-pine-dawn'
        p = {key.replace('-', '_'): value for key, value in palette.items()}
        p['ink'], p['paper'] = (p['base'], p['text']) if dark else (p['text'], p['surface'])
        # Increase contrast for small text, especially on Dawn.
        for role in ('love', 'pine', 'foam', 'gold', 'rose', 'iris', 'subtle'):
            weight = 75 if dark else 35
            if not dark and role in ('gold', 'rose'):
                weight = 22
            if role == 'pine':
                weight = 45 if dark else 90
            p['fg_' + role] = mix(p[role], weight, p['text'])
        p['secondary'] = mix(p['rose'], 15, p['highlight_med'])
        p.update(scheme='dark' if dark else 'light', dark=str(dark).lower(),
                 thin='0.75' if dark else '0.48', bg='0.26' if dark else '0.94',
                 scales=scales(p, dark))
        (DIST / f'theme-{name}.css').write_text(template.substitute(p))
    (DIST / 'theme-rose-pine-auto.css').write_text(
        '@import "./theme-rose-pine-dawn.css" (prefers-color-scheme: light);\n'
        '@import "./theme-rose-pine.css" (prefers-color-scheme: dark);\n')


if __name__ == '__main__':
    main()
