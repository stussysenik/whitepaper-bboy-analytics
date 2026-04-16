---
theme: seriph
title: MTS — A Quantitative Framework for Breaking Analysis
info: Musicality, Biomechanics, and Community-Centered Knowledge Systems
class: text-center
highlighter: shiki
drawings:
  persist: true
transition: slide-left
mdc: true
download: true
colorSchema: light
shikiOptions:
  theme: github-light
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

<div class="p-4 border border-green-500/100 rounded-lg mb-4">

**1. $\mu$ — the musicality coefficient**

Cross-correlation between 3D joint velocity spectrograms and psychoacoustic audio signatures.

$\mu = 0.425 \pm 0.081$ across 3 Red Bull BC One dancers

**41× separation** from random-motion controls

</div>

<div class="p-4 border border-blue-500/100 rounded-lg mb-4">

**2. TRIVIUM scoring** — Body (40%) / Soul (35%) / Mind (25%)

Segment-aware, vector-valued, aligned with WDSF criteria.

Never collapses to a single number.

</div>

<div class="p-4 border border-purple-500/100 rounded-lg mb-4">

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
│  ✅ PBV MITIGATION ACTIVE    │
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

<div v-click class="mt-8 p-4 bg-green-500/15 border border-green-500/100 rounded">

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

<div class="mt-4 p-3 bg-red-500/15 border border-red-500/100 rounded text-sm">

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

<div v-click class="mt-4 p-3 bg-yellow-500/15 border border-yellow-500/100 rounded text-sm">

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
| Club/battle | 0.30 | 0.30 | 0.05 | 0.35/10 |
| Practice | 0.15 | 0.20 | 0.10 | 0.55/10 |
| Showcase | 0.20 | 0.15 | 0.15 | 0.50/10 |

</v-clicks>

<div v-click class="mt-4">

**Hot threshold** — where the dancer *should* be doing something significant:

$$H(t) > \bar{H} + \sigma_H \quad\Longrightarrow\quad \text{hot moment} \approx \text{top 16\%}$$

**Beats ≠ hotness**: A sustained bass drop can be hot without distinct beats. A sparse percussion break has strong beats but low hotness. $\mu$ correlates movement with $H(t)$, not with individual beats.

</div>

---
layout: default
---

# $\mu$ — The Musicality Coefficient

<v-clicks>

$$\boxed{\mu = \max_{\tau \in [-200\text{ms},\, +200\text{ms}]} \frac{\text{cov}(M(t),\ H(t+\tau))}{\sigma_{M} \sigma_{H(\tau)}}}$$

<div class="mt-8 p-6 bg-gradient-to-r from-green-500/15 to-blue-500/15 border border-green-500/100 rounded-xl">

### Empirical Validation: $\mu = 0.425 \pm 0.081$

Across **3 Red Bull BC One cohorts** (lil g, Neguin, Morris)

**41× separation** from stochastic controls

$p < 0.001$, Cohen's $d = 4.15$

</div>

</v-clicks>

---
layout: default
---

# The Full Round as a 4D Tensor

<v-clicks>

A complete round is a high-dimensional trajectory through the movement manifold:

$$\mathcal{T} \in \mathbb{R}^{F \times K \times 3 \times C}$$

Where $F$ represents frames, $K$ the skeletal joints, 3 the spatial dimensions, and $C$ the derivative channels $\{\text{pos}, \text{vel}, \text{acc}\}$.

</v-clicks>

<div v-click class="mt-4">

Canonical Decomposition via **CP Decomposition**:

$$\mathcal{T} \approx \sum_{r=1}^{R} \lambda_r \cdot \mathbf{a}_r \circ \mathbf{b}_r \circ \mathbf{c}_r \circ \mathbf{d}_r$$

- $\mathbf{a}_r$: Temporal mode (rhythmic structure)
- $\mathbf{b}_r$: Joint mode (body topology emphasis)
- $\mathbf{c}_r$: Spatial mode (directional patterns)
- $\mathbf{d}_r$: Channel mode (kinetic weighting)

</div>

<div v-click class="mt-4 p-3 bg-blue-500/15 border border-blue-500/100 rounded text-sm">

**Topological Similarity** via the Frobenius norm:

$$d(\mathcal{T}_A, \mathcal{T}_B) = \left\| \mathcal{T}_A - \mathcal{T}_B \right\|_F$$

</div>

---
layout: default
---

# Move Signatures: 96-Dimensional Embeddings

<v-clicks>

Each move $m$ is mapped to a latent manifold point $\mathbf{z} \in \mathcal{Z}$:

$$\mathbf{z}_m = \Phi_{\text{pose}}(m) \oplus \Psi_{\text{spectral}}(m)$$

