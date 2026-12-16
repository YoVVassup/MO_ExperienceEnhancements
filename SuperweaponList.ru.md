**Язык: [English](SuperweaponList.md) | Русский | [简体中文](SuperweaponList.zh.md)**

# Список супероружий (MO / rulesmo.ini)

Источник данных: `AutoLoadDev/ini/rulesmo.ini`

- **Имя секции**: `id=имя` в `[SuperWeaponTypes]` (id 0–134, без дыр, всего 135)
- **Название**: ищется по `UIName=NAME:xxx` каждой секции в таблице перевода CSF
- **Здание-носитель**: id супероружия встречается в `SuperWeapon=` / `SuperWeapon2=` /
  **`SuperWeapons=a,b,c`** какого-либо здания (все три формы нужно уметь распознавать)

## Как искались названия

Таблицы перевода CSF лежат в `AutoLoadDev/ini/`, их три:

| Файл | Роль | Записей Name |
|---|---|---:|
| `stringtable10(单位名称).csf.txt` | **основная** | 1277 |
| `stringtable09(原版信息).csf.txt` | запасная (закрывает дыры основной) | 830 |
| `stringtable11(战役文本).csf.txt` | текст кампании, записей Name нет | 0 |

Три грабля при чтении таблиц, все реально попадались:

1. **Регистр префикса не важен**: три таблицы используют `name:` / `Name:` / `NAME:`.
   Совпадение только по одному написанию теряет целые таблицы записей (без `Name:` не находится
   `侦察机` у `SpyPlaneSpecial`).
3. **В двух таблицах 33 совпадения с разными значениями**, пришлось задать приоритет. Замер по покрытию:  
   - `UIName` супероружий: таблица 10 попадает в 93/135, таблица 09 добавляет лишь 2
     (`SpyPlaneSpecial` 侦察机 / `ForceShieldSpecial` 力场护盾)
   - поэтому **таблица 10 в приоритете, таблица 09 закрывает дыры**
   - 4 конфликта решены в пользу таблицы 10. Доказательство: `Name=Invulnerability` у
     `IronCurtainSpecial` соответствует "无敌" из таблицы 10; "铁幕装置" из таблицы 09 —
     придуманное MO название

**Текущее покрытие**: названия супероружий **103/135**;
названия зданий-носителей **64/65** различных зданий (всего 109 ссылок на привязку, из них 108 с названием).  

Всего **135**, разбиты на три группы (взаимоисключающие, в сумме 135):

| Группа | Количество | Условие |
|---|---:|---|
| **Основная таблица** | **94** | `SW.ShowCameo` не равен false **и** (есть `UIName` или привязка к зданию) |
| Внутренние вспомогательные типы | 26 | нет `UIName` **и** нет привязки ни к одному зданию (чистые секции-заглушки) |
| Намеренно скрытые | 15 | `SW.ShowCameo=false`, но есть название или привязка |

**Колонка статуса**:
- `**мгновенное**` = срабатывает одним кликом, карту кликать не нужно (критерий в notes, «Приложение:
  мгновенные супероружия»)
- `**долгое**` = класс «длительного действия» с `UseChargeDrain=yes`, по умолчанию отфильтровывается `DrainSupers=0`  

## Приоритет / синтаксис скрытия

В `[SWSidebar]` файла `MOExperience.ini` пишем `<имя секции>=<целое>`:

```ini
[SWSidebar]
; отрицательное = скрыть это супероружие
SpyPlaneSpecial=-1
; 0 или не указано = показывать по умолчанию (приоритет 1000)
; положительное = приоритет, меньше = раньше; при равных значении сортировка по SuperWeaponType::ArrayIndex
NukeSpecial=10
ChronoSphereSpecial=20
; чтобы поставить супероружие, показываемое по умолчанию, в самый верх, дайте ему 1
IronCurtainSpecial=1
```

**Имя ключа обязано точно совпадать с колонкой «имя секции» (с учётом регистра)**. Ошибка в одной
букве не даёт ошибки — просто молча не работает, потому что все нераспознанные ключи в `[SWSidebar]`
считаются «ID супероружий» и попадают в таблицу приоритетов, добавляя на панель вечную мёртвую запись.  

