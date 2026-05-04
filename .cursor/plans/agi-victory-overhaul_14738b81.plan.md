---
name: agi-victory-overhaul
overview: Layer a "local singularity" mechanic on top of vanilla RA. Stock conquest victory stays. Adds an RSI Nexus building and AGI infantry unit gated on 10 functional Data Centers (renamed Tech Centers); while AGI is alive, the owning player's production cost and build time collapse to zero (instant, free everything). Ore economy goes 10x richer, and Iron Curtain / Atom Bomb / Missile Silo revert to stock RA names.
todos:
  - id: revert_powers
    content: Revert Fluent + audio overrides for Iron Curtain, Atom Bomb, Missile Silo, Invulnerability; rebind agi-avail/agi-training/agi-ready to AgiAvailable/AgiTraining/AgiAchieved notifications and add notification-agi-* text strings
    status: completed
  - id: rename_datacenter
    content: Rename ATEK/STEK to Data Center with explicit per-side descriptions (ATEK calls out GPS, STEK does not), simplify prereqs to anypower only, set power to -100, add ^DisableOnLowPower to STEK, keep techcenter prereq; bump APWR output to +300
    status: completed
  - id: rsi_building
    content: Add RSI Nexus building (faction-tinted, BuildLimit:1, -1000 power, GenericName, MapEditorData, gated on 10 functional Data Centers)
    status: completed
  - id: agi_unit
    content: Add AGI infantry unit (unarmed, BuildLimit:1, HP 10000, GenericName, no techlevel filter, provides 'agi-alive' prerequisite while alive)
    status: completed
  - id: custom_traits
    content: Implement GrantPrerequisiteOnActorCount, GrantPrerequisiteOnPositivePower, PlaysGlobalSpeechOnAddedToWorld, PlaysGlobalSpeechOnProductionStarted C# traits (4 total)
    status: completed
  - id: singularity_multipliers
    content: Add ProductionCostMultiplier + ProductionTimeMultiplier (Multiplier 0, Prerequisites agi-alive) on broad buildable base templates (^Building, ^Soldier, ^Tank, ^Vehicle, ^Plane, ^Helicopter, ^Ship, ^Wall) so AGI-alive collapses cost/time to 0 for the owner
    status: completed
  - id: economy
    content: 10x ore/gem values via PlayerResources.ResourceValues; 10x ore regen via SeedsResource.Interval=7 on TIBR/GMINE
    status: completed
  - id: art
    content: Generate AGI sidebar icon, RSI Nexus production icon, faction-tinted RSI Nexus building sprites (white OpenAI / black Anthropic), and a custom 8-direction AGI body sprite as a PngSheet
    status: pending
  - id: wire_modyaml
    content: Register new misc.yaml, defaults.yaml override, sequences/structures.yaml in mod.yaml; insert hardtakeoff|rules/defaults.yaml immediately after ra|rules/defaults.yaml
    status: in_progress
  - id: validate
    content: make + check-yaml + launch-game smoke tests for all new behavior, including spy infiltration of Data Center / RSI / support-power buildings
    status: pending
isProject: false
---

# AGI Singularity Overhaul

Stock RA gameplay and stock conquest victory stay intact. The new endgame loop: race to build an **AGI** infantry unit. While at least one of your AGIs is alive, **everything you build is free and instant.** AGI is unarmed and fragile (10,000 HP, no weapon) — the moment it dies, your economy reverts to normal. Conquest still wins; AGI just lets you steamroll your opponent through pure production tempo.

## Mechanic flow

