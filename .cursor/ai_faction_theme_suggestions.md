# AI Faction Theme Suggestions

This document proposes a full conversion theme for the Red Alert-derived mod: a two-faction battle between Anthropic and OpenAI. The names below are intended as planning labels for later YAML, Fluent, sequence, audio, and map work. Keep the original RA ids during implementation unless there is a strong reason to break map/script compatibility.

Most checklist lines use the format `RA id` - original RA name or role -> proposed AI-theme name. If the original item is a broad category rather than a specific actor, the line names the original category first.

## Theme Direction

Anthropic is framed as a defense-oriented alignment coalition: constitutional safeguards, interpretability, containment, audits, and careful deployment. Its language should feel precise, institutional, and safety-focused.

OpenAI is framed as a frontier deployment coalition: scaling labs, model foundries, product launch infrastructure, agent swarms, and rapid capability expansion. Its language should feel fast, ambitious, and deployment-focused.

Neutral/civilian content becomes the broader compute ecosystem: datacenters, benchmarks, regulators, labs, campuses, contractors, cloud infrastructure, and public internet terrain.

## Factions

- [ ] `allies` - Allies side header -> Anthropic Alignment Bloc.
- [ ] `england` - England -> Constitutional Guard. Special identity: auditors, policy shields, defensive obfuscation.
- [ ] `france` - France -> Interpretability Directorate. Special identity: decoys, probes, deceptive-signal analysis.
- [ ] `germany` - Germany -> Frontier Safety Lab. Special identity: controlled time/rollback experiments, advanced containment.
- [ ] `soviet` - Soviet side header -> OpenAI Frontier Bloc.
- [ ] `russia` - Russia -> Scaling Division. Special identity: high-energy compute weapons, specialist researchers.
- [ ] `ukraine` - Ukraine -> Deployment Division. Special identity: rapid launches, release payloads, demolition-grade product pushes.
- [ ] `Random` - Any / random country -> Any Lab.
- [ ] `RandomAllies` - random Allied country -> Random Anthropic Team.
- [ ] `RandomSoviet` - random Soviet country -> Random OpenAI Team.

## Support Powers

- [ ] `MSLO` - Missile Silo support power: Atom Bomb -> Recursive Self-Improvement Strike. Building: Alignment Risk Silo.
- [ ] `IRON` - Iron Curtain support power: Invulnerability -> Constitutional Shield. Building: Safeguard Kernel.
- [ ] `PDOX` - Chronosphere support powers: Chronoshift / Advanced Chronoshift -> Context Window Shift / Advanced Context Shift. Building: Temporal Sandbox.
- [ ] `ATEK` - Allied Tech Center support power: GPS Satellite -> Global Eval Sweep. Building: Alignment Observatory.
- [ ] `AFLD` - Airfield support powers: Spy Plane, Paratroopers, Parabombs -> Model Probe, Red-Team Drop, Launch Cascade. Building: Deployment Terminal.
- [ ] `powerproxy.parabombs` - Parabombs single-use proxy -> Launch Cascade, Single Use.
- [ ] `powerproxy.sonarpulse` - Sonar Pulse proxy -> Capability Sweep.
- [ ] `powerproxy.paratroopers` - Paratroopers proxy -> Agent Drop.
- [ ] A-bomb notification family - original A-bomb preparing/ready/launched lines -> "Recursive strike detected", "Recursive strike ready", "Recursive strike launched".
- [ ] Chronosphere notification family - original Chronosphere charging/ready lines -> "Context shift charging", "Context shift ready".
- [ ] Iron Curtain notification family - original Iron Curtain charging/ready lines -> "Constitutional shield charging", "Constitutional shield ready".
- [ ] Spy Plane notification family - original Spy Plane inbound/ready lines -> "Model probe inbound", "Model probe ready".
- [ ] Paratroopers notification family - original Paratroopers ready/deployed lines -> "Agent drop ready", "Agent drop deployed".
- [ ] Parabombs notification family - original Parabombs ready/inbound lines -> "Launch cascade ready", "Launch cascade inbound".

## Structures and Defenses

