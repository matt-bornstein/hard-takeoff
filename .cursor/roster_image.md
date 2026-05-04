# Production Roster Image

A single composite PNG showing every unit, building, defense, and support power each consolidated faction (OpenAI / Anthropic) can produce, using the same icons the player clicks in the in-game sidebar. Useful for marketing/screenshots, README hero images, sanity-checking the consolidated faction tech tree after rules changes, and answering "what's actually different between the two sides?" in one image.

The output lives at `packaging/artwork/hard-takeoff-roster.png` (~2000x2200, ~550 KB) and is checked in.

## Files

| Path | Role |
|---|---|
| `packaging/regenerate-roster.sh` | Bash wrapper; ensures Pillow is available (auto-creates `.venv-roster/` if not), then forwards to the Python script. Always invoke this. |
| `packaging/build-roster.py` | Main script. Extracts RA icons via `./utility.sh`, composes the layout with Pillow, writes the PNG. |
| `packaging/artwork/hard-takeoff-roster.png` | Generated output, committed to the repo. |
| `.venv-roster/` | Auto-generated venv used when system Python lacks Pillow. Gitignored. |

## Regenerating

```bash
./packaging/regenerate-roster.sh                 # default: writes packaging/artwork/hard-takeoff-roster.png
./packaging/regenerate-roster.sh --help          # forwarded to build-roster.py
./packaging/regenerate-roster.sh -o /tmp/x.png   # custom output path
./packaging/regenerate-roster.sh --cache-dir ./.roster-cache   # keep extracted icons between runs
```

First invocation takes ~30 s (creates the venv, installs Pillow, extracts ~80 SHPs from `conquer.mix`, converts each to PNG, composes). Subsequent invocations with `--cache-dir` are ~3 s.

## Prerequisites

The script expects the same setup as building the mod:

- `python3` on `$PATH` (Pillow auto-installed into `.venv-roster/` if missing).
- The OpenRA engine fetched: `make` once at the repo root.
- RA content packages installed at `~/Library/Application Support/OpenRA/Content/ra/v2/*.mix`. Run `./launch-game.sh` once to trigger the first-launch installer if you haven't.

If anything is missing, the script prints a clear error pointing at the fix.

## How it picks icons

Two sources, controlled by the `ra(...)` and `ht(...)` helpers in `build-roster.py`:

- **`ra(name, label)`** — original Red Alert sidebar art, extracted on the fly from `conquer.mix`. Used for buildings, defenses, vehicles, aircraft, ships, and support-power buttons. The icons retain their baked-in English labels (e.g., the MEGA Data Center icon still shows "MISSILE SILO" inside the sprite); we render the Hard Takeoff name underneath in the cell.
- **`ht(name, label)`** — custom Hard Takeoff PNG from `mods/hardtakeoff/bits/icons/*.png`. Used for the 14 infantry units we've reskinned (Research Engineer, Soham, Karpathy, Yudkowsky, etc.). These are the same files referenced by `mods/hardtakeoff/sequences/infantry.yaml`, so what's in the image is exactly what the player clicks in the sidebar.

## Faction layout

The two columns mirror the prerequisite plumbing in `mods/hardtakeoff/rules/structures.yaml`:

- **OpenAI** = `allies` + (england / france / germany via `ProvidesPrerequisite@openai-*`).
- **Anthropic** = `soviet` + (russia / ukraine via `ProvidesPrerequisite@anthropic-*`).

Each column is broken into sections: Buildings, Defenses & Superweapons, Infantry, Vehicles, Aircraft, Ships, Support Powers. The unit lists were derived by parsing `Buildable.Prerequisites:` in `engine/mods/ra/rules/{structures,infantry,vehicles,aircraft,ships}.yaml` and filtering by which subfaction prereqs each consolidated faction inherits. See the comment block at the top of `OPENAI` / `ANTHROPIC` in `build-roster.py`.

## Editing the roster

The unit lists are plain Python data at the top of `build-roster.py`:

```python
OPENAI = {
    'Buildings': [
        ra('powricon',  'Power Plant'),
        ...
    ],
    'Infantry': [
        ht('research-engineer', 'Research Engineer'),
        ...
    ],
    ...
}
```

To add a unit, append the right `ra(...)` or `ht(...)` row in the right section. The icon basename is the SHP filename without `.shp` (e.g., `2tnkicon` for `2tnkicon.shp` — find these in `engine/mods/ra/sequences/*.yaml` next to each actor's `icon:` block) or the PNG filename without `.png` for HT custom icons under `mods/hardtakeoff/bits/icons/`.

Layout knobs (cell size, gutter, columns per row, colors) are defined as constants right below the rosters. The two faction accent colors are `OPENAI_COLOR` (OpenAI green) and `ANTHROPIC_COLOR` (Anthropic coral); change them in one place if branding shifts.

## When to regenerate

Re-run after any of the following:

- Adding or removing a Hard Takeoff infantry sprite under `mods/hardtakeoff/bits/icons/`.
- Editing display names in `mods/hardtakeoff/fluent/rules.ftl` for any unit shown in the roster.
- Touching `mods/hardtakeoff/rules/structures.yaml` in a way that changes which subfaction prereqs flow into OpenAI vs Anthropic (i.e., the consolidated tech tree shifted).
- Bumping `ENGINE_VERSION` in `mod.config` if the new engine ships different sidebar art.

The output is deterministic — re-running with no input changes produces a byte-identical PNG, so a noisy diff means something upstream actually changed.

## Known oddities

- **Renamed support buildings still show their RA labels in the sprite.** The MEGA Data Center icon (sprite `msloicon2.shp`) has "MISSILE SILO" baked in; the EA Temple icon (`ironicon.shp`) has "IRON CURTAIN" baked in. We only rebound the *support-power button* icons (`abomb`→`gpssicon`, `invuln`→`infxicon`); the building production icons themselves are untouched. The cell's text label below the sprite uses the Hard Takeoff name correctly.
- **`LST` (Transport ship) appears under both factions.** Its only prereq is `~techlevel.low` with no `~syrd`/`~spen` requirement, so each Ship-queue producer can build it.
- **`AFLD` may be unbuildable for Anthropic in practice.** Its prereq includes `~!structures.ukraine` (NOT ukraine), and Hard Takeoff's `FACT@anthropic-ukraine` provides `structures.ukraine` to all Anthropic players. The roster shows it under Anthropic per design intent; if the lobby disagrees, drop the `FACT@anthropic-ukraine` provider in `mods/hardtakeoff/rules/structures.yaml`.
