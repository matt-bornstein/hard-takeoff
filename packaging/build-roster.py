#!/usr/bin/env python3
"""Build a single image showing what each Hard Takeoff faction can train/build,
using the actual in-game production icons.

Output: packaging/artwork/hard-takeoff-roster.png

Source data:
  - Custom Hard Takeoff infantry icons from mods/hardtakeoff/bits/icons/*.png
    (these are what the player actually clicks on in the sidebar).
  - Original Red Alert sidebar icons for buildings/vehicles/aircraft/ships,
    extracted on-the-fly from the installed RA content packages via
    `./utility.sh --extract` and rendered to PNG via `./utility.sh --png`.

Faction layout follows mods/hardtakeoff/rules/structures.yaml:
  OpenAI    = allies + (england/france/germany via prereq inheritance)
  Anthropic = soviet + (russia/ukraine via prereq inheritance)

NOTE TO AI AGENTS / FUTURE MAINTAINERS:
  The OPENAI and ANTHROPIC dicts below are HAND-CURATED. They do not
  auto-discover new icons / units / buildings from the mod yaml. Before
  regenerating the roster, audit:
    - mods/hardtakeoff/rules/        - new infantry / buildings
    - mods/hardtakeoff/bits/icons/   - new icon overrides (ht())
    - mods/hardtakeoff/fluent/       - support-power renames / unit labels
  and add corresponding rows here (ht() for our custom PNGs, ra() for
  stock RA icons). Otherwise the regen will succeed but produce a stale
  image.

Requirements:
  - Python 3.9+ with Pillow installed
  - The OpenRA engine fetched (run `make` once at the repo root)
  - RA content packages installed (run the mod once to trigger the
    OpenRA installer prompt, or have ~/Library/Application Support/OpenRA
    /Content/ra/v2/*.mix already present)

Usage:
  packaging/regenerate-roster.sh                # convenience wrapper (handles venv)
  python3 packaging/build-roster.py             # if Pillow is already on $PATH
  python3 packaging/build-roster.py --help      # all options
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.stderr.write(
        "ERROR: Pillow is required.\n"
        "  Run via packaging/regenerate-roster.sh, or install manually:\n"
        "    python3 -m venv .venv && .venv/bin/pip install pillow\n"
        "    .venv/bin/python packaging/build-roster.py\n"
    )
    sys.exit(1)


# === Paths ===
SCRIPT = Path(__file__).resolve()
ROOT = SCRIPT.parent.parent
HT_ICONS = ROOT / "mods/hardtakeoff/bits/icons"
DEFAULT_OUTPUT = ROOT / "packaging/artwork/hard-takeoff-roster.png"
UTILITY = ROOT / "utility.sh"


# === Faction roster ===
# (icon_source, icon_filename, label)
#   icon_source: 'ra' = extracted RA sprite, 'ht' = Hard Takeoff override PNG
def ra(name: str, label: str) -> tuple[str, str, str]:
    return ("ra", f"{name}-0000.png", label)


def ht(name: str, label: str) -> tuple[str, str, str]:
    return ("ht", f"{name}.png", label)


# OpenAI lineup (allies + england/france/germany)
OPENAI: dict[str, list[tuple[str, str, str]]] = {
    "Buildings": [
        ra("powricon", "Power Plant"),
        ra("apwricon", "Adv. Power Plant"),
        ra("procicon", "Ore Refinery"),
        ra("siloicon", "Silo"),
        ra("tenticon", "OpenAI Barracks"),
        ra("weapicon", "War Factory"),
        ra("domeicon", "Radar Dome"),
        ra("fixicon",  "Service Depot"),
        ra("hpadicon", "Helipad"),
        ra("syrdicon", "Naval Yard"),
        ht("atek",     "Data Center"),
        ht("rsi",      "RSI Nexus"),
    ],
    "Defenses & Superweapons": [
        ra("sbagicon", "Sandbag Wall"),
        ra("brikicon", "Concrete Wall"),
        ra("pboxicon", "Pillbox"),
        ra("hboxicon", "Camo Pillbox"),
        ra("gunicon",  "Turret"),
        ra("agunicon", "AA Gun"),
        ra("gapicon",  "Gap Generator"),
        ra("pdoxicon", "Chronosphere"),
    ],
    "Infantry": [
        ht("research-engineer",  "Research Engineer"),
        ht("research-scientist", "Research Scientist"),
        ht("infra-engineer",     "Infra Engineer"),
        ht("soham",              "Soham (Spy)"),
        ht("karpathy",           "Karpathy"),
        ht("alignment",          "Alignment"),
        ht("sre",                "SRE"),
        ht("agi",                "AGI"),
    ],
    "Vehicles": [
        ra("mcvicon",  "MCV"),
        ra("harvicon", "Ore Truck"),
        ra("jeepicon", "Ranger"),
        ra("1tnkicon", "Light Tank"),
        ra("2tnkicon", "Medium Tank"),
        ra("artyicon", "Artillery"),
        ra("mnlyicon", "Minelayer"),
        ra("trukicon", "Supply Truck"),
        ra("mrjicon",  "Mobile Radar Jammer"),
        ra("mggicon",  "Mobile Gap Generator"),
        ra("ctnkicon", "Chrono Tank"),
        ra("stnkicon", "Phase Transport"),
    ],
    "Aircraft": [
        ra("tranicon", "Chinook"),
        ra("mh60icon", "Black Hawk"),
        ra("heliicon", "Longbow"),
    ],
    "Ships": [
        ra("lsticon", "Transport"),
        ra("pticon",  "Gunboat"),
        ra("ddicon",  "Destroyer"),
        ra("caicon",  "Cruiser"),
    ],
    "Support Powers": [
        ra("gpssicon", "GPS Satellite"),
        ra("camicon",  "Spy Plane"),
        ra("pinficon", "Paratroopers"),
    ],
}

# Anthropic lineup (soviet + russia/ukraine)
ANTHROPIC: dict[str, list[tuple[str, str, str]]] = {
    "Buildings": [
        ra("powricon", "Power Plant"),
        ra("apwricon", "Adv. Power Plant"),
        ra("procicon", "Ore Refinery"),
        ra("siloicon", "Silo"),
        ra("barricon", "Anthropic Barracks"),
        ra("kennicon", "Kennel"),
        ra("weapicon", "War Factory"),
        ra("domeicon", "Radar Dome"),
        ra("fixicon",  "Service Depot"),
        ra("afldicon", "Airfield"),
        ra("spenicon", "Sub Pen"),
        ht("stek",     "Data Center"),
        ht("rsi",      "RSI Nexus"),
    ],
    "Defenses & Superweapons": [
        ra("fencicon",  "Wire Fence"),
        ra("brikicon",  "Concrete Wall"),
        ra("fturicon",  "Flame Tower"),
        ra("tslaicon",  "Tesla Coil"),
        ra("samicon",   "SAM Site"),
        ra("ironicon",  "Iron Curtain"),
        ra("msloicon2", "Missile Silo"),
    ],
    "Infantry": [
        ht("yudkowsky",          "Yudkowsky (Dog)"),
        ht("research-engineer",  "Research Engineer"),
        ht("intern",             "Intern"),
        ht("research-scientist", "Research Scientist"),
        ht("dev-rel",            "Developer Relations"),
        ht("infra-engineer",     "Infra Engineer"),
        ht("distiller",          "Distiller (Thief)"),
        ht("mts",                "Member Tech Staff"),
        ht("agi",                "AGI"),
    ],
    "Vehicles": [
        ra("mcvicon",  "MCV"),
        ra("harvicon", "Ore Truck"),
        ra("apcicon",  "APC"),
        ra("3tnkicon", "Heavy Tank"),
        ra("4tnkicon", "Mammoth Tank"),
        ra("v2rlicon", "V2 Rocket Launcher"),
        ra("mnlyicon", "Minelayer"),
        ra("trukicon", "Supply Truck"),
        ra("ftrkicon", "Mobile Flak"),
        ra("ttnkicon", "Tesla Tank"),
        ra("dtrkicon", "Demolition Truck"),
        ra("qtnkicon", "MAD Tank"),
    ],
    "Aircraft": [
        ra("yakicon", "Yak"),
        ra("migicon", "MiG"),
    ],
    "Ships": [
        ra("lsticon",  "Transport"),
        ra("ssicon",   "Submarine"),
        ra("msubicon", "Missile Submarine"),
    ],
    "Support Powers": [
        ra("infxicon", "Invulnerability"),
        ra("pbmbicon", "Parabombs"),
        ra("sonricon", "Sonar Pulse"),
    ],
}

# Palette used for indexed RA sprites. temperat is the standard outdoors
# palette and renders correctly for production icons (which are tileset-
# independent in OpenRA's icon pipeline).
PALETTE = "temperat.pal"


# === Layout constants ===
ICON_SCALE = 2
ICON_W, ICON_H = 64 * ICON_SCALE, 48 * ICON_SCALE
LABEL_H = 36
CELL_W = ICON_W + 16
CELL_H = ICON_H + LABEL_H + 8
CELL_GAP_X = 6
CELL_GAP_Y = 6
GRID_COLS = 6
SECTION_HDR_H = 32
COL_PAD = 28
COL_W = CELL_W * GRID_COLS + CELL_GAP_X * (GRID_COLS - 1) + COL_PAD * 2
COLUMN_GAP = 32
HEADER_H = 100
FOOTER_H = 30

BG = (16, 18, 24)
PANEL_BG = (28, 32, 42)
SECTION_BG = (40, 48, 64)
CARD_BG = (38, 42, 54)
TEXT = (235, 238, 245)
SUBTEXT = (175, 185, 205)

OPENAI_COLOR = (16, 163, 127)
ANTHROPIC_COLOR = (215, 99, 65)


# === Icon extraction (RA content -> PNG via OpenRA.Utility) ===
def collect_ra_icons(rosters: list[dict]) -> set[str]:
    """Return the set of RA shp basenames (without the -0000.png suffix)
    referenced by every faction roster."""
    needed: set[str] = set()
    for roster in rosters:
        for items in roster.values():
            for src, fname, _ in items:
                if src == "ra":
                    needed.add(fname[: -len("-0000.png")])
    return needed


def run_utility(args: list[str], cwd: Path) -> str:
    """Invoke ./utility.sh and return stdout. Raises on non-zero exit."""
    result = subprocess.run(
        [str(UTILITY), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        sys.stderr.write(
            f"utility.sh {' '.join(args)} failed (exit {result.returncode})\n"
            f"  stdout: {result.stdout.strip()}\n"
            f"  stderr: {result.stderr.strip()}\n"
        )
        raise SystemExit(1)
    return result.stdout


def extract_ra_icons(icons: set[str], cache_dir: Path) -> dict[str, Path]:
    """Extract each RA icon SHP and convert to PNG.

    Caches outputs under cache_dir/png/. If a PNG is already cached, the
    extraction step is skipped for that icon.
    Returns a {icon_basename: png_path} map.
    """
    raw_dir = cache_dir / "raw"
    png_dir = cache_dir / "png"
    raw_dir.mkdir(parents=True, exist_ok=True)
    png_dir.mkdir(parents=True, exist_ok=True)

    if not UTILITY.exists():
        sys.stderr.write(f"ERROR: {UTILITY} not found. Run `make` at the repo root first.\n")
        raise SystemExit(1)

    # The OpenRA utility writes outputs into the engine/ directory (cwd
    # for the inner dotnet process), so we must operate there and then
    # move the artefacts out.
    engine_dir = ROOT / "engine"
    if not engine_dir.exists():
        sys.stderr.write(
            f"ERROR: {engine_dir} not found. Run `make` at the repo root to fetch the engine.\n"
        )
        raise SystemExit(1)

    # Ensure the palette is available in engine/ (cheap to re-extract).
    palette_path = engine_dir / PALETTE
    if not palette_path.exists():
        run_utility(["--extract", PALETTE], cwd=ROOT)

    # Determine which icons still need extraction.
    todo: list[str] = []
    out_map: dict[str, Path] = {}
    for icon in sorted(icons):
        cached = png_dir / f"{icon}-0000.png"
        if cached.exists():
            out_map[icon] = cached
        else:
            todo.append(icon)

    if not todo:
        return out_map

    # Extract SHPs in batches of 10 (the utility argv handling has issues
    # with very long lists; 10 is comfortably below any limit we've hit).
    batch_size = 10
    for i in range(0, len(todo), batch_size):
        batch = todo[i : i + batch_size]
        run_utility(["--extract", *(f"{n}.shp" for n in batch)], cwd=ROOT)

    # Convert each SHP -> PNG, then move the artefacts into the cache dir.
    for icon in todo:
        shp = engine_dir / f"{icon}.shp"
        if not shp.exists():
            sys.stderr.write(f"WARNING: extracted {icon}.shp missing, skipping\n")
            continue

        run_utility(["--png", f"{icon}.shp", PALETTE, "--noshadow"], cwd=ROOT)

        # The utility emits one or more frames named {icon}-NNNN.png; we
        # only need the first frame for production icons.
        for frame in sorted(engine_dir.glob(f"{icon}-*.png")):
            dest = png_dir / frame.name
            shutil.move(str(frame), dest)
            if frame.name.endswith("-0000.png"):
                out_map[icon] = dest

        # Stash the .shp under the cache too, then clean up engine/.
        shutil.move(str(shp), raw_dir / shp.name)

    return out_map


# === Composition ===
def font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    bold_paths = [
        "/System/Library/Fonts/SFNS.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    regular_paths = [
        "/System/Library/Fonts/SFNS.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in bold_paths if bold else regular_paths:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()


def section_height(items: list) -> int:
    rows = (len(items) + GRID_COLS - 1) // GRID_COLS
    return SECTION_HDR_H + rows * CELL_H + (rows - 1) * CELL_GAP_Y + 12


def column_height(faction_data: dict) -> int:
    h = 12
    for items in faction_data.values():
        h += section_height(items) + 8
    return h


def load_icon(spec: tuple[str, str, str], ra_pngs: dict[str, Path]) -> tuple[Image.Image, str]:
    src, fname, label = spec
    if src == "ra":
        key = fname[: -len("-0000.png")]
        path = ra_pngs.get(key)
        if not path or not path.exists():
            raise FileNotFoundError(f"missing extracted icon: {fname}")
    else:
        path = HT_ICONS / fname
        if not path.exists():
            raise FileNotFoundError(f"missing HT icon: {path}")

    im = Image.open(path).convert("RGBA")
    if im.size != (64, 48):
        im = im.resize((64, 48), Image.NEAREST)
    return im.resize((ICON_W, ICON_H), Image.NEAREST), label


def draw_cell(canvas, x, y, icon, label, lbl_font):
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((x, y, x + CELL_W, y + CELL_H), radius=6, fill=CARD_BG)
    canvas.paste(icon, (x + (CELL_W - ICON_W) // 2, y + 6), icon)

    # Wrap label into up to two lines.
    lines: list[str] = []
    cur = ""
    for word in label.split():
        test = (cur + " " + word).strip()
        bbox = draw.textbbox((0, 0), test, font=lbl_font)
        if bbox[2] - bbox[0] <= CELL_W - 8 or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    lines = lines[:2]

    ty = y + ICON_H + 8
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=lbl_font)
        tw = bbox[2] - bbox[0]
        draw.text((x + (CELL_W - tw) // 2, ty), line, fill=TEXT, font=lbl_font)
        ty += 14


def draw_section(canvas, x, y, title, items, hdr_font, lbl_font, accent, ra_pngs):
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((x, y, x + COL_W - COL_PAD * 2, y + 26), radius=4, fill=SECTION_BG)
    draw.rectangle((x, y + 4, x + 4, y + 22), fill=accent)
    draw.text((x + 12, y + 5), title, fill=TEXT, font=hdr_font)

    yy = y + SECTION_HDR_H
    for i, spec in enumerate(items):
        col = i % GRID_COLS
        row = i // GRID_COLS
        cx = x + col * (CELL_W + CELL_GAP_X)
        cy = yy + row * (CELL_H + CELL_GAP_Y)
        try:
            icon, label = load_icon(spec, ra_pngs)
        except FileNotFoundError as e:
            sys.stderr.write(f"WARNING: {e}\n")
            continue
        draw_cell(canvas, cx, cy, icon, label, lbl_font)

    rows = (len(items) + GRID_COLS - 1) // GRID_COLS
    return SECTION_HDR_H + rows * CELL_H + (rows - 1) * CELL_GAP_Y + 12


def draw_column(
    canvas, x, y, title, subtitle, faction_data, accent,
    sec_font, lbl_font, title_font, subtitle_font, ra_pngs,
):
    draw = ImageDraw.Draw(canvas)
    panel_h = column_height(faction_data) + 64
    draw.rounded_rectangle((x, y, x + COL_W, y + panel_h), radius=14, fill=PANEL_BG)
    draw.rounded_rectangle((x, y, x + COL_W, y + 56), radius=14, fill=accent)

    bbox = draw.textbbox((0, 0), title, font=title_font)
    tw = bbox[2] - bbox[0]
    draw.text((x + (COL_W - tw) // 2, y + 6), title, fill=(255, 255, 255), font=title_font)

    bbox = draw.textbbox((0, 0), subtitle, font=subtitle_font)
    tw = bbox[2] - bbox[0]
    draw.text((x + (COL_W - tw) // 2, y + 34), subtitle, fill=(245, 245, 245), font=subtitle_font)

    yy = y + 70
    sx = x + COL_PAD
    for sec_title, items in faction_data.items():
        h = draw_section(canvas, sx, yy, sec_title, items, sec_font, lbl_font, accent, ra_pngs)
        yy += h + 8
    return panel_h


def render(output: Path, ra_pngs: dict[str, Path]) -> None:
    title_font = font(28, bold=True)
    subtitle_font = font(14)
    hdr_font = font(36, bold=True)
    sec_font = font(15, bold=True)
    lbl_font = font(11)
    foot_font = font(11)
    sub_font = font(15)

    panel_h = max(column_height(OPENAI), column_height(ANTHROPIC)) + 64
    total_w = COL_PAD + COL_W + COLUMN_GAP + COL_W + COL_PAD
    total_h = HEADER_H + panel_h + FOOTER_H + 30

    canvas = Image.new("RGB", (total_w, total_h), BG)
    draw = ImageDraw.Draw(canvas)

    title = "HARD TAKEOFF — Production Roster"
    bbox = draw.textbbox((0, 0), title, font=hdr_font)
    draw.text(((total_w - (bbox[2] - bbox[0])) // 2, 18), title, fill=TEXT, font=hdr_font)

    sub = "Buildings, units, and powers each consolidated faction can produce"
    bbox = draw.textbbox((0, 0), sub, font=sub_font)
    draw.text(((total_w - (bbox[2] - bbox[0])) // 2, 64), sub, fill=SUBTEXT, font=sub_font)

    y = HEADER_H
    draw_column(
        canvas, COL_PAD, y, "OpenAI",
        "Side: Allies   ·   Inherits England + France + Germany",
        OPENAI, OPENAI_COLOR, sec_font, lbl_font, title_font, subtitle_font, ra_pngs,
    )
    draw_column(
        canvas, COL_PAD + COL_W + COLUMN_GAP, y, "Anthropic",
        "Side: Soviet   ·   Inherits Russia + Ukraine",
        ANTHROPIC, ANTHROPIC_COLOR, sec_font, lbl_font, title_font, subtitle_font, ra_pngs,
    )

    foot = (
        "Custom infantry sprites from mods/hardtakeoff/bits/icons/   ·   "
        "Buildings/vehicles/aircraft/ships use original Red Alert sidebar icons."
    )
    bbox = draw.textbbox((0, 0), foot, font=foot_font)
    draw.text(((total_w - (bbox[2] - bbox[0])) // 2, total_h - 22), foot, fill=SUBTEXT, font=foot_font)

    output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output, "PNG", optimize=True)
    print(f"Wrote {output} ({total_w}x{total_h})")


# === Entry point ===
def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument(
        "--output", "-o", type=Path, default=DEFAULT_OUTPUT,
        help=f"Output PNG path (default: {DEFAULT_OUTPUT.relative_to(ROOT)})",
    )
    p.add_argument(
        "--cache-dir", type=Path, default=None,
        help="Directory to cache extracted RA icons. Defaults to a temp dir "
             "that is deleted on exit; pass a path to keep extracted icons "
             "between runs for faster iteration.",
    )
    return p.parse_args()


def main() -> int:
    args = parse_args()
    needed = collect_ra_icons([OPENAI, ANTHROPIC])

    if args.cache_dir:
        cache_dir = args.cache_dir.resolve()
        cache_dir.mkdir(parents=True, exist_ok=True)
        ra_pngs = extract_ra_icons(needed, cache_dir)
        render(args.output.resolve(), ra_pngs)
    else:
        with tempfile.TemporaryDirectory(prefix="ht-roster-") as tmp:
            ra_pngs = extract_ra_icons(needed, Path(tmp))
            render(args.output.resolve(), ra_pngs)

    return 0


if __name__ == "__main__":
    sys.exit(main())