- [ ] `MSLO` - Missile Silo -> Alignment Risk Silo.
- [ ] `GAP` - Gap Generator -> Privacy Veil Generator.
- [ ] `SPEN` - Sub Pen -> Submerged Compute Dock.
- [ ] `SYRD` - Naval Yard -> Maritime Datacenter Yard.
- [ ] `IRON` - Iron Curtain -> Safeguard Kernel.
- [ ] `PDOX` - Chronosphere -> Temporal Sandbox.
- [ ] `TSLA` - Tesla Coil -> Gradient Arc Tower.
- [ ] `AGUN` - AA Gun -> Drone Denial Cannon.
- [ ] `DOME` - Radar Dome -> Telemetry Dome.
- [ ] `PBOX` - Pillbox -> Guardrail Bunker.
- [ ] `HBOX` - Camo Pillbox -> Hidden Guardrail Bunker.
- [ ] `GUN` - Turret -> Token Turret.
- [ ] `FTUR` - Flame Tower -> Red-Team Firewall.
- [ ] `SAM` - SAM Site -> Anti-Drone SAM Site.
- [ ] `ATEK` - Allied Tech Center -> Alignment Observatory.
- [ ] `WEAP` - War Factory -> Robotics Foundry.
- [ ] `FACT` - Construction Yard -> Lab Campus Core.
- [ ] `PROC` - Ore Refinery -> Data Refinery.
- [ ] `SILO` - Silo -> Dataset Vault.
- [ ] `HPAD` - Helipad -> Drone Pad.
- [ ] `AFLD` - Airfield -> Deployment Terminal.
- [ ] `POWR` - Power Plant -> Inference Power Plant.
- [ ] `APWR` - Advanced Power Plant -> Hyperscale Power Plant.
- [ ] `STEK` - Soviet Tech Center -> Frontier Model Foundry.
- [ ] `BARR` - Soviet Barracks -> Agent Training Hall.
- [ ] `KENN` - Kennel -> Watchdog Kennel.
- [ ] `TENT` - Allied Barracks -> Safety Research Annex.
- [ ] `FIX` - Service Depot -> Patch Depot.
- [ ] `SBAG` - Sandbag Wall -> Prompt Barrier.
- [ ] `FENC` - Wire Fence -> Policy Fence.
- [ ] `BRIK` - Concrete Wall -> Hard Safety Boundary.
- [ ] `CYCL` - Chain-Link Barrier -> Access-Control Fence.
- [ ] `BARB` - Barbed-Wire Fence -> Rate-Limit Fence.
- [ ] `WOOD` - Wooden Fence -> Legacy Firewall.
- [ ] `BARRACKS` - generic infantry production -> Personnel Pipeline.
- [ ] `TECHCENTER` - generic tech center -> Research Center.
- [ ] `ANYPOWER` - generic power generation -> Compute Power Source.

## Infantry and Creatures

- [ ] `DOG` - Attack Dog -> Watchdog Agent.
- [ ] `E1` - Rifle Infantry -> Prompt Operator.
- [ ] `E1R1` - Rifle Infantry veteran/rank variant -> Senior Prompt Operator.
- [ ] `E2` - Grenadier -> Eval Grenadier.
- [ ] `E3` - Rocket Soldier -> Benchmark Rocketeer.
- [ ] `E3R1` - Rocket Soldier veteran/rank variant -> Senior Benchmark Rocketeer.
- [ ] `E4` - Flame Infantry -> Red-Team Burner.
- [ ] `E6` - Engineer -> Infrastructure Engineer.
- [ ] `SPY` - Spy / British Spy variant -> Steganography Analyst.
- [ ] `E7` - Tanya -> Superforecaster Operative.
- [ ] `MEDI` - Medic -> Reliability Medic.
- [ ] `MECH` - Mechanic -> Systems Mechanic.
- [ ] `EINSTEIN` - Prof. Einstein -> Dr. Scaling Law.
- [ ] `DELPHI` - Agent Delphi -> Oracle Liaison.
- [ ] `CHAN` - Scientist -> Research Scientist.
- [ ] `GNRL` - General -> Lab Director.
- [ ] `THF` - Thief -> Credential Harvester.
- [ ] `SHOK` - Shock Trooper -> GPU Shock Trooper.
- [ ] `Zombie` - Zombie -> Mode-Collapse Husk.
- [ ] `Ant` - Giant Ant -> Swarm Agent.
- [ ] `FireAnt` - Fire Ant -> Firewall Swarm Agent.
- [ ] `ScoutAnt` - Scout Ant -> Recon Swarm Agent.
- [ ] `WarriorAnt` - Warrior Ant -> Combat Swarm Agent.

## Vehicles

- [ ] `V2RL` - V2 Rocket Launcher -> Long-Context Launcher.
- [ ] `1TNK` - Light Tank -> Small Model Rover.
- [ ] `2TNK` - Medium Tank -> Midscale Model Tank.
- [ ] `3TNK` - Heavy Tank -> Frontier Model Tank.
- [ ] `4TNK` - Mammoth Tank -> Multimodal Behemoth.
- [ ] `ARTY` - Artillery -> Token Artillery.
- [ ] `HARV` - Ore Truck -> Data Harvester.
- [ ] `MCV` - Mobile Construction Vehicle -> Mobile Lab Vehicle.
- [ ] `JEEP` - Ranger -> Rapid Response Rover.
- [ ] `APC` - Armored Personnel Carrier -> Agent Carrier.
- [ ] `MNLY` - Minelayer -> Dataset Poisoner.
- [ ] `TRUK` - Supply Truck -> Cloud Credit Truck.
- [ ] `MGG` - Mobile Gap Generator -> Mobile Privacy Veil.
- [ ] `MRJ` - Mobile Radar Jammer -> Telemetry Jammer.
- [ ] `TTNK` - Tesla Tank -> Gradient Arc Tank.
- [ ] `FTRK` - Mobile Flak -> Drone Flak Truck.
- [ ] `DTRK` - Demolition Truck -> Launch-Day Incident Truck.
- [ ] `CTNK` - Chrono Tank -> Context-Shift Tank.
- [ ] `QTNK` - MAD Tank -> Model Collapse Tank.
- [ ] `STNK` - Phase Transport -> Hidden-State Transport.

