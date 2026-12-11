# Roblox “In This Town…” — 3D story shorts

**Style ID:** `roblox-town-3d`  
**Aliases:** Roblox lore shorts; “In This Town…” Roblox story  
**Status:** `draft` — style structure documented from a user-provided skill package; no Motion video render or user aesthetic approval is recorded.  
**Scope:** independent style profile. Do not inherit the 2.5D stick-figure look.

## Provenance and confidence

Based on the user-provided `Episode 4 - Roblox Kit (Skill v3 + Master Prompt)` ZIP, including `animated-shorts-kit` v3, its Roblox story references, code map and example project descriptions. The uploaded README attributes the kit to Version Six videos 1–4. The source claims measurements across 61 Roblox shorts; those measurements were not independently reproduced in this review.

The user also supplied a YouTube reference (`zftGKJcFh7A`). The video page and transcript were not accessible during this review, so no visual/audio observations are attributed to that video.

## Purpose and audience

Short-form fictional lore stories built around a single strange rule in a Roblox-like 3D world. Typical audience is younger viewers; the source story formula frames the narrator as a child around 11–13. Keep fears, humour and stakes age-appropriate. This is a fictional storytelling format, not a factual explainer by default.

## Visual identity

- Roblox-inspired 3D characters in a coherent stylized town.
- Character forms, proportions, clothing, hair, expressions and props follow the Roblox character bank and `code/src/engine/chars/roblox.tsx`.
- The base world includes a suburban street, houses, intersections, water tower, church, power poles, trees, lamps, shop fronts, a full house, small rooms and an ice-cream truck.
- Use believable materials (brick, siding, wood, fabric, glass) and small purposeful set details; avoid a row of visually identical blank houses.
- Keep the hero object or threat readable and visually dominant.
- The source kit has day, room and night lighting variants: `rbxsoft`, `rbxday`, `rbxdayin`, `rbxhouse`, `rbxnight`, `rbxkitchen`.
- Do not use Ricks Clips Lite/Full premium lighting on Roblox scenes.

## Story identity

Core arc:
1. “In this town…” / “Ở thị trấn này…” + one strange rule immediately.
2. Show the cost of breaking the rule by roughly 10 seconds.
3. Give 3–5 visual examples of how the rule shapes the world.
4. Emphasize the one rule.
5. Reveal the narrator/hero as the weakest or strangest case.
6. Plant advice from a parent/grandparent.
7. Introduce an inciting event.
8. Escalate into a crisis where ordinary solutions fail.
9. Resolve with a visible twist connected to the hero’s weakness or planted advice.
10. End with a short callback to the rule.

Source target: at least 60 seconds, commonly 1:45–2:40. Treat the original 3.4–4.0 English words/second and 2.3–2.8 whole-video words/second as source-specific measurements, not Vietnamese timing targets.

For Vietnamese scripts:
- Prefer a short rule that can be spoken naturally in 3–5 seconds; 8–14 syllables is a writing heuristic, not a hard limit.
- Do not count whitespace-separated Vietnamese syllables as English-style words.
- Narrator pronouns, character address and dialogue register must remain consistent.
- The story must sound native when read aloud; do not translate English sentence structure literally.
- A Vietnamese narration does not automatically localize the story setting to Vietnam.

## Camera and editing

- Pick one reference channel/look per video if the user requests channel matching (e.g. Noobified, R6Rants or SensBlox). Their camera, caption and lighting approaches are distinct; do not blend them by default.
- One shot per sentence is a planning heuristic, not an absolute cut rule. A semantic beat may use a continuous camera move.
- Put the rule object or threat prominently in the hook. Use close-ups/push-ins for rule, cost and twist.
- Keep camera at a motivated subject height; eye-level framing can make a threat feel larger.
- Each shot needs a story reason and clear entrance/exit continuity.
- Build only the first ~10 seconds before extending to the full film.

## Voice and audio

- In Motion, inherit `MOTION/VOICE_POLICY.md`: Vibi is the primary voice provider for all voiced styles. Verify actual availability, model, voice ID, language support and supported delivery tags. Obtain approval before paid synthesis.
- Do not automatically fall back to ElevenLabs, Piper or another provider.
- The source kit's `pitch ×1.36 / speed ×1.25` is a measured processing experiment, not a default. For Vietnamese, A/B test carefully because pitch/speed processing can damage tone contours and intelligibility.
- Align captions and lip sync from the final processed audio. Re-run transcript/timing after any retake.
- Keep narration intelligible; match SFX to the physical action and material. Do not add a loud “boom” to every reveal.
- Measure loudness and true peak on the final encoded mix; do not treat the source kit's LUFS target as universal.

## Vietnamese localization

Use the kit's `references/roblox/R8_VIETNAMESE_LOCALIZATION.md` as the detailed standard:
- Native Vietnamese syntax, consistent pronouns and natural dialogue.
- Glossary for Roblox terms, names, numbers, units and English code-switching.
- Preserve diacritics and validate fonts/caption rendering.
- Group caption tokens by semantic phrase; Whisper token boundaries are often syllables, not lexical words.
- Keep setting localization separate from narration language.
- Use Whisper Vietnamese language mode and manually review low-confidence alignments.

## Technical pipeline and limitations

- Runtime: Three.js + React Three Fiber + Remotion, TypeScript; supporting Python/ffmpeg tools.
- Example projects: `03_roblox_10s` (starter), `02_roblox_midnight`, `04_roblox_day_house`.
- Existing generic hard gates cover logic/floor/framing for staged actors, but the engine notes Roblox characters inserted through `SetAfter` are not fully represented in `stage.people`. Manual Roblox QA is mandatory until checker coverage is extended.
- `timeline.py` in the Vietnamese kit adaptation normalizes Unicode diacritics, accepts optional `vi` mode and warns when script/transcript token match is low. A synthetic fixture passed; real Vibi/Whisper audio remains untested.
- Preserve the original v3 package for rollback. Do not claim the codebase or sample videos were fully reinstalled/rendered unless that work is actually performed.

## Boundaries and non-inheritance

- This profile does not inherit `stick-figure-2p5d` character cards, warm premium lighting, Ricks Clips camera measurements, story formula or caption defaults.
- It does not inherit `explainer3d-cutaway` photoreal cutaway conventions.
- Reuse shared Three.js/Remotion engine components only when technically compatible.
- Do not copy third-party channel characters, assets, scripts, music or exact shot sequences.
- No global Motion default style exists; select this style only when the user chooses it for the current video.