## Основная таблица (94)

| Имя секции (эти ID в конфиге) | Название | Type | Статус | Здание-носитель |
|---|---|---|---|---|
| `AmericanParaDropSpecial` | Аэродесантные войска | AmerParaDrop |  | `GAAIRC_D` Улучшение штаба ВВС: станция воздушного десанта |
| `BackwarpSpecial` | Откат | EMPulse |  | `GATECH` Технический центр |
| `BlackoutMissileSpecial` | Ракета обесточивания | EMPulse |  | `FACYBR_B` Модуль расширения сетевого ядра |
| `BlackWidowAlphaSpecial` | Глушилка «Чёрная вдова» альфа | SpyPlane |  | `GATECH` Технический центр |
| `BlackWidowSpecial` | Глушилка «Чёрная вдова» | SpyPlane |  | `GATECH` Технический центр |
| `BlasticadeSpecial` | Взрывной барьер | Firestorm | **долгое** | `FABLST` Взрывная печь |
| `BloodhoundsSpecial` | Группа аэродесантных гончих | AmerParaDrop |  | `GAAIRC_D` Улучшение штаба ВВС: станция воздушного десанта |
| `BoidBlitzSpecial` | Удар по конструкту | MultiMissile |  | `FABOID` Механический конструкт |
| `ChaosTouchSpecial` | Прикосновение фантазма | GenericWarhead |  | `FABARR_D` Улучшение казармы: протокол сетевого потока |
| `ChronoboostSpecial` | Хроноускорение | GenericWarhead |  | `GACSPH` Хроносфера |
| `ChronoliftSpecial` | Хронокран | ChronoSphere |  | `GACLAB` Экспериментальная платформа телепортации |
| `ChronoSphereSpecial` | Хронтелепорт | ChronoSphere |  | `GACSPH` Хроносфера |
| `ChronoWarpSpecial` | Хронтелепорт тип II | ChronoWarp |  | — |
| `CryoshotSpecial` | Ледяной шип | GenericWarhead |  | `GADEPO` Оружейная |
| `CryospearSpecial` | Ледяное копьё | GenericWarhead |  | `GADEPO` Оружейная |
| `DecoySquadronSpecial` | Обманная эскадрилья | UnitDelivery |  | `FACLDP_B` Модуль расширения башни «Пробивной шпиль» |
| `DecoyTeamSpecial` | Обманная группа | UnitDelivery |  | `FABARR_D` Улучшение казармы: протокол сетевого потока |
| `DevourerSpecial` | Поглощение | EMPulse |  | `FAREPR` Камера восстановления ресурсов |
| `DisruptorSpecial` | Дезрупторная ПВО-башня | UnitDelivery |  | `NANRCTUP` Ядерный преобразователь |
| `DrakuvSpecial` | Мобильная тюрьма «Дракув» | UnitDelivery |  | `NAPRIS` Полевое разведывательное управление |
| `EliteReservesSpecial` | Элитные резервы | UnitDelivery | **мгновенное** | `NATECHC` Боевая лаборатория, `NATECHR` Дворец, `NATEK` Атомное ядро |
| `EMPulsSpecial` | ЭМИ-импульс | MultiMissile |  | `NAEMPS` Станция управления ЭМИ |
| `FakeDominatorSpecial` | Психическое подчинение | GenericWarhead |  | `YAPPXT` Фальшивый доминатор |
| `FlameTowerSpecial` | Огневая башня | UnitDelivery |  | `NATECHC` Боевая лаборатория |
| `ForceShieldSpecial` | Силовое поле | ForceShield |  | `GASCEA` Штаб обороны |
| `GearChangeSpecial` | Остановка завода на ТО\nПополнение на $3000 | HunterSeeker | **мгновенное** | `NAINDP` Промышленный завод |
| `GlacialScreenSpecial` | Ледяной барьер | GenericWarhead |  | `GASCPF` Центр управления роботами |
| `GoldenWindSpecial` | Золотой ветер | Battery | **мгновенное** **долгое** | `FABLST` Взрывная печь |
| `GreatTempestSpecial` | Вершинный шторм | PsychicDominator |  | `FAELEV` Источник шторма |
| `HarbingerSpecial` | Штурмовик «Герольд» | SpyPlane |  | `FAHARB` Навигационная башня «Герольд» |
| `HijackersSpecial` | Аэродесантные угонщики | AmerParaDrop |  | `YACVLT` Модуль хаба: химический исследовательский блок |
| `HunterSeekerSpecial` | Роботы-охотники (макс. 5) | HunterSeeker | **мгновенное** | `GASCPF` Центр управления роботами |
| `IllusionSpecial` | Теневое окружение | GenericWarhead |  | `YATECH` Хаб «Пандора» |
| `InstantShelterSpecial` | Аварийный бункер | UnitDelivery |  | `NAPRIS` Полевое разведывательное управление |
| `IonStormSpecial` | — | LightningStorm |  | — |
| `IronCurtainSpecial` | Неуязвимость | IronCurtain |  | `NAIRON` Устройство «Железный занавес» |
| `IrradiateBetaSpecial` | Радиационная броня бета | GenericWarhead |  | `NANRCTUP` Ядерный преобразователь |
| `IrradiateSpecial` | Радиационная броня гамма | GenericWarhead |  | `NANRCTUP` Ядерный преобразователь |
| `KineticBarrierSpecial` | Кинетический барьер | GenericWarhead |  | `YAGVLT` Модуль хаба: генетический исследовательский блок |
| `KingsnakesSpecial` | Истребитель «Королевская змея» | UnitDelivery |  | `GACLAB` Экспериментальная платформа телепортации |
| `KnightfallSpecial` | Падение рыцарей | UnitDelivery |  | `FABARR_B` Улучшение казармы: протокол орбитальных капсул |
| `LibraCloneSpecial` | Клон Весов | AmerParaDrop |  | `YAPVLT` Модуль хаба: психический исследовательский блок |
| `LightningRodSpecial` | Громоотвод | UnitDelivery |  | `GASCEA` Штаб обороны |
| `LightningStormSpecial` | Гроза | LightningStorm |  | `GAWEAT` Устройство управления погодой |
| `MADMineSpecial` | M.A.D.-мина | UnitDelivery |  | `FABOID` Механический конструкт |
| `MagnetShiftSpecial` | Магнитный луч | UnitDelivery |  | `YAPVLT` Модуль хаба: психический исследовательский блок |
| `MaintenanceSpecial` | Обслуживание зданий | GenericWarhead |  | `CASTRF` Центр обслуживания техзданий |
| `MegaarenaSpecial` | Арена мегалодона | UnitDelivery |  | `FACYBR_B` Модуль расширения сетевого ядра |
| `MercurySpecial` | Лазерный удар «Меркурий» | EMPulse |  | `GAMERC` Терминал спутниковой системы «Меркурий» |
| `MotorAmbushSpecial` | Засада артиллерийского состава | UnitDelivery |  | `NATECHC` Боевая лаборатория |
| `MutationSpecial` | Генный взрыв | EMPulse |  | `YAGVLT` Модуль хаба: генетический исследовательский блок |
| `NanochargeSpecial` | Поле нановосстановления | HunterSeeker | **мгновенное** | `FANANO_B` Модуль расширения станка «Нановолокно» |
| `NanofiberSyncSpecial` | Синхронизация нановолокна | EMPulse |  | `FANANO` Станок «Нановолокно» |
| `NavalMineSpecial` | Морская мина | UnitDelivery |  | `NAYARD` Советская военно-морская верфь, `NAYARDAI` Советская военно-морская верфь |
| `NuclearPathSpecial` | Ядерный рывок | EMPulse |  | `NANRCTUP` Ядерный преобразователь |
| `NukeSpecial` | Тактический ядерный удар | MultiMissile |  | `NAMISL` Шахта тактических ядерок |
| `OldIronCurtainSpecial` | Неуязвимость | GenericWarhead |  | `NAICUR` Старое устройство «Железный занавес» |
| `OverchargeSpecial` | Магнитная перегрузка | GenericWarhead |  | `NATECHR` Дворец |
| `PackAttackSpecial` | Радиационный квадро-авиаудар | SpyPlane |  | `NANRCTUP` Ядерный преобразователь |
| `PaladinAidSpecial` | Подкрепление паладинов | UnitDelivery | **мгновенное** | `GACLAB` Экспериментальная платформа телепортации |
| `ParaDropSpecial` | Десантники | ParaDrop |  | `CAAIRP` Технический аэродром |
| `PostliftSpecial` | Хронтелепорт тип II | ChronoWarp |  | — |
| `PsychicDominatorSpecial` | Психическое подчинение | PsychicDominator |  | `YAPPET` Доминатор |
| `PsychicFlashSpecial` | Психический огонь | Battery | **мгновенное** **долгое** | `YATECH` Хаб «Пандора» |
| `QuickFortSpecial` | Быстрый танковый бункер | UnitDelivery |  | `YAVULT` Синтезатор |
| `RadAttackSpecial` | Радиационный авиаудар | SpyPlane |  | `NANRCTUP` Ядерный преобразователь |
| `RageInductorSpecial` | Ярость | GenericWarhead |  | `YAGNTC` Индуктор ярости |
| `RavenSpecial` | Разведывательный ворон | UnitDelivery |  | `YAPSIS` Радарная вращающаяся башня |
| `ReconSortieSpecial` | Разведывательный скан | SpyPlane |  | `FACYBR` Сетевое ядро |
| `RegenDrugsSpecial` | Восстанавливающее средство | GenericWarhead |  | `YAVULT` Синтезатор |
| `ReinfoPadSpecial` | Десант подкрепления | AmerParaDrop |  | `CATPAD` Техническая платформа подкреплений |
| `RepairDroneSpecial` | Ремонтный дрон | AmerParaDrop |  | `NAWEAP` Советский военный завод, `NAWEAPB` Советский военный завод |
| `RepairDronesSpecial` | Близнец-ремонтники | AmerParaDrop |  | `NAWEAP` Советский военный завод, `NAWEAPB` Советский военный завод |
| `RisenMonolithSpecial` | Быстрый обелиск | UnitDelivery |  | `YATECH` Хаб «Пандора» |
| `RuinerSpecial` | Подавляющий диск | UnitDelivery |  | `YAGVLT` Модуль хаба: генетический исследовательский блок |
| `SignalJammerSpecial` | Глушение сигнала | UnitDelivery |  | `FACYBR_B` Модуль расширения сетевого ядра |
| `SmokebombsSpecial` | Дымовая авиаударная | SpyPlane |  | `NATECHC` Боевая лаборатория |
| `SonarPulseSpecial` | Сонарный импульс | SonarPulse |  | `GAYARD` Союзная военно-морская верфь, `GAYARDAI` Союзная военно-морская верфь |
| `SpinbladeSpecial` | Ускоренная вращающаяся башня | UnitDelivery |  | `FACLDP` Башня «Пробивной шпиль» |
| `SpyPlaneSpecial` | Разведывательный самолёт | SpyPlane |  | `NARADR` Радарная станция |
| `SpySatSpecial` | Разведывательный спутник | PsychicReveal |  | `GAAIRC` Штаб союзных ВВС |
| `SweeperDropSpecial` | Аэродесантные дроны-сборщики | AmerParaDrop |  | `FANANO_B` Модуль расширения станка «Нановолокно» |
| `TankDropSpecial` | Аэродесантные танки | AmerParaDrop |  | `NATECHR` Дворец |
| `TargetPainterSpecial` | Захват цели | GenericWarhead |  | `GAMERC` Терминал спутниковой системы «Меркурий» |
| `TechMissileSpecial` | Ракетный удар | MultiMissile |  | `CAMISL` Техническая шахта ракет |
| `TerrorDropSpecial` | Десант террор-дронов | AmerParaDrop |  | `NATECHR` Дворец |
| `TickTrapSpecial` | Ловушка токсичных клещей | UnitDelivery |  | `YACVLT` Модуль хаба: химический исследовательский блок |
| `TimeFreezeSpecial` | Остановка времени | EMPulse |  | — |
| `ToxicStrikeSpecial` | Токсичный авиаудар | SpyPlane |  | `YACVLT` Модуль хаба: химический исследовательский блок |
| `VisionSpecial` | Психическое зрение | UnitDelivery |  | `YAPSIS` Радарная вращающаяся башня |
| `WallbusterSpecial` | Пробивная ракета | EMPulse |  | `NATEK` Атомное ядро |
| `WarpMinersSpecial` | Ультрадобывчик | UnitDelivery |  | `GACLAB` Экспериментальная платформа телепортации |
| `WonderDrugsSpecial` | Лечебное средство | GenericWarhead |  | `YAVULT` Синтезатор |
| `ZephyrBeaconSpecial` | Маяк-робот «Зефир» | UnitDelivery |  | `GASCPF` Центр управления роботами |