## Aircraft

- [ ] `BADR` - Badger -> Batch Bomber.
- [ ] `MIG` - MiG Attack Plane -> Fine-Tune Interceptor.
- [ ] `YAK` - Yak Attack Plane -> Lightweight Eval Plane.
- [ ] `TRAN` - Chinook -> Data Lift Helicopter.
- [ ] `HELI` - Longbow -> Alignment Gunship.
- [ ] `HIND` - Hind -> Frontier Gunship.
- [ ] `U2` - Spy Plane -> Telemetry Probe Plane.
- [ ] `MH60` - Black Hawk -> Incident Response Hawk.

## Ships

- [ ] `SS` - Submarine -> Dark-Fiber Submarine.
- [ ] `MSUB` - Missile Submarine -> API Missile Submarine.
- [ ] `DD` - Destroyer -> Packet Destroyer.
- [ ] `CA` - Cruiser -> Cloud Cruiser.
- [ ] `LST` - Transport -> Deployment Barge.
- [ ] `PT` - Gunboat -> Patrol Bot.

## Fake Structures

Use the same visual language as the real structures, but with intentionally misleading or synthetic branding.

- [ ] `FPWR` - fake Power Plant -> Decoy Inference Plant.
- [ ] `TENF` - fake Allied Barracks -> Decoy Safety Annex.
- [ ] `SYRF` - fake Naval Yard -> Decoy Maritime Datacenter.
- [ ] `SPEF` - fake Sub Pen -> Decoy Submerged Compute Dock.
- [ ] `WEAF` - fake War Factory -> Decoy Robotics Foundry.
- [ ] `DOMF` - fake Radar Dome -> Decoy Telemetry Dome.
- [ ] `FIXF` - fake Service Depot -> Decoy Patch Depot.
- [ ] `FAPW` - fake Advanced Power Plant -> Decoy Hyperscale Plant.
- [ ] `ATEF` - fake Allied Tech Center -> Decoy Alignment Observatory.
- [ ] `PDOF` - fake Chronosphere -> Decoy Temporal Sandbox.
- [ ] `MSLF` - fake Missile Silo -> Decoy Risk Silo.
- [ ] `FACF` - fake Construction Yard -> Decoy Campus Core.

## Civilian, Tech, Decoration, Husk, and Misc Actors

- [ ] Civilian buildings -> Neutral compute ecosystem: cloud offices, colocated datacenters, regulator buildings, university labs, startup campuses, contractor depots, benchmark arenas, press offices, and warehouse-scale compute shells.
- [ ] Tech structures -> Captureable strategic infrastructure: Open Weights Archive, Public Benchmark Lab, Compute Credit Exchange, Regulator Office, Hospital-grade Reliability Center, Satellite Telemetry Hub, and Internet Exchange Point.
- [ ] Bridges -> Fiber trunks, campus skybridges, and interconnect corridors.
- [ ] Villages and houses -> Research campuses, model-eval towns, dormitories, conference centers, and server-farm support housing.
- [ ] Trees and forests -> Cooling groves, fiber masts, solar shade structures, or ordinary terrain if maps should remain readable.
- [ ] Rocks and ice -> Cooling baffles, concrete barriers, server scrap, dry ice stacks, and thermal exhaust debris.
- [ ] Boxes and crates -> Model checkpoints, GPU crates, cloud credit caches, dataset drops, eval bundles, and red-team reports.
- [ ] Tank traps and barriers -> Rate-limit barricades, compliance bollards, API gateway blocks, and hardened firewall teeth.
- [ ] Husks -> Burned-out GPUs, model shard wrecks, crashed drone frames, collapsed datacenter racks, and corrupted checkpoint shells.
- [ ] Mines `MINV`/`MINP` -> Data poisoning traps and prompt injection traps.
- [ ] Cameras -> Eval cameras, telemetry probes, compliance monitors, and benchmark observers.
- [ ] Sonar/flare actors -> Capability sweeps, anomaly flares, and incident beacons.
- [ ] Ant queen/larva actors -> Swarm-controller models and spawned agent larvae.
- [ ] Multiplayer spawn/waypoint actors -> Deployment nodes and routing markers.
- [ ] CTF flag -> API key standard or captured model card.

