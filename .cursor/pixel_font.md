# Hard Takeoff sidebar-icon pixel font

The stock OpenRA / RA roster icons render their label band with a chunky
3-pixel-wide by 5-pixel-tall white-on-black bitmap font (see
`bits/icons/karpathy.png`, `agent.png`, `alignment.png`, etc.). When we add
new custom labels (AGI, RSI NEXUS, DATA CENTER) we want them to look
identical to the stock labels rather than rendered with a TrueType font.

This doc captures the alphabet that's been transcribed pixel-for-pixel from
those icons, so future icon work can use the exact same font without
re-deriving it.

## Layout

- Glyph cell: **3 wide x 5 tall** pixels.
- Inter-letter spacing: **1 pixel** of black.
- Space character: **3 wide x 5 tall** all-blank gap.
- The text band sits in the bottom **9 rows** of a 64x48 sidebar icon
  (rows `y=39..47`). The 5 rows of glyph occupy `y=41..45`, leaving 2 rows
  of black above and 2 rows below the text. The rows below the figure
  (`y=0..38`) hold the painted building/character art.
- Render in pure white `(255, 255, 255, 255)` on a solid black
  `(0, 0, 0, 255)` band.

To centre a label horizontally on a 64-pixel-wide canvas:

```
total_w  = len(text) * 3 + (len(text) - 1) * 1   # glyphs + gaps
start_x  = (64 - total_w) // 2
```

## Alphabet

Each glyph is given as a 5-element list of 3-character strings, one row
each. `#` is a white pixel, `.` is transparent (i.e. the underlying band
stays black).

```python
GLYPHS = {
    'A': ['.#.',
          '#.#',
          '###',
          '#.#',
          '#.#'],
    'C': ['.##',
          '#..',
          '#..',
          '#..',
          '.##'],
    'D': ['##.',
          '#.#',
          '#.#',
          '#.#',
          '##.'],
    'E': ['###',
          '#..',
          '##.',
          '#..',
          '###'],
    'G': ['.##',
          '#..',
          '#.#',
          '#.#',
          '.##'],
    'H': ['#.#',
          '#.#',
          '###',
          '#.#',
          '#.#'],
    'I': ['###',
          '.#.',
          '.#.',
          '.#.',
          '###'],
    'K': ['#.#',
          '#.#',
          '##.',
          '#.#',
          '#.#'],
    'L': ['#..',
          '#..',
          '#..',
          '#..',
          '###'],
    'M': ['#.#',
          '###',
          '###',
          '#.#',
          '#.#'],
    'N': ['#.#',
          '###',
          '###',
          '###',
          '#.#'],
    'O': ['.#.',
          '#.#',
          '#.#',
          '#.#',
          '.#.'],
    'P': ['##.',
          '#.#',
          '##.',
          '#..',
          '#..'],
    'R': ['##.',
          '#.#',
          '##.',
          '#.#',
          '#.#'],
    'S': ['.##',
          '#..',
          '.#.',
          '..#',
          '##.'],
    'T': ['###',
          '.#.',
          '.#.',
          '.#.',
          '.#.'],
    'U': ['#.#',
          '#.#',
          '#.#',
          '#.#',
          '###'],
    'W': ['#.#',
          '#.#',
          '###',
          '###',
          '#.#'],
    'X': ['#.#',
          '#.#',
          '.#.',
          '#.#',
          '#.#'],
    'Y': ['#.#',
          '#.#',
          '.#.',
          '.#.',
          '.#.'],
    ' ': ['...',
          '...',
          '...',
          '...',
          '...'],
}
```

### Provenance

Each letter was sampled from a specific stock icon to keep the visual style
consistent. If you ever need to add a glyph that isn't here, follow this
pattern: find a roster icon whose label uses that letter, pixel-extract the
3x5 cell from rows `y=41..45`, and paste the bits into the dict above.

| Glyph | Source icon | Word |
|-------|------------|------|
| A     | `karpathy.png`     | KARPATHY |
| C     | `chatbot.png`      | CHATBOT |
| D     | `distiller.png`    | DISTILLER |
| E     | `alignment.png`    | ALIGNMENT |
| G     | `alignment.png`    | ALIGNMENT |
| H     | `chatbot.png`      | CHATBOT |
| I     | `alignment.png`    | ALIGNMENT |
| K     | `karpathy.png`     | KARPATHY |
| L     | `alignment.png`    | ALIGNMENT |
| M     | `alignment.png`    | ALIGNMENT |
| N     | `alignment.png`    | ALIGNMENT |
| O     | `chatbot.png`      | CHATBOT |
| P     | `karpathy.png`     | KARPATHY |
| R     | `karpathy.png`     | KARPATHY |
| S     | `sre.png`          | SRE |
| T     | `karpathy.png`     | KARPATHY |
| U     | `yudkowsky.png`    | YUDKOWSKY |
| W     | `yudkowsky.png`    | YUDKOWSKY |
| X     | designed by analogy (no stock icon uses X) |  |
| Y     | `karpathy.png`     | KARPATHY |

Letters not yet sampled and not yet designed: **B, F, J, Q, V, Z** and any
digits or punctuation.

## Painting helper

Reference implementation for stamping a text string onto an existing icon:

```python
from PIL import Image

FIGURE_H = 39    # rows 0..38 are the painted figure
BAND_H   = 9     # rows 39..47 are the text band
TEXT_TOP = 41    # glyphs occupy rows 41..45
GLYPH_W, GLYPH_H = 3, 5
CANVAS_W = 64

def paint_label(path_in, path_out, text):
    img = Image.open(path_in).convert('RGBA')
    px = img.load()

    # Wipe the band to solid black
    for y in range(FIGURE_H, FIGURE_H + BAND_H):
        for x in range(CANVAS_W):
            px[x, y] = (0, 0, 0, 255)

    total_w = len(text) * GLYPH_W + (len(text) - 1)
    start_x = (CANVAS_W - total_w) // 2

    x = start_x
    for ch in text:
        for ry, row in enumerate(GLYPHS[ch]):
            for cx, bit in enumerate(row):
                if bit == '#':
                    px[x + cx, TEXT_TOP + ry] = (255, 255, 255, 255)
        x += GLYPH_W + 1   # 1 px spacing

    img.save(path_out)
```

## Where this is used today

- `mods/hardtakeoff/bits/icons/agi.png`  — "AGI"
- `mods/hardtakeoff/bits/icons/rsi.png`  — "RSI NEXUS"
- `mods/hardtakeoff/bits/icons/atek.png` — "DATA CENTER" on the stock
  Allied tech center art
- `mods/hardtakeoff/bits/icons/stek.png` — "DATA CENTER" on the stock
  Soviet tech center art

If you regenerate any of those icons (e.g. swap in a new building portrait),
re-stamp the label with the helper above instead of relying on the image
generator's painted text — model-rendered labels go to mush at 64x48.
