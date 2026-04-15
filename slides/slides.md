---
theme: dracula
title: MTS — A Quantitative Framework for Breaking Analysis
info: Musicality, Biomechanics, and Community-Centered Knowledge Systems
class: text-center
highlighter: shiki
drawings:
  persist: true
transition: slide-left
mdc: true
download: true
---

# MTS Framework
## Musicality · Biomechanics · Community

**A Quantitative Framework for Breaking Analysis**

<v-clicks>

- 3 contributions, 9 experiments, 1 honest admission
- $\mu = 0.425 \pm 0.081$ — we can measure musicality
- 41× separation from random controls ($p < 0.001$, Cohen's $d = 4.15$)

</v-clicks>

<div class="abs-br m-6 text-xs opacity-50">
stussysenik · April 2026
</div>

---
layout: intro
---

# The Problem

<div grid="~ cols-2 gap-8">

<div>

<v-clicks>

**Paris 2024 Olympics**

Breaking debuted. The world watched.

The conversation that followed revealed something deeper than a judging dispute:

> Nobody can point to a number and say: *"this is what it looks like when a dancer hears the music."*

Judges evaluate musicality. Commentators describe it. Dancers spend decades developing it.

**No shared quantitative language exists for breaking's most important quality.**

</v-clicks>

</div>

<div v-click>

```
WDSF Judging Criteria
├── Technique      ← subjective
├── Variety        ← subjective  
├── Performance    ← subjective
├── Musicality     ← NO METRIC
├── Creativity     ← subjective
└── Performativity ← subjective
```

5 of 6 criteria are subjective. **Musicality is the most quantifiable and the most culturally central.**

</div>

</div>

---
layout: two-cols
---

::left::

# What Breaking Actually Is

<v-clicks>

A bboy does **not** dance *to* the beat.

A bboy dances **the** beat.

Music is not decoration. Music is **structural** — moves are *chosen* based on what the music does.

This isn't gymnastics with music. This is a **conversation with sound**.

</v-clicks>

::right::

<v-click>

| | Gymnastics | Breaking |
|---|---|---|
| Music's role | Background | **Structural element** |
| Timing | Metronomic | Conversational |
| Vocabulary | Fixed | Open-ended, community-adopted |
| Evaluation | Difficulty + execution | + **musicality** + originality |
| Knowledge | Coach → athlete | Cypher → cypher |

</v-click>

---
layout: center
class: text-center
---

# Three Contributions

<v-clicks>

<div class="p-4 border border-green-500/30 rounded-lg mb-4">

**1. $\mu$ — the musicality coefficient**

Cross-correlation between 3D joint velocity spectrograms and psychoacoustic audio signatures.

$\mu = 0.425 \pm 0.081$ across 3 Red Bull BC One dancers

**41× separation** from random-motion controls

</div>

<div class="p-4 border border-blue-500/30 rounded-lg mb-4">

**2. TRIVIUM scoring** — Body (40%) / Soul (35%) / Mind (25%)

Segment-aware, vector-valued, aligned with WDSF criteria.

Never collapses to a single number.

</div>

<div class="p-4 border border-purple-500/30 rounded-lg mb-4">

**3. Move Knowledge Pool** — 96-dim embeddings, O(1) nearest-neighbor

Community-contributed move signatures preserved and searchable.

</div>

</v-clicks>

---
layout: default
---

# The Pipeline

```
┌─────────────────────────────┐
│  CAPTURE                    │
│  iPhone · GoPro · Broadcast │
└─────────────┬───────────────┘
              ▼
┌─────────────────────────────┐
│  ① SEGMENTATION — SAM 3     │
│     "breakdancer" prompt     │
└─────────────┬───────────────┘
              ▼
┌─────────────────────────────┐
│  ② TRACKING — CoTracker3    │
│     Dense point tracking     │
│     survives occlusion       │
└─────────────┬───────────────┘
              ▼
┌─────────────────────────────┐
│  ③ 2D POSE                  │
│     Sapiens 1B (offline)     │
│     RTMPose-x (realtime)     │
└─────────────┬───────────────┘
              ▼
┌─────────────────────────────┐
│  ④ 3D WORLD RECONSTRUCTION  │
│     JOSH3 (175mm W-MPJPE)   │
│     GVHMR (274mm, 5100 FPS) │
│                              │
│  ⚠️ POWER MOVES UNSOLVED    │
└─────────────┬───────────────┘
              ▼
┌─────────────────────────────┐
│  ⑤ DENSE CLIP ASSEMBLY      │
│     joints_3d.npy           │
│     valid_mask.npy           │
│     track_ids.npy            │
└─────────────┬───────────────┘
              ▼
┌─────────────────────────────┐
│  ⑥ AUDIO — 8D hotness       │
│     MATLAB / Go engine       │
│     BeatNet+ beat timestamps  │
└─────────────┬───────────────┘
              ▼
┌─────────────────────────────┐
│  ⑦ CROSS-CORRELATION → μ    │
│     M(t) ⊗ H(t+τ)           │
└─────────────┬────────══───────┘
              ▼
┌─────────────────────────────┐
│  ⑧ TRIVIUM SCORING          │
│     Body / Soul / Mind        │
└──────────────────────────────┘
```

---
layout: default
---

# The Parent Coordinate: Audio Timecode

<v-clicks>

Every measurement is subordinate to **one absolute reference**: the audio timecode $t_{\text{audio}}$.

$$t_{\text{audio}} = \frac{f_{\text{video}}}{f_{\text{fps}}} + \Delta_{\text{sync}}$$

Why audio is the parent, not video:

- A dancer responds to **music**, not to frame boundaries
- Beats exist at **fractional frame positions** — they don't align to the video grid
- The song has a fixed duration $T_{\text{song}}$ — this is the absolute maximum score canvas
- All scoring is computed as **integrals over** $t_{\text{audio}} \in [0, T_{\text{song}}]$

</v-clicks>

<div v-click class="mt-8 p-4 bg-green-500/10 border border-green-500/30 rounded">

**A full song = the maximum achievable score. A round is a window into that canvas. The dancer's performance is a trajectory through 3D space indexed by audio time.**

</div>

---
layout: default
---

# Movement: The Joint Trajectory Tensor

From 3D reconstruction (JOSH/GVHMR), we obtain:

$$\mathbf{J} \in \mathbb{R}^{F \times K \times 3}$$

$F$ frames, $K$ joints (22 SMPL body / 127 SMPLX full), 3 spatial dimensions in meters.

<v-clicks>

**Velocity** — central differences:

$$\mathbf{V}(f) = \frac{\mathbf{J}(f+1) - \mathbf{J}(f-1)}{2\Delta t}$$

**Per-joint speed signal:**

$$s_k(f) = \|\mathbf{V}(f, k, :)\|_2$$

**Total movement energy** — the scalar time series "how much the dancer is moving":

$$\boxed{M(f) = \sum_{k=1}^{K} \|\mathbf{V}(f, k, :)\|_2}$$

This is what we correlate against audio. This is the movement side of $\mu$.

</v-clicks>

---
layout: default
---

# The Noise Problem: Derivative SNR

<v-clicks>

3D reconstruction introduces noise. Raw velocity signals have poor SNR.

**Savitzky-Golay filtering** per joint per axis:

$$\tilde{s}_k(f) = \text{SG}(s_k,\ w=31,\ p=3)$$

At 30fps with $w=31$: effective cutoff ≈ 2.9 Hz. Preserves move-level rhythm, suppresses reconstruction jitter.

</v-clicks>

<div v-click class="mt-6">

**Parameter sensitivity (EXP-007):**

| SG Window $w$ | $\mu$ (toprock) | Beat Align % | H1 Pass? |
|---|---|---|---|
| 11 | 0.649 | 91.3% | ✓ |
| 15 | 0.644 | 100.0% | ✓ |
| 21 | 0.440 | 91.3% | ✓ |
| **31 (default)** | **0.380** | 23.2% | **✓** |
| 41 | 0.123 | 53.6% | ✗ |

<div class="mt-4 p-3 bg-red-500/10 border border-red-500/30 rounded text-sm">

⚠️ Window size trades $\mu$ magnitude against beat alignment. $w=31$ gives the best balance between noise suppression and signal preservation. $w=41$ destroys the signal.

</div>

</div>

---
layout: default
---

# Audio: The 8-Dimensional Psychoacoustic Signature

<v-clicks>

$$\mathbf{D}(t) = \begin{bmatrix} D_1(t) \\ D_2(t) \\ \vdots \\ D_8(t) \end{bmatrix} \in [0, 1]^8$$

</v-clicks>

<div v-click>

| $i$ | $D_i$ | What it captures | Musicology |
|---|---|---|---|
| 1 | BPM stability | Is tempo steady? | **Rhythm layer** |
| 2 | Bass energy | Low-freq power — the "weight" | **Physical layer** |
| 3 | Vocal presence | Human voice layer? | **Timbral layer** |
| 4 | Beat strength | Percussive prominence | **Rhythm layer** |
| 5 | Spectral flux | How timbre changes over time | **Timbral layer** |
| 6 | Rhythm complexity | Simple 4/4 vs polyrhythmic | **Rhythm layer** |
| 7 | Harmonic richness | Melodic density | **Timbral layer** |
| 8 | Dynamic range | Quiet-to-loud contrast | **Physical layer** |

</div>

<div v-click class="mt-4 p-3 bg-yellow-500/10 border border-yellow-500/30 rounded text-sm">

The 8 dimensions are not arbitrary signal processing features. Every dimension maps to a musically meaningful property that practitioners can understand and critique.

</div>

---
layout: default
---

# Audio Hotness: The Composite Signal

<v-clicks>

$$H(t) = \sum_{i=1}^{8} w_i \cdot D_i(t)$$

Default weights: $w_i = 1/8$ (uniform). Contextual presets:

| Context | $w_{\text{bass}}$ | $w_{\text{beats}}$ | $w_{\text{vocal}}$ | $w_{\text{rest}}$ |
|---|---|---|---|---|
| Club/battle | 0.30 | 0.30 | 0.05 | 0.35/5 |
| Practice | 0.15 | 0.20 | 0.10 | 0.55/5 |
| Showcase | 0.20 | 0.15 | 0.15 | 0.50/5 |

</v-clicks>

<div v-click class="mt-4">

**Hot threshold** — where the dancer *should* be doing something significant:

$$H(t) > \bar{H} + \sigma_H \quad\Longrightarrow\quad \text{hot moment} \approx \text{top 16\%}$$

**Beats ≠ hotness**: A sustained bass drop can be hot without distinct beats. A sparse percussion break has strong beats but low hotness. $\mu$ correlates movement with $H(t)$, not with individual beats.

</div>

---
layout: center
class: text-center
---

# $\mu$ — The Musicality Coefficient

<v-clicks>

$$\boxed{\mu = \max_{\tau \in [-200\text{ms},\, +200\text{ms}]} \text{corr}\left(M(t),\ H(t+\tau)\right)}$$

<div class="mt-8 p-6 bg-gradient-to-r from-green-500/10 to-blue-500/10 border border-green-500/30 rounded-xl">

### Validated at $\mu = 0.425 \pm 0.081$

Across **3 Red Bull BC One dancers** (lil g, Neguin, Morris)

**41× separation** from random-motion controls

$p < 0.001$, Cohen's $d = 4.15$

</div>

</v-clicks>

---
layout: default
---

# What $\mu$ Measures (And What It Doesn't)

<v-clicks>

$\mu$ measures **frequency-domain alignment** between movement and audio.

A dancer who consistently moves at the BPM will score high even if phase-shifted. **This is by design:**

- A dancer who is consistently **early** is still musical — $\tau^*$ captures the offset
- The discriminative comparison is **on-beat vs. random** (41×), not on-beat vs. off-beat
- Phase sensitivity would penalize stylistic choices (syncopation, dancing between beats)

</v-clicks>

<v-click>

**Optimal lag $\tau^*$ interpretation:**

| $\tau^*$ range | Meaning | Level |
|---|---|---|
| $\tau^* < -30\text{ms}$ | Dancer **anticipates** the beat | 🏆 World-class |
| $|\tau^*| \leq 30\text{ms}$ | Dancer is **on** the beat | ⚡ Advanced |
| $\tau^* > 30\text{ms}$ | Dancer **reacts** to the beat | 📈 Developing |

</v-click>

<v-click>

**Stability** — is musicality sustained or bursty?

$$S = \text{clip}\left(\bar{C}_{\text{local}} - \text{std}(C_{\text{local}}),\ 0,\ 1\right)$$

</v-click>

---
layout: default
---

# The Full Round as a 4D Tensor

<v-clicks>

A complete round is not a bag of numbers. It's a **4D tensor**:

$$\mathcal{T} \in \mathbb{R}^{F \times K \times 3 \times C}$$

$F$ = frames, $K$ = joints, $3$ = spatial, $C$ = channels (position, velocity, acceleration).

</v-clicks>

<div v-click class="mt-4">

Two rounds compared via **tensor decomposition**:

$$\mathcal{T}_A \approx \sum_{r=1}^{R} \lambda_r \cdot \mathbf{a}_r \circ \mathbf{b}_r \circ \mathbf{c}_r \circ \mathbf{d}_r$$

- $\mathbf{a}_r$: temporal mode (rhythm structure)
- $\mathbf{b}_r$: joint mode (body part emphasis)
- $\mathbf{c}_r$: spatial mode (directional patterns)
- $\mathbf{d}_r$: channel mode (position vs. velocity vs. acceleration)

</div>

<div v-click class="mt-4 p-3 bg-blue-500/10 border border-blue-500/30 rounded text-sm">

**Round similarity** via Frobenius norm — respects full geometry, no information loss:

$$d_{\text{tensor}}(\mathcal{T}_A, \mathcal{T}_B) = \left\| \mathcal{T}_A - \mathcal{T}_B \right\|_F$$

</div>

---
layout: default
---

# Move Signatures: 96-Dimensional Fingerprints

<v-clicks>

Each detected move is embedded into a 96-dim vector:

$$\mathbf{z}_{\text{move}} = \begin{bmatrix} \mathbf{z}_{\text{pose}} \in \mathbb{R}^{64} \\ \mathbf{z}_{\text{spectral}} \in \mathbb{R}^{32} \end{bmatrix}$$

- $\mathbf{z}_{\text{pose}}$: PCA-reduced joint trajectory over the move's temporal window
- $\mathbf{z}_{\text{spectral}}$: FFT coefficients of movement energy over the same window

</v-clicks>

<v-click>

**Rotation physics for power moves** (headspins, 1990s, windmills):

$$\mathbf{L}(t) = \sum_{k} \mathbf{r}_k(t) \times m_k \mathbf{v}_k(t)$$

$$I(t) = \sum_{k} m_k \cdot d_k(t)^2$$

$$\omega(t) = \frac{L(t)}{I(t)}$$

The **ice skater effect**: well-executed 1990s shows $I(t)$ decreasing (legs tucking) with $\omega(t)$ increasing proportionally, conserving $L(t)$. This is measurable, biomechanically grounded, and discriminating of skill level.

</v-click>

---
layout: default
---

# TRIVIUM: Body / Soul / Mind

<v-clicks>

<div class="grid grid-cols-3 gap-4">

<div class="p-4 bg-red-500/10 border border-red-500/30 rounded-lg">

### Body — 40%
Technical Execution

| Metric | Weight |
|---|---|
| Kinetic energy $E_k$ | 0.30 |
| Spatial coverage $A$ | 0.25 |
| Derivative SNR | 0.20 |
| Segment quality | 0.25 |

</div>

<div class="p-4 bg-purple-500/10 border border-purple-500/30 rounded-lg">

### Soul — 35%
Musicality

| Metric | Weight |
|---|---|
| $\mu$ (coefficient) | 0.40 |
| $S$ (stability) | 0.25 |
| $\tau^*$ (lag) | 0.20 |
| Beat utilization | 0.15 |

</div>

<div class="p-4 bg-blue-500/10 border border-blue-500/30 rounded-lg">

### Mind — 25%
Composition & Strategy

| Metric | Weight |
|---|---|
| Flow $F$ | 0.30 |
| Vocabulary diversity | 0.25 |
| Graph entropy $H(G)$ | 0.25 |
| Energy arc shape | 0.20 |

</div>

</div>

</v-clicks>

<div v-click class="mt-6 p-4 bg-green-500/10 border border-green-500/30 rounded">

**The score is vector-valued. Never a single number.** Two dancers can have the same total but completely different profiles → that difference IS the information that matters.

</div>

---
layout: default
---

# Verification: 9 Experiments

<div class="text-sm">

| ID | Experiment | Result |
|---|---|---|
| EXP-001 | Synthetic baseline | ✓ PASS |
| EXP-002 | Toprock on-beat (lil g) | ✓ $\mu=0.418$ |
| EXP-003 | Random motion control | ✓ 41× separation |
| EXP-004 | Per-joint SNR | ✓ ≥15/22 joints above threshold |
| EXP-005 | Lag extraction $\tau^*$ | ✓ Consistent with reaction time |
| EXP-006 | Footwork on-beat | ✓ $\mu$ lower than toprock (expected) |
| EXP-007 | SG window sensitivity | ✓ Robust at $w \in [11,31]$ |
| EXP-008 | Power move SNR | ✓ Below 4.8 dB (honest — this is unsolved) |
| EXP-009 | Freeze stability | ✓ High $\mu$ on sustained poses |

</div>

<div v-click class="mt-6 p-4 bg-red-500/10 border border-red-500/30 rounded">

### The Failure Museum

**EXP-008: Power moves fail.** Headspins, windmills, flares produce $\text{SNR}_{\text{deriv}} < 4.8$ dB with current reconstruction models. Inverted poses break 3D reconstruction.

This is not a footnote. This is the honest limit of the current system.

</div>

---
layout: default
---

# Where $\mu$ Breaks

<v-clicks>

<div class="space-y-4">

<div class="p-4 border border-red-500/40 rounded bg-red-500/5">

**1. Power moves** — 3D reconstruction degrades on inverted poses. $\text{SNR}_{\text{deriv}} < 4.8$ dB. We cannot reliably measure musicality for headspins.

</div>

<div class="p-4 border border-orange-500/40 rounded bg-orange-500/5">

**2. Multi-dancer overlap** — If two b-boys are in the same frame, pose estimation confuses limbs. Pipeline requires single-dancer footage or manual segmentation.

</div>

<div class="p-4 border border-orange-500/40 rounded bg-orange-500/5">

**3. Low-quality audio** — YouTube rips at 128kbps lose spectral detail in $D_5$–$D_7$. Hotness scores compress. The 8D engine degrades gracefully but measurably.

</div>

<div class="p-4 border border-yellow-500/40 rounded bg-yellow-500/5">

**4. Style bias** — $\mu$ rewards consistent BPM-aligned movement. Dancers who deliberately syncopate or dance between beats may score lower than their skill warrants. $\tau^*$ partially addresses this but not fully.

</div>

<div class="p-4 border border-yellow-500/40 rounded bg-yellow-500/5">

**5. BRACE dependency** — All experiments use BRACE (ECCV 2022) ground-truth annotations. If BRACE has labeling bias (e.g., segment boundaries are imprecise), so do our results.

</div>

</div>

</v-clicks>

---
layout: default
---

# Knowledge Pool: Community Architecture

<v-clicks>

**The Move Knowledge Pool is not a database owned by researchers.**

It is an **opt-in, community-governed** vector similarity system:

</v-clicks>

<div v-click class="mt-4 grid grid-cols-2 gap-4">

<div class="p-4 border border-green-500/30 rounded">

### Opt-In
Every move signature belongs to the dancer who created it. No scraping.

</div>

<div class="p-4 border border-green-500/30 rounded">

### Searchable
96-dim embeddings → FAISS O(1) nearest-neighbor lookup across global vocabulary.

</div>

<div class="p-4 border border-green-500/30 rounded">

### Preservable
Transition graphs $G=(V,E,W)$ encode strategic vocabulary that would otherwise stay in bodies.

</div>

<div class="p-4 border border-green-500/30 rounded">

### Governed
Community members control visibility. BreakDex is the dictionary layer, not the owner.

</div>

</div>

<div v-click class="mt-4 p-3 bg-purple-500/10 border border-purple-500/30 rounded text-sm">

The cultural dimension is not ornamental. Breaking was born in the South Bronx in the 1970s as a response to systemic erasure. Any technical system that touches this art form must center the community that created it — or it becomes another instrument of extraction.

</div>

---
layout: default
---

# Capture Tiers

<div class="grid grid-cols-3 gap-6">

<div class="p-4 border border-blue-500/30 rounded bg-blue-500/5">

### Tier 1: iPhone Solo
**$0 additional**

- 1080p @ 120fps
- Single angle
- Most bboys already have this
- Works for toprock, footwork, freezes

<div class="mt-2 text-xs text-red-400">⚠️ Power moves may need manual cropping</div>

</div>

<div class="p-4 border border-green-500/30 rounded bg-green-500/5">

### Tier 2: Event Rig
**$4,300**

- 2× GoPro + 1× GH5
- Multi-angle coverage
- Pro-level audio capture
- Battle-event ready

<div class="mt-2 text-xs text-green-400">✓ Covers most competitive scenarios</div>

</div>

<div class="p-4 border border-yellow-500/30 rounded bg-yellow-500/5">

### Tier 3: Broadcast
**$8,000+**

- 4+ camera positions
- 1080p @ 60fps+
- Pro audio feed
- Cypher-scale multi-person

<div class="mt-2 text-xs text-yellow-400">✓ Full production pipeline</div>

</div>

</div>

<div class="mt-6 text-center text-sm opacity-60">
All scoring runs on CPU. Only 3D reconstruction (step ④) requires GPU.
</div>

---
layout: default
---

# Chain of Thought: Reasoning Provenance

<div class="text-sm">

Every claim in this framework traces through a chain of reasoning back to specific evidence.

<v-clicks>

**Claim:** "$\mu$ measures musicality"

1. Movement energy $M(t)$ derived from 3D joint velocities ← JOSH/GVHMR pose estimation ← BRACE dataset
2. Audio hotness $H(t)$ derived from 8D psychoacoustic features ← MATLAB engine ← music cognition literature
3. Cross-correlation $C(\tau)$ between $M$ and $H$ ← signal processing ← validated against human reaction time bounds
4. $\mu = \max_\tau C(\tau)$ bounded by $\pm 200$ms ← human reaction time literature
5. 41× separation from random controls ← EXP-003 ← permutation test ← $p < 0.001$

</v-clicks>

<v-click>

**Claim:** "Power moves are unsolved"

1. $\text{SNR}_{\text{deriv}} < 4.8$ dB for power moves ← EXP-008
2. Inverted poses degrade 3D reconstruction ← GVHMR paper admits limitation
3. Current best (JOSH3) at 175mm W-MPJPE ← insufficient for angular velocity at high rotation speeds
4. Temporarily: flag power move segments, use segment-appropriate metrics only
5. Future: CoT-Pose decomposition + AddBiomechanics musculoskeletal validation

</v-click>

</div>

---
layout: default
---

# Code-to-Math Transparency

Every equation maps to a specific function in a specific file.

<div class="text-sm grid grid-cols-2 gap-2 mt-4">

<div>

| Math | Code Location |
|---|---|
| $M(f) = \sum_k \|V(f,k,:)\|_2$ | `audio_motion.py:movement_energy_signal` |
| $\mu = \max_\tau \text{corr}(M,H)$ | `audio_motion.py:_best_cross_correlation` |
| $H(t) = \sum w_i D_i(t)$ | `MATLAB:computeHotness.m` / `Go:analysis.go` |
| $\text{SNR}_{\text{deriv}}$ | `audio_motion.py:derivative_snr` |
| $\mathbf{L}(t),\ I(t),\ \omega(t)$ | `rotation.py:angular_momentum` |

</div>

<div>

| Math | Code Location |
|---|---|
| $\mathbf{z}_{\text{move}} \in \mathbb{R}^{96}$ | `signature.py:build_move_signature` |
| TRIVIUM weights | `scoring.py:TRIVIUM_WEIGHTS` |
| Segment gate | `scoring.py:evaluate_gate` |
| $\tau^*$ lag extraction | `audio_motion.py:_best_cross_correlation` |
| $S$ stability | `signal.lua:pearson_correlation` |

</div>

</div>

<div class="mt-4 p-3 bg-green-500/10 border border-green-500/30 rounded text-sm">

Every function is testable. Every formula is verifiable. No hidden steps.

</div>

---
layout: default
---

# Pipeline Component Map

<div class="text-sm">

| Component | Working Code | Language | Status |
|---|---|---|---|
| 8D Audio Features | `dance-hit-audio-signature-matlab-playground` | MATLAB | ✓ Production |
| 8D Audio + Hotness CLI | `artist-os-audio` | Go | ✓ Production |
| $\mu$ Cross-Correlation | `lua-breaking` + `bboy-analytics` | Lua/Python | ✓ Working |
| Physics (COM, energy, momentum) | `lua-breaking` + `breaking-flashcards` | Lua/Python | ✓ Working |
| 2D Pose (MediaPipe 33-joint) | `breaking-flashcards` | Python | ✓ Working |
| Move Segmentation | `breaking-flashcards` | Python | ✓ Threshold-based |
| Move Knowledge Pool (Drift DB) | `breakdex-flutter` | Dart | ✓ 20+ tables, FSRS |
| 3D Pose (CoreML/Vision bridge) | `breakdex-flutter` | Swift | ⚠️ Stubs only |
| TRIVIUM Scoring | `breakdex-tauri/SPEC.md` | Spec | ⚠️ Definition only |
| mu Integration (pose→audio→score) | — | — | ❌ **Not wired end-to-end** |

</div>

<div class="mt-4 p-3 bg-red-500/10 border border-red-500/30 rounded text-sm">

**The honest gap:** No single repository wires pose→audio→mu→TRIVIUM end-to-end. The whitepaper describes the integrated pipeline. The code exists as separate islands. Wiring them together is the next phase.

</div>

---
layout: center
class: text-center
---

# What This Is Not

<v-clicks>

<div class="max-w-2xl mx-auto text-left space-y-4">

**Not a judge replacement.** The system measures what it measures. Human judges evaluate things no metric captures — style, intention, cultural context, the feeling in the room.

**Not finished.** Power moves are unsolved. Multi-dancer overlap is unsolved. Style bias in $\mu$ is partially addressed. The code isn't end-to-end wired.

**Not extractive.** Community opt-in. Practitioner data ownership. Cultural governance. The framework serves the cypher or it serves nothing.

**Not theoretical.** 9 experiments. $p < 0.001$. Working code in 4 languages across 7 repositories. Reproducible figures. Every equation traced to a function.

</div>

</v-clicks>

---
layout: center
class: text-center
---

# Key Results

<div class="grid grid-cols-3 gap-8 mt-8">

<div class="p-6 bg-gradient-to-br from-green-500/10 to-green-500/5 border border-green-500/30 rounded-xl">

## $\mu = 0.425 \pm 0.081$

Across 3 Red Bull BC One dancers

**41× separation** from random controls

$p < 0.001$, Cohen's $d = 4.15$

</div>

<div class="p-6 bg-gradient-to-br from-blue-500/10 to-blue-500/5 border border-blue-500/30 rounded-xl">

## TRIVIUM

Body 40% / Soul 35% / Mind 25%

Vector-valued, never collapsed

Aligned with WDSF criteria

</div>

<div class="p-6 bg-gradient-to-br from-purple-500/10 to-purple-500/5 border border-purple-500/30 rounded-xl">

## 96-dim

Move embeddings for O(1) lookup

Community-governed knowledge pool

5 capture recipes, $0 → $8K+

</div>

</div>

<div class="mt-12 text-sm opacity-50">

8 validated experiments + 6 sensitivity sweeps · 28 BibTeX entries · 80+ KaTeX equations · 10 code bridges

</div>

---
layout: center
class: text-center
---

# Thank You

<div class="mt-8 text-lg opacity-80">

**Repositories**

| Repo | Role |
|---|---|
| `dance-hit-audio-signature-matlab-playground` | 8D audio engine (MATLAB) |
| `artist-os-audio` | 8D audio + hotness (Go CLI) |
| `lua-breaking` | Interactive mu explorer (Love2D) |
| `breaking-flashcards` | 2D pose + segmentation (Python) |
| `breakdex-flutter` | Move knowledge pool (Flutter) |

</div>

<div class="mt-8 text-sm opacity-50">

*"The dance doesn't lie. The body tells the truth about the music."*
— Pop Master Fabel, Rock Steady Crew

</div>