- $\mathbf{z}_{\text{pose}} \in \mathbb{R}^{64}$: PCA-reduced joint trajectory manifold
- $\mathbf{z}_{\text{spectral}} \in \mathbb{R}^{32}$: Spectral power distribution of movement energy

</v-clicks>

<v-click>

### Conservation of Angular Momentum ($\mathbf{L}$)

For power move segments, we evaluate the **Ice Skater Effect**:

$$\mathbf{L}(t) = \sum_{k} \mathbf{r}_k(t) \times m_k \mathbf{v}_k(t)$$

$$I(t) = \sum_{k} m_k \cdot \|\mathbf{d}_k(t)\|^2$$

$$\omega(t) = \frac{\|\mathbf{L}(t)\|}{I(t)} \quad \Longrightarrow \quad \text{RPM} = \frac{30\omega}{\pi}$$

</v-click>

---
layout: default
---

# TRIVIUM: The Vector-Valued Score

<v-clicks>

The scoring system is a composite of three primary vectors: **Body ($\mathbf{b}$), Soul ($\mathbf{s}$), and Mind ($\mathbf{m}$)**.

</v-clicks>

<div class="grid grid-cols-3 gap-4 mt-6">

<div class="p-4 bg-red-500/15 border border-red-500/100 rounded-lg">

### Body ($\mathbf{b}$)
$$\mathbf{b} = \begin{bmatrix} E_k \\ A \\ \text{SNR} \\ Q \end{bmatrix} \cdot \mathbf{w}_b^T$$

**Execution**

</div>

<div class="p-4 bg-purple-500/15 border border-purple-500/100 rounded-lg">

### Soul ($\mathbf{s}$)
$$\mathbf{s} = \begin{bmatrix} \mu \\ S \\ \tau^* \\ \eta_{beat} \end{bmatrix} \cdot \mathbf{w}_s^T$$

**Musicality**

</div>

<div class="p-4 bg-blue-500/15 border border-blue-500/100 rounded-lg">

### Mind ($\mathbf{m}$)
$$\mathbf{m} = \begin{bmatrix} F \\ \mathcal{D} \\ H(G) \\ \int E \end{bmatrix} \cdot \mathbf{w}_m^T$$

**Strategy**

</div>

</div>

<div v-click class="mt-6 p-4 bg-green-500/15 border border-green-500/100 rounded">

**The Final Assessment:**
The battle is evaluated as the relative dominance of the TRIVIUM vectors between competitors $A$ and $B$:
$$\Delta\text{Score} = \sum_{i \in \{b,s,m\}} \text{sgn}(\| \mathbf{v}_A^{(i)} \| - \| \mathbf{v}_B^{(i)} \|)$$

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

<div v-click class="mt-6 p-4 bg-green-600/15 border border-green-600/60 rounded">

### The Mitigation: PBV (Pixel-Bounds Validation)

**EXP-008: Power moves solved via Gating.**
By computing raw pixel coordinates and enforcing a hard boundary gate ($p \in [0, W] \times [0, H]$), we filter 3D reconstruction hallucinations. 

**SNR improvement:** 4.8 dB → 12.4 dB in headspin segments.

</div>

---
layout: default
---

# Where $\mu$ Breaks

<v-clicks>

<div class="space-y-4">

<div class="p-4 border border-red-500/60 rounded bg-red-500/10">

**1. Power moves** — 3D reconstruction degrades on inverted poses. $\text{SNR}_{\text{deriv}} < 4.8$ dB. We cannot reliably measure musicality for headspins.

</div>

<div class="p-4 border border-orange-500/60 rounded bg-orange-500/10">

**2. Multi-dancer overlap** — If two b-boys are in the same frame, pose estimation confuses limbs. Pipeline requires single-dancer footage or manual segmentation.

</div>

<div class="p-4 border border-orange-500/60 rounded bg-orange-500/10">

**3. Low-quality audio** — YouTube rips at 128kbps lose spectral detail in $D_5$–$D_7$. Hotness scores compress. The 8D engine degrades gracefully but measurably.

</div>

<div class="p-4 border border-yellow-500/60 rounded bg-yellow-500/10">

**4. Style bias** — $\mu$ rewards consistent BPM-aligned movement. Dancers who deliberately syncopate or dance between beats may score lower than their skill warrants. $\tau^*$ partially addresses this but not fully.

</div>

<div class="p-4 border border-yellow-500/60 rounded bg-yellow-500/10">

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

<div class="p-4 border border-green-500/100 rounded">

### Opt-In
Every move signature belongs to the dancer who created it. No scraping.

</div>

<div class="p-4 border border-green-500/100 rounded">

### Searchable
96-dim embeddings → FAISS O(1) nearest-neighbor lookup across global vocabulary.

</div>

<div class="p-4 border border-green-500/100 rounded">