```mermaid
flowchart LR
  POWR[Power Plant] --> DCEN["Data Center<br/>renamed ATEK / STEK<br/>still provides 'techcenter'"]
  DCEN -->|owned >= 10| GATE{AGI gate}
  RSI[RSI Nexus<br/>requires 10 Data Centers<br/>faction-tinted] --> GATE
  BARR[Barracks<br/>tent / barr] --> GATE
  POWR -->|net power >= 0| GATE
  DCEN -->|owned >= 10| RSI
  GATE --> AGI[AGI infantry<br/>unarmed, BuildLimit:1<br/>provides 'agi-alive' while alive]
  AGI --> COST["Cost x 0<br/>(everything free)"]
  AGI --> TIME["Build time = 0<br/>(everything instant)"]
```

Single threshold `X = 10` Data Centers gates both RSI Nexus and AGI. The AGI prereq additionally requires the RSI Nexus, a barracks, and net-positive power.

## 1. Revert reskins on Iron Curtain / Atom Bomb / Silo, and add AGI lifecycle audio + text

Edit [mods/hardtakeoff/fluent/rules.ftl](mods/hardtakeoff/fluent/rules.ftl): delete the `actor-mslo`, `actor-iron`, `notification-abomb-*`, and `notification-iron-curtain-*` blocks so upstream `engine/mods/ra/fluent/rules.ftl` strings (Atom Bomb, Iron Curtain, Missile Silo, Invulnerability) win again. Keep all infantry overrides (`actor-dog`/`e1`/`e2`/`e3`/`e4`/`e6`/`spy`/`e7`/`medi`/`mech`/`einstein`/`thf`/`shok`/`zombie`/`ant`).

Edit [mods/hardtakeoff/audio/notifications.yaml](mods/hardtakeoff/audio/notifications.yaml): drop the `AbombAvailable`/`AbombReady`/`AbombPrepping`/`AbombLaunchDetected`/`AtomBomb*`/`IronCurtain*` mappings. Add three new entries for the AGI lifecycle audio:

```yaml
Speech:
    Notifications:
        AgiAvailable: agi-avail
        AgiTraining: agi-training
        AgiAchieved: agi-ready
```

All three `.wav` files already exist in `mods/hardtakeoff/audio/` (originally generated for the AGI-themed atom bomb reskin); they get repurposed. Delete only the now-unreferenced `agi-detected.wav`, `ea-temple-charging.wav`, and `ea-temple-ready.wav`.

Add three matching transient text strings in [mods/hardtakeoff/fluent/rules.ftl](mods/hardtakeoff/fluent/rules.ftl) so the chat-area system line scrolls alongside each speech cue:

```
notification-agi-available = RSI Nexus online.
notification-agi-training = Recursive self-improvement initiated.
notification-agi-achieved = Singularity achieved.
```

### Trigger plumbing

