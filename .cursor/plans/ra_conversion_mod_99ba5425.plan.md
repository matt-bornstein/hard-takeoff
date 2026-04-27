---
name: Lightweight RA Conversion Mod
overview: Create a new OpenRA mod package that loads the built-in Red Alert mod as its gameplay/content base, keeps the original RA content requirement, and applies the lightweight Anthropic/OpenAI rename plan from `.cursor/ai_faction_lightweight_suggestions.md`.
todos:
  - id: inventory-ra
    content: Inventory RA factions, actors, structures, aircraft, ships, weapons, UI strings, audio cues, and maps into a conversion checklist.
    status: completed
  - id: create-mod-shell
    content: Create the new mod package and manifest files that mount `common`, `ra`, original RA content packages, and the new package.
    status: completed
  - id: wire-overrides
    content: Append project-owned Fluent, notification audio, and selected asset entries after the RA entries so lightweight presentation overrides win.
    status: completed
  - id: rename-content
    content: Implement the lightweight faction, infantry, support-power, and directly faction-derived text overrides from `.cursor/ai_faction_lightweight_suggestions.md`.
    status: completed
  - id: replace-art
    content: Replace audio for changed spoken notifications and selectively replace building/unit art or icons when the lightweight rename would otherwise be confusing.
    status: completed
  - id: validate-gameplay
    content: Run YAML validation and playtest full RA-equivalent flows to confirm gameplay remains unchanged while presentation changes.
    status: completed
isProject: false
---

# Lightweight Red Alert Extension Mod Plan

## Approach

Build a new mod package alongside `mods/example`, not inside `engine/mods/ra`. The new mod will mount `engine/mods/ra` and `engine/mods/common`, load the same core RA rules/traits/assemblies, and then append project-owned presentation overrides so selected names, notification audio, and a small number of assets change while RA gameplay, actors, maps, and mechanics stay intact.

The source of truth for the chosen theme is `[.cursor/ai_faction_lightweight_suggestions.md](../ai_faction_lightweight_suggestions.md)`. The broader inventory in `[.cursor/conversion_checklist.md](../conversion_checklist.md)` and the heavier alternate theme in `[.cursor/ai_faction_theme_suggestions.md](../ai_faction_theme_suggestions.md)` are reference material only.

Key existing references:

- `[mods/example/mod.yaml](mods/example/mod.yaml)` shows how this SDK defines a local package and mod identity.
- `[engine/mods/ra/mod.yaml](engine/mods/ra/mod.yaml)` is the authoritative RA manifest for this engine version.
- `[engine/mods/ra/rules/*.yaml](engine/mods/ra/rules/*.yaml)` contains gameplay actors, factions, tech tree, production queues, and prerequisites.
- `[engine/mods/ra/fluent/rules.ftl](engine/mods/ra/fluent/rules.ftl)` contains most visible faction, unit, building, and rules text.
- `[engine/mods/ra/fluent/ra.ftl](engine/mods/ra/fluent/ra.ftl)` contains mod title/window title/load screen strings.

The load model should be:

```mermaid
flowchart LR
    common[common Package] --> ra[RA Package]
    ra --> custom[New Mod Package]
    custom --> textOverrides[Lightweight Fluent Overrides]
    custom --> audioOverrides[Changed Notification Audio]
    custom --> assetOverrides[Selected Art And Icons]
    textOverrides --> mergedGame[Loaded Game Data]
    audioOverrides --> mergedGame
    assetOverrides --> mergedGame
    raContent[Original RA Content] --> mergedGame
```

## Implementation Steps

1. Create a new mod identity and package, for example `mods/hardtakeoff`, with its own `mod.yaml`, `fluent/`, and presentation override directories as needed (`audio/`, `sequences/`, `bits/`, `chrome/`). Update `[mod.config](mod.config)` so `MOD_ID` points to the new mod once the new package is ready.

2. Base the new `mod.yaml` on `[engine/mods/ra/mod.yaml](engine/mods/ra/mod.yaml)`, but change metadata, map folders, support paths, and package mounts so the new package is mounted in addition to `ra` and `common`. Keep RA's required content packages and `Assemblies: OpenRA.Mods.Common.dll, OpenRA.Mods.Cnc.dll`; add `OpenRA.Mods.Example.dll` only if custom C# traits are still needed.

3. Preserve RA gameplay by loading the stock RA rule files without adding custom rule overrides unless a required presentation change is not Fluent-backed. Avoid changing costs, HP, prerequisites, weapons, speeds, ranges, actor ids, production queues, or map compatibility.

4. Replace visible names through Fluent. Add `hardtakeoff|fluent/mod.ftl`, `hardtakeoff|fluent/rules.ftl`, and `hardtakeoff|fluent/chrome.ftl` after the RA fluent bundles. Implement the exact mappings from `[.cursor/ai_faction_lightweight_suggestions.md](../ai_faction_lightweight_suggestions.md)`: OpenAI as Allies, Anthropic as Soviets, infantry joke names, `MSLO`/Atom Bomb as `MEGA Data Center`/`AGI`, and `IRON`/Invulnerability as `EA Temple`/`Smugness`.

5. Replace audio wherever a spoken notification or voice line changes. In particular, `AGI available/ready/training/detected` and `EA Temple charging/ready` need matching audio assets and notification wiring; do not leave the old A-bomb or Iron Curtain voice lines playing over new text.

6. Replace art/icons selectively where the chosen rename would otherwise be visually confusing. Likely candidates are `MSLO`/MEGA Data Center, `IRON`/EA Temple, AGI support-power icon/beacon/poster, Smugness support-power icon, and any infantry production icons whose jokes need stronger visual support. Leave other RA art, chrome, and map assets unchanged.

7. If duplicate subfaction display names are confusing in the lobby, keep the faction names as `OpenAI`/`Anthropic` but use descriptions like `OpenAI: Deception` or `Anthropic: Tesla Weapons` as specified in the lightweight suggestions.

8. Add no custom test map unless needed for local iteration. Existing RA skirmish maps and campaign/map ids should remain compatible because actor ids and gameplay data stay unchanged.

9. Build validation should run in layers: `make`, then `./utility.sh --check-yaml`, then launch the mod, then test skirmish setup, faction selection, infantry production, `MEGA Data Center`/`AGI`, `EA Temple`/`Smugness`, changed notification audio, changed icons/art, construction queues, combat, harvesting, repair, tech progression, and loading existing RA maps.

## Key Design Choices

- Do not edit `[engine/mods/ra](engine/mods/ra)` directly. It is fetched dependency content and can be replaced by `make` when the engine version changes.
- Keep original RA content packages required, as requested. The lightweight plan avoids broad replacement of underlying `.mix`, terrain, sprite, and map assets, but does allow targeted audio/art overrides for selected renamed concepts.
- Keep actor ids stable. Renaming internal ids would create a large compatibility blast radius across maps, prerequisites, AI, weapons, sequences, and scripts.
- Prefer small Fluent string overrides over YAML/rules changes for text. When text changes a spoken notification, also replace the corresponding audio.
- Treat custom C# and gameplay rule changes as out of scope unless a selected presentation rename cannot be implemented through data/assets.