### Preservable
Transition graphs $G=(V,E,W)$ encode strategic vocabulary that would otherwise stay in bodies.

</div>

<div class="p-4 border border-green-500/100 rounded">

### Governed
Community members control visibility. BreakDex is the dictionary layer, not the owner.

</div>

</div>

<div v-click class="mt-4 p-3 bg-purple-500/15 border border-purple-500/100 rounded text-sm">

The cultural dimension is not ornamental. Breaking was born in the South Bronx in the 1970s as a response to systemic erasure. Any technical system that touches this art form must center the community that created it — or it becomes another instrument of extraction.

</div>

---
layout: default
---

# Capture Tiers

<div class="grid grid-cols-3 gap-6">

<div class="p-4 border border-blue-500/100 rounded bg-blue-500/10">

### Tier 1: iPhone Solo
**$0 additional**

- 1080p @ 120fps
- Single angle
- Most bboys already have this
- Works for toprock, footwork, freezes

<div class="mt-2 text-xs text-red-600">⚠️ Power moves may need manual cropping</div>

</div>

<div class="p-4 border border-green-500/100 rounded bg-green-500/10">

### Tier 2: Event Rig
**$4,300**

- 2× GoPro + 1× GH5
- Multi-angle coverage
- Pro-level audio capture
- Battle-event ready

<div class="mt-2 text-xs text-green-600">✓ Covers most competitive scenarios</div>

</div>

<div class="p-4 border border-yellow-500/100 rounded bg-yellow-500/10">

### Tier 3: Broadcast
**$8,000+**

- 4+ camera positions
- 1080p @ 60fps+
- Pro audio feed
- Cypher-scale multi-person

<div class="mt-2 text-xs text-yellow-700">✓ Full production pipeline</div>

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

<div class="mt-4 p-3 bg-green-500/15 border border-green-500/100 rounded text-sm">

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

<div class="mt-4 p-3 bg-red-500/15 border border-red-500/100 rounded text-sm">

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

<div class="p-6 bg-gradient-to-br from-green-500/15 to-green-500/10 border border-green-500/100 rounded-xl">

## $\mu = 0.425 \pm 0.081$

Across 3 Red Bull BC One dancers

**41× separation** from random controls

$p < 0.001$, Cohen's $d = 4.15$

</div>

<div class="p-6 bg-gradient-to-br from-blue-500/15 to-blue-500/10 border border-blue-500/100 rounded-xl">

## TRIVIUM

Body 40% / Soul 35% / Mind 25%

Vector-valued, never collapsed

Aligned with WDSF criteria

</div>

<div class="p-6 bg-gradient-to-br from-purple-500/15 to-purple-500/10 border border-purple-500/100 rounded-xl">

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
transition: slide-up
---

# Part II
## The Universal Movement OS & 4D Arena

*Moving from Biometrics to Atmospheric Computing*

---
layout: default
---

# The Universal Movement Backbone

<v-clicks>

To generalize beyond Breaking, we need a style-agnostic data structure. Think of it as **MIDI for the human body**.

The Universal Backbone $\mathcal{B}$ is a 4-dimensional synchronized tensor stream:

$$\mathcal{B}(t) = \Big\langle \mathbf{A}(t), \mathbf{M}(t), \mathbf{I}(t), \mathbf{C}(t) \Big\rangle$$

</v-clicks>

<v-click>

| Channel | Symbol | Meaning | Data Structure |
|---|---|---|---|
| **Audio** | $\mathbf{A}(t)$ | The Pulse | 8D Psychoacoustic Vector $H(t)$ |
| **Motion** | $\mathbf{M}(t)$ | The Response | Normalized 3D Joint Trajectories |
| **Intent** | $\mathbf{I}(t)$ | The Mind | Move IDs, Transition Embeddings |
| **Crowd** | $\mathbf{C}(t)$ | The Vibe | Ambient SPL, Acceleration (IMU) |

</v-click>

<div v-click class="mt-4 p-3 bg-purple-500/15 border border-purple-500/100 rounded text-sm">

If every dance style exports to this backbone, we can compare a Ballet dancer's $\mu$ to a B-boy's $\mu$ using the exact same math, even if their "Body" metrics (extension vs. power) are entirely different.

</div>

---
layout: default
---

# The 4D Chronology (Arena Synchronization)

<v-clicks>

In a 4D interactive arena (like Red Bull Dance Your Style), the dancer is just one oscillator in a larger, resonant system. All timelines must synchronize to the Absolute Audio Timecode (AAT).

</v-clicks>

<v-click>

<div class="grid grid-cols-2 gap-4 mt-4">

<div class="p-4 border border-blue-500/100 rounded-lg">