## Weapons

Keep weapon mechanics unchanged initially; rename effects around AI, compute, alignment, and deployment.

- [ ] `^Explosion` - generic explosion template -> Generic Incident Blast.
- [ ] `CrateNapalm` - napalm crate explosion -> Dataset Firestorm.
- [ ] `CrateExplosion` - generic crate explosion -> Checkpoint Detonation.
- [ ] `UnitExplode` - ground unit death explosion -> Model Shard Burst.
- [ ] `UnitExplodePlane` - aircraft death explosion -> Drone Crash Burst.
- [ ] `UnitExplodeHeli` - helicopter death explosion -> Rotor Incident Burst.
- [ ] `VisualExplode` - visual-only explosion -> Visualized Failure Event.
- [ ] `UnitExplodeShip` - ship death explosion -> Datacenter Hull Breach.
- [ ] `UnitExplodeSubmarine` - submarine death explosion -> Dark-Fiber Implosion.
- [ ] `UnitExplodeSmall` - small unit death explosion -> Small Agent Burst.
- [ ] `ArtilleryExplode` - artillery death explosion -> Token Barrage Impact.
- [ ] `V2Explode` - V2 launcher death explosion -> Long-Context Impact.
- [ ] `BuildingExplode` - building death explosion -> Campus Core Breach.
- [ ] `SmallBuildingExplode` - small building death explosion -> Lab Module Breach.
- [ ] `CivPanicExplosion` - civilian panic explosion -> Public Panic Event.
- [ ] `BarrelExplode` - explosive barrel detonation -> Coolant Barrel Burst.
- [ ] `BarrelCluster` - clustered barrel detonation -> Coolant Chain Burst.
- [ ] `ATMine` - anti-tank mine explosion -> Anti-Vehicle Data Trap.
- [ ] `APMine` - anti-personnel mine explosion -> Anti-Personnel Prompt Trap.
- [ ] `OreExplosion` - ore mine explosion -> Dataset Volatility Burst.
- [ ] `CrateNuke` - nuclear crate explosion -> Recursive Crate Strike.
- [ ] `MiniNuke` - small nuclear explosion -> Compact Recursive Strike.
- [ ] `^Cannon` - generic cannon template -> Kinetic Token Cannon.
- [ ] `25mm` - light cannon shell -> 25mm Token Cannon.
- [ ] `90mm` - medium tank shell -> 90mm Benchmark Cannon.
- [ ] `105mm` - heavy tank shell -> 105mm Capability Cannon.
- [ ] `120mm` - Mammoth tank shell -> 120mm Frontier Cannon.
- [ ] `TurretGun` - defensive turret cannon -> Sentry Token Gun.
- [ ] `^Artillery` - generic artillery template -> Long-Range Token Artillery.
- [ ] `155mm` - artillery shell -> 155mm Context Shell.
- [ ] `8Inch` - cruiser/artillery shell -> Eight-Inch Model Shell.
- [ ] `2Inch` - small mortar shell -> Two-Inch Eval Mortar.
- [ ] `Grenade` - infantry grenade -> Eval Grenade.
- [ ] `DepthCharge` - anti-submarine depth charge -> Dark-Fiber Depth Charge.
- [ ] `^AntiGroundMissile` - anti-ground missile template -> Grounded Prompt Missile.
- [ ] `^AntiAirMissile` - anti-air missile template -> Anti-Drone Missile.
- [ ] `Maverick` - aircraft ground-attack missile -> Autonomous Strike Missile.
- [ ] `Dragon` - rocket soldier missile -> Dragonfly Missile.
- [ ] `HellfireAG` - helicopter anti-ground missile -> Grounded Hellfire Prompt.
- [ ] `HellfireAA` - helicopter anti-air missile -> Aerial Hellfire Prompt.
- [ ] `MammothTusk` - Mammoth tusk missile -> Multimodal Tusk.
- [ ] `Nike` - SAM site missile -> Compliance SAM.
- [ ] `RedEye` - infantry anti-air missile -> Red-Team Eye Missile.
- [ ] `Stinger` - vehicle missile -> API Stinger.
- [ ] `StingerAA` - anti-air Stinger missile -> Anti-Drone API Stinger.
- [ ] `APTusk` - anti-personnel tusk missile -> Agent-Piercing Tusk.
- [ ] `APTusk.stnk` - Phase Transport tusk missile -> Hidden-State Tusk.
- [ ] `TorpTube` - torpedo tube -> Fiber Torpedo Tube.
- [ ] `^SubMissileDefault` - submarine missile template -> Dark-Fiber Missile Template.
- [ ] `SubMissile` - submarine missile -> Dark-Fiber Missile.
- [ ] `SubMissileAA` - submarine anti-air missile -> Dark-Fiber Anti-Drone Missile.
- [ ] `SCUD` - V2/SCUD rocket -> Long-Context SCUD.
- [ ] `^FireWeapon` - generic flame weapon template -> Firewall Weapon.
- [ ] `FireballLauncher` - fireball launcher -> Firewall Launcher.
- [ ] `Flamer` - flamethrower weapon -> Red-Team Flamethrower.
- [ ] `Napalm` - napalm weapon -> Dataset Napalm.
- [ ] `^TeslaWeapon` - generic Tesla weapon template -> Gradient Arc Weapon.
- [ ] `TeslaZap` - Tesla coil attack -> Gradient Zap.
- [ ] `PortaTesla` - Shock Trooper portable Tesla attack -> Portable Gradient Zap.
- [ ] `TTankZap` - Tesla Tank attack -> Tank-Mounted Gradient Zap.
- [ ] `DogJaw` - attack dog bite -> Watchdog Bite.
- [ ] `Heal` - medic healing weapon -> Reliability Patch.
- [ ] `Repair` - mechanic repair weapon -> Systems Repair.
- [ ] `Demolish` - engineer demolition/C4 action -> Credential Breach Charge.
- [ ] `Claw` - ant claw attack -> Swarm Claw.
- [ ] `Mandible` - ant mandible attack -> Swarm Mandible.
- [ ] `MandibleHeavy` - heavy ant mandible attack -> Heavy Swarm Mandible.
- [ ] `AntFireball` - fire ant attack -> Swarm Firewall Burst.
- [ ] `DemoTruckTargeting` - Demolition Truck targeting weapon -> Launch Incident Targeting.
- [ ] `MADTankThump` - MAD Tank pulse thump -> Collapse Pulse.
- [ ] `MADTankDetonate` - MAD Tank detonation -> Model Collapse Detonation.
- [ ] `ParaBomb` - parabomb payload -> Launch Cascade Bomb.
- [ ] `Atomic` - atom bomb payload -> Recursive Strike.
- [ ] `^AACannon` - anti-air cannon template -> Anti-Drone Cannon.
- [ ] `ZSU-23` - mobile flak cannon -> Dual GPU Flak.
- [ ] `FLAK-23-AA` - flak anti-air attack -> Anti-Air Drone Flak.
- [ ] `FLAK-23-AG` - flak anti-ground attack -> Ground Burst Drone Flak.
- [ ] `^HeavyMG` - heavy machine gun template -> Heavy Token Gun.
- [ ] `^LightMG` - light machine gun template -> Light Token Gun.
- [ ] `Vulcan` - Vulcan cannon -> Vulcan Token Stream.
- [ ] `ChainGun` - chain gun -> Chain-of-Thought Gun.
- [ ] `ChainGun.Yak` - Yak chain gun -> Airborne Chain Gun.
- [ ] `Pistol` - pistol -> Sidearm Prompt.
- [ ] `M1Carbine` - rifle/carbine -> Carbine Prompt Rifle.
- [ ] `M60mg` - M60 machine gun -> M60 Token Gun.
- [ ] `^SnipeWeapon` - sniper weapon template -> Precision Eval Rifle.
- [ ] `SilencedPPK` - spy silenced pistol -> Silent Exfiltration PPK.
- [ ] `Colt45` - Colt pistol -> Legacy Prompt Sidearm.