## Внутренние вспомогательные типы (26) — не в основной таблице

Нет ни `UIName`, ни привязки к зданиям — чистые внутренние секции-заглушки/триггеры (для скриптов,
ИИ или сюжетных событий). На панели игрока они никогда не появляются и **настраивать приоритет не нужно**.  

| Имя секции (эти ID в конфиге) | Название | Type | Статус | Здание-носитель |
|---|---|---|---|---|
| `ArsenalMedicSpawn` | — | UnitDelivery | **мгновенное** | — |
| `CeasefireSpawn` | — | UnitDelivery |  | — |
| `CeasefireSpecial` | — | GenericWarhead |  | — |
| `CSphereCloneSpecial` | — | ChronoSphere |  | — |
| `CWarpCloneSpecial` | — | ChronoWarp |  | — |
| `Deploy1Special` | — | HunterSeeker | **мгновенное** | — |
| `Deploy2Special` | — | HunterSeeker | **мгновенное** | — |
| `Deploy3Special` | — | HunterSeeker | **мгновенное** | — |
| `Deploy4Special` | — | HunterSeeker | **мгновенное** | — |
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

> Пример: `[CeasefireSpawn]` / `[Deploy1~4Special]` / `[DropPodSpawn1~4]` /
> `[Team1~4Special]` / `[WarheadSpecial1~4]` / разные `*CloneSpecial` и т.д.

