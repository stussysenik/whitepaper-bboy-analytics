# Part X: Chain-of-Thought — Reasoning Provenance

> *"Show your work."*

Every claim in this framework traces through an explicit chain of reasoning back to specific evidence. No hidden steps, no authority arguments.

---

## COT-01: "$\mu$ measures musicality"

### Chain

1. **Movement energy $M(t)$ is derived from 3D joint velocities**
   - Source: JOSH3 (W-MPJPE 175mm) / GVHMR (W-MPJPE 274mm) reconstruct $\mathbf{J} \in \mathbb{R}^{F \times K \times 3}$
   - Validated on: SMPL body model, BRACE dataset (ECCV 2022) ground-truth annotations
   - Code: `audio_motion.py:movement_energy_signal`
   - Limitation: Inverted poses (power moves) degrade reconstruction — see COT-08

2. **Savitzky-Golay filtering preserves move-level rhythm while suppressing reconstruction noise**
   - Source: Signal processing literature; EXP-007 sensitivity sweep
   - $w=31$ at 30fps → effective cutoff ≈ 2.9 Hz
   - Human dance movement bandwidth: 0.5–3 Hz for gross body movement (toprock, footwork)
   - Validated: $\mu$ stable across $w \in [11, 31]$, degrades at $w=41$
   - Limitation: $w=31$ cuts signals above 2.9 Hz, which means fast hand movements may be attenuated

3. **Audio hotness $H(t)$ is derived from 8 psychoacoustic dimensions**
   - Source: MATLAB engine (`computeBassEnergy.m`, `computeBPM.m`, etc.)
   - Production implementation: `artist-os-audio` (Go)
   - Interactive validation: `lua-breaking` section 3.3
   - Each dimension has musicological justification (rhythm/timbral/physical layers)
   - Limitation: 128kbps audio (YouTube rips) loses spectral detail in $D_5$–$D_7$

4. **Cross-correlation $C(\tau)$ between $M(t)$ and $H(t)$ captures temporal alignment**
   - Source: Standard signal processing (Pearson correlation with lag sweep)
   - Bounded by $\tau_{\max} = 200$ms (human reaction time to musical beats)
   - Code: `audio_motion.py:_best_cross_correlation`
   - Interactive: `lua-breaking/lib/signal.lua` (interactive tau slider)

5. **$\mu = \max_\tau C(\tau)$ separates on-beat dancers from random motion by 41×**
   - Source: EXP-002 (lil g toprock: $\mu=0.418$), EXP-003 (random motion: $\mu \approx 0.01$)
   - Statistical validation: $p < 0.001$, Cohen's $d = 4.15$
   - Control: Permutation test against time-shuffled movement signals

### What this chain does NOT prove