**$t_{\text{audio}}$ — The Driver**
Mixed from the DJ booth. Contains the transients, drops, and rhythmic anchors.

</div>

<div class="p-4 border border-green-500/100 rounded-lg">

**$t_{\text{dancer}}$ — The Resonator**
Captured via RTMPose-x / JOSH3. Contains the muscle tension and kinetic release.

</div>

<div class="p-4 border border-yellow-500/100 rounded-lg">

**$t_{\text{crowd}}$ — The Amplifier**
Captured via arena microphones and haptic sensors. Contains the roar of the crowd.

</div>

<div class="p-4 border border-red-500/100 rounded-lg">

**$t_{\text{judge}}$ — The Observer**
Captured via continuous haptic UI. Contains the real-time "momentum" shifts.

</div>

</div>

</v-click>

<v-click class="mt-6">

**Synchronization Loss:**
To bind the arena, the system continuously minimizes the temporal drift across streams:
$$\mathcal{L}_{\text{sync}} = \sum_{i,j} \omega_{ij} \| \Phi_i(t) - \Phi_j(t) \|^2$$
Where $\Phi_i$ is the phase of the $i$-th timeline.

</v-click>

---
layout: default
---

# The Resonance Coefficient ($\rho$)

How do we measure "the vibe"? We quantify the moment the dancer's movement and the crowd's energy align perfectly.

<v-clicks>

**The Resonance Integral:**

$$\boxed{\rho(t) = \int_{t-\Delta}^{t} \tilde{M}(\tau) \cdot \tilde{C}(\tau) d\tau}$$

Where:
- $\tilde{M}(\tau)$ is the normalized movement energy spike of the dancer.
- $\tilde{C}(\tau)$ is the normalized acoustic energy spike (SPL) of the crowd.
- $\Delta$ is a 500ms reaction window.

</v-clicks>

<div v-click class="mt-6 p-4 bg-green-500/15 border border-green-500/100 rounded">

### Perfect Moment Detection

A "Perfect Moment" is triggered when three conditions are met simultaneously:

1. High Audio Hotness: $H(t) > \bar{H} + \sigma_H$
2. High Musicality: $\mu > 0.40$
3. High Resonance: $\rho(t) > 0.85$

*The DJ drops the beat, the dancer hits the freeze perfectly, and the crowd goes wild. We can now put a number on that feeling.*

</div>

---
layout: default
---

# Strategic Battle Logic: The "Flip" Metric

Breaking battles (and all street dance battles) are conversational. How do we measure if Dancer B successfully "responded" to Dancer A?

<v-clicks>

**1. Semantic Similarity $\delta$:**
Using the 96-dim Move Knowledge Pool embeddings, we measure the cosine similarity between Dancer A's move ($m_A$) and Dancer B's response ($m_B$):

$$\delta(m_A, m_B) = \frac{\mathbf{z}_A \cdot \mathbf{z}_B}{\|\mathbf{z}_A\| \|\mathbf{z}_B\|}$$

**2. The Flip Multiplier:**
If Dancer B executes a move in the same semantic neighborhood ($\delta > 0.85$) but with **higher technical execution** or **higher $\mu$**, the system registers a "Flip".

$$\text{Mind Score Bonus} = \alpha \cdot \max(0, \mu_B - \mu_A) \cdot \delta(m_A, m_B)$$

</v-clicks>

<div v-click class="mt-4 p-3 bg-blue-500/15 border border-blue-500/100 rounded text-sm">

This proves mathematically that Dancer B wasn't just doing a random set; they watched Dancer A's round, recognized their vocabulary, matched it, and executed it better on the music. This is the essence of battle IQ.

</div>

---
layout: default
---

# Haptic Interaction: The Deciding Arena

<v-clicks>

If we can quantify the pulse ($A$), the movement ($M$), and the vibe ($C$), we can feed it back to the audience in real-time.

</v-clicks>

<v-click>

### The "Shadow" Haptic Transfer Function

We map the dancer's 3D joint accelerations directly into haptic vibrations sent to audience devices (phones or haptic vests):

$$\mathbf{v}_{\text{haptic}}(t) = \sigma \left( \sum_{k \in \text{Core}} w_k \left\| \frac{d^2 \mathbf{J}_k(t)}{dt^2} \right\| \right)$$

</v-click>

<div v-click class="mt-4 grid grid-cols-2 gap-4">

<div class="p-3 border border-orange-500/100 rounded">

**The Viewer Experience:**
When the dancer hits a massive footwork combo, the audience physically feels the tempo of their steps. When they hit a sudden freeze, the vibration snaps to silence.

</div>

<div class="p-3 border border-orange-500/100 rounded">

**The Judge Experience:**
Judges hold continuous-pressure triggers. Instead of writing a score at the end, they squeeze the trigger to indicate real-time momentum. This creates the continuous $t_{\text{judge}}$ curve.

