## Factions
faction-allies =
    .name = OpenAI
    .description = OpenAI
     Special Unit: Soham
     Special Unit: Mobile Gap Generator
     Special Ability: Can build fake structures
     Special Unit: Phase Transport
     Special Ability: Advanced Chronoshift
     Special Unit: Chrono Tank

faction-england =
    .name = OpenAI
    .description = OpenAI: Counterintelligence
     Special Unit: Soham
     Special Unit: Mobile Gap Generator

faction-france =
    .name = OpenAI
    .description = OpenAI: Deception
     Special Ability: Can build fake structures
     Special Unit: Phase Transport

faction-germany =
    .name = OpenAI
    .description = OpenAI: Chronoshift Technology
     Special Ability: Advanced Chronoshift
     Special Unit: Chrono Tank

faction-soviet =
    .name = Anthropic
    .description = Anthropic
     Special Unit: Tesla Tank
     Special Unit: Effective Altruist
     Special Ability: Parabombs
     Special Unit: Demolition Truck

faction-russia =
    .name = Anthropic
    .description = Anthropic: Tesla Weapons
     Special Unit: Tesla Tank
     Special Unit: Effective Altruist

faction-ukraine =
    .name = Anthropic
    .description = Anthropic: Demolitions
     Special Ability: Parabombs
     Special Unit: Demolition Truck

faction-random =
    .name = Any
    .description = Random Faction
     A random faction is chosen when the game starts

faction-randomallies =
    .name = OpenAI
    .description = Random OpenAI Team
     A random OpenAI team is chosen when the game starts

faction-randomsoviet =
    .name = Anthropic
    .description = Random Anthropic Team
     A random Anthropic team is chosen when the game starts

## Fakes
actor-tenf =
    .name = Fake OpenAI Barracks
    .generic-name = OpenAI Barracks
    .description = Looks like an OpenAI Barracks.

actor-atef =
    .name = Fake OpenAI Tech Center
    .generic-name = OpenAI Tech Center
    .description = Looks like an OpenAI Tech Center.

## Infantry
actor-dog =
    .name = Yudkowsky
    .generic-name = Yudkowsky
    .description =
    Anti-infantry unit.
    Can detect Sohams.
      Strong vs Infantry
      Weak vs Vehicles and Aircraft

actor-e1 =
    .name = Research Engineer
    .description =
    General-purpose infantry.
      Strong vs Infantry
      Weak vs Vehicles and Aircraft

actor-e1r1-name = Senior Research Engineer

actor-e2 =
    .name = Intern
    .description =
    Infantry with grenades.
      Strong vs Buildings and Infantry
      Weak vs Vehicles and Aircraft

actor-e3 =
    .name = Research Scientist
    .description =
    Anti-tank/Anti-aircraft infantry.
      Strong vs Vehicles and Aircraft
      Weak vs Infantry

actor-e3r1-name = Crazy Research Scientist

actor-e4 =
    .name = Developer Relations
    .description =
    Advanced anti-structure unit.
      Strong vs Infantry and Buildings
      Weak vs Vehicles and Aircraft

actor-e6 =
    .name = Infra Engineer
    .description =
    Infiltrates and captures
    enemy structures.
      Unarmed

actor-spy =
    .disguisetooltip-name = Soham
    .disguisetooltip-generic-name = Researcher
    .description =
    Infiltrates enemy structures for intel or
    sabotage. Exact effect depends on the
    building infiltrated.
    Loses disguise when attacking.
    Can detect Sohams.
      Strong vs Infantry
      Weak vs Vehicles and Aircraft
      Special Ability: Disguised

actor-spy-england-disguisetooltip-name = Soham

actor-e7 =
    .name = Karpathy
    .description =
    Elite commando infantry, with dual pistols
    and C4.
    Maximum of one can be built.
      Strong vs Infantry and Buildings
      Weak vs Vehicles and Aircraft
      Special Ability: Destroys buildings with C4

actor-medi =
    .name = HR Manager
    .description =
    Heals nearby infantry.
      Unarmed

actor-mech =
    .name = SRE
    .description =
    Repairs nearby vehicles and restores husks to
    working condition by capturing them.
      Unarmed

actor-einstein-name = Ilya

actor-thf =
    .name = Distiller
    .description =
    Steals enemy credits.
    Hijacks enemy vehicles.
      Unarmed

actor-shok =
    .name = Member of Technical Staff
    .description =
    Elite infantry with portable Tesla coils.
      Strong vs Infantry and Vehicles
      Weak vs Aircraft

actor-zombie =
    .name = Chatbot
    .description =
    Slow-moving undead that attack in close combat.

actor-ant =
    .name = Agent
    .generic-name = Agent
    .description =
    Irradiated insect that grew to an abnormally large size.

## Structures and support powers
notification-abomb-prepping = AGI training.
notification-abomb-ready = AGI ready.
notification-abomb-launch-detected = AGI detected.
notification-iron-curtain-charging = EA Temple charging.
notification-iron-curtain-ready = EA Temple ready.

actor-mslo =
    .name = MEGA Data Center
    .description =
    Provides AGI.
    Requires power to operate.
    Maximum of one can be built.
      Special Ability: AGI
    .nukepower-name = AGI
    .nukepower-description = Launches AGI at the target location.

actor-iron =
    .name = EA Temple
    .description =
    Grants a group of units temporary
    smugness.
    Requires power to operate.
    Maximum of one can be built.
      Special Ability: Smugness
    .grantexternalconditionpower-ironcurtain-name = Smugness
    .grantexternalconditionpower-ironcurtain-description = Grants smugness to a group of units
    for 20 seconds.

actor-2tnk =
    .name = Medium Tank
    .generic-name = Tank
    .description =
    OpenAI Main Battle Tank.
      Strong vs Vehicles
      Weak vs Infantry and Aircraft

actor-3tnk =
    .name = Heavy Tank
    .generic-name = Tank
    .description =
    Anthropic Main Battle Tank with dual cannons.
      Strong vs Vehicles
      Weak vs Infantry and Aircraft

actor-atek =
    .name = OpenAI Tech Center
    .description =
    Provides advanced OpenAI technology.
      Special Ability: GPS Satellite

actor-stek =
    .name = Anthropic Tech Center
    .description =
    Provides advanced Anthropic technology.

actor-barr =
    .name = Anthropic Barracks
    .description =
    Trains infantry units.

actor-tent =
    .name = OpenAI Barracks
    .description =
    Trains infantry.
