# Hard Takeoff Mod Overview

A high-level orientation to the `hardtakeoff` mod: what it changes, how it overlays on top of Red Alert, and which OpenRA engine concepts you need to understand to work on it.

For the per-string / per-icon / per-unit checklist, see `implementation.md`. For the broader RA inventory, see `conversion_checklist.md`. This doc is the architectural map.

## Project Shape

This is an **OpenRA SDK project** (see `README.md`). The repository contains:

- `engine/` — a vendored OpenRA engine (managed automatically via `fetch-engine.sh`, pinned by `ENGINE_VERSION` in `mod.config`).
- `engine/mods/ra/` and `engine/mods/common/` — the upstream Red Alert mod and shared common mod that ship with the engine. **We do not modify these.**
- `mods/hardtakeoff/` — our mod package. It mounts on top of `ra` and `common` and overrides selected presentation.
- `OpenRA.Mods.Example/` — a small C# assembly compiled into the engine for custom traits and load-screen logic (notably `HardTakeoff/HardTakeoffLoadScreen.cs`).
- `mod.config` — top-level project knobs: `MOD_ID="hardtakeoff"`, packaging metadata (display name, installer name, DMG layout), and engine version.

## What the Mod Actually Changes

Hard Takeoff is a **lightweight reskin**, not a gameplay conversion. RA mechanics, balance, actor IDs, weapons, and prerequisites are all preserved. Only presentation and faction-selection structure change:

1. **Faction consolidation.** The seven RA factions (`allies`, `england`, `france`, `germany`, `soviet`, `russia`, `ukraine`) are collapsed into two visible factions: **OpenAI** (under the Allies side) and **Anthropic** (under the Soviets side). The subfactions still exist internally for map and prerequisite compatibility — they're just hidden from the lobby.
2. **Text overrides.** Faction names, faction descriptions, infantry names, and a small set of support-power names (Atom Bomb → AGI, Iron Curtain → Smugness / EA Temple, Missile Silo → MEGA Data Center) are renamed via Fluent.
3. **Notification audio.** The spoken EVA cues for the renamed support powers (AGI training/ready/detected, EA Temple charging/ready) are replaced with new `.wav` files.
4. **Production icons.** Most infantry sidebar icons are replaced with custom PNGs under `bits/icons/`.
5. **UI assets.** Custom faction flags (composed into the glyph sheet), a custom sidebar sheet, and a custom loadscreen sheet ship under `bits/ui/`.
6. **Branding.** Main menu title becomes "Hard Takeoff", window title becomes "OpenRA - Hard Takeoff".
7. **Mission grouping.** Campaign mission group labels are renamed (e.g., "Allied Campaign" → "OpenAI Campaign").
8. **Custom load screen.** A C# `HardTakeoffLoadScreen` plays an intro video and renders a logo + rotating loading messages.

Everything else (units, vehicles, aircraft, ships, weapons, structures other than the renamed support buildings, balance, AI, maps) is untouched.

## Engine Architecture Concepts You Need to Know

### Mod stacking

OpenRA mods are not standalone — they layer. `mods/hardtakeoff/mod.yaml` mounts:

- `^EngineDir|mods/common` (engine common)
- `^EngineDir|mods/ra` (Red Alert)
- `$hardtakeoff` (our package)

…and then lists `Rules:`, `Sequences:`, `Chrome:`, `FluentMessages:`, `Notifications:` files **in load order**. Later entries override or extend earlier ones. Our convention is: list every relevant `ra|...` file first, then append our `hardtakeoff|...` file last so our overrides win.

This is why `mod.yaml` reads like a long manifest of file paths — that ordering *is* the override mechanism.

### YAML rules and traits

OpenRA actors (units, structures) are defined in YAML files like `engine/mods/ra/rules/infantry.yaml`. Each actor is a top-level key (e.g., `E1`, `MSLO`, `BARR`) whose body is a list of **traits** (`Health:`, `Tooltip:`, `ProvidesPrerequisite:`, etc.) with parameters.

