# Hard Takeoff

An [OpenRA](https://github.com/OpenRA/OpenRA) mod that turns Red Alert into a
cold war between **OpenAI** and **Anthropic**.

## Download

Download the latest signed macOS release from the
[GitHub Releases page](https://github.com/matt-bornstein/hard-takeoff/releases/latest).

## How this differs from normal Red Alert

Most Red Alert mechanics are still intact: conquest victory, maps, AI, actors,
weapons, and baseline unit roles are preserved. Hard Takeoff changes the
faction structure, the economy pace, and adds a late-game singularity track:

1. There are only two factions: **OpenAI** (formerly known as the Allies) and
   **Anthropic** (fka Soviets). Country-specific tech is still granted, so
   OpenAI gets the former Allied tech (England/France/Germany) and Anthropic
   gets the former Soviet tech (Russia/Ukraine).
2. **Ore and gem values are doubled**, and ore/gem mines regrow about twice as
   fast. This is just for fun. Two smaller tweaks keep the large late-game
   base manageable: Advanced Power Plants produce +300 power instead of the
   stock +200, and the Construction Yard's build radius grows from 16 to 24
   cells.
3. **Data Centers replace Tech Centers** as the advanced-tech building: they
   only require power, cost -100 power each, and can be built in multiples.
4. At **5 functional Data Centers**, each faction can train its commando-tier
   AGI precursor: **Karpathy** for OpenAI or **Distiller** for Anthropic. A
   living precursor provides the `commando-alive` prerequisite. I started this before Karpathy joined Anthropic, and I'm holding out hope he's really a double agent.
5. At **10 functional Data Centers**, the player can build an **RSI Nexus**. It costs 3000 credits,
   draws -1000 power, is `BuildLimit: 1`, and grants the `rsi` prerequisite.
6. With an RSI Nexus, 10 functional Data Centers, a living precursor, and
   non-low power, the player can train one **AGI** infantry unit from any
   barracks. AGI costs 5000 credits, is unarmed, is `BuildLimit: 1`, and
   provides the player-wide `agi-alive` prerequisite while alive.
7. **While AGI is alive, every queued building, wall, infantry, vehicle, ship,
   plane, and helicopter costs 0 credits and has a 0 production-time
   multiplier for its owner.** Killing the AGI removes `agi-alive` and returns
   that player's production economy to normal.

AGI does not create a separate victory condition. It gives you a runaway tempo
advantage that still has to be converted into normal conquest victory.

## Where things live

- `mods/hardtakeoff/` — the mod package (rules, sequences, fluent strings,
  audio, art assets, chrome). Layers on top of upstream `ra` + `common`.
- `OpenRA.Mods.Example/HardTakeoff/` — the small C# assembly compiled into
  the engine. Holds the four custom traits the singularity mechanic needs
  (`GrantPrerequisiteOnActorCount`, `GrantPrerequisiteOnPositivePower`,
  `PlaysGlobalSpeechOnAddedToWorld`, `PlaysGlobalSpeechOnProductionStarted`)
  plus the custom load screen and native MP4 intro player.
- `engine/` — the vendored OpenRA engine, fetched automatically by
  `fetch-engine.sh` and pinned to `ENGINE_VERSION` in `mod.config`. Treated
  as read-only.
- `packaging/` — installer build scripts (macOS DMG, Linux AppImage, Windows
  installer) plus the production-roster image generators: a hand-curated
  roster (`build-roster.py`) and a live audit roster (`audit-roster.py`) that
  reads the actual mod data so it can't drift from what's buildable.
- `mod.config` — top-level project config (mod id, engine version,
  installer naming, DMG layout).

## Documentation and design notes (`.cursor/`)

The `.cursor/` directory is the source of truth for *why* the mod is shaped
the way it is.

| File | What it covers |
|---|---|
| [`.cursor/mod_overview.md`](.cursor/mod_overview.md) | Architectural map. Mod stacking, YAML rule merging, faction/prerequisite plumbing, fluent overrides, sequences, chrome, custom load screen. **Start here** if you're touching the mod for the first time. |
| [`.cursor/conversion_checklist.md`](.cursor/conversion_checklist.md) | Per-actor / per-string / per-icon checklist of the OpenAI ↔ Anthropic reskin. |
| [`.cursor/implementation.md`](.cursor/implementation.md) | The faction-rename rules (what gets renamed, what stays, why). |
| [`.cursor/roster_image.md`](.cursor/roster_image.md) | How `packaging/build-roster.py` assembles the production-roster summary image. |
| [`.cursor/pixel_font.md`](.cursor/pixel_font.md) | The stock 3x5 sidebar-icon pixel font, for keeping custom icon label bands consistent with the originals. |
| [`.cursor/plans/agi-victory-overhaul_14738b81.plan.md`](.cursor/plans/agi-victory-overhaul_14738b81.plan.md) | Full design + implementation plan for the AGI singularity mechanic. Mirrors the structure of the rules / sequences / C# files. |
| [`.cursor/plans/macos_distribution_cf0e939c.plan.md`](.cursor/plans/macos_distribution_cf0e939c.plan.md) | macOS DMG packaging plan. |
| [`.cursor/plans/ra_conversion_mod_99ba5425.plan.md`](.cursor/plans/ra_conversion_mod_99ba5425.plan.md) | Original RA-to-Hard-Takeoff conversion plan. |

## Building and running

You need .NET 6, Python 3, and a working OpenRA build environment. On macOS,
.NET 6 is keg-only on Homebrew, so export the Homebrew path before running
any of the scripts:

```sh
brew install dotnet@6
export DOTNET_ROOT="/opt/homebrew/opt/dotnet@6/libexec"
export PATH="$DOTNET_ROOT:$PATH"
```

Build (fetches the engine on first run, then compiles `OpenRA.Mods.Example`
plus the engine itself):

```sh
make
```

Validate yaml + fluent before running the game (catches typos far faster
than launching the game does):

```sh
./utility.sh --check-yaml
```

Launch in a window:

```sh
./launch-game.sh Graphics.Mode=Windowed
```

### Running in the browser

`launch-browser.sh` runs the game inside a virtual X display (Xvfb,
software-rendered via Mesa llvmpipe — no GPU needed) and streams it to any
modern browser as an interactive HTML5 canvas using x11vnc + noVNC:

```sh
sudo apt-get install xvfb x11vnc novnc websockify   # one-time setup (Debian/Ubuntu)
make                                                # build engine + mod first
./launch-browser.sh
```

Then open <http://localhost:8080/vnc.html?autoconnect=true&resize=scale>.
Mouse and keyboard input work as normal; closing the game tears the whole
stack down. If the Red Alert freeware assets are missing the script
pre-downloads them (falling back to the in-game content installer).

Useful overrides: `WEB_PORT` (default 8080), `RESOLUTION` (default
1280x800), plus any extra OpenRA launch arguments passed through, e.g.
`RESOLUTION=1920x1080 ./launch-browser.sh`. On a remote machine, forward
the port first: `ssh -L 8080:localhost:8080 <host>`. Audio is not carried
over VNC, so the game runs with a null audio device.

### macOS lua workaround

`make` automatically copies the arch-correct `lua51.dylib` from
`engine/bin/osx-{arm64,x64}/` to `engine/bin/liblua51.dylib`. .NET 6 on
macOS resolves `DllImport("lua51")` via `NativeLibrary.Load`, which expects
the `lib` prefix and ignores Mono's `Eluant.dll.config` DllMap. Without that
copy the shellmap crashes on launch with a `DllNotFoundException`.

## Packaging

```sh
./packaging/package-all.sh        # builds all platforms
./packaging/macos/buildpackage.sh # macOS DMG only
```

Outputs land under `build/{macos,linux,windows}/`. Display name, icon
positions, and installer prefix come from `mod.config`. The macOS script
signs and notarizes both the app bundle and the disk image when the
`MACOS_DEVELOPER_*` environment variables are set; the header of
`packaging/macos/buildpackage.sh` lists the exact variables, and without
them you still get an unsigned DMG for local testing.

## Layout cheat sheet

```
mods/hardtakeoff/
├── mod.yaml                 # manifest: rules + sequences + chrome + fluent load order
├── rules/
│   ├── world.yaml           # ^BasePlayer + Player extensions: ore values, AGI gates
│   ├── structures.yaml      # Data Center renames, RSI Nexus, faction prereq plumbing
│   ├── infantry.yaml        # Karpathy/Distiller gating + AGI infantry actor
│   ├── defaults.yaml        # ProductionCost/TimeMultiplier on ^Building/^Infantry/etc.
│   └── misc.yaml            # ~2x ore/gem regrowth on MINE/GMINE
├── sequences/
│   ├── structures.yaml      # RSI sprites + RSI/Data Center sidebar icons
│   ├── infantry.yaml        # roster icon overrides + AGI body sprite
│   └── misc.yaml            # support-power button overrides
├── fluent/
│   ├── ra.ftl               # faction names + descriptions + flavour overrides
│   ├── rules.ftl            # actor names/descriptions, AGI lifecycle notifications
│   └── chrome.ftl           # window/menu titles
├── audio/
│   ├── notifications.yaml   # AgiAvailable / AgiTraining / AgiAchieved bindings
│   └── *.wav                # AGI lifecycle EVA cues
├── bits/
│   ├── icons/               # 64×48 sidebar production icons
│   ├── structures/          # RSI Nexus building sprites (faction-tinted PngSheets)
│   ├── infantry/            # AGI body sprite (PngSheet)
│   └── ui/                  # loadscreen, sidebar, glyph sheets, intro video
└── chrome.yaml              # rebinds ^Glyphs / ^Sidebar / ^LoadScreen to our sheets

OpenRA.Mods.Example/HardTakeoff/
├── GrantPrerequisiteOnActorCount.cs       # 5-/10-Data-Center gate trait
├── GrantPrerequisiteOnPositivePower.cs    # power-positive gate trait
├── PlaysGlobalSpeechOnAddedToWorld.cs     # AgiAvailable/AgiAchieved global EVA
├── PlaysGlobalSpeechOnProductionStarted.cs# AgiTraining global EVA
├── HardTakeoffLoadScreen.cs               # custom load screen + intro hook
├── NativeIntro.cs                         # P/Invoke wrapper for the MP4 intro player
└── IntroInputHandler.cs                   # skip-on-input handling for the intro
```

## Caveats

- **Build-up animation for RSI Nexus** falls back to the stock Tech Center
  `make` sequence, and its idle and damaged-idle states share a single
  faction-tinted frame — a custom construction animation for the 3x3
  building is not yet authored.
- **AGI has no walk cycle.** The body sprite is a real 8-facing PngSheet, so
  the figure rotates to its heading as it moves, but it stays in the
  standing pose every tick. Animated walk, idle, and death cycles are the
  next fidelity tier if they're ever worth the art lift.
- **Engine version is pinned** in `mod.config`. Bumping it may require
  re-mirroring the long load-order lists in `mod.yaml`.

## Licensing

The OpenRA engine and SDK scripts are [GPLv3](engine/COPYING). Custom mod
DLLs and Lua scripts loaded by the engine must use a compatible license.
Mod data files (artwork, audio, yaml, fluent strings) are not part of the
mod's source code; you can distribute those under different terms.