- That $\mu$ captures *quality* of musical interpretation (syncopation, between-beat dancing)
- That $\mu$ generalizes beyond Red Bull BC One footage (3 dancers, specific genre)
- That the 8D audio features are the optimal set (they're musically grounded but not formally optimal)

---

## COT-02: "Power moves are unsolved"

### Chain

1. **Power moves involve axial rotation (headspins, 1990s, windmills)**
   - Source: Breaking practice, biomechanics literature, BRACE labels

2. **Rotating/inverted poses degrade 3D human pose estimation**
   - Source: GVHMR paper acknowledges degradation on non-upright poses
   - Source: JOSH3 paper — trained primarily on upright motion
   - Evidence: SMPL body model assumes feet-on-ground default pose

3. **$\text{SNR}_{\text{deriv}} < 4.8$ dB for power moves with both reconstructors**
   - Source: EXP-008
   - GVHMR: ~2.1 dB (below threshold)
   - JOSH: ~3.5 dB (below threshold)
   - Both fail the minimum signal quality requirement

4. **Without adequate SNR, velocity signals are dominated by reconstruction noise**
   - Math: When $\text{SNR} < 4.8$ dB, signal power < 3× noise power
   - Consequence: $M(t)$ during power moves is unreliable → $\mu$ is unreliable

5. **Therefore: mu measurements during power move segments must be flagged, not reported**
   - This is the honest limit. No workaround exists in the current pipeline.

### What could break this chain

- A reconstruction model trained specifically on inverted poses (CoT-Pose? AddBiomechanics?)
- IMU-based joint tracking (circumvents vision entirely)
- Multi-view reconstruction reducing occlusion

---

## COT-03: "TRIVIUM aligns with WDSF criteria"

### Chain

1. **WDSF judging criteria are: Technique, Variety, Performance, Musicality, Creativity, Performativity**
   - Source: WDSF Breaking for Paris 2024 rulebook

2. **TRIVIUM maps as follows:**
   - Body (40%) → Technique (execution, energy, coverage, cleanliness)
   - Soul (35%) → Musicality (mu, stability, lag, beat utilization)
   - Mind (25%) → Variety + Creativity (flow, vocabulary, entropy, energy arc)
   - Performance and Performativity are partially captured in coverage (stage use) and energy arc (dramatic structure)

3. **The mapping is not 1:1**
   - "Performativity" (charisma, crowd engagement, attitude) has NO quantitative proxy in TRIVIUM
   - "Creativity" is proxied by vocabulary diversity and transition entropy, but originality of invention is unmeasured
   - The weights (40/35/25) are initial defaults, not empirically validated

### What this chain does NOT prove

- That the weight split 40/35/25 is optimal (it's a reasonable starting point)
- That TRIVIUM captures everything judges evaluate (it explicitly doesn't capture performativity)
- That segment-appropriate scoring (toprock vs. power move vs. freeze) is correctly weighted

---

## COT-04: "96-dimensional move embeddings enable O(1) lookup"

### Chain

1. **Move signature $\mathbf{z}_{\text{move}} \in \mathbb{R}^{96}$** is composed of 64-dim pose PCA + 32-dim spectral FFT
   - Code: `signature.py:build_move_signature`
   - PCA captures dominant pose variation; FFT captures rhythm pattern

2. **FAISS enables O(1) approximate nearest-neighbor search**
   - Source: Facebook AI Research, FAISS library documentation
   -前提: embedding dimension is fixed (96), database is pre-indexed

3. **"Moves of the same type cluster tightly; moves of different types are well-separated"**
   - Source: §2.5.3 claims Euclidean distance discrimination
   - **NOT yet validated with real data** — this is a theoretical claim
   - Requires: labeled move dataset (from BreakDex or manual annotation)

### What this chain does NOT prove

- That 64 PCA components capture meaningful pose variation (could need more or fewer)
- That Euclidean distance is the right metric (cosine similarity may be better — §2.5.4 exists for this reason)
- That the embedding generalizes across dancers of different body sizes (scale normalization is applied but not validated)

---

## COT-05: "Audio timecode is the parent coordinate"

### Chain

1. **Dancers respond to music, not to frame boundaries**
   - Source: Every practitioner interview, cultural knowledge, WDSF rules (musicality is a judging criterion)

2. **Beats exist at fractional frame positions**
   - At 30 fps, a 120 BPM track has beats every 500ms = every 15 frames
   - But beats rarely align exactly to frame boundaries — a beat at 3.233s is at frame 97.0, but the actual beat may be at frame 96.99
   - BeatNet+ produces sub-frame beat timestamps with confidence scores

3. **Audio-video synchronization offset $\Delta_{\text{sync}}$ is nonzero for broadcast footage**
   - Direct capture: < 40ms (measured)
   - Broadcast: up to 200ms (reported in broadcast engineering literature)
   - This offset must be calibrated per source

4. **Therefore: all measurements are indexed by $t_{\text{audio}}$, not frame number**
   - This is an architectural decision, not just a mathematical convenience
   - It means the pipeline must have an audio processing step BEFORE any scoring can happen

### What this chain does NOT prove

- That $\Delta_{\text{sync}}$ is always measurable (for old footage, it may not be)
- That BeatNet+ is the best beat detector (it's the one we use; madmom, librosa, etc. exist)

---

## COT-06: "Angular momentum conservation distinguishes skill level in power moves"

### Chain

1. **Ice skater effect: $I(t)$ decreases → $\omega(t)$ increases, conserving $L(t)$**
   - Source: Conservation of angular momentum (classical mechanics)
   - Code: `rotation.py:angular_momentum`

2. **Well-executed 1990s show the expected pattern**
   - Source: Biomechanics literature on figure skating pirouettes
   - A tucking skater reduces $I$ by ~40% and $\omega$ increases proportionally

3. **BUT: 3D reconstruction during rotation has $\text{SNR} < 4.8$ dB (COT-02)**
   - Therefore: $I(t)$, $L(t)$, and $\omega(t)$ measurements during power moves are unreliable
   - The physics is correct; the measurement is not

4. **Angular momentum validation can only come from:**
   - Multi-view reconstruction (future)
   - IMU data (different sensor modality)
   - Simulated data with known ground truth (EXP-001 synthetic baseline)

### What this chain does NOT prove

- That we can currently measure angular momentum in real power moves (we can't, reliably)
- That the ice skater effect holds for breaking specifically ( empirically plausible but unvalidated)

---

## COT-07: "The 8D audio signature captures musically meaningful properties"

### Chain

1. **Each dimension has a musicological justification** (§2.2.4)
   - BPM stability, bass energy, vocal presence, beat strength, spectral flux, rhythm complexity, harmonic richness, dynamic range
   - These correspond to rhythm layer, timbral layer, physical layer

2. **The MATLAB engine implements each dimension independently**
   - Code: `computeBassEnergy.m`, `computeBPM.m`, etc.
   - Each is a well-defined DSP operation with documented input/output

3. **The Go implementation (`artist-os-audio`) produces equivalent results**
   - Cross-validated against MATLAB output
   - Production-ready, deployed as CLI

4. **Interactive validation exists** (`lua-breaking` section 3.3)
   - Users can adjust weights, see hotness change in real time
   - Tau slider shows how cross-correlation changes with lag

### What this chain does NOT prove

- That these 8 dimensions are the optimal set (information-theoretically)
- That uniform weights ($w_i = 1/8$) are optimal for any specific context
- That the hotness threshold $H > \bar{H} + \sigma_H$ correctly identifies "hot" moments (it identifies the top ~16% by definition; whether those are perceptually "hot" is a psychophysics question)

---

## COT-08: "BRACE ground truth is valid"

### Chain

1. **BRACE (ECCV 2022) provides segment annotations for Red Bull BC One footage**
   - Toprock, footwork, power move, freeze, transition
   - This is the only breaking-specific dataset with labeled segments

2. **All mu experiments use BRACE annotations**
   - EXP-002 through EXP-009 depend on BRACE for ground truth

3. **If BRACE has labeling bias, so do our results**
   - Possible biases: segment boundaries may be imprecise, labels may miss transitional states, inter-annotator agreement is not reported for all segments

4. **We have no alternative ground truth**
   - No other dataset with labeled breaking segments exists
   - Manual annotation by practitioners would be ideal but is not available in the quantities needed

### What this chain does NOT prove

- That BRACE annotations are error-free (they almost certainly aren't)
- That results generalize beyond Red Bull BC One footage (specific competition, specific camera angles)

---

## COT-09: "The score is vector-valued, never collapsed"

### Chain

1. **Two dancers with the same total score can have completely different profiles**
   - Example: Power specialist ($\mu=0.22$, coverage=0.8, energy=High, flow=Low) vs. Musicality specialist ($\mu=0.65$, coverage=0.3, energy=Medium, flow=High)

2. **Collapsing to a single number destroys this information**
   - This is a design principle, not a theorem

3. **TRIVIUM preserves the vector: $(\mu, S, A_{\text{cov}}, E_k, F, \tau^*)$**
   - Each component is independently interpretable
   - The weight split (40/35/25) produces a composite only for ranking, not for understanding

### What this chain does NOT prove

- That the 6 components are sufficient (they may not capture performativity, originality)
- That the components are uncorrelated ($\mu$ and $S$ are likely correlated — high stability often accompanies high musicality)

---

*Every chain is testable. Every link has a code reference. Every limitation is stated.*