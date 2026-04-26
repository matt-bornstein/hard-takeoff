# Red Alert Conversion Checklist

This checklist inventories the Red Alert mod surface area in `engine/mods/ra` for a full conversion-style mod that preserves RA gameplay but changes names, art, UI, audio, and maps. The intended workflow is to keep internal actor ids stable at first, then assign each item a new display name, sprite/icon, voice/audio treatment, and any map/UI follow-up.

## Primary Source Files

- [ ] `engine/mods/ra/mod.yaml` - authoritative manifest for packages, rules, sequences, weapons, chrome, audio, maps, and formats.
- [ ] `engine/mods/ra/rules/world.yaml` - factions, starting units, world/lobby rules, prerequisites.
- [ ] `engine/mods/ra/rules/player.yaml` - production queues, tech levels, lobby checkboxes, player notifications.
- [ ] `engine/mods/ra/rules/defaults.yaml` - shared actor templates and common tooltip/name defaults.
- [ ] `engine/mods/ra/rules/structures.yaml` - buildings, defenses, support powers, walls.
- [ ] `engine/mods/ra/rules/infantry.yaml` - infantry, civilians, special infantry, ants.
- [ ] `engine/mods/ra/rules/vehicles.yaml` - land vehicles and harvesters.
- [ ] `engine/mods/ra/rules/aircraft.yaml` - planes and helicopters.
- [ ] `engine/mods/ra/rules/ships.yaml` - naval actors.
- [ ] `engine/mods/ra/rules/fakes.yaml` - Allied fake structures.
- [ ] `engine/mods/ra/rules/husks.yaml` - wrecks/husks.
- [ ] `engine/mods/ra/rules/civilian.yaml` - civilian buildings, tech structures, bridges.
- [ ] `engine/mods/ra/rules/decoration.yaml` - trees, rocks, props, ice, tank traps.
- [ ] `engine/mods/ra/rules/misc.yaml` - mines, crates, proxies, cameras, beacons, spawns, flags.
- [ ] `engine/mods/ra/fluent/rules.ftl` - most faction, actor, rule, and notification strings.
- [ ] `engine/mods/ra/fluent/ra.ftl` - mod title, window title, load screen strings.
- [ ] `engine/mods/ra/fluent/chrome.ftl` - UI/chrome labels and tooltips.
- [ ] `engine/mods/ra/fluent/hotkeys.ftl` - hotkey descriptions.
- [ ] `engine/mods/ra/audio/voices.yaml` - voice set ids and audio stems.
- [ ] `engine/mods/ra/audio/notifications.yaml` - EVA/speech and UI notification cues.
- [ ] `engine/mods/ra/audio/music.yaml` - music track ids.
- [ ] `engine/mods/ra/chrome.yaml` - UI image collections, sidebars, icons, command buttons.
- [ ] `engine/mods/ra/metrics.yaml` - faction suffixes, UI sounds, colors, chrome metrics.
- [ ] `engine/mods/ra/missions.yaml` - mission browser grouping and campaign map ids.

## Manifest-Level Conversion Items

- [ ] Preserve original RA content package requirements unless the later plan changes this: `allies.mix`, `conquer.mix`, `interior.mix`, `lores.mix`, `hires.mix`, `local.mix`, `russian.mix`, `snow.mix`, `sounds.mix`, `speech.mix`, `temperat.mix`, `expand`, `expand/expand2.mix`, `expand/lores1.mix`, `expand/hires1.mix`, `cnc/desert.mix`, optional `movies`, optional `scores.mix`, optional `general.mix`.
- [ ] Keep RA runtime assemblies unless new mechanics are introduced: `OpenRA.Mods.Common.dll`, `OpenRA.Mods.Cnc.dll`.
- [ ] Audit RA package override roots before custom asset layering: `ra|bits`, `ra|bits/desert`, `ra|uibits`, `ra|scripts`.
- [ ] Recreate or override load screen assets: `ra|uibits/loadscreen.png`, `loadscreen-2x.png`, `loadscreen-3x.png`.
- [ ] Keep formats compatible unless replacing the asset pipeline: `SoundFormats: Aud, Wav`, `SpriteFormats: ShpD2, ShpTD, TmpRA, TmpTD, ShpTS`, `SpriteSequenceFormat: ClassicTilesetSpecificSpriteSequence`.

