# Lightweight AI Faction Theme Suggestions

This version assumes a minimal conversion: Anthropic and OpenAI are literally at war using mostly Red Alert-style military forces. Most unit names, weapon names, support powers, actions, and structures should remain unchanged, with three intentional exception groups: faction-derived text, infantry joke names, and a small set of support-power jokes.

## Conversion Rule

- Change faction names and faction-derived strings.
- Apply the explicit infantry and support-power joke overrides listed below.
- Keep the Red Alert gameplay vocabulary: tanks, infantry, barracks, airfields, submarines, missile silos, atom bombs, Chronosphere, etc. Specific support-power jokes can override this, like AGI and Smugness.
- Keep other unit, weapon, action, and structure names unless the name directly says Allied, Soviet, England, France, Germany, Russia, or Ukraine.
- Prefer small Fluent string overrides over YAML/rules changes.
- Keep internal actor ids and country ids stable for map, AI, and prerequisite compatibility.

## Factions

- [x] `allies` - Allies category, selectable faction name OpenAI.
- [x] `soviet` - Soviets category, selectable faction name Anthropic.
- [x] `england` - England -> OpenAI; hidden from selection, merged into OpenAI.
- [x] `france` - France -> OpenAI; hidden from selection, merged into OpenAI.
- [x] `germany` - Germany -> OpenAI; hidden from selection, merged into OpenAI.
- [x] `russia` - Russia -> Anthropic; hidden from selection, merged into Anthropic.
- [x] `ukraine` - Ukraine -> Anthropic; hidden from selection, merged into Anthropic.
- [ ] `Random` - Any / random country -> Any Faction.
- [x] `RandomAllies` - random Allied country -> hidden from selection.
- [x] `RandomSoviet` - random Soviet country -> hidden from selection.

## Faction Descriptions

Keep the mechanical descriptions intact, but replace country/faction framing.

- [x] OpenAI visible faction tooltip lists all former Allied specials: Soham, Mobile Gap Generator, fake structures, Phase Transport, Advanced Chronoshift, and Chrono Tank.
- [x] Anthropic visible faction tooltip lists all former Soviet specials: Tesla Tank, Effective Altruist, Parabombs, and Demolition Truck.
- [x] England: Counterintelligence -> OpenAI: Counterintelligence; hidden from selection.
- [x] France: Deception -> OpenAI: Deception; hidden from selection.
- [x] Germany: Chronoshift Technology -> OpenAI: Chronoshift Technology; hidden from selection.
- [x] Russia: Tesla Weapons -> Anthropic: Tesla Weapons; hidden from selection.
- [x] Ukraine: Demolitions -> Anthropic: Demolitions; hidden from selection.
- [ ] Random Country -> Random Faction.
- [ ] Random Allied Country -> Random OpenAI Team.
- [ ] Random Soviet Country -> Random Anthropic Team.

## Directly Faction-Derived Unit and Structure Text

Only rename labels in this section that explicitly include Allied/Soviet/country language. Leave the underlying unit/building concepts unchanged unless a later section explicitly overrides them.

- [ ] Allied Tech Center -> OpenAI Tech Center.
- [ ] Soviet Tech Center -> Anthropic Tech Center.
- [ ] Allied Barracks -> OpenAI Barracks.
- [ ] Soviet Barracks -> Anthropic Barracks.
- [ ] British Spy -> OpenAI Spy.
- [ ] Fake Allied Barracks -> Fake OpenAI Barracks.
- [ ] Fake Allied Tech Center -> Fake OpenAI Tech Center.
- [ ] Any tooltip or description saying "Allied" -> "OpenAI".
- [ ] Any tooltip or description saying "Soviet" -> "Anthropic".
- [ ] Any tooltip or description saying "British" -> "OpenAI".
- [ ] Any tooltip or description saying "Russian" -> "Anthropic".
- [ ] Any tooltip or description saying "Ukrainian" -> "Anthropic".

## Infantry Name Overrides

These are the lightweight conversion's main non-faction unit renames. Keep the actor ids and gameplay unchanged.