## Намеренно скрытые (15) — `SW.ShowCameo=false`

Движок не рисует их cameo, и мы тоже не показываем. Но это **настоящие супероружия с названиями,
привязанные к реальным зданиям**, в основном эффекты для ИИ или сюжетных триггеров — не то же самое,
что «внутренние вспомогательные» выше:

| Имя секции (эти ID в конфиге) | Название | Type | Статус | Здание-носитель |
|---|---|---|---|---|
| `ConfusionGridSpawn` | Сетка путаницы | UnitDelivery |  | `FACONFS` Сетка путаницы |
| `CraneSpecial` | Ремонтный кран | EMPulse |  | `CAEXPS` Технический форпост расширения, `NADRON` Ремонтный кран |
| `CrateDropSpecial` | — | HunterSeeker | **мгновенное** | — |
| `CryomineSpawn` | Криомина | UnitDelivery |  | `GACRYOS` Криомина |
| `EliteReservesMessage` | — | HunterSeeker | **мгновенное** | `F_ERESB` |
| `EMPMineSpawn` | ЭМИ-мина | UnitDelivery |  | `NATRAPS` ЭМИ-мина |
| `FakeChemplugSpawn` | — | GenericWarhead |  | `YATXCH` Фальшивый хаб «Пандора» |
| `FauxDominatorSpecial` | Психическое подчинение | EMPulse |  | — |
| `GenomineSpawn` | Генная мина | UnitDelivery |  | `YAVNMMS` Генная мина |
| `IronGuardSpecial` | Стальной страж | EMPulse |  | `NAIRDM` Стальной страж |
| `KnightfallSpawn` | Падение рыцарей | DropPod |  | `FADROP` Маяк орбитальной капсулы |
| `PsychicBeaconSpecial` | Время до готовности психического маяка: | PsychicDominator |  | — |
| `ReproCashFix` | — | UnitDelivery |  | `FAREPR` Камера восстановления ресурсов |
| `StasisGridSpawn` | Сетка стазиса | UnitDelivery |  | `FAFILDS` Сетка стазиса |
| `TickTrapSpawn` | — | UnitDelivery | **мгновенное** | `YATUNL` Гнездо токсичных клещей |