## UI, Chrome, Hotkeys, and Text

- [ ] Mod title -> "Hard Takeoff: Anthropic vs OpenAI".
- [ ] Window title -> "Hard Takeoff".
- [ ] Loading string -> "Loading model theater...".
- [ ] Resource name -> "Compute Credits" or "Data Credits".
- [ ] Tech levels -> "Sandbox Only", "Limited Deployment", "Frontier Trial", "No Recursive Powers", "Unrestricted Scaling".
- [ ] Kill bounties -> "Incident Bounties".
- [ ] Redeployable MCVs -> "Redeployable Campus Cores".
- [ ] Reusable engineers -> "Reusable Infrastructure Engineers".
- [ ] Main menu visual language -> two competing lab operating rooms, not battlefield nostalgia.
- [ ] Production tabs -> Infrastructure, Defenses, Personnel, Vehicles, Aircraft, Naval, Powers.
- [ ] Attack move -> "Advance and Evaluate".
- [ ] Guard -> "Monitor".
- [ ] Deploy -> "Deploy Model".
- [ ] Sell -> "Decommission".
- [ ] Repair -> "Patch".
- [ ] Power down -> "Throttle".
- [ ] Observer UI -> "Eval Observer", "Paused Evaluation", "Incident Timeline".
- [ ] Faction sidebars -> Anthropic sidebar uses safety/audit/lab motifs; OpenAI sidebar uses frontier/deployment/compute motifs.
- [ ] Production icons -> replace all RA silhouettes with unit-specific AI/compute silhouettes.
- [ ] Cursor theme -> terminal pointer, targeting reticle, compliance stamp, patch wrench, deploy arrow, recursive strike marker.
- [ ] Tilesets -> keep RA geometry initially; rename as "Temperate Campus", "Snowbound Compute Zone", "Interior Lab", "Desert Datacenter".

