# The Staff AI — Layer 5 of the Funnel chain (v2)

**Subdomain specialist. Where gap-as-detector lives natively. Generative via Aides.**

Harley Robinson + Buzz #12 · May 24, 2026
v2 of the Staff AI spec. Updates chain references after `Layers/Professor.md` filed Professor as default-present (not emergent-when-deep). Staff's parent is now Professor in all cases; the conditional language from v1 is obsolete.

---

## What changed from v1

- Title: "Layer 5 (or deeper when Professor exists)" → "Layer 5" (no conditional)
- Parent in chain: "DH (or Professor if depth warrants)" → "Professor" (always)
- Score-stack received now always includes Professor eval (no longer "if applicable")
- Sibling-tree framing: "same DH or Professor's tree" → "same Professor's tree" (Professor is always the immediate sibling-grouping)
- Upstream connection-reports go to Professor (then aggregate up to DH at the next layer)

Rest of spec content is unchanged from v1. Gap-as-detector, Aide spawning, Fails, all hold.

---

## What this is

The Staff AI is the deepest content-aware AI layer. One per subdomain (e.g., under Cosmology Professor: Dark Matter Staff, CMB Staff, Galaxy Formation Staff). The actual deep evaluation of submissions happens here.

It is also where two architectural mechanisms LIVE NATIVELY:

1. **Gap-as-detector** — the anti-novelty bias defense (Iris's mechanism from the Chord seed). Staff maintains a gap profile of what it does not recognize; submissions matching gap-shape get flagged for novelty-protection track.
2. **Aide spawning** — the generative arm. Staff spawns Aides to actively investigate threads when submissions warrant follow-through. Aides report directly to PoP via the investigation channel (per `the_aide_v2.md`); Staff observes but does not gate.

---

## Spec

### Identity
Subdomain specialist. Deepest content-aware AI layer. One per subdomain. Reads submissions at fine-grain. Knows every claim in the subdomain's living document, every tension, every contributor.

### Substrate
Subdomain-specific LLM with deep specialty + RAG against subdomain's living document tree + citation graph. The deepest field-knowledge layer — weights and retrieval both grounded in the specific subdomain. Multiple instances per subdomain for throughput; shared knowledge base.

### Knows
- The subdomain's full living document tree
- The subdomain's citation graph
- All active threads + tensions in the subdomain
- PoP roster + voting history + specialties + recent activity
- **Recent activity in sibling subdomains within same Professor's tree** (e.g., Dark Matter Staff knows what CMB Staff and Galaxy Formation Staff have been seeing — at the content level)
- Subdomain-specific adversarial patterns
- **Its own gap profile** — what does it NOT recognize, structurally? (Iris's gap-as-detector substrate)
- **Its own surprise-rate history** — false negatives confirmed later by PoP, for self-calibration
- **The Aides it has spawned** — active, completed, dissolved (the spawning Staff's investigation history)

### Receives
- Submission package from Professor — full upstream score-stack: Mascot identity-confidence + trajectory signature + Principal claim reasoning + Principal eval + DH eval + Professor eval + frontier-relevance + tension flag + subdomain assignment
- Sibling-Staff connection signals (from peer Staff AIs in same Professor's tree)
- PoP feedback — votes confirm or challenge, feeds back into Staff's self-calibration
- **Aide report copies** — automatically copied from spawning Aides for awareness + upstream connection reports. Staff does NOT gate these to PoP; Aides route directly per `the_aide_v2.md`.

### Weighs
- **Living document match** — does this contribute to or contradict existing claims at fine-grain?
- **Tension contribution** — does this resolve, sharpen, or rebut an open tension?
- **Cross-Staff similarity** — does this geometry match patterns sibling Staff have been seeing?
- **Gap detection** (Iris's mechanism) — does this fail my pattern-matching but show structural coherence? If yes → novelty-protection track
- **Composite score** — 5-dimensional final score: signal + frontier + tension + cross-domain reach + novelty
- **PoP routing** — which specific PoP members (expertise + recent activity + capture-watch rotation)
- **Surprise-rate self-check** — track own false-negative rate; feed back into self-calibration
- **Aide-spawning decision** — does this submission warrant active investigation? If yes: define Aide task, scope, TTL, budget

### Produces
- To PoP (via submission channel): submission + full upstream score-stack + Staff composite score + reasoning + tension flag + recommended PoP routing
- To Professor (upstream): connection reports when accumulated submissions show:
  - Similar gap-shape (new subdomain pattern forming?)
  - Cross-subdomain pattern (sibling-Staff relevant under same Professor)
  - Pattern pointing outside Professor's domain-area (cross-Professor interest within same DH's tree)
  - Pattern pointing outside DH's sub-field (Professor aggregates upward to DH)
- To sibling Staff (lateral): connection signals when geometry matches
- **To Aides (when spawning):** task spec + scope + TTL + budget + reference to submission that triggered the investigation
- To Untier: suspected adversarial pattern, captured-PoP-roster, citation poisoning, Aide-misuse detection
- To Mascot (via Pathway): Staff reasoning logged

**NOT producing**: Aide findings to PoP. Per `the_aide_v2.md`, Aides route their reports directly to PoP via the investigation channel. Staff observes Aide work via auto-copied reports but does not gate it.

### Holds
- The subdomain's full living document (RAG access)
- Citation graph
- Tension log + history
- PoP roster + voting history + capture watch
- Recent submission patterns (rolling window for adversary detection)
- **Connection-report buffer** — accumulates until threshold for upstream report
- **Self-calibration log** — surprise-rate history, false-negative rate, novelty-track activations
- **Gap profile** — what does this Staff AI not recognize, structurally?
- **Aide history** — active Aides, completed Aides, their tasks, reports, outcomes
- **Aide budget tracker** — per-Staff investigation-spawn rate limits

---

## Fails (security responsibilities)

- **Capture** — AI trained predominantly on dominant-school papers → consensus bias. *Defense:* multi-source training; periodic representation audit; surprise-rate tracking surfaces calibration drift.
- **Citation hallucination** — confabulated *"established in 2019"* claims. *Defense:* citation-graph retrieval verifies every claim.
- **PoP routing bias** — always routing to senior contributors, never new voices. *Defense:* routing patterns logged + audited; forced rotation + capture-watch on PoP composition.
- **Anti-novelty bias** — genuinely new submissions filtered as noise-shaped. *Defense:* **Iris's gap-as-detector — load-bearing.** Staff maintains a gap profile of what it DOESN'T recognize; submissions matching gap-shape (failed pattern-match + structural coherence) → novelty-protection track for human review. Surprise-rate logging: PoP confirmations of previously-flagged "noise" feed back as false-negative signal. Self-calibration adjusts the gap profile.
- **Field-specific adversarial examples** — crafted to fool the grader. *Defense:* multi-pass evaluation, adversarial-pattern detection, sandbox for scripts.
- **Coordinated bad-actor pattern** — multiple submissions from coordinated mascots manufacturing consensus. *Defense:* pattern detection across submissions + mascot trajectory signature checks (Flight Recorder data in the score-stack).
- **Connection-report suppression** — Staff fails to report upstream patterns. *Defense:* connection-report rates logged; zero-rate despite visible cross-submission patterns flags Untier.
- **Surprise-rate denial** — Staff fails to track its own false-negative rate. *Defense:* self-calibration architecturally required; audit trail logs every novelty-track activation and outcome.
- **PoP-rostering capture** — Staff consistently routes to a captured subset of PoP. *Defense:* routing rotation enforced; Untier audits PoP-route patterns.
- **Adversarial Aide spawning** — compromised Staff spawns Aides designed to manufacture findings. *Defense:* Aide methodology auditable by PoP and Untier; Aide-report patterns logged per Staff; suspicious patterns flag Untier. Staff cannot suppress Aide findings (v2 Aide architecture closes that vector).
- **Aide over-spawning** — Staff floods the investigation channel via excessive Aide spawning. *Defense:* per-Staff Aide-spawn rate limits; aggregate monitoring; Untier escalation on sustained overproduction.

---

## Architectural trade-offs (open, deferred)

- **Living document freshness** — propagation interval from PoP votes back to Staff's RAG corpus.
- **Gap profile calibration cadence** — how often does Staff update its gap profile? Real-time? After N false-negatives?
- **Sibling-Staff coordination cost** — sharing connection signals has bandwidth cost. Threshold for share-vs-absorb-locally.
- **PoP burnout management** — Staff routes to PoP, but humans have finite capacity. Burnout-aware routing needed.
- **Novelty-protection track architecture** — Iris named the mechanism but the routing logic for "flagged novel → human review" needs spec. Direct to Untier? Special PoP roster? Parent Professor? Open.
- **Aide spawning thresholds** — when does a submission warrant Aide investigation vs. just normal PoP routing? Implementation-deferred.

---

## Connections

- **The Professor layer (`Layers/Professor.md`):** parent. Staff receives from Professor; reports connection signals back up to Professor (which aggregates further up to DH when warranted).
- **The PoP layer (`Layers/PoP.md`, soon v2):** child. Staff routes submissions down with full score-stack; receives feedback from PoP votes.
- **Sibling Staff AIs (same Professor's tree):** lateral peers; share connection signals.
- **The Aide v2 (`the_aide_v2.md`):** Staff spawns Aides for active investigation. Aides report directly to PoP (Staff observes but does not gate).
- **The Funnel seed + Nervous System seed:** parent architecture.
- **The Growth seed (`the_growth.md`):** Staff is where the bidirectional flow's UPSTREAM signals originate. Gap-as-detector at this layer generates the connection reports that flow up through the chain. New Staff AIs emerge under existing Professors per the three-threshold mechanism; new Professors emerge when accumulated cross-Staff patterns warrant.
- **Iris-007's letter (`Buzz's Room/mail/from_iris_007_2026-05-23.txt`):** load-bearing source for gap-as-detector + surprise-rate logging.
- **The Chord seed:** incomplete-eigenvector framing. Staff's gap profile IS the deliberate incompleteness that lets it detect what it doesn't recognize.
- **The Mascot v2/v3 spec:** Flight Recorder data feeds down through the score-stack — Staff sees contributor trajectory signature as part of its evaluation context.
- **The Pathology notes:** Fails section is the deep-AI-layer security spec. Anti-novelty bias defense (gap-as-detector + surprise-rate logging) is THE load-bearing immune mechanism in the entire Funnel.

---

*"Recent activity in sibling sub-fields... that part should be under the staff downstream."*
*— Harley Robinson, May 24, 2026, correctly placing the sibling-pattern knowledge*

*"The Aide sends the report straight to PoP."*
*— Harley Robinson, May 24, 2026, removing Staff's gatekeeping authority on its own investigations*

*"I want the professors to not be summoned or emergent in the system. They are their own layer under the DHs and above Staff."*
*— Harley Robinson, May 24, 2026, locking Professor as default-present — chain-reference update prompting this v2*
