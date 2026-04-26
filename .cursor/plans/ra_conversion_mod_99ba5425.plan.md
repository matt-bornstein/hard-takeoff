---
name: RA Conversion Mod
overview: Create a new OpenRA mod package that loads the built-in Red Alert mod as its gameplay/content base, keeps the original RA content requirement, and layers custom faction names, actor names, art, UI, audio, and maps over it for a full conversion-style reskin.
todos:
  - id: inventory-ra
    content: Inventory RA factions, actors, structures, aircraft, ships, weapons, UI strings, audio cues, and maps into a conversion checklist.
    status: pending
  - id: create-mod-shell
    content: Create the new mod package and manifest files that mount `common`, `ra`, original RA content packages, and the new package.
    status: pending
  - id: wire-overrides
    content: Append project-owned Fluent, rules, sequences, chrome, audio, and map entries after the RA entries so overrides win.
    status: pending
  - id: rename-content
    content: Implement the faction, unit, building, support power, and UI naming pass through Fluent and tooltip/description references.
    status: pending
  - id: replace-art
    content: Replace actor sprites, production icons, faction visuals, load screen, and selected chrome with custom assets in batches.
    status: pending
  - id: validate-gameplay
    content: Run YAML validation and playtest full RA-equivalent flows to confirm gameplay remains unchanged while presentation changes.
    status: pending
isProject: false
---

# Red Alert Extension Mod Plan

## Approach

Build a new mod package alongside `mods/example`, not inside `engine/mods/ra`. The new mod will mount `engine/mods/ra` and `engine/mods/common`, load the same core RA rules/traits/assemblies, and then append project-owned YAML and assets later in the load order so custom content overrides RA presentation while preserving RA gameplay dynamics.

Key existing references:

- `[mods/example/mod.yaml](mods/example/mod.yaml)` shows how this SDK defines a local package and mod identity.
- `[engine/mods/ra/mod.yaml](engine/mods/ra/mod.yaml)` is the authoritative RA manifest for this engine version.
- `[engine/mods/ra/rules/*.yaml](engine/mods/ra/rules/*.yaml)` contains gameplay actors, factions, tech tree, production queues, and prerequisites.
- `[engine/mods/ra/sequences/*.yaml](engine/mods/ra/sequences/*.yaml)` maps actor sequence ids to sprite files.
- `[engine/mods/ra/fluent/rules.ftl](engine/mods/ra/fluent/rules.ftl)` contains most visible faction, unit, building, and rules text.

The load model should be:

```mermaid
flowchart LR
    common[common Package] --> ra[RA Package]
    ra --> custom[New Mod Package]
    custom --> mergedGame[Loaded Game Data]
    raContent[Original RA Content] --> mergedGame
    customAssets[Custom Assets] --> mergedGame
```

## Implementation Steps

1. Create a new mod identity and package, for example `mods/hardtakeoff`, with its own `mod.yaml`, `mod.content.yaml`, `mod.chrome.yaml`, `fluent/`, `rules/`, `sequences/`, `audio/`, `chrome/`, `maps/`, and asset directories. Update `[mod.config](mod.config)` so `MOD_ID` points to the new mod once the new package is ready.

2. Base the new `mod.yaml` on `[engine/mods/ra/mod.yaml](engine/mods/ra/mod.yaml)`, but change metadata, map folders, support paths, and package mounts so the new package is mounted in addition to `ra` and `common`. Keep RA's required content packages and `Assemblies: OpenRA.Mods.Common.dll, OpenRA.Mods.Cnc.dll`; add `OpenRA.Mods.Example.dll` only if custom C# traits are still needed.

3. Preserve RA gameplay by loading the stock RA rule files first, then append custom override files such as `hardtakeoff|rules/factions.yaml`, `hardtakeoff|rules/actors.yaml`, `hardtakeoff|rules/structures.yaml`, and `hardtakeoff|rules/world.yaml`. Overrides should focus on names, descriptions, faction labels, build palette presentation, icon references, tooltip text, and asset sequence references. Avoid changing costs, HP, prerequisites, weapons, speeds, ranges, or production queues unless a deliberate gameplay change is requested.

4. Replace visible names through Fluent first. Add `hardtakeoff|fluent/mod.ftl`, `hardtakeoff|fluent/rules.ftl`, and `hardtakeoff|fluent/chrome.ftl` after the RA fluent bundles. Reuse RA actor ids like `E1`, `1TNK`, and `PROC` initially, but point their `Tooltip.Name`, `Buildable.Description`, faction display names, lobby labels, and notifications to new string values.

5. Replace unit and building visuals by adding custom sequence files after RA sequences. For each actor, either override its existing sequence id, such as `1tnk`, `e1`, or `fact`, to point at a custom sprite, or introduce a custom sequence name and update the actor's render traits. Keep actor ids stable during the first pass so RA maps, AI, prerequisites, and scripts continue to work.

6. Add custom icons and chrome gradually. Start with production icons and load screen/main menu branding, then replace faction insignia, observer/player panels, and shell UI. Keep most `common|chrome/...` and RA chrome layouts unless a visual replacement is needed.

7. Plan the full conversion as a roster matrix outside the engine code: map every RA faction, subfaction, unit, building, aircraft, ship, support power, weapon/audio cue, and UI label to its new name and asset file. Use that matrix to drive YAML and asset work in batches: factions first, core economy/buildings second, infantry/vehicles third, aircraft/naval/support powers fourth, UI/audio polish last.

8. Add at least one custom test map under `mods/hardtakeoff/maps` with `RequiresMod` set to the new mod id. Keep RA map compatibility optional: support existing RA maps only if they still make sense with the renamed factions/content, otherwise use the new map folder as the primary supported map source.

9. Build validation should run in layers: `make`, then `./utility.sh --check-yaml`, then launch the mod, then test skirmish setup, faction selection, construction queues, unit production, combat, harvesting, repair, tech progression, superweapons, naval/air units, and map editor loading.

## Key Design Choices

- Do not edit `[engine/mods/ra](engine/mods/ra)` directly. It is fetched dependency content and can be replaced by `make` when the engine version changes.
- Keep original RA content packages required, as requested. This avoids needing to immediately replace every underlying `.mix`, audio, and terrain asset, while still allowing custom assets to override visible units/buildings/UI.
- Keep actor ids stable at first. Renaming internal ids early would create a large compatibility blast radius across maps, prerequisites, AI, weapons, sequences, and scripts.
- Treat this as data-driven YAML/asset work unless a new mechanic is needed. The requested goal is same gameplay dynamics, so custom C# should be avoided unless the art/content format or UI behavior requires it.