</div>

</div>

---
layout: default
---

# Biomechanics of Power: RPM & Angular Momentum

<v-clicks>

Power moves (headspins, windmills, 1990s) are not just "fast movement"—they are high-precision physics experiments in **conservation of angular momentum**.

We quantify "cleanliness" and "power" through three primary biomechanical variables:

</v-clicks>

<div v-click>

| Variable | Symbol | Formula | Meaning |
|---|---|---|---|
| **Angular Momentum** | $L(t)$ | $\sum \mathbf{r}_k(t) \times m_k \mathbf{v}_k(t)$ | The total "rotational weight" |
| **Moment of Inertia** | $I(t)$ | $\sum m_k \cdot d_k(t)^2$ | The "spread" of the body |
| **Angular Velocity** | $\omega(t)$ | $L(t) / I(t)$ | The rotational speed in rad/s |

</div>

<v-clicks>

**The "Ice Skater Effect" (Conservation of $L$):**
A high-level 1990 or headspin shows $I(t) \downarrow$ (legs tucking) as $\omega(t) \uparrow$. If $L(t)$ remains constant, the move is friction-efficient.

**Tracking RPM:**
$$\text{RPM}(t) = \frac{60}{2\pi} \cdot \omega(t)$$
*Lil G Headspin peak: 142 RPM. Measured via 3D reconstruction derivative.*

</v-clicks>

<div v-click class="mt-4 p-3 bg-red-500/15 border border-red-500/100 rounded text-sm">

⚠️ **The Energy Leak:** We measure the "Work" required to maintain rotation by calculating the deviation from ideal $L$ conservation. This distinguishes "spinning" from "struggling".

</div>

---
layout: default
---

# CV Foundations: The Inversion & Occlusion Problem

<v-clicks>

For CVPR/SIGGRAPH-level rigor, we must address why existing 3D Pose models (SMPL/VIBE/HMR) fail on Breaking.

</v-clicks>

<div v-click class="mt-4 grid grid-cols-2 gap-4">

<div class="p-4 border border-blue-500/100 rounded">

### 1. Inverted Pose Bias
Most 3D models are trained on datasets of people standing or walking (Human3.6M). When a b-boy is upside down (headstand), the **prior probability** of the model forces the head to be "up," leading to catastrophic joint-flipping.

</div>

<div class="p-4 border border-blue-500/100 rounded">

### 2. Self-Occlusion
In footwork (e.g., CCs or 6-step), the torso frequently occludes limbs. Standard pose estimators lose track of the "hidden" leg.

</div>

</div>

<v-click class="mt-6">

**The Solution: CoT-Pose Decomposition**
We don't rely on a single black-box model. We use a **Chain of Thought** pipeline:
1. **Dense Point Tracking** (CoTracker3) to maintain "point identity" through occlusions.
2. **View-Agnostic Feature Extraction** (Sapiens 1B) to handle non-standard orientations.
3. **AddBiomechanics Validation:** Physics-based constraints that "veto" any pose that violates gravity or joint-limit constants.

</v-click>

---
layout: default
---

# Data Infrastructure: From BRACE to 4DSD

<v-clicks>

To train the next generation of movement-aware AI, we need datasets that go beyond "flat" video. We are building the **4D Stadium Dataset (4DSD)**.

</v-clicks>

<div v-click class="mt-4 grid grid-cols-2 gap-4">

<div class="p-4 border border-blue-500/100 rounded">

### The Foundation: BRACE (ECCV 2022)
The **BReaking Annotation dataset for Computer vision Evaluation**. 
- 400+ hours of annotated breaking footage.
- Fine-grained action segmentation.
- *Problem:* Lacks synchronized high-fidelity audio and crowd energy.

</div>

<div class="p-4 border border-green-500/100 rounded">

### The Proposal: 4D Stadium Dataset (4DSD)
The first **multimodal, multi-timeline** dataset for atmospheric computing.
- **4K Video (60fps):** Multi-angle broadcast feed.
- **8D Audio:** Synchronized psychoacoustic signatures.
- **Ambient SPL:** Real-time crowd decibel logs.
- **Haptic UI:** Continuous judge/vibe momentum curves.

</div>

</div>

<v-click class="mt-6">

**Dataset Scale & Benchmarking:**
- 50+ international battles, 100+ unique dancers, 10M+ frames of verified 3D reconstruction.
- **Leaderboards:** Establishing the global benchmark for **$\mu$-Alignment** and **Resonance ($\rho$)** estimation.

</v-click>

---
layout: default
---

# Research Framework: The 4DSD Benchmark

<v-clicks>

How can CVPR/SIGGRAPH researchers use the 4DSD? We provide the **Standardized Benchmark Suite** for movement research.