## Audio Cues

- [ ] `GenericVoice` -> Field Operator Voice.
- [ ] `VehicleVoice` -> Autonomous Vehicle Voice.
- [ ] `EngineerVoice` -> Infrastructure Engineer Voice.
- [ ] `MedicVoice` -> Reliability Medic Voice.
- [ ] `MechanicVoice` -> Systems Mechanic Voice.
- [ ] `TanyaVoice` -> Superforecaster Operative Voice.
- [ ] `DogVoice` -> Watchdog Agent Voice.
- [ ] `SpyVoice` -> Steganography Analyst Voice.
- [ ] `ThiefVoice` -> Credential Harvester Voice.
- [ ] `CivilianMaleVoice` -> Civilian Researcher Voice A.
- [ ] `CivilianFemaleVoice` -> Civilian Researcher Voice B.
- [ ] `EinsteinVoice` -> Dr. Scaling Law Voice.
- [ ] `ShokVoice` -> GPU Shock Trooper Voice.
- [ ] `AntVoice` -> Swarm Agent Voice.
- [ ] `StavrosVoice` -> Lab Director Voice.
- [ ] Anthropic voice style -> calm, measured, safety-review language.
- [ ] OpenAI voice style -> urgent, launch-oriented, frontier-lab language.
- [ ] EVA style -> "Operations Console" for both sides, with faction-specific variants later.
- [ ] `RadarUp` / `RadarDown` -> "Telemetry online" / "Telemetry offline".
- [ ] `CashTickUp` / `CashTickDown` -> "Credits gained" / "Credits spent".
- [ ] `LevelUp` -> "Capability increased".
- [ ] `DisablePower` / `EnablePower` -> "Throttle enabled" / "Throttle lifted".
- [ ] `ChatLine` -> "Secure channel".
- [ ] `PlayerJoined` / `PlayerLeft` -> "Lab joined" / "Lab disconnected".
- [ ] `Beacon` -> "Incident beacon".
- [ ] `BaseSetup` -> "Campus core deployed".
- [ ] Music direction -> tense electronic lab score, cooling fans, server-room percussion, synthetic choir for recursive powers.
- [ ] Base tracks -> rename around "Eval Run", "Scaling Curve", "Incident Report", "Sandbox Breach", "Deployment Window", "Benchmark Night", and "Compute Storm".
- [ ] Counterstrike tracks -> rename around red-team exercises and adversarial evaluations.
- [ ] Aftermath tracks -> rename around post-incident audits and capability overhang.

## Maps

For implementation, map conversion can either keep original filenames with new titles, or copy maps into the new package with new ids. The suggestions below are new in-game titles.

### Packaged Skirmish Maps