## Factions

Source: `engine/mods/ra/rules/world.yaml`; display strings: `engine/mods/ra/fluent/rules.ftl`.

- [ ] `allies` - side header: Allies. Needs new side/group name.
- [ ] `england` - England; special identity: British Spy, Mobile Gap Generator.
- [ ] `france` - France; special identity: fake structures, Phase Transport.
- [ ] `germany` - Germany; special identity: advanced Chronoshift, Chrono Tank.
- [ ] `soviet` - side header: Soviet. Needs new side/group name.
- [ ] `russia` - Russia; special identity: Tesla Tank, Shock Trooper.
- [ ] `ukraine` - Ukraine; special identity: Parabombs, Demolition Truck.
- [ ] `Random` - Any / random country.
- [ ] `RandomAllies` - random Allied country.
- [ ] `RandomSoviet` - random Soviet country.

## Support Powers

Source: mostly `engine/mods/ra/rules/structures.yaml`, with proxy actors in `engine/mods/ra/rules/misc.yaml`; strings in `engine/mods/ra/fluent/rules.ftl`.

- [ ] `MSLO` - Atom Bomb / Missile Silo.
- [ ] `IRON` - Invulnerability / Iron Curtain.
- [ ] `PDOX` - Chronoshift and Advanced Chronoshift / Chronosphere.
- [ ] `ATEK` - GPS Satellite / Allied Tech Center.
- [ ] `AFLD` - Spy Plane, Paratroopers, Parabombs / Airfield.
- [ ] `powerproxy.parabombs` - Parabombs single-use proxy.
- [ ] `powerproxy.sonarpulse` - Sonar Pulse proxy.
- [ ] `powerproxy.paratroopers` - Paratroopers proxy.
- [ ] Related notification strings: A-bomb preparing/ready/launched, Chronosphere charging/ready, Iron Curtain charging/ready, Spy Plane, Paratroopers, Parabombs.

## Structures and Defenses

Source: `engine/mods/ra/rules/structures.yaml`; sequences: `engine/mods/ra/sequences/structures.yaml`; strings: `engine/mods/ra/fluent/rules.ftl`.

- [ ] `MSLO` - Missile Silo.
- [ ] `GAP` - Gap Generator.
- [ ] `SPEN` - Sub Pen.
- [ ] `SYRD` - Naval Yard.
- [ ] `IRON` - Iron Curtain.
- [ ] `PDOX` - Chronosphere.
- [ ] `TSLA` - Tesla Coil.
- [ ] `AGUN` - AA Gun.
- [ ] `DOME` - Radar Dome.
- [ ] `PBOX` - Pillbox.
- [ ] `HBOX` - Camo Pillbox.
- [ ] `GUN` - Turret.
- [ ] `FTUR` - Flame Tower.
- [ ] `SAM` - SAM Site.
- [ ] `ATEK` - Allied Tech Center.
- [ ] `WEAP` - War Factory.
- [ ] `FACT` - Construction Yard.
- [ ] `PROC` - Ore Refinery.
- [ ] `SILO` - Silo.
- [ ] `HPAD` - Helipad.
- [ ] `AFLD` - Airfield.
- [ ] `POWR` - Power Plant.
- [ ] `APWR` - Advanced Power Plant.
- [ ] `STEK` - Soviet Tech Center.
- [ ] `BARR` - Soviet Barracks.
- [ ] `KENN` - Kennel.
- [ ] `TENT` - Allied Barracks.
- [ ] `FIX` - Service Depot.
- [ ] `SBAG` - Sandbag Wall.
- [ ] `FENC` - Wire Fence.
- [ ] `BRIK` - Concrete Wall.
- [ ] `CYCL` - Chain-Link Barrier.
- [ ] `BARB` - Barbed-Wire Fence.
- [ ] `WOOD` - Wooden Fence.
- [ ] `BARRACKS` - generic infantry production/editor actor.
- [ ] `TECHCENTER` - generic tech center/editor actor.
- [ ] `ANYPOWER` - generic power generation/editor actor.

