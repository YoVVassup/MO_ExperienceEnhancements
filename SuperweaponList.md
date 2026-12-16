**Language: English | [Русский](SuperweaponList.ru.md) | [简体中文](SuperweaponList.zh.md)**

# Superweapon list (MO / rulesmo.ini)

Data source: `AutoLoadDev/ini/rulesmo.ini`

- **Section name**: `id=section` in `[SuperWeaponTypes]` (ids 0–134, no gaps, 135 total)
- **Name**: look up each section's `UIName=NAME:xxx` in the CSF translation table
- **Attached building**: the superweapon id appears in some building's `SuperWeapon=` /
  `SuperWeapon2=` /
  **`SuperWeapons=a,b,c`** (all three forms must be recognized)

## How the names were looked up

The CSF translation tables live in `AutoLoadDev/ini/`, three of them:

| File | Role | Name entries provided |
|---|---|---:|
| `stringtable10(单位名称).csf.txt` | **primary** | 1277 |
| `stringtable09(原版信息).csf.txt` | fallback (fills gaps of the primary) | 830 |
| `stringtable11(战役文本).csf.txt` | campaign text, no Name entries | 0 |

Three pitfalls when reading the tables, all actually hit:

1. **The prefix is case-insensitive**: the three tables use `name:` / `Name:` / `NAME:`
   respectively. Matching only one spelling drops entire tables' worth of entries (without `Name:`
   `SpyPlaneSpecial`'s `侦察机` cannot be found).
3. **The two tables have 33 same-name/different-value conflicts**, so a priority had to be decided.
   Measured by coverage:
   - Superweapon `UIName`: table 10 hits 93/135, table 09 adds only 2 more
     (`SpyPlaneSpecial` 侦察机 / `ForceShieldSpecial` 力场护盾)
   - so **table 10 wins, table 09 fills gaps**
   - 4 conflicts resolved in favor of table 10. Proof: `IronCurtainSpecial`'s
     `Name=Invulnerability` maps to table 10's "无敌"; table 09's "铁幕装置" is an MO-coined name

**Current coverage**: superweapon names **103/135**;
attached-building names **64/65** distinct buildings (109 attachment references in total, 108 of them named).  

**135** total, split into three groups (mutually exclusive, sum to 135):

| Group | Count | Criteria |
|---|---:|---|
| **Main table** | **94** | `SW.ShowCameo` is not false **and** (has a `UIName` or is attached to a building) |
| Internal helper types | 26 | no `UIName` **and** not attached to any building (pure placeholder sections) |
| Intentionally hidden | 15 | `SW.ShowCameo=false`, but has a name or is attached |