- [ ] [both] `E1` - Rifle Infantry -> Research Engineer
- [ ] [both] `E1R1` - Rifle Infantry variant -> Senior Research Engineer.
- [ ] [both] `E2` - Grenadier -> Intern.
- [ ] [both] `E3` - Rocket Soldier -> Research Scientist.
- [ ] [both] `E3R1` - Rocket Soldier variant -> Crazy Research Scientist.
- [ ] [both] `E6` - Engineer -> Infra Engineer.
- [ ] [both] `Zombie` - Zombie -> Chatbot.
- [ ] [both] `Ant` - Giant Ant -> Agent.
- [ ] [allies] `SPY` - Spy -> Soham.
- [ ] [allies] `E7` - Tanya -> Karpathy.
- [ ] [allies] `MEDI` - Medic -> HR Manager.
- [ ] [allies] `MECH` - Mechanic -> SRE.
- [ ] [soviet] `DOG` - Attack Dog -> Yudkowski.
- [ ] [soviet] `E4` - Flame Infantry -> Developer Relations.
- [ ] [soviet] `THF` - Thief -> Distiller.
- [ ] [soviet] `SHOK` - Shock Trooper -> Member of Technical Staff.
- [ ] [campaign] `EINSTEIN` - Prof. Einstein -> Ilya.

## Support Power Name Overrides

These keep the original support-power mechanics but change the visible concept.

- [ ] `MSLO` - Missile Silo -> MEGA Data Center.
- [ ] `actor-mslo.nukepower-name` - Atom Bomb -> AGI.
- [ ] `AbombAvailable` / `notification-abomb-available` - A-bomb available -> AGI available.
- [ ] `AbombReady` / `notification-abomb-ready` - A-bomb ready -> AGI ready.
- [ ] `AbombPrepping` / `notification-abomb-prepping` - A-bomb preparing -> AGI training.
- [ ] `AbombLaunchDetected` / `notification-abomb-launch-detected` - A-bomb launch detected -> AGI detected.
- [ ] `AtomBombLaunchDetected` - Atom bomb launch detected -> AGI detected.
- [ ] `AtomBombPrepping` - Atom bomb preparing -> AGI training.
- [ ] `IRON` - Iron Curtain -> EA Temple.
- [ ] `actor-iron.grantexternalconditionpower-ironcurtain-name` - Invulnerability -> Smugness.
- [ ] `actor-iron.grantexternalconditionpower-ironcurtain-description` - Grants invulnerability to a group of units -> Grants smugness to a group of units.
- [ ] `IronCurtainCharging` / `notification-iron-curtain-charging` - Iron Curtain charging -> EA Temple charging.
- [ ] `IronCurtainReady` / `notification-iron-curtain-ready` - Iron Curtain ready -> EA Temple ready.

## Lobby, UI, and Chrome Text

- [x] Side category labels remain `Allies` and `Soviets`.
- [x] Selectable faction names are `OpenAI` under Allies and `Anthropic` under Soviets.
- [ ] Country/faction picker wording: Country -> Team or Faction.
- [ ] Random Allied Country -> Random OpenAI Team.
- [ ] Random Soviet Country -> Random Anthropic Team.
- [ ] Allied campaign label -> OpenAI Campaign, only if campaign content is exposed.
- [ ] Soviet campaign label -> Anthropic Campaign, only if campaign content is exposed.
- [ ] Allied player/sidebar labels -> OpenAI labels.
- [ ] Soviet player/sidebar labels -> Anthropic labels.
- [ ] Allied victory/defeat strings, if any -> OpenAI victory/defeat strings.
- [ ] Soviet victory/defeat strings, if any -> Anthropic victory/defeat strings.
- [x] Main menu title string `label-openra` -> `Hard Takeoff`.

## Maps and Missions

For lightweight conversion, avoid renaming every skirmish map. Only rename campaign groupings and mission labels that directly say Allied or Soviet.

- [ ] Allied Campaign -> OpenAI Campaign.
- [ ] Soviet Campaign -> Anthropic Campaign.
- [ ] Any mission title containing "Allied" -> replace with "OpenAI".
- [ ] Any mission title containing "Soviet" -> replace with "Anthropic".
- [ ] Any briefing text containing "Allies" or "Allied forces" -> "OpenAI" or "OpenAI forces".
- [ ] Any briefing text containing "Soviets" or "Soviet forces" -> "Anthropic" or "Anthropic forces".
- [ ] Keep neutral skirmish map names unchanged unless they explicitly mention Allied/Soviet/country names.

