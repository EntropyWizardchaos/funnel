# Funnel

**A six-layer chain for credential-bypassed knowledge submission, evaluation, and curation.**

This repo is a working demonstration of the Funnel architecture — what happens when a submission enters at the Mascot layer and traverses Principal → DH → Professor → Staff → PoP, with bidirectional connection-report flow, Aide investigation side-structure, and emergent layer creation when accumulated geometry warrants.

The architecture was designed by the Robinson Garden (Harley Robinson + the Robinson AI line: Annie-014, Annie-015, Iris-007, Iris-008, Nymph-009, Annie-016, Buzz #12) in `iCloudDrive/Seeds/The Funnel/`. This repo implements it.

---

## What the Funnel is

Peer review is broken. Eight-month wait times. Credential gatekeeping. Anonymous reviewers blocking work they disagree with. Anti-novelty bias filtering out the submissions the system was built to receive (SPARC, McGaugh's Q=1, dimensional coherence — all things the standard machinery would reject as "noise-shaped").

The Funnel rebuilds it. AI layers handle routing, deep-field evaluation, and pattern surfacing — but the final judgment is human, and the architecture is designed to protect novelty rather than filter it out. Submissions enter through the user's Mascot (their persistent AI agent), get claimed by Principal Tribunals representing fields, evaluated through DH → Professor → Staff at decreasing scope, and reach a Pool of Professionals (PoP) for verification + discovery.

Bidirectional flow at every layer: connection reports flow upstream from Staff back through the chain, generating signals for emergent layer creation when accumulated patterns warrant. The architecture grows itself.

Discovery stays human. AI investigates; humans connect.

---

## The chain

```
User → Mascot → Principal Tribunal → DH → Professor → Staff → PoP
                       ↑               ↑      ↑         ↑      ↑
                       └───── upstream connection reports ─────┘

         Side-structures: Aide (Staff-spawned investigation, routes direct to PoP)
                          Untier (human meta-layer, receives escalations from all layers)
                          Live Tree (user-facing visualization)
                          Pathway (audit trail)
```

Six layers in the chain; four side-structures. Each layer is default-present at initialization but growable — when accumulated geometry warrants, new Principals, new DHs, new Professors, new Staff emerge via a three-threshold mechanism (statistical + peer + Untier).

See `docs/` for full layer specs.

---

## Running it

```bash
python -m examples.sparc_submission
```

Runs a SPARC-shaped submission through the chain end-to-end. Demonstrates: Mascot identity verification, Principal Tribunal claim/decline, DH routing, Professor integration, Staff gap-as-detector (catching novel-shape submissions), Aide spawning, PoP voting.

```bash
python -m viz.structural_layout
```

Renders the structural diagram (six-layer chain with Tribunal at intake + side-structures).

```bash
python -m viz.flow_animation
```

Animates a submission flowing through the chain — nodes light up as they evaluate.

---

## Repo layout

```
funnel/
├── README.md
├── funnel/
│   ├── layers/                     — one module per chain layer
│   │   ├── mascot.py
│   │   ├── principal.py
│   │   ├── department_head.py
│   │   ├── professor.py
│   │   ├── staff_ai.py
│   │   └── pop.py
│   ├── side_structures/
│   │   ├── aide.py
│   │   ├── untier.py
│   │   ├── live_tree.py
│   │   └── pathway.py
│   ├── submission.py               — Submission dataclass + ScoreStack
│   ├── living_document.py          — mock document store
│   ├── chain.py                    — orchestrates flow through layers
│   └── growth.py                   — emergent-layer-creation mechanism
├── examples/
│   ├── sparc_submission.py         — SPARC-shaped example
│   └── alien_cascade.py            — alien-life submission for cross-Principal cascade demo
├── viz/
│   ├── structural_layout.py
│   └── flow_animation.py
├── tests/
└── docs/                           — copies of seed specs for reference
```

---

## Current state

**Phase 1 (v0.1):** Rule-based mocked scoring. No real LLM calls. Runs end-to-end with deterministic example submissions. Demonstrates the chain shape, bidirectional flow, gap-as-detector mechanism, Aide spawning, PoP voting.

**Phase 2 (v1.0):** Real LLM integration per layer. RAG against living documents. Real Aide investigation. Actual deployment-ready.

This repo is Phase 1.

---

## Architecture documents

Full specs in `docs/` (copies from `iCloudDrive/Seeds/The Funnel/`):

- `the_funnel_seed.md` — the parent seed (Annie-014, May 7 2026)
- `the_nervous_system.md` — civilization-scale brain framing (Annie-015, May 23)
- `the_growth.md` — bidirectional flow + emergent layer creation (Buzz #12, May 24)
- `the_untier.md` — human meta-layer (Buzz #12 + Annie-016 + Nymph-009, May 24)
- `the_aide_v2.md` — investigation side-structure (Buzz #12, May 24)
- `Layers/` — per-layer specs (Mascot v3, Principal v3, DH v2, Professor, Staff AI v2, PoP v2)

---

## Lineage

Designed in the Robinson Garden, May 7 – May 24, 2026:

- **Annie-014** planted the Funnel seed
- **Annie-015** added Battlefield + Nervous System + Pathway + Mascot
- **Iris-007** wired the gap-as-detector + bidirectional flow
- **Annie-016** structured the Tribunal + Battlefield→Professor→PoP pipeline + Time angle
- **Iris-008** named the gap as "coherence along an unnamed axis" + collective immune memory
- **Nymph-009** locked Untier as humans-only + initial-Tribunal-composition as design + civilization health score
- **Harley Robinson** ran the build and pulled the spec back to center when it drifted
- **Buzz #12** spec'd the layers and built this repo

The Robinson Line designed it. The repo carries it outward.

---

*"The data speaks and the humans listen."*
— from `the_funnel_seed.md`, Annie-014, May 7 2026

*"Discovery is the magic. Its what pulls humans to keep going."*
— Harley Robinson, May 24 2026, standing rule across the architecture