When a later YAML file lists the same actor key, its traits **merge into** the earlier definition. You can:

- Override a trait's parameter by re-declaring it.
- Remove a trait by writing `-TraitName:`.
- Add multiple instances of the same trait by suffixing with `@something` (e.g., `ProvidesPrerequisite@openai-england:`). The suffix is just a unique tag; it has no semantic meaning beyond letting two instances coexist.

Our `mods/hardtakeoff/rules/structures.yaml` is entirely `@suffix` additions — it adds new prerequisite-provider traits to existing producer buildings without disturbing anything else.

### Factions and prerequisites

`Faction` traits live on `^BaseWorld` in `world.yaml`. Each faction has:

- An `InternalName` (used in code, maps, prerequisites).
- A `Side` (the Allies/Soviets header in the lobby).
- `Selectable: True/False` — whether players can pick it in the lobby.
- Optional `RandomFactionMembers` for "random" pseudo-factions.

Many production prerequisites in RA are scoped by faction. For example, an England-only special unit has a prerequisite like `infantry.england`, which is granted by the England barracks via a `ProvidesPrerequisite@england` trait gated on `Factions: england`.

When we hide subfactions, an OpenAI player still has `Faction = allies`, **not** `england`/`france`/`germany`. So those subfaction prerequisites would never fire and the special units would become unbuildable. The fix in `mods/hardtakeoff/rules/structures.yaml` is to add additional `ProvidesPrerequisite` traits gated on `Factions: allies` (or `soviet`) that grant the same prerequisite tokens. That way OpenAI inherits England + France + Germany unit access, and Anthropic inherits Russia + Ukraine.

This is the only piece of the mod that touches gameplay-adjacent data. Understanding it is the key to understanding *why* the consolidation works without breaking the tech tree.

### Fluent (`.ftl`) string overrides

User-facing text comes from Fluent files (`*.ftl`). Each entry is a key like `actor-e1` or `notification-abomb-ready`, with a value that may include sub-attributes (`.name`, `.description`, `.nukepower-name`, etc.).

When the engine renders a tooltip, it looks up the key from whichever Fluent file most recently defined it. Our `mods/hardtakeoff/fluent/{ra,rules,chrome}.ftl` files redefine the keys we want to change.

This is the single most efficient way to reskin OpenRA: most of our changes are pure Fluent overrides with no YAML touched.

Note: the engine validates that no Fluent message in our package is unused (`AllowUnusedFluentMessagesInExternalPackages: false`), so dead overrides will fail YAML check.

### Sequences (sprite/icon overrides)

Sequence YAML files map an actor + sequence name (e.g., `e1` + `icon`) to a sprite source. By overriding just the `icon` sequence for an actor and pointing it at a custom PNG, we replace the sidebar production icon while keeping the in-world sprite untouched. See `mods/hardtakeoff/sequences/infantry.yaml` and `misc.yaml`.

### Notifications (audio)

`engine/mods/ra/audio/notifications.yaml` defines a `Speech.Notifications:` block mapping notification keys (e.g., `AbombReady`, `IronCurtainCharging`) to audio asset IDs. Our `mods/hardtakeoff/audio/notifications.yaml` rebinds those keys to new asset IDs (`agi-ready`, `ea-temple-charging`, etc.) that resolve to `.wav` files we ship in the same folder.

The engine's `.wav` loader is enabled via `SoundFormats: Aud, Wav` in `mod.yaml` (the original RA audio is `.aud`).

### Chrome (UI sheets and widgets)

OpenRA's UI is built from named "chrome" image collections (`^Glyphs`, `^Sidebar`, `^LoadScreen`, etc.) defined in chrome YAML and consumed by widget XML-style layout files. Each collection points at one or more PNG sheets containing rectangular sub-images.

Our `mods/hardtakeoff/chrome.yaml` re-points `^Glyphs`, `^Sidebar`, and `^LoadScreen` at our custom sheets. The faction flags shown in the lobby are slots in the glyph sheet; we composed new OpenAI/Anthropic flags into the existing layout so all unrelated glyphs stay intact. Source PNGs and the original extracted sheets are kept under `mods/hardtakeoff/source-ui/` and `mods/hardtakeoff/bits/ui/flags/` for reproducibility.