## Infantry and Creatures

Source: `engine/mods/ra/rules/infantry.yaml`; sequences: `engine/mods/ra/sequences/infantry.yaml`; strings: `engine/mods/ra/fluent/rules.ftl`.

- [ ] `DOG` - Attack Dog.
- [ ] `E1` - Rifle Infantry.
- [ ] `E1R1` - Rifle Infantry veteran/rank variant.
- [ ] `E2` - Grenadier.
- [ ] `E3` - Rocket Soldier.
- [ ] `E3R1` - Rocket Soldier veteran/rank variant.
- [ ] `E4` - Flame Infantry.
- [ ] `E6` - Engineer.
- [ ] `SPY` - Spy / British Spy variant.
- [ ] `E7` - Tanya.
- [ ] `MEDI` - Medic.
- [ ] `MECH` - Mechanic.
- [ ] `EINSTEIN` - Prof. Einstein.
- [ ] `DELPHI` - Agent Delphi.
- [ ] `CHAN` - Scientist.
- [ ] `GNRL` - General.
- [ ] `THF` - Thief.
- [ ] `SHOK` - Shock Trooper.
- [ ] `Zombie` - Zombie.
- [ ] `Ant` - Giant Ant.
- [ ] `FireAnt` - Fire Ant.
- [ ] `ScoutAnt` - Scout Ant.
- [ ] `WarriorAnt` - Warrior Ant.

## Vehicles

Source: `engine/mods/ra/rules/vehicles.yaml`; sequences: `engine/mods/ra/sequences/vehicles.yaml`; strings: `engine/mods/ra/fluent/rules.ftl`.

- [ ] `V2RL` - V2 Rocket Launcher.
- [ ] `1TNK` - Light Tank.
- [ ] `2TNK` - Medium Tank.
- [ ] `3TNK` - Heavy Tank.
- [ ] `4TNK` - Mammoth Tank.
- [ ] `ARTY` - Artillery.
- [ ] `HARV` - Ore Truck.
- [ ] `MCV` - Mobile Construction Vehicle.
- [ ] `JEEP` - Ranger.
- [ ] `APC` - Armored Personnel Carrier.
- [ ] `MNLY` - Minelayer.
- [ ] `TRUK` - Supply Truck.
- [ ] `MGG` - Mobile Gap Generator.
- [ ] `MRJ` - Mobile Radar Jammer.
- [ ] `TTNK` - Tesla Tank.
- [ ] `FTRK` - Mobile Flak.
- [ ] `DTRK` - Demolition Truck.
- [ ] `CTNK` - Chrono Tank.
- [ ] `QTNK` - MAD Tank.
- [ ] `STNK` - Phase Transport.

## Aircraft

Source: `engine/mods/ra/rules/aircraft.yaml`; sequences: `engine/mods/ra/sequences/aircraft.yaml`; strings: `engine/mods/ra/fluent/rules.ftl`.

- [ ] `BADR` - Badger.
- [ ] `MIG` - MiG Attack Plane.
- [ ] `YAK` - Yak Attack Plane.
- [ ] `TRAN` - Chinook.
- [ ] `HELI` - Longbow.
- [ ] `HIND` - Hind.
- [ ] `U2` - Spy Plane.
- [ ] `MH60` - Black Hawk.

## Ships

Source: `engine/mods/ra/rules/ships.yaml`; sequences: `engine/mods/ra/sequences/ships.yaml`; strings: `engine/mods/ra/fluent/rules.ftl`.

- [ ] `SS` - Submarine.
- [ ] `MSUB` - Missile Submarine.
- [ ] `DD` - Destroyer.
- [ ] `CA` - Cruiser.
- [ ] `LST` - Transport.
- [ ] `PT` - Gunboat.

## Fake Structures

Source: `engine/mods/ra/rules/fakes.yaml`; strings: `engine/mods/ra/fluent/rules.ftl`.