All three notifications fire **globally** (every player's EVA hears them, like the upstream `AbombPrepping` warning) so both sides know when the singularity is coming online. Two small new traits in [OpenRA.Mods.Example/HardTakeoff/](OpenRA.Mods.Example/HardTakeoff/):

- `PlaysGlobalSpeechOnAddedToWorld.cs` — implements `INotifyAddedToWorld`. On the RSI Nexus, fires the `AgiAvailable` notification on first appearance. On the AGI actor, fires the `AgiAchieved` notification when the unit emerges from the barracks. Each call also pushes the matching `notification-agi-*` text via `TextNotificationsManager.AddTransientLine` so the on-screen log gets the line. Configured by:
  ```yaml
  RSI:
      PlaysGlobalSpeechOnAddedToWorld:
          Notification: AgiAvailable
          TextNotification: notification-agi-available
  AGI:
      PlaysGlobalSpeechOnAddedToWorld:
          Notification: AgiAchieved
          TextNotification: notification-agi-achieved
  ```
- `PlaysGlobalSpeechOnProductionStarted.cs` — Player-level trait that polls each owned `ClassicProductionQueue.CurrentItems` once per tick and fires the configured speech + text notification globally the first time an item whose name is in `ActorTypes` appears. We can't use `INotifyOtherProduction` on the producer building because that fires when the unit spawns, not when training starts. Configured on `^BasePlayer`:
  ```yaml
  ^BasePlayer:
      PlaysGlobalSpeechOnProductionStarted:
          ActorTypes: agi
          Notification: AgiTraining
          TextNotification: notification-agi-training
  ```

## 2. Rename Tech Center to Data Center, simplify prereqs, set power draw

Extend [mods/hardtakeoff/rules/structures.yaml](mods/hardtakeoff/rules/structures.yaml):

```yaml
ATEK:
    Buildable:
        Prerequisites: anypower, ~structures.allies, ~techlevel.low
    Power:
        Amount: -100

STEK:
    Inherits@IDISABLE: ^DisableOnLowPower    # missing upstream; needed so unpowered STEK doesn't count toward AGI gate
    Buildable:
        Prerequisites: anypower, ~structures.soviet, ~techlevel.low
    Power:
        Amount: -100

APWR:
    Power:
        Amount: 300
```

ATEK and STEK keep their existing `ProvidesPrerequisite: techcenter` (defined in [engine/mods/ra/rules/structures.yaml](engine/mods/ra/rules/structures.yaml) lines 998-999 and 1744-1745), so Cruiser, Spy Plane, GPS, Atom Bomb, Iron Curtain, Chronosphere, Tanya all continue to work as in stock RA. Neither has `BuildLimit` upstream, so multiple may be built natively — no need to remove anything. ATEK already inherits `^DisableOnLowPower` upstream; STEK does not, so we add that inherit explicitly so the `RequireFunctional` filter on the data-center count trait (section 5) works symmetrically for both sides.

APWR's power output is bumped from +200 to +300 to slightly tame the late-game power-plant sprawl.

Update display-name + description Fluent overrides in [mods/hardtakeoff/fluent/rules.ftl](mods/hardtakeoff/fluent/rules.ftl), making the GPS asymmetry explicit:

```
actor-atek =
    .name = Data Center
    .description =
    OpenAI Data Center.
    Provides advanced technology.
      Special Ability: GPS Satellite

actor-stek =
    .name = Data Center
    .description =
    Anthropic Data Center.
    Provides advanced technology.
```

## 3. New building: RSI Nexus

Add to [mods/hardtakeoff/rules/structures.yaml](mods/hardtakeoff/rules/structures.yaml):

```yaml
RSI:
    Inherits: ^ScienceBuilding
    Inherits@IDISABLE: ^DisableOnLowPowerOrPowerDown
    Inherits@shape: ^2x2Shape
    Buildable:
        Queue: Building
        BuildPaletteOrder: 160
        Prerequisites: datacenter-count, ~techlevel.high
        BuildLimit: 1
        Description: actor-rsi.description
    Valued:
        Cost: 3000
    Tooltip:
        Name: actor-rsi.name
        GenericName: actor-rsi.generic-name
    Building:
        Footprint: xx xx
        Dimensions: 2,2
    Health:
        HP: 90000
    Armor:
        Type: Wood
    Power:
        Amount: -1000
    ProvidesPrerequisite@rsi:
        Prerequisite: rsi
    RenderSprites:
        Image: rsi
        FactionImages:
            allies: rsi-openai
            england: rsi-openai
            france: rsi-openai
            germany: rsi-openai
            soviet: rsi-anthropic
            russia: rsi-anthropic
            ukraine: rsi-anthropic
    WithBuildingBib:
    Targetable:
        TargetTypes: GroundActor, Structure, C4, DetonateAttack, SpyInfiltrate
    MapEditorData:
        Categories: Tech
```

Faction-tinted sprites use the same `FactionImages` mechanism RA itself uses for `MINV`/`MINP` (see [engine/mods/ra/rules/misc.yaml](engine/mods/ra/rules/misc.yaml)).

## 4. New infantry: AGI

Extend [mods/hardtakeoff/rules/infantry.yaml](mods/hardtakeoff/rules/infantry.yaml):

```yaml
AGI:
    Inherits: ^Soldier
    Buildable:
        Queue: Infantry
        BuildAtProductionType: Soldier
        BuildPaletteOrder: 200
        Prerequisites: ~barracks, rsi, datacenter-count, agi-power-positive
        BuildLimit: 1                # only one AGI alive at a time per player
        Description: actor-agi.description
    Valued:
        Cost: 5000
    Tooltip:
        Name: actor-agi.name
        GenericName: actor-agi.generic-name
    Health:
        HP: 10000
    RenderSprites:
        Image: agi                   # custom 8-direction PngSheet at bits/infantry/agi.png; see section 9
    ProvidesPrerequisite@agi-alive:
        Prerequisite: agi-alive
    PlaysGlobalSpeechOnAddedToWorld:
        Notification: AgiAchieved
        TextNotification: notification-agi-achieved
```

AGI is intentionally **unarmed and non-aggressive**: no `Armament` trait, no `^AutoTarget*` inherit, no `AttackFrontal`, no `AnnounceOnKill`. `^Soldier` itself adds no weapons (it only chains `^Infantry` + `UpdatesPlayerStatistics`); weapons are added per-actor on E1/E2/E3/etc. AGI just inherits movement and selectability and walks around peacefully.

The `Buildable.Prerequisites` list intentionally omits any `~techlevel.*` filter: the 10-Data-Centers + RSI + barracks + positive-power gates are already large, and tying AGI to `~techlevel.unrestricted` would silently hide it on every default-lobby map (where techlevel defaults to "No Superweapons" / `high`).

`ProvidesPrerequisite@agi-alive` is the linchpin of the singularity mechanic: while at least one AGI exists, its owner holds the `agi-alive` prerequisite token. The `ProductionCostMultiplier` and `ProductionTimeMultiplier` traits in section 7 watch for this prereq and slam cost/time to zero. The token auto-revokes the moment the AGI dies (built into engine `ProvidesPrerequisite`).

`BuildLimit: 1` enforces "only one AGI alive at a time" — the engine treats `BuildLimit` as alive-count, not lifetime-count. If AGI dies the player can train another (and during the brief window between death and re-train, their economy is back to normal).

## 5. World rules: resources, regen, prerequisite-count traits

Extend [mods/hardtakeoff/rules/world.yaml](mods/hardtakeoff/rules/world.yaml):

```yaml
^BasePlayer:
    PlayerResources:
        ResourceValues:
            Ore: 250
            Gems: 500
    GrantPrerequisiteOnActorCount@DATACENTER_GATE:
        Prerequisite: datacenter-count
        ActorTypes: atek, stek
        Minimum: 10           # X
        RequireFunctional: true
    GrantPrerequisiteOnPositivePower@AGI_POWER:
        Prerequisite: agi-power-positive
```

For ore regen, add a new file [mods/hardtakeoff/rules/misc.yaml](mods/hardtakeoff/rules/misc.yaml) and register it in `mod.yaml`:

```yaml
TIBR:
    SeedsResource:
        Interval: 7
GMINE:
    SeedsResource:
        Interval: 7
```

Stock interval is 75 (see [engine/OpenRA.Mods.Common/Traits/SeedsResource.cs](engine/OpenRA.Mods.Common/Traits/SeedsResource.cs) line 20); 7 is ~10x faster.

## 6. Custom C# traits in `OpenRA.Mods.Example`

Four new files under [OpenRA.Mods.Example/HardTakeoff/](OpenRA.Mods.Example/HardTakeoff/):

- `GrantPrerequisiteOnActorCount.cs` — Player-level trait. Implements `ITechTreePrerequisite` + `ITick`. Each tick, counts world actors owned by `self.Owner` whose type is in `ActorTypes` and (if `RequireFunctional`) lacking the `disabled` condition; grants `Prerequisite` token when count >= `Minimum`. Calls `TechTree.ActorChanged(self)` when crossing the threshold so the production sidebar refreshes. Pattern mirrors [engine/OpenRA.Mods.Common/Traits/Player/ProvidesPrerequisite.cs](engine/OpenRA.Mods.Common/Traits/Player/ProvidesPrerequisite.cs).
- `GrantPrerequisiteOnPositivePower.cs` — Player-level trait. Reads `PowerManager.PowerState`; grants `Prerequisite` only when state is `Normal` (not `Low` / `Critical`). Same `ITechTreePrerequisite` plumbing.
- `PlaysGlobalSpeechOnAddedToWorld.cs` — actor-level trait. Implements `INotifyAddedToWorld`; in `AddedToWorld`, iterates `self.World.Players` and calls `Game.Sound.PlayNotification` with the configured `Notification` name on each non-spectator player using their faction, then `TextNotificationsManager.AddTransientLine` with the `TextNotification` Fluent key. Drives the `AgiAvailable` (on RSI) and `AgiAchieved` (on AGI) cues.
- `PlaysGlobalSpeechOnProductionStarted.cs` — Player-level trait. Each tick, polls `self.Owner.PlayerActor.TraitsImplementing<ClassicProductionQueue>()` and inspects each queue's `CurrentItems()`. Tracks which actor types it has already announced this game; when a new item whose name is in `ActorTypes` first appears, fires the configured `Notification` speech globally and adds the matching `TextNotification` line. Polling avoids needing an internal engine event subscription.

The previous "victory cinematic" surface (`AgiVictoryConditions.cs`, `AgiVictoryTrigger.cs`, `AgiAchievedLogic.cs`, `chrome/agi-achieved.yaml`, `bits/ui/agi-achieved.png`) is **dropped** — conquest victory is restored, no fullscreen takeover, no end-of-match override. The originally-planned `ConditionalSupportPowerChargeMultiplier.cs` is **also dropped**: support-power cooldowns are intentionally outside the singularity scope to keep custom-trait risk low.

## 7. Singularity multipliers — collapse cost and build time

The heart of the mechanic. Activates when the owner holds the `agi-alive` prerequisite (granted by AGI's `ProvidesPrerequisite@agi-alive`) and reverts the moment that AGI dies.

Stock engine traits, no custom code. Add to every broad buildable base template in a new file [mods/hardtakeoff/rules/defaults.yaml](mods/hardtakeoff/rules/defaults.yaml). The exact set of templates is verified at execution time by reading `engine/mods/ra/rules/defaults.yaml`, but the expected list is:

```yaml
^Building:
    ProductionCostMultiplier@AGI:
        Multiplier: 0
        Prerequisites: agi-alive
    ProductionTimeMultiplier@AGI:
        Multiplier: 0
        Prerequisites: agi-alive

^Soldier:
    ProductionCostMultiplier@AGI:
        Multiplier: 0
        Prerequisites: agi-alive
    ProductionTimeMultiplier@AGI:
        Multiplier: 0
        Prerequisites: agi-alive

# Same pair repeated for: ^Tank, ^Vehicle, ^Plane, ^Helicopter, ^Ship, ^Wall.
# (Walls included on purpose: AGI-spammed wall lines are a desired flavor of the singularity.)
```

The `ProductionCostMultiplier` and `ProductionTimeMultiplier` engine traits ([engine/OpenRA.Mods.Common/Traits/Multipliers/](engine/OpenRA.Mods.Common/Traits/Multipliers/)) check the owning player's `TechTree.HasPrerequisites(...)` at queue-add time; when `agi-alive` is granted, every queued item gets cost x 0 and time x 0. Build time formula in [engine/OpenRA.Mods.Common/Traits/Player/ProductionQueue.cs](engine/OpenRA.Mods.Common/Traits/Player/ProductionQueue.cs) line 526-540 falls back to cost when `BuildDuration == -1` (the default), so cost = 0 already implies time = 0; the explicit `ProductionTimeMultiplier@AGI` is belt-and-suspenders for any actor that sets a non-default `BuildDuration`.

Support-power cooldowns are **out of scope** — they retain their stock charge intervals even while AGI is alive. Cost and time alone produce a runaway tempo advantage that's already overwhelming.

## 8. mod.yaml registration changes

Edit [mods/hardtakeoff/mod.yaml](mods/hardtakeoff/mod.yaml) `Rules:` list:

```yaml
Rules:
    ...
    ra|rules/misc.yaml
    hardtakeoff|rules/misc.yaml          # new (ore regen)
    ra|rules/world.yaml
    hardtakeoff|rules/world.yaml         # already present, extend it
    ra|rules/defaults.yaml
    hardtakeoff|rules/defaults.yaml      # new (singularity cost/time multipliers on base templates)
    ...
    ra|rules/structures.yaml
    ra|rules/infantry.yaml
    ...
    hardtakeoff|rules/structures.yaml    # already present, extend it
    hardtakeoff|rules/infantry.yaml      # already present, extend it
```

Also add `hardtakeoff|sequences/structures.yaml` to `Sequences:`. No new ChromeLayout entry needed (no cinematic widget any more).

## 9. Art generation (image-gen step)

Five assets to generate. The AGI body sprite is the largest sub-task and the highest art-quality risk.

- `mods/hardtakeoff/bits/icons/agi.png` — production icon (64x48 RA sidebar size). Brief: angelic figure, soft halo, gold + white palette.
- `mods/hardtakeoff/bits/icons/rsi.png` — production icon for RSI Nexus (single shared icon, not faction-tinted; faction tinting only applies to the in-world building sprite).
- `mods/hardtakeoff/bits/structures/rsi-openai.png` — building sprite sheet, very tall sleek white tower in RA isometric perspective; 2x2 footprint with extra height. Includes `idle` and `make` (build-up) sequences.
- `mods/hardtakeoff/bits/structures/rsi-anthropic.png` — same silhouette, sleek black.
- `mods/hardtakeoff/bits/infantry/agi.png` — **custom 8-direction infantry body sprite as a PngSheet**. Mod's `mod.yaml` already lists `PngSheet` in `SpriteFormats`, so we don't need SHP packing. Required sub-sequences:
  - `stand` — 1+ frames per facing, 8 facings (idle pose)
  - `walk` — ~6 frames per facing, 8 facings (walk cycle)
  - `die-1` through `die-5` — death animations (can reuse a single direction for simplicity)
  
  Style brief: same angelic figure as the icon, walking serenely. Pre-fall-Lucifer aesthetic — luminous, calm, slightly unsettling. This is the largest art deliverable; expect multiple iterations to get consistent character across rotations.

Add corresponding sequence entries:

- New file [mods/hardtakeoff/sequences/structures.yaml](mods/hardtakeoff/sequences/structures.yaml) with `rsi-openai` / `rsi-anthropic` `idle` and `make` sequences pointing at the building PNGs. Register it in `mod.yaml`'s `Sequences:` list.
- Extend [mods/hardtakeoff/sequences/infantry.yaml](mods/hardtakeoff/sequences/infantry.yaml) with an `agi:` block: `icon` pointing at `bits/icons/agi.png`, plus `stand` / `walk` / `die-N` sequences pointing into `bits/infantry/agi.png`.

Add fluent strings (descriptions reflect the actual mechanic — singularity, no support-power line):

```
actor-rsi =
    .name = RSI Nexus
    .generic-name = Research Center
    .description =
    Houses recursive self-improvement research.
    Required to train AGI.

actor-agi =
    .name = AGI
    .generic-name = Researcher
    .description =
    While alive, all production for the owning player
    is free and instant.
    Unarmed.
```

## 10. Validation

- `make` from repo root — confirms C# compiles.
- `./utility.sh --check-yaml` — catches Fluent + YAML errors (especially the `AllowUnusedFluentMessagesInExternalPackages: false` constraint).
- `./launch-game.sh` — start a skirmish, verify:
  1. Atom Bomb + Iron Curtain show original RA names and play original audio.
  2. Tech Center is renamed Data Center, builds with just a power plant, can be built multiple times. ATEK description mentions GPS Satellite, STEK does not.
  3. RSI Nexus only enables once 10 functional (powered) Data Centers exist; sprite changes between OpenAI / Anthropic sides. Cutting power to one Data Center to drop the count below 10 disables RSI in the sidebar; restoring power re-enables it.
  4. AGI only enables with barracks + RSI + 10 Data Centers + positive power. Going into low-power state disables AGI; restoring positive power re-enables it. AGI is buildable on default lobby tech levels (no `~techlevel.unrestricted` gate).
  5. Destroying the enemy still wins the game (stock conquest victory intact).
  6. Producing AGI plays "AGI achieved" notification globally and *while AGI is alive*, queueing any building / unit / wall shows cost 0 in the sidebar and completes in ~1 tick. The opponent (without AGI) keeps paying normal cost and waiting normal time.
  7. Killing AGI immediately reverts cost and build time back to normal for that player. Items already in queue keep the locked-at-queue-time numbers (queue captures cost on add).
  8. Ore values (10x) and ore regrowth (10x) feel right.
  9. Spy infiltration still works correctly: spy entering ATEK / STEK / MSLO / IRON / PDOX / AFLD triggers stock RA effects (cash steal, support-power reset, etc.) — none of our overrides should regress this.
  10. Notification text lines ("RSI Nexus online.", "Recursive self-improvement initiated.", "Singularity achieved.") appear in the chat ticker alongside the speech audio.

## Constants in one place (for easy iteration)

- `X` (Data Centers required to unlock RSI Nexus and AGI): **10**
- Data Center power draw (ATEK + STEK): **-100** (was -200 / -100 in stock RA)
- Advanced Power Plant output (APWR): **+300** (was +200 in stock RA)
- RSI Nexus power draw: **-1000**
- AGI cost: 5000
- AGI HP: 10000
- AGI armament: none (unarmed, non-combatant)
- AGI BuildLimit: 1 (one alive at a time per player)
- Singularity cost multiplier (while AGI alive): **0%** (free)
- Singularity build-time multiplier (while AGI alive): **0%** (instant; ProductionCostMultiplier:0 already collapses time, so this is belt-and-suspenders)
- Singularity support-power cooldowns: **unchanged** (out of scope; stock charge intervals retained even under AGI)
- Ore value: 250 (10x)
- Gems value: 500 (10x)
- Ore regen interval: 7 ticks (10x faster than 75)

### Endgame power-plant calculation

AGI-track draw alone:

- 10 Data Centers x -100 = **-1000**
- 1 RSI Nexus = **-1000**
- Subtotal: **-2000**

To net positive on the AGI track only:

- **7 Advanced Power Plants** (-2000 / +300 = 6.67), or
- **20 Power Plants** (-2000 / +100), or any mix.

Plus a typical late-game base (rough estimate, varies a lot by playstyle):

- 1 PROC (-30), 2 SILO (-20), 1 BARR/TENT (-20), 1 WEAP (-30), 1 HPAD (-10), 1 AFLD (-20), 1 SYRD (-20), 1 DOME (-40), ~5 mixed defenses (~-200), 1 IRON or PDOX (-200), 1 MSLO (-150) ~= **-740**

Combined draw with AGI track ~= **-2740**. To net positive:

- **10 APWR** alone (-2740 / +300 = 9.13), or
- **28 POWR** alone, or
- e.g. **5 APWR + 13 POWR** (1500 + 1300 = 2800).

Substantially less absurd than the prior numbers (~38 APWR), but still pushes you to dedicate a meaningful chunk of base footprint to power infrastructure.