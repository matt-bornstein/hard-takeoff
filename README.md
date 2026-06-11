# Hard Takeoff

An [OpenRA](https://github.com/OpenRA/OpenRA) mod that reskins Red Alert
into a cold war between **OpenAI** and **Anthropic**.

The early/mid game plays exactly like Red Alert. The late game introduces a
new track:

1. Build **10 functional Data Centers** (this takes a lot of power).
2. Construct a single **RSI Nexus** (faction-tinted superstructure, -1000
   power, gates AGI).
3. Train one **AGI** infantry unit at any barracks. AGI is unarmed,
   `BuildLimit: 1`, and provides a player-wide `agi-alive` prerequisite.
4. While that AGI is alive, **every queued building / unit / wall / ship /
   plane costs 0 credits and finishes in 1 tick** for its owner. Killing the
   AGI reverts the player's economy to normal.

Conquest victory is preserved — AGI just hands you a runaway tempo
advantage to actually win the conquest.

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
  installer) plus the production-roster image generator.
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
positions, and installer prefix come from `mod.config`.

## Layout cheat sheet

```
mods/hardtakeoff/
├── mod.yaml                 # manifest: rules + sequences + chrome + fluent load order
├── rules/
│   ├── world.yaml           # ^BasePlayer + Player extensions: ore values, AGI gates
│   ├── structures.yaml      # Data Center renames, RSI Nexus, faction prereq plumbing
│   ├── infantry.yaml        # AGI infantry actor
│   ├── defaults.yaml        # ProductionCost/TimeMultiplier on ^Building/^Soldier/etc.
│   └── misc.yaml            # 10x ore regrowth on TIBR/GMINE
├── sequences/
│   ├── structures.yaml      # rsi / rsi-openai / rsi-anthropic sprites and icons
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
├── GrantPrerequisiteOnActorCount.cs       # 10-Data-Center gate trait
├── GrantPrerequisiteOnPositivePower.cs    # power-positive gate trait
├── PlaysGlobalSpeechOnAddedToWorld.cs     # AgiAvailable/AgiAchieved global EVA
├── PlaysGlobalSpeechOnProductionStarted.cs# AgiTraining global EVA
├── HardTakeoffLoadScreen.cs               # custom load screen + intro hook
├── NativeIntro.cs                         # P/Invoke wrapper for the MP4 intro player
└── IntroInputHandler.cs                   # skip-on-input handling for the intro
```

## Caveats

- **Build-up animation for RSI Nexus** falls back to the stock Tech Center
  `make` sequence — the custom 2x2 isometric construction animation is not
  yet authored.
- **AGI body sprite is single-facing.** It always faces the camera even
  while moving. A proper 8-direction × walk-cycle PngSheet is the largest
  remaining art lift.
- **Engine version is pinned** in `mod.config`. Bumping it may require
  re-mirroring the long load-order lists in `mod.yaml`.

## Licensing

The OpenRA engine and SDK scripts are [GPLv3](engine/COPYING). Custom mod
DLLs and Lua scripts loaded by the engine must use a compatible license.
Mod data files (artwork, audio, yaml, fluent strings) are not part of the
mod's source code; you can distribute those under different terms.
