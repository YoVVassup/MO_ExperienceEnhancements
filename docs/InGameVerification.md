# In-Game Verification Checklist — MO_ExperienceEnhancements (dev)

Manual verification for the `MO_ExperienceEnhancements` DLL injected into
**Mental Omega 3.3.6** (`gamemd.exe`). Run after any change touching
localization, hooks, or rendering. Fill the result table at the end.

## 0. Prerequisites

- [ ] Mental Omega 3.3.6 installed; game launches without the mod.
- [ ] Injector available (SyringeEx recommended); `MOExperience.dll` in game folder.
- [ ] Clean game state (no leftover test saves/mods).
- [ ] Log file location known (if logging enabled).
- [ ] Baseline screenshots for comparison (optional).

## 1. Language switching (ESC menu)

- [ ] Launch game with mod; open ESC menu.
- [ ] Language selector shows 4 options: ZH / EN / RU / AUTO.
- [ ] Selecting EN updates all localized ESC menu strings immediately (or after reload trigger).
- [ ] Selecting RU shows Russian strings; no mojibake/garbled glyphs.
- [ ] Selecting ZH shows Chinese strings.
- [ ] Selecting AUTO follows system/game locale.
- [ ] Switching EN→RU→EN→ZH does not crash or leave stale mixed text.
- [ ] Missing key in selected locale falls back to EN (no empty/blank labels).
- [ ] No freeze/hitch during switch; game remains responsive.

## 2. UnitPanel tooltips

- [ ] Hover over units; tooltips render.
- [ ] Armor type labels (Armor1..Armor11) localized per selected language.
- [ ] TipOre…TipHeal tips localized and not truncated for long labels.
- [ ] "More" and "PerSec" labels localized.
- [ ] Long localized labels are not cut off (regression check for RenderLine/lstrlenW).
- [ ] Switching language and reloading panel updates tooltips without restart (if hot reload enabled).
- [ ] No crash when hovering units with missing localization keys.

## 3. PvP notices

- [ ] Trigger a PvP auto-message scenario.
- [ ] Message text matches selected language (RU text in RU mode).
- [ ] No garbled characters in chat/message area.
- [ ] Message appears once (no duplicate spam).
- [ ] Disabling/option (if any) suppresses the notice as expected.

## 4. Reload / hot reload

- [ ] Trigger reload (if implemented) updates EscMenu + UnitPanel + notice text.
- [ ] No stale cached strings after reload.
- [ ] Reload does not reset unrelated game state.

## 5. Stability & diagnostics

- [ ] No crash during 10+ minutes of normal play with mod.
- [ ] Log file (if enabled) contains no unexpected errors/warnings.
- [ ] No performance regression (frame pacing acceptable).

## 6. Result table

| Date | Tester | Build/commit | Language tests | UnitPanel | PvP notices | Stability | Notes |
|---|---|---|---|---|---|---|---|
| | | | Pass/Fail | Pass/Fail | Pass/Fail | Pass/Fail | |

## Notes

- Attach screenshots for any failure.
- If a test cannot be run (missing game/account), mark N/A and explain.