- [ ] `Siberian-Pass.oramap` -> Siberian Compute Pass.
- [ ] `a-path-beyond.oramap` -> A Path Beyond Alignment.
- [ ] `agenda.oramap` -> Hidden Roadmap.
- [ ] `altercation.oramap` -> Lab Altercation.
- [ ] `archipelago.oramap` -> Datacenter Archipelago.
- [ ] `ardennes.oramap` -> Ardennes Eval Zone.
- [ ] `ascent.oramap` -> Scaling Ascent.
- [ ] `asymmetric-battle.oramap` -> Asymmetric Capabilities.
- [ ] `behind-the-veil.oramap` -> Behind the Privacy Veil.
- [ ] `blitz.oramap` -> Launch Blitz.
- [ ] `bombardment-islands.oramap` -> Benchmark Islands.
- [ ] `chaos-canyon.oramap` -> Chaos Canyon.
- [ ] `climax-rev15.oramap` -> Release Candidate 15.
- [ ] `collaboration.oramap` -> Failed Collaboration.
- [ ] `countercross.oramap` -> Counter-Eval Crossing.
- [ ] `crossfire.oramap` -> Cross-Lab Fire.
- [ ] `discovery.oramap` -> Capability Discovery.
- [ ] `doubles.oramap` -> Dual Deployment.
- [ ] `doublestep.oramap` -> Double-Step Scaling.
- [ ] `doughnut.oramap` -> Ring Datacenter.
- [ ] `dual-cold-front.oramap` -> Dual Cold Front.
- [ ] `dusttown-battle.oramap` -> Dusttown Benchmark.
- [ ] `ensio-kaivo.oramap` -> Ensio Compute Well.
- [ ] `europe.oramap` -> European Regulatory Theater.
- [ ] `forgotten-plains.oramap` -> Forgotten Training Plains.
- [ ] `fortified.oramap` -> Fortified Sandbox.
- [ ] `forward-progress.oramap` -> Forward Progress.
- [ ] `great-sahara-2.oramap` -> Great Sahara Datacenter.
- [ ] `green-belt.oramap` -> Green Compute Belt.
- [ ] `hypothermia.oramap` -> Cooling Failure.
- [ ] `imminent-destruction.oramap` -> Imminent Incident.
- [ ] `jungle-law.oramap` -> Jungle Law Benchmark.
- [ ] `keep-off-the-grass-2.oramap` -> Keep Off the Training Set.
- [ ] `mad-science.oramap` -> Mad Science.
- [ ] `maelstrom.oramap` -> Model Maelstrom.
- [ ] `marigold-town.oramap` -> Marigold Campus.
- [ ] `mass-confliction.oramap` -> Mass Conflict Resolution.
- [ ] `minor-pressure.oramap` -> Minor Scaling Pressure.
- [ ] `nine-lives.oramap` -> Nine Rollbacks.
- [ ] `operation-goldmine.oramap` -> Operation Goldmine Dataset.
- [ ] `ore-gardens.oramap` -> Data Gardens.
- [ ] `ore-lord.oramap` -> Compute Lord.
- [ ] `outdoor-trails.oramap` -> Outdoor Eval Trails.
- [ ] `pie-of-animosity.oramap` -> Pie of Animosity.
- [ ] `pitfight.oramap` -> Sandbox Pitfight.
- [ ] `polar-disorder.oramap` -> Polar Disorder.
- [ ] `pool-party.oramap` -> Pool Party Postmortem.
- [ ] `pressure.oramap` -> Release Pressure.
- [ ] `progress.oramap` -> Capabilities Progress.
- [ ] `ridges.oramap` -> Firewall Ridges.
- [ ] `ritual-circle.oramap` -> Training Ritual Circle.
- [ ] `shadowfiend-II.oramap` -> Shadow Model II.
- [ ] `sidestep.oramap` -> Policy Sidestep.
- [ ] `singles.oramap` -> Single-Agent Trial.
- [ ] `sudden-death.oramap` -> Sudden Takeoff.
- [ ] `sunstroke.oramap` -> Thermal Throttle.
- [ ] `synergy.oramap` -> Synergy Failure.
- [ ] `tandem.oramap` -> Tandem Labs.
- [ ] `temperal.oramap` -> Temporal Benchmark.
- [ ] `tournament-island.oramap` -> Eval Tournament Island.
- [ ] `trapped.oramap` -> Trapped in Sandbox.
- [ ] `unconventional-warfare.oramap` -> Unconventional Alignment.
- [ ] `union-sacree.oramap` -> Sacred Union Protocol.
- [ ] `vegetation.oramap` -> Cooling Vegetation.
- [ ] `warwind.oramap` -> Warwind Compute Front.
- [ ] `x-lake.oramap` -> X Lake Datacenter.
- [ ] `ysmir.oramap` -> YSMIR Eval Range.

### Folder Maps

