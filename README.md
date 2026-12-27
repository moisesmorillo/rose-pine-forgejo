<p align="center">
    <img src="https://github.com/rose-pine/rose-pine-theme/raw/main/assets/icon.png" width="80" />
    <h2 align="center">Rosé Pine for Forgejo</h2>
</p>

<p align="center">All natural pine, faux fur and a bit of soho vibes for the classy minimalist</p>

## Variants

| Theme name | Variant | Mode |
| --- | --- | --- |
| `rose-pine` | Rosé Pine | Dark |
| `rose-pine-moon` | Rosé Pine Moon | Dark |
| `rose-pine-dawn` | Rosé Pine Dawn | Light |
| `rose-pine-auto` | Dawn or Rosé Pine | Follows the system |

## Usage

1. Download the four files from `dist/` or from the latest release.
2. Copy them to `custom/public/assets/css/` under the Forgejo work directory.
   For a different custom path, use `public/assets/css/` there. Give the Forgejo user read access.
3. In `app.ini`, append the four names to `THEMES` under `[ui]`:

   ```ini
   [ui]
   THEMES = forgejo-auto,forgejo-light,forgejo-dark,rose-pine,rose-pine-moon,rose-pine-dawn,rose-pine-auto
   ```

   If `THEMES` is absent, start with the built-in list for your Forgejo version.
4. Restart Forgejo.
5. Select the theme under **Settings** → **Appearance**.

To make it the theme for new users and visitors, set `DEFAULT_THEME = rose-pine-auto`.

## How it works

Each file imports the matching built-in Forgejo theme and then sets the color variables again.
A variable that a later Forgejo version adds keeps its built-in value.
The code colors (Chroma) also come from the palette.

The CSS uses `color-mix(in srgb, …)` for shades, contrast and opacity. Use a browser that supports it.

Tested with Forgejo 17.0.5. This package does not include the Forgejo stylesheets.

## Gallery

### Rosé Pine

<img width="720" alt="Rosé Pine with Forgejo" src="assets/rose-pine.png" />

### Rosé Pine Moon

<img width="720" alt="Rosé Pine Moon with Forgejo" src="assets/rose-pine-moon.png" />

### Rosé Pine Dawn

<img width="720" alt="Rosé Pine Dawn with Forgejo" src="assets/rose-pine-dawn.png" />

## Thanks to

- [moisesmorillo](https://github.com/moisesmorillo)
- The [Rosé Pine](https://github.com/rose-pine/rose-pine-theme) contributors, for the palette

## Contributing

Only the Python standard library is necessary:

```sh
python3 build.py
```

Edit `palette.json`, `theme.css.in` or the color scales in `build.py`.
Build all four files again after each change and commit `dist/`.

## License

MIT. The color values come from the official [Rosé Pine palette](https://github.com/rose-pine/rose-pine-palette) (MIT).
