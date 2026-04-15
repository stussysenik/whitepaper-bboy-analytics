# Part XI: Honest Gaps, Failure Modes, and Unvalidated Claims

> *"What we know is a drop. What we don't know is an ocean."*

---

## G-01: Power Moves Are Unsolvable with Current Vision

**Status**: Hard limit. No workaround in current pipeline.

3D reconstruction (JOSH3, GVHMR) produces $\text{SNR}_{\text{deriv}} < 4.8$ dB for inverted/rotating poses. This means:

- Headspins: joints swap positions, root trajectory is circular (not vertical), SMPL body model assumes upright
- Windmills: continuous rotation with ground contact changes every 0.5s, CoM trajectory is chaotic
- 1990s: single-hand support, near-vertical body axis, rapid rotation ≈ 2–4 rev/s

The ice skater effect ($I \downarrow, \omega \uparrow, L \approx \text{const}$) is biomechanically correct but currently unmeasurable in breaking footage.

**Possible paths forward**:
1. Multi-view reconstruction (3+ camera angles reduce occlusion)
2. IMU-based measurement (bypasses vision entirely)
3. CoT-Pose decomposition: break rotation into canonical sub-poses and reasoning steps
4. AddBiomechanics musculoskeletal validation (ground reaction forces constrain $L$)

**None of these are implemented. This is future work.**

---

## G-02: Multi-Dancer Overlap Breaks the Pipeline

**Status**: Hard limit. Single-dancer assumption is architectural.

SAM 3 segments "a breakdancer" — but cannot distinguish bboy A from bboy B when they're in the same cypher. CoTracker3 can track multiple point sets, but the 3D reconstruction step (JOSH/GVHMR) requires single-person input.

**Workaround**: Manual segmentation of multi-person footage into single-person clips. Not scalable.

**Path forward**: MultiPhys (multi-person physics-aware estimation) exists in the literature but is not integrated.

---

## G-03: Low-Quality Audio Degrades the 8D Signature

**Status**: Partial limitation. Graceful degradation, not failure.

At 128kbps (typical YouTube):
- $D_3$ (vocal presence): HNR in 300–3400 Hz loses detail, but main vocal peaks remain
- $D_5$ (spectral flux): Fine spectral changes are compressed, reducing flux responsiveness
- $D_7$ (harmonic richness): Harmonic peaks above ~8kHz are attenuated or missing

The 8D engine degrades gracefully — it doesn't crash or produce garbage. But the hotness signal $H(t)$ compresses toward the mean, reducing the dynamic range that $\mu$ relies on for discrimination.

**Not measured**: We have not quantified the $\mu$ degradation curve vs. audio bitrate. This is an experiment we should run.

---

## G-04: Style Bias in $\mu$

**Status**: Known limitation, partially addressed.

$\mu$ rewards consistent BPM-aligned movement. Dancers who deliberately:
- Syncopate (hitting between beats)
- Dance to the "space between" (intentional lag)
- Emphasize off-beat elements (backbeat, upbeats)

...may score lower than their musicality warrants, because the fixed $\tau_{\max} = 200$ms window penalizes large intentional lags.

$\tau^*$ partially addresses this (negative $\tau^*$ = anticipation, positive = reaction). But the score does not capture the *quality* of being off-beat — whether it's intentional musical expression or simply being off rhythm.

**Not solved**. A style-aware extension would need:
- Per-genre calibration (hip-hop vs. funk vs. Latin)
- Syncopation detection (accenting weak beats)
- Qualitative assessment of "pocket" vs. "on-top" vs. "laid-back" timing

---

## G-05: BRACE Dataset Limitations

**Status**: Structural dependency. All experiments depend on BRACE.

BRACE (ECCV 2022) is the only labeled breaking dataset. Limitations:
- Red Bull BC One footage only (specific competition, elite dancers)
- No inter-annotator agreement scores published for all segment types
- Segment boundaries may not align perfectly with perceptual boundaries
- No ground-truth for musicality — only for segment types

**What we don't have**:
- Beginner/amateur footage (only elite dancers)
- Practice session footage (only competition)
- Non-Red Bull footage (no local/jam footage)
- Ground-truth musicality ratings from practitioners