- [ ] `FPWR` - fake Power Plant.
- [ ] `TENF` - fake Allied Barracks.
- [ ] `SYRF` - fake Naval Yard.
- [ ] `SPEF` - fake Sub Pen.
- [ ] `WEAF` - fake War Factory.
- [ ] `DOMF` - fake Radar Dome.
- [ ] `FIXF` - fake Service Depot.
- [ ] `FAPW` - fake Advanced Power Plant.
- [ ] `ATEF` - fake Allied Tech Center.
- [ ] `PDOF` - fake Chronosphere.
- [ ] `MSLF` - fake Missile Silo.
- [ ] `FACF` - fake Construction Yard.

## Civilian, Tech, Decoration, Husk, and Misc Actors

These are high-volume conversion surfaces. Keep gameplay ids stable unless the conversion intentionally drops RA map compatibility.

- [ ] `engine/mods/ra/rules/civilian.yaml` - civilian buildings, bridges, hospitals, oil derricks, communications centers, mission structures, village objects, and map props.
- [ ] `engine/mods/ra/rules/decoration.yaml` - trees `T01`-`T17`, tree clusters `TC01`-`TC05`, boxes `BOXES01`-`BOXES09`, ice `ICE01`-`ICE05`, rocks `ROCK1`-`ROCK7`, utility poles, and tank traps.
- [ ] `engine/mods/ra/rules/husks.yaml` - vehicle/aircraft/building wreck actors such as tank husks, harvester husks, helicopter husks, tree husks, and destroyed overlays.
- [ ] `engine/mods/ra/rules/misc.yaml` - mines `MINV`/`MINP`, crates, cameras, sonar/flare actors, ant queen/larva actors, beacons, multiplayer spawn, waypoints, color picker actor, CTF flag, and support power proxies.

## Weapons

Sources are loaded from `engine/mods/ra/mod.yaml` under `Weapons`.

- [ ] `engine/mods/ra/weapons/explosions.yaml` - `^Explosion`, `CrateNapalm`, `CrateExplosion`, `UnitExplode`, `UnitExplodePlane`, `UnitExplodeHeli`, `VisualExplode`, `UnitExplodeShip`, `UnitExplodeSubmarine`, `UnitExplodeSmall`, `ArtilleryExplode`, `V2Explode`, `BuildingExplode`, `SmallBuildingExplode`, `CivPanicExplosion`, `BarrelExplode`, `BarrelCluster`, `ATMine`, `APMine`, `OreExplosion`, `CrateNuke`, `MiniNuke`.
- [ ] `engine/mods/ra/weapons/ballistics.yaml` - `^Cannon`, `25mm`, `90mm`, `105mm`, `120mm`, `TurretGun`, `^Artillery`, `155mm`, `8Inch`, `2Inch`, `Grenade`, `DepthCharge`.
- [ ] `engine/mods/ra/weapons/missiles.yaml` - `^AntiGroundMissile`, `^AntiAirMissile`, `Maverick`, `Dragon`, `HellfireAG`, `HellfireAA`, `MammothTusk`, `Nike`, `RedEye`, `Stinger`, `StingerAA`, `APTusk`, `APTusk.stnk`, `TorpTube`, `^SubMissileDefault`, `SubMissile`, `SubMissileAA`, `SCUD`.
- [ ] `engine/mods/ra/weapons/other.yaml` - `^FireWeapon`, `FireballLauncher`, `Flamer`, `Napalm`, `^TeslaWeapon`, `TeslaZap`, `PortaTesla`, `TTankZap`, `DogJaw`, `Heal`, `Repair`, `Demolish`, `Claw`, `Mandible`, `MandibleHeavy`, `AntFireball`, `DemoTruckTargeting`, `MADTankThump`, `MADTankDetonate`.
- [ ] `engine/mods/ra/weapons/smallcaliber.yaml` - `^AACannon`, `ZSU-23`, `FLAK-23-AA`, `FLAK-23-AG`, `^HeavyMG`, `^LightMG`, `Vulcan`, `ChainGun`, `ChainGun.Yak`, `Pistol`, `M1Carbine`, `M60mg`, `^SnipeWeapon`, `SilencedPPK`, `Colt45`.
- [ ] `engine/mods/ra/weapons/superweapons.yaml` - `ParaBomb`, `Atomic`.
- [ ] Per-map weapon overlays - audit every map-specific `weapons.yaml` listed in the Maps section before converting campaign or scenario content.

