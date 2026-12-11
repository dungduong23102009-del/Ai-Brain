# Roblox “In This Town…” — regression log

Only observed issues are recorded as regressions. Unverified risks remain in QA as proposed checks, not as confirmed failures.

## RBX-001 — Vietnamese script/transcript token normalization
- **Date:** 2026-12-11.
- **Source:** inspection of the user-provided `animated-shorts-kit` v3 `code/src/engine/tools/timeline.py`.
- **Scope:** Roblox Vietnamese localization / timeline tooling.
- **Severity:** P1.
- **Symptom:** the original normalizer used `re.sub(r"[^a-z0-9']", "", s.lower())`. Precomposed Vietnamese characters with diacritics are outside ASCII and are removed, so script tokens can fail to match Whisper output; this can misplace shot starts and captions.
- **Cause:** token normalization was English/ASCII-only.
- **Prevention:** Unicode NFKD normalization, remove combining marks after decomposition, explicitly map `đ` to `d`, preserve original accented text in generated output, use UTF-8 file reads/writes, and report low match coverage.
- **Regression test:** synthetic Vietnamese script/transcript fixture with 17 syllable tokens including `ở`, `thị`, `trấn`, `tiếng`, `mình`, `đây`; expect 100% normalized token match, two shot markers and five Vietnamese caption groups.
- **Status:** `fixed-unverified` in the adapted kit candidate. The synthetic fixture passed; real Vibi/Whisper audio, names, code-switching and number normalization remain unverified.

## RBX-002 — Roblox characters bypass part of the generic stage gates
- **Date:** 2026-12-11.
- **Source:** inspection of the uploaded `code/src/engine/ENGINE.md` and `code/src/engine/check/gates.ts`.
- **Scope:** Roblox runtime and visual QA.
- **Severity:** P1.
- **Symptom:** the engine documentation states Roblox actors are staged through `SetAfter`, not through `stage.people[]`, and the generic gates do not see those characters yet. Therefore a generic gate PASS cannot prove all Roblox character collision, foot, hand, occlusion or camera constraints.
- **Cause:** Roblox actor staging is not fully integrated with the existing stage-based checker inputs.
- **Prevention:** keep manual Roblox frame-level QA mandatory; add dedicated checker integration before treating automated gate coverage as complete.
- **Regression test:** test a walk past another actor, wall, door and prop; foot plant across a walk; hand target contact; occlusion for five or more frames; camera crop/proximity; inspect contiguous native-rate frames at action boundaries.
- **Status:** `open`. No checker integration or Roblox render test was performed in this adaptation.