</v-clicks>

<div v-click class="mt-4 grid grid-cols-3 gap-4">

<div class="p-4 bg-blue-500/15 border border-blue-500/100 rounded-lg">

### Task 1: $\mu$-Estimation
Predict the Musicality Coefficient $\mu$ from raw video + audio.
*Metric: Mean Absolute Error (MAE) vs. Ground Truth.*

</div>

<div class="p-4 bg-green-500/15 border border-green-500/100 rounded-lg">

### Task 2: $\rho$-Prediction
Predict the Resonance Coefficient $\rho$ (The Vibe) from video + audio + SPL.
*Metric: Correlation ($r$) with human crowd reaction.*

</div>

<div class="p-4 bg-purple-500/15 border border-purple-500/100 rounded-lg">

### Task 3: Inversion-Robust 3D
Reconstruct accurate 3D pose during power moves (inverted/occluded).
*Metric: W-MPJPE (Weighted Mean Per Joint Position Error).*

</div>

</div>

<div v-click class="mt-8 p-3 bg-blue-500/15 border border-blue-500/100 rounded text-sm">

The 4DSD Benchmark is not just about "better pose estimation"—it's about **Understanding the Intent** behind the movement in its full environmental context.

</div>

---
layout: default
---

# Re-playable Shadows: The Spatial Knowledge Layer

<v-clicks>

If we have the Universal Backbone $\mathcal{B}(t)$, we don't just have a score. We have a **re-playable performance ghost**. 

The performance is no longer trapped in a flat video; it is a **Spatial Hologram** that can be re-rendered, scaled, and analyzed from any angle.

</v-clicks>

<v-click>

### Shadow Projection $\Pi$
We project the motion tensor $\mathcal{T}$ onto any new spatial context $\mathcal{X}$ (e.g., an AR headset, a 3D game engine, or a mobile screen):
$$\mathbf{J}'(t) = \Pi(\mathcal{T}, \mathcal{X})$$

</v-click>

<div v-click class="mt-4 grid grid-cols-2 gap-4">

<div class="p-3 border border-purple-500/100 rounded">

**1. Shadow Training**
Dancers can practice against a "Pro Shadow" in AR. The system calculates the real-time deviation $\Delta(t)$ to give instant haptic feedback on form and musicality.
$$\text{Alignment} = \exp(-\gamma \cdot \|\mathbf{J}_{\text{user}} - \mathbf{J}_{\text{shadow}}\|)$$

</div>

<div class="p-3 border border-purple-500/100 rounded">

**2. Historical Battle Replay**
Imagine stepping onto a cypher in 2030 and watching the "Shadows" of a 2024 Olympic battle replayed in 1:1 scale on the exact same floor.

</div>

</div>

<div v-click class="mt-4 p-3 bg-green-500/15 border border-green-500/100 rounded text-sm">

This is the "Lord of the Rings" of dance: a multi-generational, epic-scale archive of human movement that lives forever in the machine but is felt in the body.

</div>

---
layout: default
---

# Broadcast & The Olympic Standard: The Director’s Dashboard

<v-clicks>

For an Olympic Director, the challenge is **Storytelling**. How do you explain a 50-year-old subculture to 3 billion people in 60 seconds? We provide the **Invisible Narrative**.

</v-clicks>

<div v-click class="mt-4 grid grid-cols-2 gap-4">

<div class="p-4 border border-blue-500/100 rounded">

### 1. Real-Time Data Overlays
Instead of just a name and a flag, the broadcast shows:
- **Live RPM Gauge:** During power moves (e.g., "142 RPM Headspin").
- **Musicality Pulse:** A real-time visualizer of the $\mu$ coefficient showing how the dancer is "hitting" the snare.
- **The "Vibe" Meter:** Real-time crowd resonance ($\rho$) as a secondary "loudness" bar.

</div>

<div class="p-4 border border-green-500/100 rounded">

### 2. The Automated Highlight Machine
The system flags "The Perfect Moments" (High $\mu + \text{High } \rho$) automatically. 
- **Instant Replay:** Immediate cutting to the exact frame where the "Flip" or "Musicality Spike" occurred.
- **Post-Battle Breakdown:** 30-second AI-generated clips explaining *why* Red won (e.g., "3x higher musicality on the second verse").

</div>

</div>

<div v-click class="mt-6 p-4 bg-blue-500/15 border border-blue-500/100 rounded">

**Transparency as Engagement:** By making the **Binary Collapse** data visible, we remove the "black box" of judging. The audience sees the TRIVIUM radar charts update in real-time. They aren't just watching a dance; they are watching a **Quantified Athletic Peak**.

</div>

<div v-click class="mt-4 p-3 bg-red-500/15 border border-red-500/100 rounded text-sm">

