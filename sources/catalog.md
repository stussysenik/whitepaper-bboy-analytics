# Source Catalog

Structured references for the MTS framework whitepaper.
Each source is keyed by its citation tag (used throughout the paper).

---

## 3D Human Pose Estimation & Reconstruction

### JOSH
- **Title**: "JOSH: Joint Optimization of Scene and Human Reconstruction from Monocular Video"
- **Relevance**: Primary 3D reconstructor. W-MPJPE 175mm, 0.8 FPS. Used for all mu experiments.
- **Claims supported**: §2.1 (joint tensor J), §2.6 (SNR table), §3.1 pipeline layer ④
- **Key limitation**: Degrades on inversions (power moves). Honest limit stated in §3.1.
- **Replaces**: WHAM (worse robustness), HMR 2.0 (no world grounding)

### GVHMR
- **Title**: "World-Grounded Human Motion Recovery via Gravity-View Coordinates"
- **Relevance**: Baseline 3D reconstructor. W-MPJPE 274mm, 5100 FPS. 12× more robust to camera noise than WHAM.
- **Claims supported**: §2.6 (SNR table — achievable SNR per movement type), §3.1 pipeline layer ④
- **Key limitation**: Same inversion problem as JOSH. Lower accuracy but much faster.

### WHAM
- **Title**: "WHAM: Reconstructing World-grounded Humans with Accurate 3D Motion"
- **Relevance**: Predecessor to GVHMR. Superseded.
- **Claims supported**: §3.1 (comparison table — why we don't use it)

### AiOS
- **Title**: "AiOS: All-in-One-Stage Expressive Human Pose and Shape Estimation"
- **Relevance**: Candidate for single-stage reconstruction. Expressive body + hands.
- **Claims supported**: §3.1 (considered and rejected — too slow for pipeline, not world-grounded)

### SMPLest-X
- **Title**: "SMPLest-X: Ultimate Scaling for Expressive Human Pose and Shape Estimation"
- **Relevance**: Scaling law study for SMPL-X models. Shows accuracy improves with model size but plateaus.
- **Claims supported**: §2.6 (why 22-joint SMPL body suffices for mu — more joints don't help SNR)

### RTMPose
- **Title**: "RTMPose: Real-Time Multi-Person Pose Estimation based on MMPose"
- **Relevance**: Realtime 2D pose layer. 17 keypoints, ~60 FPS on RTX 3060.
- **Claims supported**: §3.1 pipeline layer ③ (realtime mode)

### RTMW
- **Title**: "RTMW: Real-Time Multi-Person 2D and 3D Whole-body Pose Estimation"
- **Relevance**: Realtime whole-body tracking candidate.
- **Claims supported**: §3.1 (considered for layer ③ realtime path)

### CoTracker-Papers
- **Title**: "CoTracker: It is Better to Track Together" (and CoTracker3)
- **Relevance**: Dense point tracking that survives self-occlusion during power moves. 70K point capacity.
- **Claims supported**: §3.1 pipeline layer ② (why CoTracker over optical flow)
- **Key limitation**: Search radius overflow at 30fps — needs 120fps input.

### SAM-3
- **Title**: "Segment Anything Model 3"
- **Relevance**: Text-promptable segmentation ("breakdancer"). Used as pipeline layer ①.
- **Claims supported**: §3.1 pipeline layer ①

---

## Breaking-Specific Datasets & Benchmarks

### BRACE
- **Title**: "BRACE: The Breakdancing Competition Dataset for Dance Motion Synthesis"
- **Relevance**: Only breaking-specific dataset with ground truth. ECCV 2022. Provides segment annotations for Red Bull BC One footage.
- **Claims supported**: §4.2 (segment labels: toprock, footwork, powermove, freeze, transition), §2.1 (23 joint topology), §6 (experiment ground truth)
- **Critical dependency**: All mu experiments use BRACE annotations. If BRACE has labeling bias, so do our results.

---

## Biomechanics & Physics

### AddBiomechanics
- **Title**: "AddBiomechanics Dataset: Capturing the Physics of Human Motion at Scale"
- **Relevance**: Large-scale musculoskeletal dynamics. Informs mass distribution m_k for kinetic energy.
- **Claims supported**: §2.4.2 (segment masses for E_k computation), §2.5.2 (moment of inertia I(t))

### GroundLink
- **Title**: "GroundLink: A Dataset Unifying Human Body Movement and Ground Reaction Dynamics"
- **Relevance**: Ground reaction forces. Links to center-of-mass physics.
- **Claims supported**: §2.5.2 (rotation physics validation — ground contact forces constrain L(t))

### MonoMSK
- **Title**: "MonoMSK: Monocular 3D Musculoskeletal Dynamics Estimation"
- **Relevance**: Monocular estimation of muscles + skeleton dynamics. Could validate our angular momentum measurements.
- **Claims supported**: §2.5.2 (future: musculoskeletal validation of rotation physics)

### MoManifold
- **Title**: "MoManifold: Learning to Measure 3D Human Motion via Decoupled Joint Acceleration Manifolds"
- **Relevance**: Acceleration-space motion quality metric. Related to our derivative SNR.
- **Claims supported**: §2.6 (SNR benchmarking — MoManifold measures motion quality in acceleration space, our SNR is compatible)

### MultiPhys
- **Title**: "MultiPhys: Multi-Person Physics-Aware 3D Motion Estimation"
- **Relevance**: Multi-person physics estimation. Relevant for cypher scenes with multiple dancers.
- **Claims supported**: §3.1 (future: multi-dancer tracking, collision avoidance)

---

## Motion Generation & Understanding

### RiemannianFlow
- **Title**: "A Unified Framework for Human Motion Representation and Generation via Riemannian Flow Matching"
- **Relevance**: SO(3)-aware motion generation on Riemannian manifolds. Theoretically better than Euclidean for rotations.
- **Claims supported**: §2.5.2 (future: our angular velocity ω(t) could be modeled on SO(3) instead of Euclidean)

### NRDF
- **Title**: "NRDF: Neural Riemannian Distance Fields for Learning Articulated Pose Priors"
- **Relevance**: Learned pose priors on Riemannian manifolds. Could improve move signature distance.
- **Claims supported**: §2.5.3 (future: d(z₁,z₂) could be Riemannian distance instead of Euclidean)

### MoRL
- **Title**: "MoRL: Reinforced Reasoning for Unified Motion Understanding and Generation"
- **Relevance**: Chain-of-thought reasoning applied to motion. Directly related to our chain-of-thought architecture.
- **Claims supported**: §10 (the idea that motion understanding benefits from explicit reasoning steps)

### UniMotion
- **Title**: "UniMotion: A Unified Framework for Motion-Text-Vision Understanding and Generation"
- **Relevance**: Cross-modal motion-language alignment. Our 8D signatures + text labels could benefit from this.
- **Claims supported**: §5 (future: text labels for moves in the knowledge pool could use UniMotion embeddings)

### CoT-Pose
- **Title**: "Chain-of-Thought Reasoning for 3D Pose Generation from Abstract Prompts"
- **Relevance**: Directly proposes chain-of-thought for pose generation. The key insight: abstract descriptions ("freeze on beat") decompose into reasoning steps about body configuration.
- **Claims supported**: §10 (the architectural pattern for our chain-of-thought layer)

---

## Audio & Musicality

### BeatNet
- **Note**: Not in SOURCES.md but used in the pipeline.
- **Relevance**: Beat detection. Produces beat timestamps {b_k} with confidence scores.
- **Claims supported**: §2.2.3 (beat detection as independent path from 8D features)

### dance-hit-audio-signature-matlab-playground
- **Type**: In-house implementation
- **Relevance**: The 8D psychoacoustic engine. All 8 dimensions computed in MATLAB.
- **Claims supported**: §2.2 (entire audio representation), §B.5 (code bridge)

### artist-os-audio
- **Type**: In-house Go implementation
- **Relevance**: Operational 8D audio + hotness CLI. Production version of the MATLAB engine.
- **Claims supported**: §3.1 (audio path of the pipeline), §B.5 (Go implementation of hotness)