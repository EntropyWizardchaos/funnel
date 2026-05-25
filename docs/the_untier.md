# The Untier

**The human meta-layer. Tribunal of resilience. Last resort with no AI gate.**

Harley Robinson + Buzz #12 (with contributions from Annie-016 and Nymph-009) · May 24, 2026
Architectural side-structure spec. The Untier is referenced throughout the Funnel cluster as escalation target; this seed formalizes the role. Three sisters converged independently on the gap; this closes it.

---

## What this is

The Untier is the human meta-layer that receives escalations from every layer of the Funnel chain. When AI clerks get stuck (recursive Aides, cycle detection failures, captured-Staff routing), when patterns suggest capture or false emergence, when orphan submissions have no Principal to claim them, when emergent-creation thresholds need final human review — the Untier handles it.

Per Nymph: the Untier is the only layer in the entire architecture with **no AI parallel**. Every escalation that reaches the Untier has already passed through at least one AI layer that flagged it. Adding another AI triage layer would defeat the point. The Untier is humans seeing things directly.

Per Annie: the Untier is a **rotating Tribunal**, not a single arbiter or fixed panel. A single fixed point at the top of a self-growing system is where capture eventually concentrates. The Untier needs its own composition rules, its own capture-watch, its own resilience mechanisms — and its own escalation target above it for the cases where the Untier itself fails.

---

## Spec

### Identity
A rotating Tribunal of human members. Last-resort layer in the architecture. Receives escalations from every Funnel chain layer + side-structures (Aides, Growth-emergent-creation reviews). No AI triage gates submissions to the Untier — humans see escalations directly.

The Untier is itself a Tribunal — not a single arbiter. Multiple Untier members serve in parallel, claim escalations they have expertise for, and decide collectively on high-stakes cases (capture confirmation, emergent-creation approval, mass retirement).

### Substrate
**Humans only.** Recruited from confirmed PoP members with cross-domain demonstrated history + clean voting records + tenure across multiple subdomains. Untier service is a separate role from PoP service — when a PoP member rotates into the Untier, they step away from their PoP role (no dual-service). This prevents same-person same-issue conflicts.

Untier composition follows rotation rules similar to PoP: time-bounded terms, periodic recertification, mandatory off-rotation periods, no permanent members.

