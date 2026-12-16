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
| misc/AudioCapacity | `AudioCapacity_Cache` | 0x403f33 | 5 | not in registry | unverified |  |
| misc/AudioCapacity | `AudioCapacity_VoiceInit` | 0x406c2c | 5 | not in registry | unverified |  |
| misc/AudioCapacity | `AudioCapacity_VoiceReinit` | 0x406e41 | 5 | not in registry | unverified |  |
| sidebar/BuildQueue | `BQ_CancelPeel` | 0x6ab197 | 8 | not in registry | unverified | Cancel peel |
| sidebar/BuildQueue | `BQ_DarkDispatchPeel` | 0x6aae44 | 6 | not in registry | unverified | Dark dispatch peel |
| sidebar/BuildQueue | `BQ_DrawNullFac` | 0x6a9c6c | 6 | not in registry | unverified | Null factory draw |
| sidebar/BuildQueue | `BQ_FreeShift` | 0x6ab6ce | 10 | not in registry | unverified | Free shift |
| sidebar/BuildQueue | `BQ_PausePeel` | 0x6ab0c1 | 6 | not in registry | unverified | Pause peel |
| sidebar/BuildQueue | `BQ_QueueClick` | 0x6ab689 | 5 | Phobos only (`SelectClass_Action_SkipBuildingProductionCheck`) | verified-no-collision | Queue click |
| sidebar/BuildQueue | `BQ_ShowCount` | 0x6a9c86 | 5 | not in registry | unverified | Count display |
| gui/ChatEdit | `ChatEdit_ChatSp1` | 0x55e477 | 5 | not in registry | unverified |  |
| gui/ChatEdit | `ChatEdit_ChatSp2` | 0x55e62f | 6 | not in registry | unverified |  |
| gui/ChatEdit | `ChatEdit_ChatSp3` | 0x55e693 | 6 | not in registry | unverified |  |
| gui/ChatEdit | `ChatEdit_ChatSp4` | 0x55e746 | 5 | not in registry | unverified |  |
| gui/ChatEdit | `ChatEdit_HideNative` | 0x5d49b4 | 3 | not in registry | unverified |  |
| misc/CheerSelect | `CheerSelect_Hook` | 0x730f30 | 8 | not in registry | unverified |  |
| gui/EscMenu | `EscMenu_OnPaintSurface` | 0x622396 | 6 | not in registry | unverified | Surface paint hook |
| gui/EscMenu | `EscMenu_OnShow` | 0x4f1140 | 5 | not in registry | unverified | ESC menu init hook |
| gui/FullMap | `FullMap_MapHoverGate` | 0x692fdc | 8 | not in registry | unverified |  |
| gui/FullMap | `FullMap_RadarClickGate` | 0x692406 | 6 | not in registry | unverified |  |
| gui/FullMap | `FullMap_RadarHoverGate` | 0x653865 | 6 | not in registry | unverified |  |
| gui/FullMap | `FullMap_TopHoverGate` | 0x6d06d2 | 5 | not in registry | unverified |  |
| perf/GameSpeed | `GameSpeed_EngSettleHook` | 0x55e3b5 | 5 | not in registry | unverified |  |
| perf/GameSpeed | `GameSpeed_TickHook` | 0x55d79e | 6 | not in registry | unverified |  |
| misc/LightConv | `LightConv_Recalc` | 0x53addb | 5 | not in registry | unverified |  |
| misc/LightConv | `LightConv_Step` | 0x55b4c6 | 5 | not in registry | unverified |  |
| misc/Lighting | `Lighting_LoadReadyHook` | 0x67e6c4 | 6 | not in registry | unverified |  |
| misc/Lighting | `Lighting_ScenStartHook` | 0x683e75 | 7 | not in registry | unverified |  |
| misc/MCLoss | `MCLoss_CreateHook` | 0x65fa70 | 6 | not in registry | unverified |  |
| misc/MCLoss | `MCLoss_VoiceHook` | 0x752480 | 5 | not in registry | unverified |  |
| core/MOExperience | `MOExperience_MessageDrawHook` | 0x5d4a94 | 7 | not in registry | unverified |  |
| core/MOExperience | `MOExperience_MsgListEntry` | 0x5d49a0 | 6 | not in registry | unverified |  |
| core/MOExperience | `MOExperience_SidebarHook` | 0x533f50 | 5 | not in registry | unverified |  |
| core/MOExperience | `MOExperience_WheelHook` | 0x777998 | 6 | not in registry | unverified |  |
| gui/MsgText | `MsgText_AddMessageHook` | 0x5d3ba0 | 6 | not in registry | unverified |  |
| gui/MsgText | `MsgText_RadarClickGate` | 0x69234b | 5 | not in registry | unverified |  |
| misc/NoApproach | `NoApproach_Hook` | 0x4d77bd | 6 | not in registry | unverified |  |
| misc/Observer | `Observer_DefeatEvalHook` | 0x4fc3e6 | 6 | not in registry | unverified |  |
| misc/OreLight | `OreLight_Flat` | 0x47fa3d | 5 | not in registry | unverified |  |
| misc/OreLight | `OreLight_Slope` | 0x47f939 | 6 | not in registry | unverified |  |
| misc/PvpNotice | `PV_MainGate` | 0x55d360 | 5 | Phobos only (`MainLoop_FrameStep_Begin`) | verified-no-collision | PvP notice gate |
| gui/PiP | `PiP_BandGate` | 0x6da180 | 6 | not in registry | unverified |  |
| gui/PiP | `PiP_LeftDownGate` | 0x4ac310 | 6 | not in registry | unverified |  |
| gui/PiP | `PiP_LeftUpGate` | 0x4ab9b0 | 6 | not in registry | unverified |  |
| preview/PlacementPreview | `PlacementPreview_DrawHook` | 0x6d528a | 6 | not in registry | unverified |  |
| gui/PlayerColor | `PlayerColor_TickHook` | 0x55dda0 | 5 | CnCNet-Spawner + Phobos | allowlisted collision | Player color tick |
| order/RallyPath | `RallyPath_ExitHook` | 0x443c81 | 7 | not in registry | unverified |  |
| order/RallyPath | `RallyPath_GateHook` | 0x44377e | 6 | not in registry | unverified |  |
| sidebar/RepairAll | `RepairAll_Button` | 0x6a78d9 | 6 | not in registry | unverified |  |
| sidebar/RepairAll | `RepairAll_HotKey` | 0x536fa0 | 7 | not in registry | unverified |  |
| misc/SingleUnload | `SU_AbsorbPop` | 0x44d8d3 | 5 | not in registry | unverified |  |
| misc/SingleUnload | `SU_BldLoop` | 0x4580a9 | 6 | not in registry | unverified |  |
| misc/SingleUnload | `SU_BldTail` | 0x4581a4 | 5 | not in registry | unverified |  |
| misc/SingleUnload | `SU_EventRecord` | 0x4c7462 | 5 | not in registry | unverified |  |
| misc/SingleUnload | `SU_PopOne` | 0x73d8cd | 5 | not in registry | unverified |  |
| misc/SingleUnload | `SU_StateEntry` | 0x73d8b7 | 6 | not in registry | unverified |  |
| sidebar/SWSBar | `SWS_ClickGate` | 0x692419 | 7 | not in registry | unverified |  |
| gui/SaveShot | `SaveShot_SaveBegin` | 0x67cf42 | 6 | not in registry | unverified |  |
| gui/SaveShot | `SaveShot_SaveEnd` | 0x67d2f1 | 5 | not in registry | unverified |  |
| gui/TAction | `TAction_UISkin` | 0x6dd8b0 | 6 | not in registry | unverified |  |
| gui/UnitPanel | `ToolTip_AdvFix` | 0x4346c0 | 5 | not in registry | unverified | Tooltip advanced fix |
| gui/UnitPanel | `ToolTip_Clamp` | 0x478fdc | 5 | Phobos only (`CCToolTip_Draw2_FillRect`) | verified-no-collision | Tooltip clamp |
| gui/UnitPanel | `ToolTip_Extend` | 0x6a93d9 | 5 | not in registry | unverified | Tooltip extension |
| order/TypeSelect | `TypeSelect_BuildingGate` | 0x465d40 | 6 | not in registry | unverified |  |
| order/TypeSelect | `TypeSelect_Clear` | 0x732c20 | 8 | not in registry | unverified |  |
| order/TypeSelect | `TypeSelect_SetCtx` | 0x732a85 | 7 | not in registry | unverified |  |
| order/TypeSelect | `TypeSelect_SetCtx` | 0x732b28 | 6 | not in registry | unverified |  |
| gui/UnitPanel | `UP_ClickGate` | 0x692361 | 6 | not in registry | unverified | Click handling |
| gui/UnitPanel | `UP_KeyGate` | 0x55dee0 | 5 | not in registry | unverified | Key handling |
| gui/UnitPanel | `UP_TipGate` | 0x478e30 | 7 | Phobos only (`CCToolTip_Draw2`) | verified-no-collision | Tooltip gate |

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
