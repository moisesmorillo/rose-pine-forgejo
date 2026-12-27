"""Check the published CSS against Forgejo 17 variable names."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
THEME = TESTS.parent
DIST = THEME / 'dist'
VARIANTS = {'rose-pine': 'dark', 'rose-pine-moon': 'dark', 'rose-pine-dawn': 'light'}


class ThemeTest(unittest.TestCase):
    def test_build(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            for name in ('build.py', 'palette.json', 'theme.css.in'):
                shutil.copy(THEME / name, work)
            subprocess.run([sys.executable, work / 'build.py'], check=True, timeout=15)
            expected = {f'theme-{name}.css' for name in [*VARIANTS, 'rose-pine-auto']}
            for folder in (work / 'dist', DIST):
                self.assertEqual({p.name for p in folder.glob('*.css')}, expected)
            for name in expected:
                self.assertEqual((work / 'dist' / name).read_bytes(), (DIST / name).read_bytes(), name)

    def test_colors(self):
        palettes = json.loads((THEME / 'palette.json').read_text())
        for name, scheme in VARIANTS.items():
            with self.subTest(name=name):
                css = (DIST / f'theme-{name}.css').read_text()
                self.assertTrue(css.startswith(f'@import "./theme-forgejo-{scheme}.css";'))
                root = re.search(r':root\s*\{([^}]+)\}', css)[1]
                values = dict(re.findall(r'(--[\w-]+):\s*([^;]+);', root))
                fixture = TESTS / f'data/forgejo-17-{scheme}-variables.txt'
                self.assertFalse(set(fixture.read_text().splitlines()) - values.keys())
                self.assertEqual(values['--is-dark-theme'], str(scheme == 'dark').lower())
                self.assertIn(f'color-scheme: {scheme};', root)
                self.assertEqual(values['--color-body'], palettes[name]['base'])
                self.assertIn('.chroma .k', css)
                colors = set(re.findall(r'#[\da-fA-F]+', css))
                self.assertFalse(colors - set(palettes[name].values()))

    def test_auto(self):
        css = (DIST / 'theme-rose-pine-auto.css').read_text()
        self.assertEqual(css.splitlines(), [
            '@import "./theme-rose-pine-dawn.css" (prefers-color-scheme: light);',
            '@import "./theme-rose-pine.css" (prefers-color-scheme: dark);',
        ])