## Дополнительные заметки

### Ни одного `Action=None`

Все 135 супероружий имеют ключ `Action`: `Custom` — 125; `IronCurtain` — 2;
`LightningStorm` — 2; `ChronoSphere` / `ChronoWarp` / `ForceShield` /
`Nuke` / `ParaDrop` / `PsychicDominator` — по 1; **`None` — 0**.

Поэтому критерий `Action=None` в проверке «стреляет по клику» в этом проекте **не срабатывает ни
разу**; реально работают `Type ∈ {HunterSeeker, Battery}` в связке с `SW.UseAITargeting`.

### 3 шт. с `UseChargeDrain=yes` (класс долгого действия)

| Имя секции | Название | Type | ChargeToDrainRatio | RechargeTime |
|---|---|---|---|---|
| `BlasticadeSpecial` | Взрывной барьер | **Firestorm** | .5 | 4 |
| `PsychicFlashSpecial` | Психический огонь | Battery | .25 | 6 |
| `GoldenWindSpecial` | Золотой ветер | Battery | .2 | 5 |

У всех трёх `ShowTimer=yes` + `SW.Unstoppable=yes`.

**Обратите внимание: `Type` у `BlasticadeSpecial` — `Firestorm`, а не `Battery`** — за счёт
`UseChargeDrain` + `ChargeToDrainRatio` он достигает того же эффекта, что и `Battery`,
но критерию «мгновенное» **не удовлетворяет**. То есть это «долгое, но не мгновенное», и он
фильтруется `DrainSupers=0`.