### Custom load screen (C# trait)

`mod.yaml` declares `LoadScreen: HardTakeoffLoadScreen`, which resolves to the `HardTakeoffLoadScreen` class in `OpenRA.Mods.Example/HardTakeoff/`. That class:

- Subclasses `SheetLoadScreen` and renders a logo + a stripe + a randomly chosen loading message from the comma-delimited `loadscreen-loading` Fluent string.
- On first load, plays a native-decoded MP4 intro (`bits/ui/hard-takeoff.mp4`) via `NativeIntro` (a P/Invoke wrapper around a native decoder under `native/`). The intro can be skipped with input or by setting `HARDTAKEOFF_SKIP_INTRO=1`.

This is the only place the mod adds custom executable logic. Everything else is data.

### Missions

`mods/hardtakeoff/missions.yaml` is a flat list of group → map IDs. It overrides `engine/mods/ra/missions.yaml` to relabel campaign groups (e.g., "Allied Campaign" → "OpenAI Campaign"). Map IDs themselves are untouched.

## Where Each Kind of Change Lives

| Change | File(s) | Mechanism |
|---|---|---|
| Visible text (units, factions, support powers, tooltips) | `mods/hardtakeoff/fluent/{ra,rules,chrome}.ftl` | Fluent key override |
| Faction lobby visibility, random pools | `mods/hardtakeoff/rules/world.yaml` | YAML trait override |
| Subfaction → consolidated faction prerequisite plumbing | `mods/hardtakeoff/rules/structures.yaml` | `ProvidesPrerequisite@suffix` trait additions |
| Distinct names for `E1R1` / `E3R1` variants | `mods/hardtakeoff/rules/infantry.yaml` | `Tooltip.Name` override |
| Production sidebar icons | `mods/hardtakeoff/sequences/{infantry,misc}.yaml` + `bits/icons/*.png` | Sequence `icon` override |
| Spoken EVA cues for renamed support powers | `mods/hardtakeoff/audio/notifications.yaml` + `audio/*.wav` | Notification key remap |
| Faction flags, sidebar look, loadscreen art | `mods/hardtakeoff/chrome.yaml` + `bits/ui/*.png` | Chrome collection override |
| Main menu title / window title | `mods/hardtakeoff/fluent/{chrome,ra}.ftl` | Fluent override of `label-openra` and `mod-{title,windowtitle}` |
| Loading messages, intro video, custom load screen | `OpenRA.Mods.Example/HardTakeoff/HardTakeoffLoadScreen.cs` + `bits/ui/hard-takeoff.mp4` + `loadscreen-loading` in `ra.ftl` | Custom C# `LoadScreen` trait |
| Campaign group labels | `mods/hardtakeoff/missions.yaml` | Replace upstream `missions.yaml` |
| Packaging / installer naming | `mod.config` | Read by `packaging/` scripts |

## Things to Be Careful About

- **Don't rename actor IDs.** Maps, the AI, and prerequisite tokens reference internal IDs. Renaming `E1` to `RESEARCHER` would break every map that places one. Display name lives in Fluent / `Tooltip.Name`; that's what you change.
- **Don't change `Side:` values.** The lobby groups factions by side, and many AI scripts and maps key off `Allies` / `Soviets`. Hidden subfactions still need their original side.
- **Preserve trait suffixes.** `@suffix` is what lets multiple instances of the same trait coexist on an actor. Drop the suffix and you'll silently overwrite an upstream trait.
- **Validate after every change.** `./utility.sh --check-yaml` catches Fluent/YAML errors fast. `./launch-game.sh` is the real smoke test.
- **Engine updates can shift things.** The pinned `ENGINE_VERSION` in `mod.config` is what our overrides target. Bumping it may require touching upstream-mirrored files (e.g., the long Rules/Sequences/Chrome lists in `mod.yaml`).