If BRACE has systematic biases (e.g., segment boundaries consistently early or late), our $\mu$ results inherit those biases.

---

## G-06: No End-to-End Integration

**Status**: Honest admission. The whitepaper describes an integrated pipeline; the code exists as separate islands.

| Component | Working Code In | Integrated? |
|---|---|---|
| 8D Audio Features | MATLAB playground, artist-os-audio | Standalone |
| $\mu$ Cross-Correlation | lua-breaking, bboy-analytics | Standalone |
| Physics (COM, rotation) | lua-breaking, breaking-flashcards | Standalone |
| 2D Pose | breaking-flashcards (MediaPipe) | Standalone |
| Move Knowledge Pool | breakdex-flutter (Drift DB) | Standalone |
| 3D Pose | breakdex-flutter (CoreML stubs) | Stub only |
| TRIVIUM Scoring | breakdex-tauri (SPEC.md) | Spec only |

**No single script takes a video → produces a TRIVIUM score vector.** That integration is the next phase.

---

## G-07: SG Window Sensitivity Creates a Tension

**Status**: Validated tension, not a bug.

SG window $w=11$ gives $\mu=0.649$ but 91.3% beat alignment. SG window $w=31$ gives $\mu=0.380$ but only 23.2% beat alignment (EXP-007).

This means **the choice of smoothing parameter affects both the magnitude of $\mu$ and whether individual beats are resolved**. We chose $w=31$ as default because:
- It preserves move-level rhythm > 2.9 Hz
- It suppresses reconstruction noise to measurable levels
- Beat alignment can be assessed independently via beat utilization rate

But this is a hyperparameter, not a law of nature. Different smoothing choices will produce different $\mu$ values, and the community should be aware of this.

---

## G-08: $\mu$ and $S$ Are Likely Correlated

**Status**: Suspected but unvalidated.

Musicality coefficient $\mu$ and stability score $S$ both derive from the cross-correlation function $C(\tau)$. High $\mu$ implies that there's a strong peak; $S$ measures whether that peak persists across time windows. It would be surprising if they were independent.

**We have not computed the correlation between $\mu$ and $S$ across our experiments.** If they're highly correlated ($r > 0.8$), including both in TRIVIUM's Soul dimension effectively double-counts the same information.

**Remediation**: Run correlation analysis on all experiment data. If highly correlated, consider replacing $S$ with an independent metric (e.g., spectral flatness of $C(\tau)$, or kurtosis of the lag distribution).

---

## G-09: The Hotness Threshold Is Arbitrary

**Status**: By definition. $H > \bar{H} + \sigma_H$ selects the top ~16% by a Gaussian assumption.

This threshold identifies "hot" moments — where dancers should be doing something significant. But:
- The distribution of $H(t)$ is not necessarily Gaussian
- Some songs have flat energy landscapes (no "hot" moments by this definition)
- Some songs are uniformly "hot" (no quiet moments)
- The 16% threshold may not match practitioner intuition of "the drop" or "the peak"

**Alternative approaches not yet tested**:
- Adaptive thresholding based on song-specific distribution
- Beat-anchored hotness (mark a window as hot if it contains a strong beat)
- Practitioner-labeled "peak moments" as ground truth (requires new data collection)

---

## G-10: We Validated on 3 Dancers

**Status**: Small sample. Statistically significant but not comprehensive.

All $\mu$ experiments use three Red Bull BC One dancers: lil g, Neguin, Morris. These are elite practitioners. We do not know:
- How $\mu$ performs on intermediate or beginner dancers
- How $\mu$ varies across dance styles (bboy vs. bgirl, toprock-heavy vs. power-heavy)
- How $\mu$ performs on non-hip-hop genres (contemporary, waacking, house)

The 41× separation from random controls is robust. But the absolute value $\mu = 0.425 \pm 0.081$ should not be treated as a universal constant — it's specific to elite male breaking on funk/breakbeat music.

---

*This is not a footnote section. These gaps are central to understanding what the framework can and cannot do.*