**Status column**:
- `**instant**` = takes effect on a single click, no map click needed (criteria in notes, "Appendix:
  instant-type superweapons")
- `**sustained**` = the `UseChargeDrain=yes` "long-duration" kind, filtered out by default via `DrainSupers=0`  

## Priority / hiding syntax

Write `<section name>=<integer>` in `[SWSidebar]` of `MOExperience.ini`:

```ini
[SWSidebar]
; negative = hide this superweapon
SpyPlaneSpecial=-1
; 0 or omitted = show by default (priority 1000)
; positive = priority, smaller number comes first; same values sort by SuperWeaponType::ArrayIndex
NukeSpecial=10
ChronoSphereSpecial=20
; to push a default-shown superweapon to the very front, give it 1
IronCurtainSpecial=1
```

**The key name must match the "section name" column exactly (case-sensitive)**. One wrong letter
produces no error — it silently does nothing, because every unrecognized key in `[SWSidebar]` is
treated as a "superweapon ID" and collected into the priority table, adding an entry to the sidebar
that never lights up.

## Main table (94)

| Section name (use this ID in config) | Name | Type | Status | Attached building |
|---|---|---|---|---|
| `AmericanParaDropSpecial` | Airborne Troops | AmerParaDrop |  | `GAAIRC_D` Air Force Command upgrade: Airborne Control Station |
| `BackwarpSpecial` | Rewind | EMPulse |  | `GATECH` Tech Center |
| `BlackoutMissileSpecial` | Blackout Missile | EMPulse |  | `FACYBR_B` Network Core expansion module |
| `BlackWidowAlphaSpecial` | Black Widow Jammer Alpha | SpyPlane |  | `GATECH` Tech Center |
| `BlackWidowSpecial` | Black Widow Jammer | SpyPlane |  | `GATECH` Tech Center |
| `BlasticadeSpecial` | Blast Barrier | Firestorm | **sustained** | `FABLST` Blast Furnace |
| `BloodhoundsSpecial` | Airborne Hound Squad | AmerParaDrop |  | `GAAIRC_D` Air Force Command upgrade: Airborne Control Station |
| `BoidBlitzSpecial` | Construct Strike | MultiMissile |  | `FABOID` Machine Construct |
| `ChaosTouchSpecial` | Phantasmal Touch | GenericWarhead |  | `FABARR_D` Barracks upgrade: Network Stream Protocol |
| `ChronoboostSpecial` | Chrono Boost | GenericWarhead |  | `GACSPH` Chronosphere |
| `ChronoliftSpecial` | Chrono Crane | ChronoSphere |  | `GACLAB` Experimental Teleport Platform |
| `ChronoSphereSpecial` | Chrono Teleport | ChronoSphere |  | `GACSPH` Chronosphere |
| `ChronoWarpSpecial` | Chrono Teleport Type II | ChronoWarp |  | — |
| `CryoshotSpecial` | Ice Spike | GenericWarhead |  | `GADEPO` Armory |
| `CryospearSpecial` | Ice Spear | GenericWarhead |  | `GADEPO` Armory |
| `DecoySquadronSpecial` | Decoy Squadron | UnitDelivery |  | `FACLDP_B` Cloudpiercer Spire expansion module |
| `DecoyTeamSpecial` | Decoy Team | UnitDelivery |  | `FABARR_D` Barracks upgrade: Network Stream Protocol |
| `DevourerSpecial` | Annex | EMPulse |  | `FAREPR` Resource Regeneration Chamber |
| `DisruptorSpecial` | Disruptor AA Tower | UnitDelivery |  | `NANRCTUP` Nuclear Converter |
| `DrakuvSpecial` | Drakuv Mobile Prison | UnitDelivery |  | `NAPRIS` Field Intelligence Bureau |
| `EliteReservesSpecial` | Elite Reserves | UnitDelivery | **instant** | `NATECHC` Battle Lab, `NATECHR` Palace, `NATEK` Atomic Core |
| `EMPulsSpecial` | EMP | MultiMissile |  | `NAEMPS` EMP Control Station |
| `FakeDominatorSpecial` | Psychic Dominance | GenericWarhead |  | `YAPPXT` Fake Psychic Dominator |
| `FlameTowerSpecial` | Flame Turret | UnitDelivery |  | `NATECHC` Battle Lab |
| `ForceShieldSpecial` | Force Shield | ForceShield |  | `GASCEA` Defense Command |
| `GearChangeSpecial` | Factory maintenance shutdown\nFunds +$3000 | HunterSeeker | **instant** | `NAINDP` Industrial Factory |
| `GlacialScreenSpecial` | Glacial Barrier | GenericWarhead |  | `GASCPF` Robot Control Center |
| `GoldenWindSpecial` | Golden Wind | Battery | **instant** **sustained** | `FABLST` Blast Furnace |
| `GreatTempestSpecial` | Apex Storm | PsychicDominator |  | `FAELEV` Storm Origin |
| `HarbingerSpecial` | Vanguard Gunship | SpyPlane |  | `FAHARB` Vanguard Nav Tower |
| `HijackersSpecial` | Airborne Hijackers | AmerParaDrop |  | `YACVLT` Hub upgrade: Chemical Research Module |
| `HunterSeekerSpecial` | Hunter-Killer Robots (max 5) | HunterSeeker | **instant** | `GASCPF` Robot Control Center |
| `IllusionSpecial` | Shadow Surround | GenericWarhead |  | `YATECH` Pandora Hub |
| `InstantShelterSpecial` | Emergency Bunker | UnitDelivery |  | `NAPRIS` Field Intelligence Bureau |
| `IonStormSpecial` | — | LightningStorm |  | — |
| `IronCurtainSpecial` | Invulnerability | IronCurtain |  | `NAIRON` Iron Curtain Device |
| `IrradiateBetaSpecial` | Radiation Armor Beta | GenericWarhead |  | `NANRCTUP` Nuclear Converter |
| `IrradiateSpecial` | Radiation Armor Gamma | GenericWarhead |  | `NANRCTUP` Nuclear Converter |
| `KineticBarrierSpecial` | Kinetic Barrier | GenericWarhead |  | `YAGVLT` Hub upgrade: Genetics Research Module |
| `KingsnakesSpecial` | Kingsnake Fighter | UnitDelivery |  | `GACLAB` Experimental Teleport Platform |
| `KnightfallSpecial` | Knightfall | UnitDelivery |  | `FABARR_B` Barracks upgrade: Orbital Pod Protocol |
| `LibraCloneSpecial` | Libra Clone | AmerParaDrop |  | `YAPVLT` Hub upgrade: Psychic Research Module |
| `LightningRodSpecial` | Lightning Rod | UnitDelivery |  | `GASCEA` Defense Command |
| `LightningStormSpecial` | Lightning Storm | LightningStorm |  | `GAWEAT` Weather Control Device |
| `MADMineSpecial` | M.A.D. Mine | UnitDelivery |  | `FABOID` Machine Construct |
| `MagnetShiftSpecial` | Magnetic Ray | UnitDelivery |  | `YAPVLT` Hub upgrade: Psychic Research Module |
| `MaintenanceSpecial` | Building Maintenance | GenericWarhead |  | `CASTRF` Tech Building Maintenance Center |
| `MegaarenaSpecial` | Megalodon Arena | UnitDelivery |  | `FACYBR_B` Network Core expansion module |
| `MercurySpecial` | Mercury Laser Strike | EMPulse |  | `GAMERC` Mercury Satellite System Terminal |
| `MotorAmbushSpecial` | Artillery Train Ambush | UnitDelivery |  | `NATECHC` Battle Lab |
| `MutationSpecial` | Gene Blast | EMPulse |  | `YAGVLT` Hub upgrade: Genetics Research Module |
| `NanochargeSpecial` | Nano Recovery Field | HunterSeeker | **instant** | `FANANO_B` Nanofiber Loom expansion module |
| `NanofiberSyncSpecial` | Nanofiber Sync | EMPulse |  | `FANANO` Nanofiber Loom |
| `NavalMineSpecial` | Naval Mine | UnitDelivery |  | `NAYARD` Soviet Naval Shipyard, `NAYARDAI` Soviet Naval Shipyard |
| `NuclearPathSpecial` | Nuclear Surge | EMPulse |  | `NANRCTUP` Nuclear Converter |
| `NukeSpecial` | Tactical Nuke Strike | MultiMissile |  | `NAMISL` Tactical Nuke Silo |
| `OldIronCurtainSpecial` | Invulnerability | GenericWarhead |  | `NAICUR` Old Iron Curtain Device |
| `OverchargeSpecial` | Magnetic Overload | GenericWarhead |  | `NATECHR` Palace |
| `PackAttackSpecial` | Radiation Quad Airstrike | SpyPlane |  | `NANRCTUP` Nuclear Converter |
| `PaladinAidSpecial` | Paladin Reinforcements | UnitDelivery | **instant** | `GACLAB` Experimental Teleport Platform |
| `ParaDropSpecial` | Paratroopers | ParaDrop |  | `CAAIRP` Tech Airfield |
| `PostliftSpecial` | Chrono Teleport Type II | ChronoWarp |  | — |
| `PsychicDominatorSpecial` | Psychic Dominance | PsychicDominator |  | `YAPPET` Psychic Dominator |
| `PsychicFlashSpecial` | Psychic Fire | Battery | **instant** **sustained** | `YATECH` Pandora Hub |
| `QuickFortSpecial` | Quick Tank Bunker | UnitDelivery |  | `YAVULT` Synthesis Vat |
| `RadAttackSpecial` | Radiation Airstrike | SpyPlane |  | `NANRCTUP` Nuclear Converter |
| `RageInductorSpecial` | Frenzy | GenericWarhead |  | `YAGNTC` Frenzy Inducer |
| `RavenSpecial` | Scout Raven | UnitDelivery |  | `YAPSIS` Radar Spinner Tower |
| `ReconSortieSpecial` | Recon Scan | SpyPlane |  | `FACYBR` Network Core |
| `RegenDrugsSpecial` | Recovery Drug | GenericWarhead |  | `YAVULT` Synthesis Vat |
| `ReinfoPadSpecial` | Reinforcement Drop | AmerParaDrop |  | `CATPAD` Tech Reinforcement Platform |
| `RepairDroneSpecial` | Repair Drone | AmerParaDrop |  | `NAWEAP` Soviet War Factory, `NAWEAPB` Soviet War Factory |
| `RepairDronesSpecial` | Gemini Repair Drones | AmerParaDrop |  | `NAWEAP` Soviet War Factory, `NAWEAPB` Soviet War Factory |
| `RisenMonolithSpecial` | Quick Obelisk | UnitDelivery |  | `YATECH` Pandora Hub |
| `RuinerSpecial` | Suppression Disc | UnitDelivery |  | `YAGVLT` Hub upgrade: Genetics Research Module |
| `SignalJammerSpecial` | Signal Jamming | UnitDelivery |  | `FACYBR_B` Network Core expansion module |
| `SmokebombsSpecial` | Smoke Bomb Airstrike | SpyPlane |  | `NATECHC` Battle Lab |
| `SonarPulseSpecial` | Sonar Pulse | SonarPulse |  | `GAYARD` Allied Naval Shipyard, `GAYARDAI` Allied Naval Shipyard |
| `SpinbladeSpecial` | Boost Spinner Tower | UnitDelivery |  | `FACLDP` Cloudpiercer Spire |
| `SpyPlaneSpecial` | Spy Plane | SpyPlane |  | `NARADR` Radar Station |
| `SpySatSpecial` | Spy Satellite | PsychicReveal |  | `GAAIRC` Allied Air Force Command |
| `SweeperDropSpecial` | Airdropped Sweeper Drones | AmerParaDrop |  | `FANANO_B` Nanofiber Loom expansion module |
| `TankDropSpecial` | Airdropped Tanks | AmerParaDrop |  | `NATECHR` Palace |
| `TargetPainterSpecial` | Target Lock | GenericWarhead |  | `GAMERC` Mercury Satellite System Terminal |
| `TechMissileSpecial` | Missile Strike | MultiMissile |  | `CAMISL` Tech Missile Silo |
| `TerrorDropSpecial` | Terror Drone Drop | AmerParaDrop |  | `NATECHR` Palace |
| `TickTrapSpecial` | Toxic Tick Trap | UnitDelivery |  | `YACVLT` Hub upgrade: Chemical Research Module |
| `TimeFreezeSpecial` | Time Freeze | EMPulse |  | — |
| `ToxicStrikeSpecial` | Toxic Airstrike | SpyPlane |  | `YACVLT` Hub upgrade: Chemical Research Module |
| `VisionSpecial` | Psychic Vision | UnitDelivery |  | `YAPSIS` Radar Spinner Tower |
| `WallbusterSpecial` | Wallbuster Missile | EMPulse |  | `NATEK` Atomic Core |
| `WarpMinersSpecial` | Ultimate Miner | UnitDelivery |  | `GACLAB` Experimental Teleport Platform |
| `WonderDrugsSpecial` | Medicine | GenericWarhead |  | `YAVULT` Synthesis Vat |
| `ZephyrBeaconSpecial` | Zephyr Beacon Bot | UnitDelivery |  | `GASCPF` Robot Control Center |

## Internal helper types (26) — not in the main table

No `UIName` and not attached to any building — pure internal placeholder/trigger sections (for
scripts, AI or story events). They never appear on the player's sidebar and **need no priority config**.  

| Section name (use this ID in config) | Name | Type | Status | Attached building |
|---|---|---|---|---|
| `ArsenalMedicSpawn` | — | UnitDelivery | **instant** | — |
| `CeasefireSpawn` | — | UnitDelivery |  | — |
| `CeasefireSpecial` | — | GenericWarhead |  | — |
| `CSphereCloneSpecial` | — | ChronoSphere |  | — |
| `CWarpCloneSpecial` | — | ChronoWarp |  | — |
| `Deploy1Special` | — | HunterSeeker | **instant** | — |
| `Deploy2Special` | — | HunterSeeker | **instant** | — |
| `Deploy3Special` | — | HunterSeeker | **instant** | — |
| `Deploy4Special` | — | HunterSeeker | **instant** | — |
| `DropPodSpawn1` | — | DropPod |  | — |
| `DropPodSpawn2` | — | DropPod |  | — |
| `DropPodSpawn3` | — | DropPod |  | — |
| `DropPodSpawn4` | — | DropPod |  | — |
| `JudgementSpecial` | — | EMPulse |  | — |
| `LSCloneSpecial` | — | LightningStorm |  | — |
| `NukeCloneSpecial` | — | MultiMissile |  | — |
| `StratoSpecial` | — | SpyPlane |  | — |
| `SuperFlashSpawn` | — | LightningStorm |  | — |
| `Team1Special` | — | UnitDelivery |  | — |
| `Team2Special` | — | UnitDelivery |  | — |
| `Team3Special` | — | UnitDelivery |  | — |
| `Team4Special` | — | UnitDelivery |  | — |
| `WarheadSpecial1` | — | GenericWarhead |  | — |
| `WarheadSpecial2` | — | GenericWarhead |  | — |
| `WarheadSpecial3` | — | GenericWarhead |  | — |
| `WarheadSpecial4` | — | GenericWarhead |  | — |

> Example: `[CeasefireSpawn]` / `[Deploy1~4Special]` / `[DropPodSpawn1~4]` /
> `[Team1~4Special]` / `[WarheadSpecial1~4]` / the various `*CloneSpecial` etc.

## Intentionally hidden (15) — `SW.ShowCameo=false`

The engine doesn't draw their cameos and neither do we. But these are **real superweapons with names
attached to real buildings**, mostly effects for AI or story triggers — not the same thing as the
"internal helpers" above:

| Section name (use this ID in config) | Name | Type | Status | Attached building |
|---|---|---|---|---|
| `ConfusionGridSpawn` | Confusion Grid | UnitDelivery |  | `FACONFS` Confusion Grid |
| `CraneSpecial` | Repair Crane | EMPulse |  | `CAEXPS` Tech Expansion Outpost, `NADRON` Repair Crane |
| `CrateDropSpecial` | — | HunterSeeker | **instant** | — |
| `CryomineSpawn` | Cryo Mine | UnitDelivery |  | `GACRYOS` Cryo Mine |
| `EliteReservesMessage` | — | HunterSeeker | **instant** | `F_ERESB` |
| `EMPMineSpawn` | EMP Mine | UnitDelivery |  | `NATRAPS` EMP Mine |
| `FakeChemplugSpawn` | — | GenericWarhead |  | `YATXCH` Fake Pandora Hub |
| `FauxDominatorSpecial` | Psychic Dominance | EMPulse |  | — |
| `GenomineSpawn` | Gene Mine | UnitDelivery |  | `YAVNMMS` Gene Mine |
| `IronGuardSpecial` | Steel Guard | EMPulse |  | `NAIRDM` Steel Guard |
| `KnightfallSpawn` | Knightfall | DropPod |  | `FADROP` Orbital Pod Beacon |
| `PsychicBeaconSpecial` | Time until the psychic beacon is ready: | PsychicDominator |  | — |
| `ReproCashFix` | — | UnitDelivery |  | `FAREPR` Resource Regeneration Chamber |
| `StasisGridSpawn` | Stasis Grid | UnitDelivery |  | `FAFILDS` Stasis Grid |
| `TickTrapSpawn` | — | UnitDelivery | **instant** | `YATUNL` Toxic Tick Nest |

## Additional notes

### Not a single `Action=None`

All 135 superweapons have an `Action` key: `Custom` 125; `IronCurtain` 2;
`LightningStorm` 2; `ChronoSphere` / `ChronoWarp` / `ForceShield` /
`Nuke` / `ParaDrop` / `PsychicDominator` 1 each; **`None` 0**.

So the `Action=None` criterion in the "fires on click" test **never hits once** in this project; what
actually does the work is `Type ∈ {HunterSeeker, Battery}` together with `SW.UseAITargeting`.

### The 3 with `UseChargeDrain=yes` (sustained kind)

| Section name | Name | Type | ChargeToDrainRatio | RechargeTime |
|---|---|---|---|---|
| `BlasticadeSpecial` | Blast Barrier | **Firestorm** | .5 | 4 |
| `PsychicFlashSpecial` | Psychic Fire | Battery | .25 | 6 |
| `GoldenWindSpecial` | Golden Wind | Battery | .2 | 5 |

All three carry `ShowTimer=yes` + `SW.Unstoppable=yes`.

**Note that `BlasticadeSpecial`'s `Type` is `Firestorm`, not `Battery`** — it reaches the same effect
as `Battery` via `UseChargeDrain` + `ChargeToDrainRatio`,
but does **not** satisfy the "instant" criterion. So it is "sustained but not instant" and gets
filtered by `DrainSupers=0`.

### Still without names

- **27 have no `UIName` key**: 26 of them are also not attached to any building (i.e. the "internal
  helper types"). The exceptions are `ReproCashFix` (attached to `FAREPR`) and `TickTrapSpawn`
  (attached to `YATUNL`) — no name but actually referenced by a building, so by cameo they belong to
  the main table / intentionally hidden.
- **1 attached building has no name to be found**: `F_ERESB`. It is itself a placeholder building —
  `Name=Fake Elite Reserves (Do Not Use)`, `UIName=NAME:DUMMYDUMMY`,
  `Selectable=no`, `Insignificant=yes`, `AIBuildThis=no`.
  It exists only to give `EliteReservesMessage` an attachment point; it is not a building the player
  can see, so having no name is normal — **not a missing translation-table entry**.
- **2 superweapons have a `UIName` but neither CSF finds them**:
  `IonStormSpecial` (`NAME:UltimaWeapon`), `CrateDropSpecial` (`NAME:CrateDrop`).
  The binary `ra2md.csf` in the same directory is a non-standard CSF v3 variant; per the "don't
  reverse-engineer the game" rule it was not parsed, so these two names are **unknown, not made up**.
- **1 CSF entry exists but its content is clearly wrong**: `PsychicBeaconSpecial` →
  `距离心灵信标准备完成时间：` — a timer string put into `UIName`,
  presumably a problem with the mod data itself.
- The Chinese entries of `HunterSeekerSpecial` / `GearChangeSpecial` contain parentheses or a newline
  (`猎杀机器人（最多5架）` = "Hunter-Killer Robots (max 5)" /
  `工厂停产维护\n资金增加$3000` = "Factory maintenance shutdown\nFunds +$3000") — exactly as in the
  mod data.

### Three pitfalls when scanning the ini (all actually hit)

1. **The `2` in `SuperWeapon2=` is not the plural `s`**. Matching with `SuperWeapons?` misses the
   entire second slot, and misjudges the superweapons attached to it as "unattached" (this once made
   the count 25 short).
2. **`SuperWeapons=` is a comma-separated list**. Taking only the first token misses the other
   superweapons on the same building (all 18 of them, e.g. Radiation Quad Airstrike, are in the
   plural form).
3. **Don't reuse `cur` left over from the previous section in a loop**. When rescanning the file,
   forgetting to reset the "current section" makes the entire attachment table point at the same
   section name (this once showed every superweapon's "attached building" as `VariableNames`).