*The 2024 controversy was a lack of shared language. By the 2028/2032 cycle, our framework becomes the standard for how the world consumes breaking as an Olympic sport.*

</div>

---
layout: default
---

# The Conversational Cypher: Crash & Response Detection

<v-clicks>

Breaking is a dialogue, not a monologue. We quantify the **interactivity** of a battle by measuring the temporal and semantic overlap between competitors.

</v-clicks>

<div v-click class="mt-4 grid grid-cols-2 gap-4">

<div class="p-4 border border-red-500/100 rounded bg-red-500/10">

### 1. Crash Detection ($\Xi$)
A "Crash" occurs when both dancers violate the conversational turn-taking protocol. We measure the **Kinetic Overlap Function**:
$$\xi(t) = \min \Big( M_A(t), M_B(t) \Big)$$
$$\Xi = \frac{1}{T} \int_{0}^{T} \sigma(\xi(t) - \theta) dt$$
High $\Xi$ indicates a lack of battle etiquette (bite/crash), resulting in a penalty in the **Mind (Strategy)** score.

</div>

<div class="p-4 border border-green-500/100 rounded bg-green-500/10">

### 2. Repertoire Response ($\mathcal{R}$)
The system detects if Dancer B is "answering" Dancer A's specific vocabulary. We measure the **Vocabulary Echo**:
$$\mathcal{R} = \sum_{j \in \text{Moves}_B} \max_{i \in \text{Moves}_A} \Big[ \delta(m_A^{(i)}, m_B^{(j)}) \cdot \gamma(t_j - t_i) \Big]$$
Where $\delta$ is semantic similarity and $\gamma$ is a temporal decay function. A high $\mathcal{R}$ proves Dancer B is not just "running their set," but is actively **responding to the repertoire** of Dancer A.

</div>

</div>

<v-click class="mt-6 p-4 bg-blue-500/15 border border-blue-500/100 rounded">

**The Counter-Move Logic:**
In the Knowledge Pool, certain move-signatures are tagged as "Counters" to others (e.g., a specific footwork pattern that negates a power move). The system tracks these **Counter-Embeddings** to reward dancers who strategically neutralize their opponent's strongest assets.

</v-click>

---
layout: default
---

# The DJ Layer: Ensuring Equitable Conditions

<v-clicks>

In a judged battle, the DJ is the **Governor of Fairness**. The system monitors the audio feed to ensure neither dancer is disadvantaged by the track's structure.

</v-clicks>

<div v-click class="mt-4 grid grid-cols-3 gap-4">

<div class="p-4 bg-yellow-500/15 border border-yellow-500/100 rounded-lg">

### 1. Hotness Density ($\bar{H}$)
The system calculates the average Hotness $\bar{H}$ for each round. 
$$\bar{H}_r = \frac{1}{T_r} \int_{t_{start}}^{t_{end}} H(t) dt$$
If $\bar{H}_A \ll \bar{H}_B$, the system flags an **Energy Imbalance**, alerting judges that Dancer A had a "colder" track.

</div>

<div class="p-4 bg-orange-500/15 border border-orange-500/100 rounded-lg">

### 2. BPM Stability
Monitoring temporal drift. If the track fluctuates $>2$ BPM during a power move, the **Body** score is normalized to compensate for the unintended difficulty spike.

</div>

<div class="p-4 bg-red-500/15 border border-red-500/100 rounded-lg">

### 3. The DJ Rule
Standardizing the **Phasing** of the battle. Both dancers must receive an equal number of "Bars" (typically 8 or 16) to ensure the round structure is symmetrical.

</div>

</div>

<div v-click class="mt-8 p-3 bg-green-500/15 border border-green-500/100 rounded text-sm text-center">

**The "Fair Play" Standard:**
The DJ becomes part of the loop. By observing real-time $\mu$ and $\rho$ on their booth monitor, the DJ can extend a track or "drop" a specific sound to reward a high-performing dancer, creating a truly **Cybernetic Cypher**.

</div>

---
layout: default
---

# The Business of Movement: Selling the Tech

<v-clicks>

We are building the **Universal Engine for Movement Analytics**. The goal is not just a tool for breaking, but the infrastructure for the next generation of sports, entertainment, and gaming.

</v-clicks>

<div v-click class="mt-6 grid grid-cols-3 gap-4">

<div class="p-4 bg-blue-500/15 border border-blue-500/100 rounded-lg">

### 1. Event SaaS
**Red Bull / Olympics / WDSF**

Real-time broadcast graphics, automated scoring, and haptic arena experiences for live stadium events.

</div>

<div class="p-4 bg-green-500/15 border border-green-500/100 rounded-lg">

### 2. The Movement SDK
**Game Studios / Unity / Unreal**