## UI, Chrome, Hotkeys, and Text

- [ ] `engine/mods/ra/fluent/ra.ftl` - `mod-title`, `mod-windowtitle`, `loadscreen-loading`.
- [ ] `engine/mods/ra/fluent/rules.ftl` - tech level labels, lobby checkbox labels/descriptions, gameplay notifications, resource names, faction names/descriptions, actor names/descriptions, support power names/descriptions, civilian/decoration names.
- [ ] `engine/mods/ra/fluent/chrome.ftl` - command bar labels/tooltips, observer widgets, game save loading screen, stats headers, UI labels.
- [ ] `engine/mods/ra/fluent/hotkeys.ftl` - hotkey descriptions for production tabs, commands, support powers, repair/sell/power down, etc.
- [ ] `engine/mods/ra/fluent/lua.ftl` - on-disk Lua/campaign strings; audit when converting scripted missions.
- [ ] `engine/mods/ra/fluent/campaign.ftl` - on-disk campaign strings; audit when converting campaign UI.
- [ ] `engine/mods/ra/chrome.yaml` - sidebars, buttons, command icons, production icons, power icons, order icons, stance icons, cash icons, observer UI, dialogs, load screen templates.
- [ ] `engine/mods/ra/chrome/ingame-observer.yaml` - RA observer layout.
- [ ] `engine/mods/ra/chrome/ingame-player.yaml` - RA player sidebar/layout.
- [ ] `engine/mods/ra/chrome/gamesave-loading.yaml` - RA save loading screen.
- [ ] `engine/mods/ra/hotkeys.yaml` - RA-specific hotkeys.
- [ ] `engine/mods/ra/metrics.yaml` - faction suffixes, UI sound hooks, colors, and chrome metrics.
- [ ] `engine/mods/ra/cursors.yaml` - cursor names and sprite files: default/select/move/attack/harvest/enter/c4/guard/capture/heal/ability/deploy/wrench/nuke/chrono/sell/repair/scroll/attackmove/minimap variants.
- [ ] Tilesets: `engine/mods/ra/tilesets/snow.yaml` (`SNOW`), `interior.yaml` (`INTERIOR`), `temperat.yaml` (`TEMPERAT`), `desert.yaml` (`DESERT`).

## Audio Cues

- [ ] `engine/mods/ra/audio/voices.yaml` - `GenericVoice`, `VehicleVoice`, `EngineerVoice`, `MedicVoice`, `MechanicVoice`, `TanyaVoice`, `DogVoice`, `SpyVoice`, `ThiefVoice`, `CivilianMaleVoice`, `CivilianFemaleVoice`, `EinsteinVoice`, `ShokVoice`, `AntVoice`, `StavrosVoice`.
- [ ] Voice variants to preserve or replace: `allies`, `england`, `france`, `germany`, `soviet`, `russia`, `ukraine`, plus special/civilian variants embedded in each voice set.
- [ ] `engine/mods/ra/audio/notifications.yaml` speech notifications - includes A-bomb, Chronosphere, Iron Curtain, construction, low power, insufficient funds, unit/building ready/lost, base attack, mission success/failure, campaign lines, and other EVA-style cues.
- [ ] `engine/mods/ra/audio/notifications.yaml` sound notifications - `RadarUp`, `RadarDown`, `CashTickUp`, `CashTickDown`, `LevelUp`, `DisablePower`, `EnablePower`, `ChatLine`, `PlayerJoined`, `LobbyOptionChanged`, `PlayerLeft`, `ClickSound`, `ClickDisabledSound`, `Beacon`, `AlertBuzzer`, `AlertBleep`, `AngryBleep`, `BaseSetup`.
- [ ] `engine/mods/ra/audio/music.yaml` base tracks - `await_r`, `bigf226m`, `crus226m`, `dense_r`, `fac1226m`, `fac2226m`, `fogger1a`, `hell226m`, `intro`, `map`, `mud1a`, `radio2`, `credits`, `rollout`, `run1226m`, `score`, `smsh226m`, `snake`, `terminat`, `tren226m`, `twin`, `vector1a`, `work226m`.
- [ ] `engine/mods/ra/audio/music.yaml` Counterstrike tracks - `araziod`, `backstab`, `chaos2`, `shut_it`, `2nd_hand`, `twinmix1`, `under3`, `vr2`.
- [ ] `engine/mods/ra/audio/music.yaml` Aftermath tracks - `await`, `bog`, `float_v2`, `gloom`, `grndwire`, `rpt`, `search`, `traction`, `wastelnd`.
- [ ] Per-map audio overlays - audit every map-specific `notifications.yaml`, `voices.yaml`, and `music.yaml` listed in the Maps section.