### Остались без названий

- **У 27 нет ключа `UIName`**: из них 26 также не привязаны ни к одному зданию (то есть «внутренние
  вспомогательные типы»). Исключения — `ReproCashFix` (привязан к `FAREPR`) и `TickTrapSpawn`
  (привязан к `YATUNL`) — названия нет, но здание их реально ссылается, поэтому по cameo они
  относятся к основной таблице / намеренно скрытым.
- **У 1 здания-носителя не находится названия**: `F_ERESB`. Это сам заглушечный объект —
  `Name=Fake Elite Reserves (Do Not Use)`, `UIName=NAME:DUMMYDUMMY`,
  `Selectable=no`, `Insignificant=yes`, `AIBuildThis=no`.
  Он существует только чтобы дать `EliteReservesMessage` точку привязки; это не здание, которое видит
  игрок, так что отсутствие названия — норма, **а не пропуск в таблице перевода**.
- **У 2 супероружий есть `UIName`, но ни одна CSF их не находит**:
  `IonStormSpecial` (`NAME:UltimaWeapon`), `CrateDropSpecial` (`NAME:CrateDrop`).
  Бинарная `ra2md.csf` в том же каталоге — нестандартный вариант CSF v3; по правилу «игру не
  реверсить» её не парсили, поэтому эти два названия **неизвестны, а не выдуманы**.
- **У 1 записи в CSF содержимое явно напутано**: `PsychicBeaconSpecial` →
  `距离心灵信标准备完成时间：` — в `UIName` затесалась строка таймера,
  по-видимому, проблема самих данных мода.
- Китайские записи `HunterSeekerSpecial` / `GearChangeSpecial` содержат скобки или перевод строки
  (`猎杀机器人（最多5架）` = «Роботы-охотники (макс. 5)» /
  `工厂停产维护\n资金增加$3000` = «Остановка завода на ТО\nПополнение на $3000») — ровно как в данных мода.  

### Три грабля при сканировании ini (все реально попадались)

1. **`2` в `SuperWeapon2=` — это не множественное число `s`**. Совпадение `SuperWeapons?` теряет
   весь второй слот и заодно ошибочно считает привязанные к нему супероружия «непривязанными» (из-за
   этого не хватало 25 штук).
2. **`SuperWeapons=` — список через запятую**. Взятие только первого токена теряет остальные
   супероружия того же здания (все 18 шт., например Радиационный квадро-авиаудар, как раз в
   множественной форме).
3. **Не переиспользовать `cur`, оставшийся от прошлой секции, в цикле**. При повторном скане файла
   забыть сбросить «текущую секцию» — и вся таблица привязок укажет на одно имя секции (из-за этого
   «здание-носитель» у всех супероружий отображалось как `VariableNames`).
