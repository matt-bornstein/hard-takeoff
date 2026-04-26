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

- [ ] `allies` - Allies side header -> OpenAI.
- [ ] `soviet` - Soviet side header -> Anthropic.
- [ ] `england` - England -> OpenAI.
- [ ] `france` - France -> OpenAI.
- [ ] `germany` - Germany -> OpenAI.
- [ ] `russia` - Russia -> Anthropic.
- [ ] `ukraine` - Ukraine -> Anthropic.
- [ ] `Random` - Any / random country -> Any Faction.
- [ ] `RandomAllies` - random Allied country -> Random OpenAI Team.
- [ ] `RandomSoviet` - random Soviet country -> Random Anthropic Team.

## Faction Descriptions

Keep the mechanical descriptions intact, but replace country/faction framing.

- [ ] England: Counterintelligence -> OpenAI: Counterintelligence.
- [ ] France: Deception -> OpenAI: Deception.
- [ ] Germany: Chronoshift Technology -> OpenAI: Chronoshift Technology.
- [ ] Russia: Tesla Weapons -> Anthropic: Tesla Weapons.
- [ ] Ukraine: Demolitions -> Anthropic: Demolitions.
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

- [ ] [both] `E1` - Rifle Infantry -> Researcher.
- [ ] [both] `E1R1` - Rifle Infantry variant -> Senior Researcher.
- [ ] [both] `E2` - Grenadier -> Intern.
- [ ] [both] `E3` - Rocket Soldier -> Member of Technical Staff.
- [ ] [both] `E3R1` - Rocket Soldier variant -> Crazy Member of Technical Staff.
- [ ] [both] `E6` - Engineer -> Infra Engineer.
- [ ] [both] `Zombie` - Zombie -> Chatbot.
- [ ] [both] `Ant` - Giant Ant -> Agent.
- [ ] [allies] `SPY` - Spy -> Soham.
- [ ] [allies] `E7` - Tanya -> Karpathy.
- [ ] [allies] `MEDI` - Medic -> Product Manager.
- [ ] [allies] `MECH` - Mechanic -> SRE.
- [ ] [soviet] `DOG` - Attack Dog -> Yudkowski.
- [ ] [soviet] `E4` - Flame Infantry -> ??.
- [ ] [soviet] `THF` - Thief -> ??.
- [ ] [soviet] `SHOK` - Shock Trooper -> Effective Altruist.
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

- [ ] Side selection label: Allies -> OpenAI.
- [ ] Side selection label: Soviet -> Anthropic.
- [ ] Country/faction picker wording: Country -> Team or Faction.
- [ ] Random Allied Country -> Random OpenAI Team.
- [ ] Random Soviet Country -> Random Anthropic Team.
- [ ] Allied campaign label -> OpenAI Campaign, only if campaign content is exposed.
- [ ] Soviet campaign label -> Anthropic Campaign, only if campaign content is exposed.
- [ ] Allied player/sidebar labels -> OpenAI labels.
- [ ] Soviet player/sidebar labels -> Anthropic labels.
- [ ] Allied victory/defeat strings, if any -> OpenAI victory/defeat strings.
- [ ] Soviet victory/defeat strings, if any -> Anthropic victory/defeat strings.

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
- [ ] Actor ids, sequence ids, weapon ids, voice set ids, and prerequisites.

## Suggested Implementation Scope

The first implementation pass should be mostly Fluent-only:

- [ ] Override `faction-*` strings in `rules.ftl`.
- [ ] Override directly faction-derived actor strings such as Allied/Soviet Tech Center and Barracks names.
- [ ] Override `MSLO` and atom-bomb support-power strings so the building is MEGA Data Center and the power/notifications are AGI.
- [ ] Override `IRON` and Iron Curtain support-power strings so the building is EA Temple, the power is Smugness, and the charge/ready notifications say EA Temple.
- [ ] Override lobby/country picker strings where "country" feels wrong.
- [ ] Override campaign group labels only if campaigns are included.
- [ ] Run YAML validation and launch the mod to confirm no gameplay data changed.