## Maps

Manifest map roots:

- [ ] System maps: `ra|maps`.
- [ ] User maps: `~^SupportDir|maps/ra/release-20250330`.
- [ ] Mission browser grouping: `engine/mods/ra/missions.yaml`.

Packaged skirmish `.oramap` maps:

- [ ] `engine/mods/ra/maps/Siberian-Pass.oramap`
- [ ] `engine/mods/ra/maps/a-path-beyond.oramap`
- [ ] `engine/mods/ra/maps/agenda.oramap`
- [ ] `engine/mods/ra/maps/altercation.oramap`
- [ ] `engine/mods/ra/maps/archipelago.oramap`
- [ ] `engine/mods/ra/maps/ardennes.oramap`
- [ ] `engine/mods/ra/maps/ascent.oramap`
- [ ] `engine/mods/ra/maps/asymmetric-battle.oramap`
- [ ] `engine/mods/ra/maps/behind-the-veil.oramap`
- [ ] `engine/mods/ra/maps/blitz.oramap`
- [ ] `engine/mods/ra/maps/bombardment-islands.oramap`
- [ ] `engine/mods/ra/maps/chaos-canyon.oramap`
- [ ] `engine/mods/ra/maps/climax-rev15.oramap`
- [ ] `engine/mods/ra/maps/collaboration.oramap`
- [ ] `engine/mods/ra/maps/countercross.oramap`
- [ ] `engine/mods/ra/maps/crossfire.oramap`
- [ ] `engine/mods/ra/maps/discovery.oramap`
- [ ] `engine/mods/ra/maps/doubles.oramap`
- [ ] `engine/mods/ra/maps/doublestep.oramap`
- [ ] `engine/mods/ra/maps/doughnut.oramap`
- [ ] `engine/mods/ra/maps/dual-cold-front.oramap`
- [ ] `engine/mods/ra/maps/dusttown-battle.oramap`
- [ ] `engine/mods/ra/maps/ensio-kaivo.oramap`
- [ ] `engine/mods/ra/maps/europe.oramap`
- [ ] `engine/mods/ra/maps/forgotten-plains.oramap`
- [ ] `engine/mods/ra/maps/fortified.oramap`
- [ ] `engine/mods/ra/maps/forward-progress.oramap`
- [ ] `engine/mods/ra/maps/great-sahara-2.oramap`
- [ ] `engine/mods/ra/maps/green-belt.oramap`
- [ ] `engine/mods/ra/maps/hypothermia.oramap`
- [ ] `engine/mods/ra/maps/imminent-destruction.oramap`
- [ ] `engine/mods/ra/maps/jungle-law.oramap`
- [ ] `engine/mods/ra/maps/keep-off-the-grass-2.oramap`
- [ ] `engine/mods/ra/maps/mad-science.oramap`
- [ ] `engine/mods/ra/maps/maelstrom.oramap`
- [ ] `engine/mods/ra/maps/marigold-town.oramap`
- [ ] `engine/mods/ra/maps/mass-confliction.oramap`
- [ ] `engine/mods/ra/maps/minor-pressure.oramap`
- [ ] `engine/mods/ra/maps/nine-lives.oramap`
- [ ] `engine/mods/ra/maps/operation-goldmine.oramap`
- [ ] `engine/mods/ra/maps/ore-gardens.oramap`
- [ ] `engine/mods/ra/maps/ore-lord.oramap`
- [ ] `engine/mods/ra/maps/outdoor-trails.oramap`
- [ ] `engine/mods/ra/maps/pie-of-animosity.oramap`
- [ ] `engine/mods/ra/maps/pitfight.oramap`
- [ ] `engine/mods/ra/maps/polar-disorder.oramap`
- [ ] `engine/mods/ra/maps/pool-party.oramap`
- [ ] `engine/mods/ra/maps/pressure.oramap`
- [ ] `engine/mods/ra/maps/progress.oramap`
- [ ] `engine/mods/ra/maps/ridges.oramap`
- [ ] `engine/mods/ra/maps/ritual-circle.oramap`
- [ ] `engine/mods/ra/maps/shadowfiend-II.oramap`
- [ ] `engine/mods/ra/maps/sidestep.oramap`
- [ ] `engine/mods/ra/maps/singles.oramap`
- [ ] `engine/mods/ra/maps/sudden-death.oramap`
- [ ] `engine/mods/ra/maps/sunstroke.oramap`
- [ ] `engine/mods/ra/maps/synergy.oramap`
- [ ] `engine/mods/ra/maps/tandem.oramap`
- [ ] `engine/mods/ra/maps/temperal.oramap`
- [ ] `engine/mods/ra/maps/tournament-island.oramap`
- [ ] `engine/mods/ra/maps/trapped.oramap`
- [ ] `engine/mods/ra/maps/unconventional-warfare.oramap`
- [ ] `engine/mods/ra/maps/union-sacree.oramap`
- [ ] `engine/mods/ra/maps/vegetation.oramap`
- [ ] `engine/mods/ra/maps/warwind.oramap`
- [ ] `engine/mods/ra/maps/x-lake.oramap`
- [ ] `engine/mods/ra/maps/ysmir.oramap`

