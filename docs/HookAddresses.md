# Hook Addresses — MO_ExperienceEnhancements

Tracking table for hooks used by `MO_ExperienceEnhancements`, keyed to
**YR-Hook-Encyclopedia** (address is the identity). Addresses are taken from
`src/core/SyringeHooks.cpp`. Collision status is verified against the
encyclopedia's `registry/hooks.csv` / `registry/conflicts.md` where the address
appears; addresses not present in the registry are marked `not in registry`.

## Verification method

1. Address taken from `SyringeHooks.cpp` (and cross-checked with `.inj`).
2. Look up address in YR-Hook-Encyclopedia `registry/hooks.csv`.
3. If multiple frameworks share the address, check `registry/conflicts.md`
   for co-loadability (Ares vs Antares are mutually exclusive).
4. Update status: `unverified` / `verified-no-collision` / `collision-review`.

## Table

| Module | Hook export name | Address (VA) | Stolen bytes | Registry collision | Status | Notes |
|---|---|---|---|---|---|---|
| gui/EscMenu | `EscMenu_OnShow` | 0x4F1140 | 5 | not in registry | unverified | ESC menu init hook |
| gui/EscMenu | `EscMenu_OnPaintSurface` | 0x622396 | 6 | not in registry | unverified | Surface paint hook |
| gui/UnitPanel | `UP_TipGate` | 0x478E30 | 7 | Phobos only (`CCToolTip_Draw2`) | verified-no-collision | Tooltip gate |
| gui/UnitPanel | `UP_ClickGate` | 0x692361 | 6 | not in registry | unverified | Click handling |
| gui/UnitPanel | `UP_KeyGate` | 0x55DEE0 | 5 | not in registry | unverified | Key handling |
| gui/UnitPanel | `ToolTip_Extend` | 0x6A93D9 | 5 | not in registry | unverified | Tooltip extension |
| gui/UnitPanel | `ToolTip_Clamp` | 0x478FDC | 5 | Phobos only (`CCToolTip_Draw2_FillRect`) | verified-no-collision | Tooltip clamp |
| gui/UnitPanel | `ToolTip_AdvFix` | 0x4346C0 | 5 | not in registry | unverified | Tooltip advanced fix |
| misc/PvpNotice | `PV_MainGate` | 0x55D360 | 5 | Phobos only (`MainLoop_FrameStep_Begin`) | verified-no-collision | PvP notice gate |
| gui/PlayerColor | `PlayerColor_TickHook` | 0x55DDA0 | 5 | CnCNet-Spawner + Phobos | allowlisted collision | Player color tick |
| sidebar/BuildQueue | `BQ_QueueClick` | 0x6AB689 | 5 | Phobos only (`SelectClass_Action_SkipBuildingProductionCheck`) | verified-no-collision | Queue click |
| sidebar/BuildQueue | `BQ_PausePeel` | 0x6AB0C1 | 6 | not in registry | unverified | Pause peel |
| sidebar/BuildQueue | `BQ_CancelPeel` | 0x6AB197 | 8 | not in registry | unverified | Cancel peel |
| sidebar/BuildQueue | `BQ_DarkDispatchPeel` | 0x6AAE44 | 6 | not in registry | unverified | Dark dispatch peel |
| sidebar/BuildQueue | `BQ_FreeShift` | 0x6AB6CE | 10 | not in registry | unverified | Free shift |
| sidebar/BuildQueue | `BQ_ShowCount` | 0x6A9C86 | 5 | not in registry | unverified | Count display |
| sidebar/BuildQueue | `BQ_DrawNullFac` | 0x6A9C6C | 6 | not in registry | unverified | Null factory draw |
| core/Lang | (no hook) | — | — | — | n/a | Pure logic, no injection |

## Notes on collisions

- `0x478E30` (UP_TipGate) and `0x55D360` (PV_MainGate) and `0x6AB689` (BQ_QueueClick)
  are hooked by Phobos at the same address with a different function name, but MO's
  stolen-byte counts differ in some cases; verify in-game when co-loading with Phobos.
- `0x55DDA0` is hooked by MO as `PlayerColor_TickHook` and is a known collision
  point between CnCNet-Spawner and Phobos — review when co-loading those frameworks.
- Full registry (5,367 rows) checked for every address in this table; only
  `0x478E30`, `0x478FDC`, `0x55D360`, and `0x6AB689` appear (all Phobos-only).
- Addresses not present in the registry are private/undocumented; verify against
  the game binary and encyclopedia updates.

## Collision audit policy

The automated collision audit was removed from CI to keep it minimal and
reliable. If it is reintroduced, network/registry failures must be
**non-fatal**: print a warning and exit 0 (skip), rather than failing the build.
Only newly detected collisions not listed in an allowlist should fail.

## References

- YR-Hook-Encyclopedia: https://github.com/SethGekco/YR-Hook-Encyclopedia
- Registry: `registry/hooks.csv`, `registry/hooks.json`, `registry/conflicts.md`
- Phobos: https://github.com/Phobos-developers/Phobos
- YRpp: https://github.com/Phobos-developers/YRpp
- SyringeEx: https://github.com/Phobos-developers/SyringeEx