#!/usr/bin/env python3
"""Live audit roster generator.

Unlike packaging/build-roster.py (which renders a hand-curated dict of icons
and labels and goes stale every time the mod changes), this script walks the
actual mod data on disk and renders every buildable actor it finds:

  * Rules:    parses every yaml listed under mod.yaml's `Rules:` section in
              load order (engine RA + our hardtakeoff overrides), merges
              actors by key, then for each actor that ends up with a
              Buildable: trait collects (Queue, Prerequisites, Tooltip.Name,
              RenderSprites.Image, BuildPaletteOrder).
  * Fluent:   parses every .ftl under `FluentMessages:` to resolve
              `actor-XXX.name` -> player-visible label. Our overrides win.
  * Sequences: parses every yaml under `Sequences:` to resolve each actor's
              image -> icon sprite filename. If the filename starts with
              `hardtakeoff|`, the script loads our custom PNG directly.
              Otherwise it shells out to `./utility.sh --extract` + `--png`
              to dump the stock SHP, caching results under
              .roster-cache/audit-png/.
  * Factions: a buildable's `~structures.X` / `~factions.X` prereqs are
              inspected to decide whether OpenAI, Anthropic, or both can
              produce it.

Output: packaging/artwork/hard-takeoff-roster-live.png (a separate file from
build-roster.py's output so the two can be diffed).

NOTE TO AI AGENTS / FUTURE MAINTAINERS:
  This file is the SOURCE OF TRUTH for "what's actually buildable right
  now"; build-roster.py is the curated promo image. If they diverge it's
  almost always build-roster.py that's stale.
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.stderr.write(
        "ERROR: Pillow is required.\n"
        "  Easiest: run via packaging/regenerate-roster.sh (it sets up a venv).\n"
        "  Manual:  python3 -m venv .venv && .venv/bin/pip install pillow\n"
        "           .venv/bin/python packaging/audit-roster.py\n"
    )
    sys.exit(1)


# === Paths ===
SCRIPT = Path(__file__).resolve()
ROOT = SCRIPT.parent.parent
DEFAULT_OUTPUT = ROOT / "packaging/artwork/hard-takeoff-roster-live.png"
UTILITY = ROOT / "utility.sh"
CACHE_DIR = ROOT / ".roster-cache" / "audit-png"
PALETTE = "temperat.pal"

# Map mod prefix -> filesystem root for `prefix|path` style refs in mod.yaml
MOD_PREFIXES = {
    "ra":          ROOT / "engine/mods/ra",
    "cnc":         ROOT / "engine/mods/cnc",
    "common":      ROOT / "engine/mods/common",
    "hardtakeoff": ROOT / "mods/hardtakeoff",
}


# === MiniYAML parser (just enough for our needs) ===
def parse_miniyaml(text: str) -> dict:
    """Parse OpenRA's tab-indented mini-yaml into nested dicts.

    Each node is a {key: (value, children_dict)} mapping. Comments (lines
    starting with '#'), blank lines, and the `-Trait:` removal syntax are
    silently dropped (we don't need them for inventory purposes).
    """
    root: dict = {}
    # Stack of (indent_level, dict_to_insert_into).
    stack: list[tuple[int, dict]] = [(-1, root)]

    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        # Count leading tabs (OpenRA mini-yaml is tab-indented). A single
        # leading space is also tolerated.
        indent = 0
        for ch in raw:
            if ch == "\t":
                indent += 1
            else:
                break
        line = raw[indent:].rstrip()
        if ":" not in line:
            # Continuation line; we ignore it for inventory.
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        # `-Trait:` removes an inherited trait. Keep it as a sentinel in
        # the tree (under the literal key) so resolve_inherits can act
        # on it after merging.
        # Pop stack until we are at the right parent indent.
        while stack and stack[-1][0] >= indent:
            stack.pop()
        parent = stack[-1][1]
        node: dict = {}
        # When duplicate keys appear at the same level, later wins (mimics
        # OpenRA's merge behaviour for repeated top-level actors across files).
        parent[key] = (value, node)
        stack.append((indent, node))

    return root


def merge_into(dst: dict, src: dict) -> None:
    """Merge `src` into `dst` (deep, src wins on scalar conflict)."""
    for k, (v, sub) in src.items():
        if k in dst:
            dv, dsub = dst[k]
            if v != "":
                dst[k] = (v, dsub)
            merge_into(dsub, sub)
        else:
            dst[k] = (v, sub)


# === Mod loading ===
def resolve_ref(ref: str) -> Path:
    """Resolve `prefix|path/to/file.yaml` -> absolute Path."""
    if "|" not in ref:
        return Path(ref)
    prefix, _, rest = ref.partition("|")
    base = MOD_PREFIXES.get(prefix)
    if base is None:
        raise SystemExit(f"Unknown mod prefix in mod.yaml: {prefix!r}")
    return base / rest


def parse_mod_yaml() -> tuple[list[Path], list[Path], list[Path]]:
    """Return ordered (rule_files, seq_files, fluent_files) per mod.yaml."""
    text = (ROOT / "mods/hardtakeoff/mod.yaml").read_text()
    sections: dict[str, list[str]] = {}
    cur: str | None = None
    for raw in text.splitlines():
        if not raw or raw.startswith("#"):
            continue
        if raw[0].isalpha():
            cur = raw.split(":")[0].strip()
            sections.setdefault(cur, [])
        elif cur and raw.startswith("\t"):
            entry = raw.strip()
            if entry and "|" in entry:
                sections[cur].append(entry)

    return (
        [resolve_ref(r) for r in sections.get("Rules", [])],
        [resolve_ref(r) for r in sections.get("Sequences", [])],
        [resolve_ref(r) for r in sections.get("FluentMessages", [])],
    )


def load_actors(rule_files: list[Path]) -> dict[str, dict]:
    """Merge every rules yaml in load order and return the actor tree."""
    actors: dict = {}
    for f in rule_files:
        if not f.exists():
            sys.stderr.write(f"WARNING: missing rules file {f}\n")
            continue
        merge_into(actors, parse_miniyaml(f.read_text()))
    return actors


# === Inheritance resolution ===
def resolve_inherits(actors: dict[str, tuple[str, dict]]) -> dict[str, dict]:
    """Flatten each actor's trait set by walking its Inherits: chains.

    Returns a {actor_id: {trait_name: {field: value}}} dict. Templates whose
    name starts with `^` are skipped from the result but still serve as
    inheritance sources.
    """
    # Cache resolved trait sets keyed by actor id.
    resolved: dict[str, dict[str, dict]] = {}

    def to_traits(node: dict) -> tuple[dict[str, dict], set[str]]:
        """Flatten the immediate trait children of an actor block.

        Returns (added_traits, removed_trait_names). A child entry whose
        key starts with `-` (e.g. `-Buildable:`) is a removal directive
        that strips the named trait from the inherited set.
        """
        out: dict[str, dict] = {}
        removed: set[str] = set()
        for k, (v, sub) in node.items():
            if k.startswith("Inherits"):
                continue
            if k.startswith("-"):
                removed.add(k[1:].split("@", 1)[0])
                continue
            base = k.split("@", 1)[0]
            fields = {ck: cv for ck, (cv, _) in sub.items()}
            # If the trait appears under multiple @suffixes we keep the last
            # one's fields - good enough for our inventory of (Queue,
            # Prerequisites, Tooltip.Name, ...).
            out[base] = fields
        return out, removed

    def resolve(actor_id: str) -> dict[str, dict]:
        if actor_id in resolved:
            return resolved[actor_id]
        if actor_id not in actors:
            return {}
        _, node = actors[actor_id]
        merged: dict[str, dict] = {}
        # Walk Inherits: and Inherits@X: entries first.
        for k, (parent_id, _) in node.items():
            if k.startswith("Inherits"):
                parent_traits = resolve(parent_id)
                for tname, fields in parent_traits.items():
                    merged.setdefault(tname, {}).update(fields)
        own_traits, removed = to_traits(node)
        # Apply removals before re-adding the actor's own traits, so an
        # actor can both -Trait: and Trait: (re-defining with a fresh
        # slate). This matches OpenRA's behaviour for cases like E1R1.
        for tname in removed:
            merged.pop(tname, None)
        for tname, fields in own_traits.items():
            merged.setdefault(tname, {}).update(fields)
        resolved[actor_id] = merged
        return merged

    out: dict[str, dict] = {}
    for actor_id in actors:
        if actor_id.startswith("^"):
            continue
        out[actor_id] = resolve(actor_id)
    return out


# === Fluent parsing ===
ATTR_RE     = re.compile(r"^\s+\.([a-z][a-z0-9-]*)\s*=\s*(.+)$")
HEADER_RE   = re.compile(r"^([a-z][a-z0-9-]*)\s*=\s*$")
FLAT_KEY_RE = re.compile(r"^([a-z][a-z0-9-]*)\s*=\s*(.+)$")


def load_fluent(files: list[Path]) -> dict[str, str]:
    """Build a flat {fluent_key: text} dict from a list of .ftl files.

    Handles both shapes the engine uses:

      actor-agi =                          # block with attributes
          .name = AGI
          .description = ...
          .disguisetooltip-name = ...

      actor-e1r1-name = ...                # flat top-level key

    Each `.attr = value` inside a block is stored under both `block.attr`
    and `block-attr` so any Tooltip.Name reference variant resolves. The
    bare `.name` attribute is also stored under the block key itself for
    callers that look up the actor id directly. Later files win.
    """
    out: dict[str, str] = {}
    for path in files:
        if not path.exists():
            continue
        cur: str | None = None
        for line in path.read_text().splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            m = HEADER_RE.match(line)
            if m:
                cur = m.group(1)
                continue
            m = ATTR_RE.match(line)
            if m and cur:
                attr, value = m.group(1), m.group(2).strip()
                out[f"{cur}.{attr}"] = value
                # Some Tooltip.Name fields use a hyphenated flat form like
                # `actor-spy-disguisetooltip-name`; mirror to both shapes.
                out[f"{cur}-{attr}"] = value
                if attr == "name":
                    out[cur] = value
                continue
            m = FLAT_KEY_RE.match(line)
            if m and not (line.startswith(" ") or line.startswith("\t")):
                out[m.group(1)] = m.group(2).strip()
                cur = None
    return out


# === Sequence parsing ===
def load_sequences(files: list[Path]) -> dict[str, dict[str, str]]:
    """Return {image_name: {sequence_name: filename}}.

    Skips inheritance for sequences; OpenRA tilesets vary per-platform and
    we only care about which file the `icon` sequence resolves to.
    """
    out: dict[str, dict[str, str]] = {}
    for f in files:
        if not f.exists():
            continue
        tree = parse_miniyaml(f.read_text())
        for img, (_, sub) in tree.items():
            block = out.setdefault(img, {})
            for seq_name, (seq_val, seq_children) in sub.items():
                # Either the sequence value is the inline filename, or the
                # Filename is nested as a child field.
                filename = seq_val
                if not filename:
                    inner = seq_children.get("Filename")
                    if inner:
                        filename = inner[0]
                # Some sequences (e.g. `Defaults:`) supply the fallback
                # filename for the whole image - capture that too.
                if filename:
                    block[seq_name] = filename
    return out


# === Faction classification ===
ALLIES_FACTIONS  = {"allies", "england", "france", "germany"}
SOVIET_FACTIONS  = {"soviet", "russia", "ukraine"}

# Side-locked building actor IDs in stock RA. A buildable that depends on
# one of these is implicitly locked to that side, even if it has no
# `~structures.X` / `~factions.X` prereq. This is how stock RA gates Cruiser
# / Yak / etc - they require an Allied naval yard or Soviet airfield, never
# an explicit faction token. Building variants (atek.openai, tent.fake, etc)
# are detected by stripping the dotted suffix before lookup.
OPENAI_BUILDINGS    = {"tent", "syrd", "hpad", "atek", "gap", "pdox"}
ANTHROPIC_BUILDINGS = {"barr", "afld", "spen", "stek", "kenn"}


def classify_factions(prereqs: list[str]) -> set[str]:
    """Return any subset of {'openai', 'anthropic'} that can build the
    actor. Honours both explicit `~structures.X` / `~factions.X` faction
    tokens and implicit side-locking via faction-specific building
    prereqs (atek / tent / syrd / hpad / stek / barr / afld / spen / kenn).
    """
    openai = anthropic = False
    saw_any_signal = False

    for p in prereqs:
        p = p.strip().lower()
        if not p:
            continue
        # An inverted prereq `!structures.X` blocks a faction; we don't
        # try to model exclusion accurately - skip these so they don't
        # narrow the result by accident.
        body = p.lstrip("~")
        if body.startswith("!"):
            continue

        # `~category.faction` style tokens (e.g. ~structures.allies).
        if "." in body:
            _, faction = body.split(".", 1)
            # Some tokens are `building.suffix` (e.g. `atek.openai` or
            # `stek.fake`); the side comes from the building id, not the
            # suffix - fall through to the building-id check below for
            # those.
            if faction in ALLIES_FACTIONS:
                openai = True;    saw_any_signal = True
                continue
            if faction in SOVIET_FACTIONS:
                anthropic = True; saw_any_signal = True
                continue
            building = body.split(".", 1)[0]
        else:
            building = body

        if building in OPENAI_BUILDINGS:
            openai = True;    saw_any_signal = True
        elif building in ANTHROPIC_BUILDINGS:
            anthropic = True; saw_any_signal = True

    if not saw_any_signal:
        return {"openai", "anthropic"}
    out: set[str] = set()
    if openai:    out.add("openai")
    if anthropic: out.add("anthropic")
    return out


# === Icon resolution ===
def split_csv(value: str) -> list[str]:
    return [x.strip() for x in value.split(",") if x.strip()]


def actor_image(actor_id: str, traits: dict[str, dict]) -> str:
    """RenderSprites.Image defaults to the actor id lowercased."""
    rs = traits.get("RenderSprites", {})
    return rs.get("Image", actor_id).lower()


def find_icon(image: str, sequences: dict[str, dict[str, str]]) -> str | None:
    """Return the icon Filename for the given image, or None."""
    block = sequences.get(image) or sequences.get(image.lower())
    if not block:
        return None
    fn = block.get("icon")
    if fn:
        return fn
    # Some images use a different sequence name (e.g. fakeicon).
    for k in ("fake-icon", "iconanim", "icon-default"):
        if k in block:
            return block[k]
    return None


def open_icon(filename: str) -> Image.Image | None:
    """Load an icon by its sequence Filename.

    PNG paths land directly. SHP filenames trigger an extract + --png pass.
    """
    if not filename:
        return None
    if "|" in filename:
        prefix, _, rest = filename.partition("|")
        base = MOD_PREFIXES.get(prefix)
        if not base:
            return None
        path = base / rest
        if path.exists():
            return Image.open(path).convert("RGBA")
        return None
    if filename.endswith(".shp"):
        stem = filename[:-4]
        png_path = CACHE_DIR / f"{stem}-0000.png"
        if not png_path.exists():
            extract_shp(stem)
        if png_path.exists():
            return Image.open(png_path).convert("RGBA")
    return None


def extract_shp(stem: str) -> None:
    """Use ./utility.sh to extract <stem>.shp from the mix files and convert
    to PNG, depositing under CACHE_DIR."""
    if not UTILITY.exists():
        sys.stderr.write(f"ERROR: {UTILITY} missing. Run `make` first.\n")
        return
    engine_dir = ROOT / "engine"
    engine_dir.mkdir(exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    if not (engine_dir / PALETTE).exists():
        subprocess.run([str(UTILITY), "--extract", PALETTE], cwd=ROOT,
                       check=False, capture_output=True)
    shp = engine_dir / f"{stem}.shp"
    if not shp.exists():
        r = subprocess.run([str(UTILITY), "--extract", f"{stem}.shp"],
                           cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0 or not shp.exists():
            return
    r = subprocess.run(
        [str(UTILITY), "--png", f"{stem}.shp", PALETTE, "--noshadow"],
        cwd=ROOT, capture_output=True, text=True,
    )
    for frame in sorted(engine_dir.glob(f"{stem}-*.png")):
        shutil.move(str(frame), CACHE_DIR / frame.name)


# === Buildable collection ===
QUEUE_DISPLAY_NAMES = {
    "Building":  "Buildings",
    "Defense":   "Defenses & Superweapons",
    "Infantry":  "Infantry",
    "Vehicle":   "Vehicles",
    "Ship":      "Ships",
    "Aircraft":  "Aircraft",
}
QUEUE_ORDER = ["Building", "Defense", "Infantry", "Vehicle", "Aircraft", "Ship"]

# Soft-prereq markers the engine never grants in a default skirmish. Any
# actor with one of these in its prereqs is effectively a campaign-only /
# scripted / hidden variant - filter them out so the audit only lists
# things the player could ever actually queue in a normal lobby.
HIDDEN_PREREQ_MARKERS = {"~disabled", "~bio", "~campaign"}


def collect_buildables(actors: dict[str, dict[str, dict]]) -> list[dict]:
    items: list[dict] = []
    for aid, traits in actors.items():
        if aid.endswith(".husk") or aid.startswith("^"):
            continue
        b = traits.get("Buildable")
        if not b:
            continue
        queue = b.get("Queue", "").strip()
        if not queue:
            continue
        prereqs_raw = split_csv(b.get("Prerequisites", ""))
        if any(p in HIDDEN_PREREQ_MARKERS for p in prereqs_raw):
            continue
        # Most actors expose their player-visible name via Tooltip.Name. The
        # spy and other disguising actors strip Tooltip and use DisguiseTooltip
        # instead - fall back to that so we don't blank-label them.
        tooltip_ref = (traits.get("Tooltip", {}).get("Name")
                       or traits.get("DisguiseTooltip", {}).get("Name")
                       or "")
        for q in split_csv(queue):
            items.append({
                "actor_id":       aid.lower(),
                "queue":          q,
                "prereqs":        prereqs_raw,
                "order":          int(b.get("BuildPaletteOrder", "9999")),
                "tooltip_ref":    tooltip_ref,
                "image":          actor_image(aid, traits),
            })
    return items


# === Rendering (layout copied from build-roster.py) ===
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

BG          = (16, 18, 24)
PANEL_BG    = (28, 32, 42)
SECTION_BG  = (40, 48, 64)
CARD_BG     = (38, 42, 54)
MISSING_BG  = (60, 30, 30)
TEXT        = (235, 238, 245)
SUBTEXT     = (175, 185, 205)
WARN        = (255, 196, 110)

OPENAI_COLOR    = (16, 163, 127)
ANTHROPIC_COLOR = (215, 99, 65)


def get_font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    paths = [
        "/System/Library/Fonts/SFNS.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold
            else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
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
        if items:
            h += section_height(items) + 8
    return h


def draw_cell(canvas, x: int, y: int, icon: Image.Image | None,
              label: str, lbl_font, warn: bool = False):
    draw = ImageDraw.Draw(canvas)
    bg = MISSING_BG if warn else CARD_BG
    draw.rounded_rectangle((x, y, x + CELL_W, y + CELL_H), radius=6, fill=bg)

    if icon is not None:
        if icon.size != (64, 48):
            icon = icon.resize((64, 48), Image.NEAREST)
        icon = icon.resize((ICON_W, ICON_H), Image.NEAREST)
        canvas.paste(icon, (x + (CELL_W - ICON_W) // 2, y + 6), icon)
    else:
        draw.text((x + 8, y + 8), "no icon", fill=WARN, font=lbl_font)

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


def draw_section(canvas, x: int, y: int, title: str, cells: list[tuple],
                 hdr_font, lbl_font, accent):
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((x, y, x + COL_W - COL_PAD * 2, y + 26),
                           radius=4, fill=SECTION_BG)
    draw.rectangle((x, y + 4, x + 4, y + 22), fill=accent)
    draw.text((x + 12, y + 5), title, fill=TEXT, font=hdr_font)

    yy = y + SECTION_HDR_H
    for i, (icon, label, warn) in enumerate(cells):
        col = i % GRID_COLS
        row = i // GRID_COLS
        cx = x + col * (CELL_W + CELL_GAP_X)
        cy = yy + row * (CELL_H + CELL_GAP_Y)
        draw_cell(canvas, cx, cy, icon, label, lbl_font, warn=warn)

    rows = (len(cells) + GRID_COLS - 1) // GRID_COLS
    return SECTION_HDR_H + rows * CELL_H + (rows - 1) * CELL_GAP_Y + 12


def draw_column(canvas, x: int, y: int, title: str, subtitle: str,
                faction_data: dict, accent, title_font, sub_font,
                hdr_font, lbl_font) -> int:
    draw = ImageDraw.Draw(canvas)
    h = column_height(faction_data) + HEADER_H + 12
    draw.rounded_rectangle((x - COL_PAD, y - 40, x + COL_W - COL_PAD, y + h),
                           radius=10, fill=PANEL_BG)
    draw.rounded_rectangle((x - COL_PAD + 12, y - 40, x + COL_W - COL_PAD - 12, y - 12),
                           radius=6, fill=accent)
    tb = draw.textbbox((0, 0), title, font=title_font)
    draw.text((x + (COL_W - 2 * COL_PAD - (tb[2] - tb[0])) // 2 - COL_PAD, y - 37),
              title, fill=TEXT, font=title_font)
    sb = draw.textbbox((0, 0), subtitle, font=sub_font)
    draw.text((x + (COL_W - 2 * COL_PAD - (sb[2] - sb[0])) // 2 - COL_PAD, y - 12),
              subtitle, fill=SUBTEXT, font=sub_font)

    yy = y + 12
    for sec_name in QUEUE_ORDER:
        cells = faction_data.get(sec_name)
        if not cells:
            continue
        sh = draw_section(canvas, x, yy, QUEUE_DISPLAY_NAMES[sec_name],
                          cells, hdr_font, lbl_font, accent)
        yy += sh + 8
    return h


# === Pipeline ===
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("-o", "--output", type=Path, default=DEFAULT_OUTPUT,
                    help="output PNG path")
    args = ap.parse_args()

    print("==> Reading mod.yaml")
    rule_files, seq_files, fluent_files = parse_mod_yaml()
    print(f"    rules:    {len(rule_files)} files")
    print(f"    sequences: {len(seq_files)} files")
    print(f"    fluent:   {len(fluent_files)} files")

    print("==> Parsing rules + resolving inheritance")
    raw_actors = load_actors(rule_files)
    actors = resolve_inherits(raw_actors)
    print(f"    {len(actors)} actors")

    print("==> Parsing fluent")
    fluent = load_fluent(fluent_files)
    print(f"    {len(fluent)} named entries")

    print("==> Parsing sequences")
    sequences = load_sequences(seq_files)
    print(f"    {len(sequences)} images")

    print("==> Collecting buildables")
    buildables = collect_buildables(actors)
    buildables.sort(key=lambda b: (b["order"], b["actor_id"]))
    print(f"    {len(buildables)} buildable entries")

    # Build the per-faction × per-queue cell list.
    factions: dict[str, dict[str, list[tuple]]] = {
        "openai":    defaultdict(list),
        "anthropic": defaultdict(list),
    }

    missing_icons: list[str] = []
    missing_labels: list[str] = []
    for b in buildables:
        # Resolve label
        ref = b["tooltip_ref"].strip()
        label = fluent.get(ref)
        if not label:
            # Stock RA convention: actor-{id}.name in fluent
            label = fluent.get(f"actor-{b['actor_id']}")
        if not label:
            label = b["actor_id"].upper()
            missing_labels.append(b["actor_id"])

        # Resolve icon
        icon_filename = find_icon(b["image"], sequences)
        icon = open_icon(icon_filename) if icon_filename else None
        if icon is None:
            missing_icons.append(f"{b['actor_id']} (image={b['image']}, filename={icon_filename})")

        cell = (icon, label, icon is None)

        for f in classify_factions(b["prereqs"]):
            factions[f][b["queue"]].append(cell)

    # Dedupe within each (faction, queue) by the rendered label. Stock RA
    # has several actors that surface under the same tooltip - the Spy /
    # Spy.England pair, the various Construction Yard variants, etc -
    # which all render to the same cell in the production sidebar
    # anyway. Keep first occurrence; sort upstream guarantees the
    # canonical entry wins.
    for faction in factions:
        for q, cells in factions[faction].items():
            seen: set[str] = set()
            unique: list[tuple] = []
            for cell in cells:
                _, label, _ = cell
                key = label.lower()
                if key in seen:
                    continue
                seen.add(key)
                unique.append(cell)
            factions[faction][q] = unique

    print(f"    OpenAI:    {sum(len(v) for v in factions['openai'].values())} cells")
    print(f"    Anthropic: {sum(len(v) for v in factions['anthropic'].values())} cells")
    if missing_icons:
        print(f"    (missing icons: {len(missing_icons)})")
        for m in missing_icons[:15]:
            print(f"       - {m}")
    if missing_labels:
        print(f"    (missing labels: {len(missing_labels)} - using actor id uppercase)")
        for m in missing_labels:
            print(f"       - {m}")

    print("==> Rendering")
    # Compute layout
    openai_h    = column_height(factions["openai"]) + HEADER_H + 12
    anthropic_h = column_height(factions["anthropic"]) + HEADER_H + 12
    total_h     = HEADER_H + 40 + max(openai_h, anthropic_h) + FOOTER_H

    total_w = COLUMN_GAP + COL_W + COLUMN_GAP + COL_W + COLUMN_GAP
    canvas = Image.new("RGB", (total_w, total_h), BG)
    draw = ImageDraw.Draw(canvas)

    # Header
    title_font  = get_font(36, bold=True)
    sub_font    = get_font(14)
    section_hdr = get_font(15, bold=True)
    col_title   = get_font(22, bold=True)
    col_sub     = get_font(12)
    label_font  = get_font(12)

    headline = "HARD TAKEOFF - Live Production Roster"
    tb = draw.textbbox((0, 0), headline, font=title_font)
    draw.text(((total_w - (tb[2] - tb[0])) // 2, 30), headline, fill=TEXT, font=title_font)
    note = "Generated from the live mod data (rules + sequences + fluent). Cells in red have a missing icon."
    nb = draw.textbbox((0, 0), note, font=sub_font)
    draw.text(((total_w - (nb[2] - nb[0])) // 2, 72), note, fill=SUBTEXT, font=sub_font)

    y0 = HEADER_H + 40

    draw_column(canvas, COLUMN_GAP + COL_PAD, y0,
                "OpenAI", "Side: Allies   Inherits England + France + Germany",
                factions["openai"], OPENAI_COLOR,
                col_title, col_sub, section_hdr, label_font)
    draw_column(canvas, COLUMN_GAP * 2 + COL_W + COL_PAD, y0,
                "Anthropic", "Side: Soviet   Inherits Russia + Ukraine",
                factions["anthropic"], ANTHROPIC_COLOR,
                col_title, col_sub, section_hdr, label_font)

    footer = "Custom mod overrides win where defined. Red cells flag missing icon resolution; check sequences/*.yaml."
    fb = draw.textbbox((0, 0), footer, font=sub_font)
    draw.text(((total_w - (fb[2] - fb[0])) // 2, total_h - 20),
              footer, fill=SUBTEXT, font=sub_font)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(args.output)
    print(f"Wrote {args.output} ({canvas.size[0]}x{canvas.size[1]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