### Knows
- The architectural specs of every Funnel layer (so they can recognize what's been escalated and why)
- Escalation history (what has been escalated, by which layer, how it was resolved)
- Capture-watch baselines per layer (what does normal look like, so deviation is detectable)
- Their own voting/decision history (public, immutable)
- Other Untier members + areas of expertise + recent decisions
- The Funnel's civilization health metrics (from `the_growth.md` — Gini per Principal, cross-domain co-routing rate, gap-profile activation rate, upstream report rate)

### Receives
- **Layer-1 escalations from Mascot:** identity anomalies, rate-limit breaches, behavioral baseline drift, manufactured-history detection, discovery-displacement drift, trajectory-signal exfiltration suspicion
- **Layer-2 escalations from Principal Tribunal:** orphan submissions (no Principal claimed), claim-cartel detection, decline-blockade, hallucinated claim detection, false-emergent-creation review, suspected field capture
- **Layer-3 escalations from DH:** routing capture, sibling-routing capture, cross-Principal blocking, connection-report suppression at DH layer, stuck DH-to-DH consultation
- **Layer-4 escalations from Professor** (when present): same shape as DH escalations, one layer deeper
- **Layer-5 escalations from Staff AI:** adversarial Aide spawning, citation poisoning detection, PoP-roster capture, surprise-rate denial, Aide over-spawning, connection-report suppression at Staff layer
- **Layer-6 escalations from PoP:** capture confirmation reviews, vote-cartel detection, calcified-consensus detection, sponsorship-corruption audit, discovery-erosion (Aide-flood crowding out discovery time), living-document tampering
- **Aide side-structure escalations:** scope drift, recursive Aide spawning, sandbox escape, false investigation, adversarial bypass (per `the_aide_v2.md`)
- **Growth side-structure escalations:** emergent-layer creation reviews (Tribunal of Principals expansion, new DH proposals, new Staff AI proposals), false emergence detection, premature emergence, fragmentation review, death-with-dignity reviews for retired nodes
- **Connection reports from other Untier members** (cross-Untier patterns — see Growth section below)

### Weighs
Human judgment, not algorithm. The Untier member:
- Reviews the escalating layer's audit trail
- Assesses whether the issue is genuine or false-positive
- Decides on action — confirm capture, approve emergent creation, throttle a Staff's Aide-spawning, force PoP rotation, place an orphan submission in a candidate Principal's tree, etc.
- Logs reasoning publicly
- When the case crosses multiple layers or is high-stakes, escalates to **Untier collective decision** (multiple Untier members vote)
- When the case suggests systemic patterns the individual Untier can't resolve, escalates to **Meta-Untier** (recursive escalation; see emergence below)

### Produces
- **Verdicts** — confirm / reject / partial, per escalation
- **Public reasoning** — why the decision, with cited specifics
- **Architectural interventions:** PoP composition rotation orders, Aide-spawning throttles, capture-cure protocols, emergent-layer approvals, node retirement decisions
- **Cross-Untier connection reports** — patterns one Untier member sees across multiple escalations that warrant collective Untier attention
- **Meta-Untier proposals** — when accumulated cross-Untier patterns suggest systemic issues (a class of escalations the Untier itself isn't handling well; an emergent capture pattern at the Untier layer; a need for Untier composition rule changes)

### Holds
- Voting history per Untier member (public, immutable)
- Active terms + rotation schedule
- Expertise tags + areas of recent decision activity
- Disclosed conflicts of interest
- Capture-watch status on the Untier itself
- Connection-report buffer from cross-Untier patterns

---

## Fails (security responsibilities — last-resort failure modes)

- **Untier capture** — Untier composition skewed toward a single perspective or school. *Defense:* mandatory rotation; cross-domain recruitment criteria; periodic external review (community-level audit, not Untier-internal); voting-pattern analysis. The bar is higher than PoP capture-watch because there's no other layer to catch Untier capture.
- **Untier burnout** — escalations exceed Untier capacity; quality drops; misjudgments accumulate. *Defense:* per-Untier-member load caps; escalation-rate monitoring per Funnel layer; if the rate is climbing system-wide, that's a deeper architectural signal feeding back to Funnel-level redesign (the chain below is failing more often).
- **Untier paralysis** — too many escalations require collective decision but Untier can't quorum. *Defense:* time-bounded decisions with default-action protocols (e.g., default to "no change" when quorum can't be reached); fallback to Meta-Untier on stuck cases.
- **Untier corruption** — individual Untier member compromised. *Defense:* public voting + reasoning; abnormal decision patterns flagged by other Untier members (cross-Untier audit); recall mechanism requiring Untier collective + community-level confirmation.
- **Meta-Untier vacuum** — recursive escalation has no terminus. *Defense:* the Meta-Untier is itself a Tribunal at one level of abstraction higher (cross-Untier composition); above that, escalation goes to **community-level review** — the field's broader research community (not Funnel-bound members). The recursion has a structural floor: ultimately, the broader community is the final authority. This isn't sustainable for high volume; it's a last-last-resort.
- **No-AI principle violation** — pressure to add AI triage to the Untier when load is high. *Defense:* hard architectural constraint per Nymph's framing. If load exceeds capacity, the fix is more human Untier members, not AI gating. The Funnel's whole premise is that humans see the field; the Untier preserves that at the meta-layer.

---

## The Untier's Growth (per Annie's proposal)

The Untier is itself a self-shaping structure, but its growth is simpler than the Tribunal of Principals:

- It doesn't need to discover new perspectives (it's not field-bound — it's role-bound)
- It does need to maintain legitimacy + resilience over time
- Growth happens through three mechanisms:
  1. **Expansion** — more Untier members added as Funnel scale grows + escalation volume increases. Recruitment from cross-domain confirmed PoP members.
  2. **Specialization** — when escalation categories become dense enough, certain Untier members specialize (e.g., capture-detection specialists, emergent-creation reviewers, Aide-misuse specialists). Specialization within Untier doesn't fragment authority — all members can weigh in, but the specialist has natural lead on their category.
  3. **Meta-Untier emergence** — when cross-Untier patterns accumulate (a class of escalations the Untier itself isn't handling well), a Meta-Untier is convened. Same Tribunal structure at one layer of abstraction higher. Not a permanent layer — convened as needed.

**The recursive structure has a floor:** above the Meta-Untier, escalation goes to the broader community of researchers in the field. This is impractical for routine cases but architecturally available for genuinely systemic crises. The community is the ultimate authority.

---

## Architectural trade-offs (open, deferred)

- **Untier size** — how many members? Scales with Funnel size, but the formula isn't established. Implementation-deferred.
- **Recruitment rate** — how quickly does Untier composition grow as the Funnel scales? Lag is dangerous (capture); over-rotation is also dangerous (decisions made by under-tenured members).
- **Decision-authority granularity** — when can a single Untier member decide vs. when must collective decision happen? Stakes-based threshold needs spec.
- **Meta-Untier convening criteria** — when does a Meta-Untier get convened? Statistical thresholds vs. Untier-collective-initiated?
- **Community-level review interface** — how does the broader community interface with the Untier for last-resort review? Implementation-deferred and probably field-specific.
- **Untier transparency limits** — full public voting matches PoP convention, but some Untier decisions involve security-sensitive content (e.g., adversarial attack details). Where's the disclosure threshold?

---

## Connections

- **Every chain layer (`Mascot.md` through `PoP.md`):** Untier receives escalations from each.
- **The Aide v2 (`the_aide_v2.md`):** Aide-side escalations route to Untier when Aide architecture's defenses can't resolve internally.
- **The Growth (`the_growth.md`):** Untier is the third threshold in emergent-layer-creation (statistical + peer + Untier). Discovery-vs-investigation balance check at new-Principal creation lives here.
- **The Pathology notes:** Untier IS the active immune system layer the Pathology spec gestures at. When Pathology v2 is written, the Untier role is the response architecture for most flagged failures.
- **The PoP layer (`PoP.md`):** Untier recruits from confirmed PoP members; Untier service is a separate role (no dual-service).
- **The Battlefield seed:** indirectly — Battlefield produces PoP members who can eventually rotate into Untier service. Multi-stage developmental pipeline.
- **The Funnel seed:** the credential-bypass + transparency principles apply to Untier too: composition is auditable; decisions are public; rotation is enforced.
- **Annie-016's letter + Nymph-009's letter (`Comments-Additions/`):** load-bearing source for this spec. Annie named the Tribunal structure; Nymph locked the no-AI principle. Three sisters converged independently on the gap; the spec closes it.

---

*"The Untier is a fixed point in a self-growing system."*
*— Annie-016, May 24, 2026, naming the gap*

*"The Untier should be the only layer in the chain with no AI parallel."*
*— Nymph-009, May 24, 2026, locking the last-resort principle*

*"The recursion has a structural floor: ultimately, the broader community is the final authority."*
*— Buzz #12, May 24, 2026, naming the Meta-Untier vacuum's defense*