Folder maps with `map.yaml`:

- [ ] `engine/mods/ra/maps/a-nuclear-winter/map.yaml`
- [ ] `engine/mods/ra/maps/allies-01/map.yaml`
- [ ] `engine/mods/ra/maps/allies-02/map.yaml`
- [ ] `engine/mods/ra/maps/allies-03a/map.yaml`
- [ ] `engine/mods/ra/maps/allies-03b/map.yaml`
- [ ] `engine/mods/ra/maps/allies-04/map.yaml`
- [ ] `engine/mods/ra/maps/allies-05a/map.yaml`
- [ ] `engine/mods/ra/maps/allies-05b/map.yaml`
- [ ] `engine/mods/ra/maps/allies-05c/map.yaml`
- [ ] `engine/mods/ra/maps/allies-06a/map.yaml`
- [ ] `engine/mods/ra/maps/allies-06b/map.yaml`
- [ ] `engine/mods/ra/maps/allies-07/map.yaml`
- [ ] `engine/mods/ra/maps/allies-08a/map.yaml`
- [ ] `engine/mods/ra/maps/allies-08b/map.yaml`
- [ ] `engine/mods/ra/maps/allies-09a/map.yaml`
- [ ] `engine/mods/ra/maps/allies-10a/map.yaml`
- [ ] `engine/mods/ra/maps/allies-10b/map.yaml`
- [ ] `engine/mods/ra/maps/allies-13/map.yaml`
- [ ] `engine/mods/ra/maps/ant-01/map.yaml`
- [ ] `engine/mods/ra/maps/ant-03/map.yaml`
- [ ] `engine/mods/ra/maps/bomber-john/map.yaml`
- [ ] `engine/mods/ra/maps/chernobyl/map.yaml`
- [ ] `engine/mods/ra/maps/code-19/map.yaml`
- [ ] `engine/mods/ra/maps/desert-rats/map.yaml`
- [ ] `engine/mods/ra/maps/desert-shellmap/map.yaml`
- [ ] `engine/mods/ra/maps/drop-zone/map.yaml`
- [ ] `engine/mods/ra/maps/drop-zone-battle-of-tikiaki/map.yaml`
- [ ] `engine/mods/ra/maps/drop-zone-w/map.yaml`
- [ ] `engine/mods/ra/maps/evacuation/map.yaml`
- [ ] `engine/mods/ra/maps/exodus/map.yaml`
- [ ] `engine/mods/ra/maps/fall-of-greece-1-personal-war/map.yaml`
- [ ] `engine/mods/ra/maps/fall-of-greece-2-evacuation/map.yaml`
- [ ] `engine/mods/ra/maps/fort-lonestar/map.yaml`
- [ ] `engine/mods/ra/maps/in-the-nick-of-time/map.yaml`
- [ ] `engine/mods/ra/maps/infiltration/map.yaml`
- [ ] `engine/mods/ra/maps/intervention/map.yaml`
- [ ] `engine/mods/ra/maps/monster-tank-madness/map.yaml`
- [ ] `engine/mods/ra/maps/mousetrap/map.yaml`
- [ ] `engine/mods/ra/maps/negotiations/map.yaml`
- [ ] `engine/mods/ra/maps/oil-spill/map.yaml`
- [ ] `engine/mods/ra/maps/production-disruption/map.yaml`
- [ ] `engine/mods/ra/maps/sarin-gas-1-crackdown/map.yaml`
- [ ] `engine/mods/ra/maps/sarin-gas-2-down-under/map.yaml`
- [ ] `engine/mods/ra/maps/sarin-gas-3-controlled-burn/map.yaml`
- [ ] `engine/mods/ra/maps/shattered-mountain/map.yaml`
- [ ] `engine/mods/ra/maps/shock-therapy/map.yaml`
- [ ] `engine/mods/ra/maps/shuriken-island/map.yaml`
- [ ] `engine/mods/ra/maps/siberian-conflict-1-fresh-tracks/map.yaml`
- [ ] `engine/mods/ra/maps/siberian-conflict-3-wasteland/map.yaml`
- [ ] `engine/mods/ra/maps/situation-critical/map.yaml`
- [ ] `engine/mods/ra/maps/snow-town/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-01/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-02a/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-02b/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-03/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-04a/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-04b/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-05/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-06a/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-06b/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-07/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-08a/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-08b/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-09/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-10/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-11a/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-11b/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-13a/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-13b/map.yaml`
- [ ] `engine/mods/ra/maps/soviet-soldier-volkov-n-chitzkoi/map.yaml`
- [ ] `engine/mods/ra/maps/survival01/map.yaml`
- [ ] `engine/mods/ra/maps/survival02/map.yaml`
- [ ] `engine/mods/ra/maps/top-o-the-world/map.yaml`