- [ ] `a-nuclear-winter` -> A Recursive Winter.
- [ ] `allies-01` -> Anthropic 01: First Safety Case.
- [ ] `allies-02` -> Anthropic 02: Campus Defense.
- [ ] `allies-03a` -> Anthropic 03A: Forked Evaluation.
- [ ] `allies-03b` -> Anthropic 03B: Alternate Mitigation.
- [ ] `allies-04` -> Anthropic 04: Secure the Benchmark.
- [ ] `allies-05a` -> Anthropic 05A: Containment Breach.
- [ ] `allies-05b` -> Anthropic 05B: Incident Branch.
- [ ] `allies-05c` -> Anthropic 05C: Escalation Branch.
- [ ] `allies-06a` -> Anthropic 06A: Hidden Weights.
- [ ] `allies-06b` -> Anthropic 06B: Redacted Weights.
- [ ] `allies-07` -> Anthropic 07: Guardrail Offensive.
- [ ] `allies-08a` -> Anthropic 08A: Telemetry Sweep.
- [ ] `allies-08b` -> Anthropic 08B: Counterfactual Sweep.
- [ ] `allies-09a` -> Anthropic 09A: The Alignment Observatory.
- [ ] `allies-10a` -> Anthropic 10A: Temporal Sandbox.
- [ ] `allies-10b` -> Anthropic 10B: Advanced Context Shift.
- [ ] `allies-13` -> Anthropic 13: Final Safety Review.
- [ ] `ant-01` -> Swarm 01: Emergent Agents.
- [ ] `ant-03` -> Swarm 03: Hive Benchmark.
- [ ] `bomber-john` -> Batch Bomber John.
- [ ] `chernobyl` -> Datacenter Meltdown.
- [ ] `code-19` -> Code 19: Unsafe Capability.
- [ ] `desert-rats` -> Desert Datacenter Rats.
- [ ] `desert-shellmap` -> Desert Shell Campus.
- [ ] `drop-zone` -> Agent Drop Zone.
- [ ] `drop-zone-battle-of-tikiaki` -> Agent Drop: Tikiaki Eval.
- [ ] `drop-zone-w` -> Agent Drop West.
- [ ] `evacuation` -> Researcher Evacuation.
- [ ] `exodus` -> Model Exodus.
- [ ] `fall-of-greece-1-personal-war` -> Fall of Governance 1: Personal War.
- [ ] `fall-of-greece-2-evacuation` -> Fall of Governance 2: Evacuation.
- [ ] `fort-lonestar` -> Fort Lonestar Lab.
- [ ] `in-the-nick-of-time` -> In the Nick of Runtime.
- [ ] `infiltration` -> Prompt Infiltration.
- [ ] `intervention` -> Regulatory Intervention.
- [ ] `monster-tank-madness` -> Behemoth Model Madness.
- [ ] `mousetrap` -> Honeypot Mousetrap.
- [ ] `negotiations` -> Model Governance Negotiations.
- [ ] `oil-spill` -> Data Spill.
- [ ] `production-disruption` -> Deployment Disruption.
- [ ] `sarin-gas-1-crackdown` -> Toxic Output 1: Crackdown.
- [ ] `sarin-gas-2-down-under` -> Toxic Output 2: Down Under.
- [ ] `sarin-gas-3-controlled-burn` -> Toxic Output 3: Controlled Burn.
- [ ] `shattered-mountain` -> Shattered Compute Mountain.
- [ ] `shock-therapy` -> Gradient Shock Therapy.
- [ ] `shuriken-island` -> Shuriken Eval Island.
- [ ] `siberian-conflict-1-fresh-tracks` -> Siberian Conflict 1: Fresh Logs.
- [ ] `siberian-conflict-3-wasteland` -> Siberian Conflict 3: Wasteland Weights.
- [ ] `situation-critical` -> Situation Critical.
- [ ] `snow-town` -> Snowbound Server Town.
- [ ] `soviet-01` -> OpenAI 01: First Launch.
- [ ] `soviet-02a` -> OpenAI 02A: Scaling Route.
- [ ] `soviet-02b` -> OpenAI 02B: Product Route.
- [ ] `soviet-03` -> OpenAI 03: Telemetry Blackout.
- [ ] `soviet-04a` -> OpenAI 04A: Frontier Push.
- [ ] `soviet-04b` -> OpenAI 04B: Alternate Release.
- [ ] `soviet-05` -> OpenAI 05: Compute Capture.
- [ ] `soviet-06a` -> OpenAI 06A: Deployment Race.
- [ ] `soviet-06b` -> OpenAI 06B: Scaling Race.
- [ ] `soviet-07` -> OpenAI 07: Gradient Offensive.
- [ ] `soviet-08a` -> OpenAI 08A: Agent Swarm.
- [ ] `soviet-08b` -> OpenAI 08B: Hidden-State Swarm.
- [ ] `soviet-09` -> OpenAI 09: Model Foundry.
- [ ] `soviet-10` -> OpenAI 10: Launch Cascade.
- [ ] `soviet-11a` -> OpenAI 11A: Recursive Pressure.
- [ ] `soviet-11b` -> OpenAI 11B: Deployment Pressure.
- [ ] `soviet-13a` -> OpenAI 13A: Hard Takeoff.
- [ ] `soviet-13b` -> OpenAI 13B: Overhang.
- [ ] `soviet-soldier-volkov-n-chitzkoi` -> OpenAI Special: Volkov and Chitzkoi Agents.
- [ ] `survival01` -> Survival 01: Red-Team Holdout.
- [ ] `survival02` -> Survival 02: Infinite Eval.
- [ ] `top-o-the-world` -> Top of the Model World.

## Implementation Notes for Later

- [ ] Use Anthropic and OpenAI as the only selectable playable factions; map old subfactions to doctrine variants or remove them from the lobby.
- [ ] Keep original actor ids for the first implementation pass to preserve maps, prerequisites, AI, and scripts.
- [ ] Put final visible text in Fluent files, not hardcoded YAML names, where the RA mod already uses Fluent keys.
- [ ] Treat the suggestions above as default strings; final art direction may rename units again once sprites and icons exist.
- [ ] When a name is too long for the production sidebar, create a shorter UI name and keep the full name in the description.