## Audio and Notifications

Keep all existing audio cue names and most voice lines. Only change visible text or replacement voice lines where the spoken line directly names a faction.

- [ ] "Allied forces approaching" -> "OpenAI forces approaching".
- [ ] Any EVA line saying "Allied" -> "OpenAI".
- [ ] Any EVA line saying "Soviet" -> "Anthropic".
- [ ] Any campaign-specific voice line naming England, France, Germany, Russia, or Ukraine -> replace with the corresponding OpenAI/Anthropic team name.
- [ ] Keep generic military notifications unchanged: unit ready, building, construction complete, low power, base under attack, Chronosphere ready. Override atom bomb notifications as AGI notifications and Iron Curtain notifications as EA Temple notifications.

## Implemented Presentation Assets

These items have been implemented in the `hardtakeoff` mod package.

- [x] Created the mod shell at `mods/hardtakeoff/mod.yaml`, mounted alongside `common` and `ra`, and set `MOD_ID="hardtakeoff"` in `mod.config`.
- [x] Added Fluent overrides in `mods/hardtakeoff/fluent/ra.ftl` and `mods/hardtakeoff/fluent/rules.ftl`.
- [x] Added notification audio mapping in `mods/hardtakeoff/audio/notifications.yaml`.
- [x] Generated replacement spoken notification assets in `mods/hardtakeoff/audio/`: `agi-avail.wav`, `agi-ready.wav`, `agi-training.wav`, `agi-detected.wav`, `ea-temple-charging.wav`, and `ea-temple-ready.wav`.
- [x] Added mission group relabeling in `mods/hardtakeoff/missions.yaml`.
- [x] Added `mods/hardtakeoff/rules/infantry.yaml` so `E1R1` and `E3R1` can have distinct visible names.
- [x] Added `mods/hardtakeoff/rules/world.yaml` so only OpenAI and Anthropic are selectable.
- [x] Added `mods/hardtakeoff/rules/structures.yaml` so former England/France/Germany specials merge into OpenAI and former Russia/Ukraine specials merge into Anthropic.
- [x] Added support icon overrides in `mods/hardtakeoff/sequences/misc.yaml`.
- [x] Added infantry production icon overrides in `mods/hardtakeoff/sequences/infantry.yaml`.
- [x] Stored extracted original RA infantry icon sources in `mods/hardtakeoff/source-icons/original/`.
- [x] Stored editable original icon PNGs in `mods/hardtakeoff/source-icons/original/png/` and original `.shp` files plus `temperat.pal` in `mods/hardtakeoff/source-icons/original/shp/`.
- [x] Added `mods/hardtakeoff/fluent/chrome.ftl` to retitle the main menu from `OpenRA` to `Hard Takeoff`.
- [x] Added `mods/hardtakeoff/chrome.yaml` to override `^Glyphs`, `^Sidebar`, and `^LoadScreen`.
- [x] Added custom OpenAI/Anthropic flags by composing edited flag slots into `mods/hardtakeoff/bits/ui/glyphs.png`, `glyphs-2x.png`, and `glyphs-3x.png`.
- [x] Kept editable source flag inputs in `mods/hardtakeoff/bits/ui/flags/flag-openai.png` and `mods/hardtakeoff/bits/ui/flags/flag-anthropic.png`.
- [x] Added custom sidebar sheet at `mods/hardtakeoff/bits/ui/sidebar.png`.
- [x] Added custom loadscreen sheets at `mods/hardtakeoff/bits/ui/loadscreen.png`, `loadscreen-2x.png`, and `loadscreen-3x.png`.
- [x] Stored extracted original RA UI sheets and crops in `mods/hardtakeoff/source-ui/original/`.
- [x] Documented original RA UI source images in `mods/hardtakeoff/source-ui/original/README.md`.

Current production icon files in `mods/hardtakeoff/bits/icons/`:

- [x] `e1icon-0000.png` -> `researcher.png` with label `RESEARCHER`.
- [x] `e2icon-0000.png` -> `intern.png` with label `INTERN`.
- [x] `e3icon-0000.png` -> `mts.png` with label `MEMBER OF` / `TECHNICAL STAFF`.
- [x] `e6icon-0000.png` -> `infra-engineer.png` with label `INFRA ENG.`.
- [x] `zombicon-0000.png` -> `chatbot.png` with label `CHATBOT`.
- [x] `anticon-0000.png` -> `agent.png` with label `AGENT`.
- [x] `spyicon-0000.png` -> `soham.png` with label `SOHAM`.
- [x] `e7icon-0000.png` -> `karpathy.png` with label `KARPATHY`.
- [x] `mediicon-0000.png` -> `hr-manager.png` with label `HR MANAGER`.
- [x] `mechicon-0000.png` -> `sre.png` with label `SRE`.
- [x] `dogicon-0000.png` -> `yudkowsky.png` with label `YUDKOWSKY`.
- [x] `e4icon-0000.png` -> `dev-rel.png` with label `DEVELOPER` / `RELATIONS`.
- [x] `shokicon-0000.png` -> `effective-altruist.png` with label `EFFECTIVE` / `ALTRUIST`.
- [x] `thficon-0000.png` -> `unknown-thief.png`; preserved as an original Thief icon until the replacement name is chosen.

Validation performed:

- [x] `make` completed successfully after creating the mod.
- [x] `./utility.sh --check-yaml` passed after adding text/audio/icon overrides.
- [x] `./utility.sh --check-yaml` passed after merging subfactions into two selectable factions.
- [x] `./launch-game.sh` loaded `hardtakeoff` successfully after the two-faction merge.
- [x] `./utility.sh --check-yaml` passed after adding faction glyph overrides, custom sidebar, custom loadscreen, main menu title, and faction tooltips.
- [x] `./launch-game.sh` loaded `hardtakeoff` successfully at `1280x720` after the restored remote reset.

## Things To Leave Unchanged

- [ ] Infantry gameplay, actor ids, costs, prerequisites, weapons, and behavior.
- [ ] Vehicle names: Light Tank, Medium Tank, Heavy Tank, Mammoth Tank, V2 Rocket Launcher, Artillery, Ore Truck, MCV, Ranger, APC, etc.
- [ ] Aircraft names: MiG, Yak, Chinook, Longbow, Hind, Spy Plane, Black Hawk.
- [ ] Ship names: Submarine, Missile Submarine, Destroyer, Cruiser, Transport, Gunboat.
- [ ] Support powers other than AGI and Smugness: Chronoshift, GPS Satellite, Spy Plane, Paratroopers, Parabombs.
- [ ] Weapons: cannon shells, missiles, flamethrowers, Tesla weapons, mines, torpedoes, machine guns, nukes.
- [ ] Generic structures: Construction Yard, Ore Refinery, Silo, Power Plant, Advanced Power Plant, War Factory, Airfield, Helipad, Service Depot, walls, defenses.
- [ ] Resources: Ore, Gems, Valuable Minerals, unless later art direction wants a deeper reskin.
- [ ] Map filenames and internal ids.
- [ ] Actor ids, sequence ids, weapon ids, and voice set ids. Some faction prerequisite providers are intentionally extended so two visible factions get all former subfaction specials.

## Suggested Implementation Scope

The first implementation pass should be mostly Fluent-only:

- [ ] Override `faction-*` strings in `rules.ftl`.
- [ ] Override directly faction-derived actor strings such as Allied/Soviet Tech Center and Barracks names.
- [ ] Override `MSLO` and atom-bomb support-power strings so the building is MEGA Data Center and the power/notifications are AGI.
- [ ] Override `IRON` and Iron Curtain support-power strings so the building is EA Temple, the power is Smugness, and the charge/ready notifications say EA Temple.
- [ ] Override lobby/country picker strings where "country" feels wrong.
- [ ] Override campaign group labels only if campaigns are included.
- [ ] Run YAML validation and launch the mod to confirm no gameplay data changed.
