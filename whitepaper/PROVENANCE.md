# Provenance

This repository is the canonical home for the MTS breaking analysis project.
Content arrives from multiple source repos and is tracked here.

## Source Repositories

| Repo | Location | Role | Pipeline Status |
|------|----------|------|-----------------|
| `dance-hit-audio-signature-matlab-playground` | `repos/` | 8D audio feature extraction (MATLAB reference) | **Working** — all 8 dims, hotness, DTW, blend ranking |
| `artist-os-audio` | `repos/` | Go CLI — operational 8D audio + hotness | **Working** — FFT, BPM, hotness scoring |
| `lua-breaking` | `repos/` | Love2D interactive explorer — mu viz, physics lib | **Working** — cross-correlation, COM, angular momentum |
| `breaking-flashcards` | `repos/` | Python — 2D pose (MediaPipe) + COM + segmentation | **Working** — real pose extraction, threshold segmentation |
| `breakdex-flutter` | `repos/` | Flutter app — move dictionary, FSRS, CoreML bridge | **Working** — 20+ tables, spaced repetition, Vision stubs |
| `breakdex-tauri` | `repos/` | Archived — TRIVIUM spec, Phoenix backend | **Spec only** — TRIVIUM definitions in SPEC.md |
| `rb-breakdex` | `repos/` | Ruby DSL — architecture meta-model | **Meta-tool** — no pipeline code |
| `godot-jolt-playground` | `repos/` | Godot game — frame-counted state machine | **Exploration** — temporal move modeling concept |
| `bboy-filter` | `repos/` | Browser AR — face nod detection (MediaPipe) | **Peripheral** — gesture concept only |
| `audion` | `repos/` | Chrome DevTools extension (upstream fork) | **Unrelated** — Web Audio debugging tool |

## Artifacts from autoresearch-playground

Imported 2026-04-15 from `~/Desktop/autoresearch-playground/`:

| Artifact | Source path |
|----------|------------|
| Whitepaper (11 sections + bib + figs) | `autoresearch-playground/whitepaper/` |
| Engine reference | `autoresearch-playground/engine/` |
| Algebra reference | `autoresearch-playground/algebra/` |
| Key experiments | `autoresearch-playground/experiments/{bboy-battle-analysis,...}` |

## Pipeline Component Map

| Component | Working Code In | Spec/Concept Only |
|-----------|----------------|-------------------|
| 3D Pose Estimation | breakdex-flutter (CoreML/Vision bridge) | — |
| Audio Feature Extraction (8D) | MATLAB playground, artist-os-audio | — |
| mu Musicality Coefficient | lua-breaking (interactive viz) | breakdex-tauri PRD |
| TRIVIUM Scoring | — | breakdex-tauri SPEC.md |
| Move Knowledge Pool | breakdex-flutter (Drift DB) | — |
| Physics (COM, energy, momentum) | lua-breaking, breaking-flashcards | — |
| Move Segmentation | breaking-flashcards | — |
| Hotness Scoring | MATLAB playground, artist-os-audio | — |
| DJ Blend Ranking | MATLAB playground | — |