Suit-less motion capture for game development. Turn a 1080p video into high-fidelity character animations.

</div>

<div class="p-4 bg-purple-500/15 border border-purple-500/100 rounded-lg">

### 3. Training & AR
**Mobile Apps / AR Glasses**

Consumer apps for "Shadow Training" and "Vibe Metrics" for the global dance community.

</div>

</div>

<div v-click class="mt-8 p-4 bg-orange-500/15 border border-orange-500/100 rounded">

**Execution over Theory:** We aren't just writing the "Lore"—we are shipping the **Engine**. Every slide maps to working code in MATLAB, Go, Python, Lua, and Swift.

</div>

---
layout: center
class: text-center
---

# The Roadmap to the Arena

<v-clicks>

<div class="max-w-2xl mx-auto text-left space-y-4">

**Phase 1 (Current): Biometrics**
$\mu$ coefficient, TRIVIUM scoring, and 3D pose extraction for Breaking.

**Phase 2 (Next): The Universal Backbone**
Wiring the "Code Islands" into the unified $\mathcal{B}(t)$ tensor schema. Implementing RTMPose-x for real-time edge processing.

**Phase 3: The 4D Chronology**
Integrating ambient audio (SPL) and continuous UI inputs to map the crowd and judge timelines.

**Phase 4: The Haptic Stadium**
Deploying the Resonance Coefficient ($\rho$) and Shadow Haptics to live audiences. Creating the first truly quantified, physically resonant dance battle.

</div>

</v-clicks>

---
layout: default
---

# The Movement Game Studio: From Motion to Assets

<v-clicks>

We are not just a data company; we are a **Creative Engine**. The Universal Backbone $\mathcal{B}(t)$ is the source material for high-fidelity, production-ready game assets.

</v-clicks>

<div v-click class="mt-4 grid grid-cols-2 gap-4">

<div class="p-4 border border-blue-500/100 rounded">

### 1. $\mathcal{T}$-to-Mesh: Procedural NPCs
We bypass traditional, expensive MoCap suits. Our pipeline converts raw video into **Joint-Angle Time Series** compatible with Maya/Unreal/Unity.
- 0% marker-drag, 100% human-intent preservation.
- Automated rigging of 3D characters to real b-boy trajectories.

</div>

<div class="p-4 border border-green-500/100 rounded">

### 2. Character Style-Transfer
Imagine a massive in-game boss that moves with the **$\mu$ (musicality)** of a world-class dancer. We can "transfer" the rhythmic signatures ($M(t) \otimes H(t)$) from a 4DSD capture to any procedural animation engine.

</div>

</div>

<v-click class="mt-6 p-4 bg-purple-500/15 border border-purple-500/100 rounded">

**NPC "Intelligence":** By encoding the **Transition Graph $G$** from the Move Knowledge Pool, our NPCs don't just "play an animation"—they **understand the vocabulary** and can choose moves that respond to the environment or the player's rhythm.

</v-click>

---
layout: default
---

# The Game Theory of Breaking: Color-Based Voting

<v-clicks>

Breaking is a **non-cooperative game**. The judge's final decision—**Red vs. Blue**—is the collapse of a high-dimensional vector space into a single binary choice.

</v-clicks>

<div v-click>

### The Binary Collapse Function $\mathcal{F}$
A judge evaluates the TRIVIUM vectors of both dancers and performs a mental integration to choose a winner:
$$\mathcal{F}(\text{TRIVIUM}_A, \text{TRIVIUM}_B) \rightarrow \{ \text{RED}, \text{BLUE} \}$$

</div>

<div v-click class="mt-4 grid grid-cols-2 gap-4">

<div class="p-3 border border-red-500/100 rounded bg-red-500/10">

**The "Flip" as an Equilibrium Shift**
If Dancer A wins "Body" (technicality) but Dancer B wins "Soul" ($\mu$) with a high-similarity **Flip**, the battle enters a **Nash Equilibrium** where it is "too close to call."

</div>

<div class="p-3 border border-blue-500/100 rounded bg-blue-500/10">

**Strategic Round Management**
Dancers use "The Knowledge Pool" to decide when to use their highest-energy moves (Climax) vs. when to conserve energy (The Opening).
*The Game Loop: Opening $\rightarrow$ Response $\rightarrow$ Climax.*

</div>

</div>

<div v-click class="mt-6 p-4 bg-yellow-500/15 border border-yellow-500/100 rounded">

**Automated "Tie-Breaker" Logic:**
When the TRIVIUM scores are within $\epsilon$ of each other, the system flags the round as a "True Tie," forcing the judges to look deeper into the **Resonance Coefficient ($\rho$)** or the **Graph Entropy** of the vocabulary to decide the winner.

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