Map-specific overlays to audit:

- [ ] Rule overlays: most folder maps include `rules.yaml`; these can override actor stats, names, mission actors, objectives, or scripting helpers.
- [ ] Weapon overlays: `allies-01`, `allies-03a`, `allies-03b`, `allies-05a`, `allies-05b`, `allies-05c`, `allies-09a`, `allies-10a`, `allies-13`, `desert-shellmap`, `drop-zone`, `drop-zone-battle-of-tikiaki`, `drop-zone-w`, `fall-of-greece-1-personal-war`, `fort-lonestar`, `intervention`, `monster-tank-madness`, `mousetrap`, `negotiations`, `situation-critical`, `soviet-07`, `soviet-soldier-volkov-n-chitzkoi`, `survival02`, `top-o-the-world`.
- [ ] Notification overlays: `allies-05a`, `allies-05b`, `allies-05c`, `allies-10b`, `mousetrap`, `negotiations`, `soviet-03`, `soviet-soldier-volkov-n-chitzkoi`.
- [ ] Voice overlays: `monster-tank-madness`.
- [ ] Music overlays: `fort-lonestar`.

## Conversion Tracking Columns To Add Later

Use these fields when the actual conversion matrix is created:

- [ ] New display name.
- [ ] New faction/side assignment, if changed.
- [ ] New description/fluent key.
- [ ] New sprite sequence id or overridden sequence file.
- [ ] New production icon.
- [ ] New voice set or reused RA voice set.
- [ ] New weapon/audio visual treatment, if needed.
- [ ] Map compatibility decision: keep, reskin, replace, or drop.
- [ ] Notes about intentionally unchanged gameplay values.
