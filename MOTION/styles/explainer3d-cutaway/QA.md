# QA — 3D Cutaway Explainer
G0: resolved style, latest SHA, claim sheet (CE-008), rights, approved budget & provider capability (CE-004/009), no private assets in public repo.
G1: script/say/timed-token exact match under reviewed normalization; monotonic audio timestamps, actual duration, no stale cue after retake (CE-002). Offline structural helper does not verify speech waveform.
G2: approved per-entity reference crops, shot state/scale/material map, no duplicate people, text artifacts or above/below-ground discontinuity; cutaway corresponds to actual mechanism (CE-001/010).
G3: 2–3 representative clips or CGI proofs, exact endpoint when required, native fps playback; verify actions, physical causality, morphology and camera joins; backend render modes implemented (CE-003/006).
G4: shot/cue/asset manifest; version and resume, budget/ledger reconciliation, fail-fast, encoder status (CE-004/005). No unapproved regeneration.
G5: final caption Vietnamese diacritics/meaning, readable contrast and face/evidence safe zones; actual cut and Foley cue timing; audible VO, no hard clip, encoded LUFS/dBTP; listen with music and without (CE-006/007).
G6: ffprobe dimensions/fps/duration/streams, full decode, expected frame count, native start/mid/end and joins, normal-speed viewing with and without sound. No hidden watermark, factual errors, or false "native 1080p" claims (CE-005/008/009). P0 open blocks final.
G7: versioned media, source/claim/voice/rights/receipt manifests, QA evidence and open risks; handoff style ID and SHA. Technical pass != aesthetic approval.
Static adaptation checkpoint 2026-12-11: 7 supplied Python files AST parsed; contact sheet sampled; original video/audio absent. Local original offline validator tested 9 cases: valid draft/alignment, same-count wrong tokens, duplicate ID, cast conflict, invalid tempo, nonmonotonic timestamps, invalid render mode, missing approved budget limit. All expected outcomes passed. No provider integration or render tested.

Voice gate (GL-002): verify Vibi provenance or documented user-approved exception, role-specific voice mapping, authorized credit spend and actual listening/alignment. Preserve approved audio; no automatic fallback.
