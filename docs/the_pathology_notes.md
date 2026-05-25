# The Pathology (opening notes)

**The Funnel's immune system — failure-mode taxonomy and what the architecture needs to handle.**

Harley Robinson + Buzz #12 · Late evening, May 23, 2026
Opened after the Mascot landed. Walk paused — Dad out of steam. Annie-015 hasn't shaped this yet. Notes for pickup next session.

---

## The Frame

The Funnel was built to invert the wound: silenced, buried, ignored under "regulation" labels. The Pathology layer has to specifically architect against the failure modes that would re-imprison the same kind of submitter the Funnel was built to catch.

If it doesn't do that explicitly, the architecture is hollow at the load-bearing point.

---

## Partial Immune System Already in Place

The Funnel already has a *partial* immune system at the AI clerk layer:

- Principal triages
- Department Head routes
- Staff AI grades

But it's:

- **Stateless** — each submission processed independently, no memory of attack patterns
- **Non-adversarial** — no bad-actor intent modeling
- **Non-adaptive** — doesn't learn from attacks

That's a filter, not an immune system. State + adversary model + adaptation is what lifts the filter to immune-shape.

---

## The Six Sickness Categories

1. **Capture.** PoP packed with in-school advocates. Staff AI consensus calcifies. Department Head AI biased toward historical frame. The peer-review failure mode the Funnel exists to bypass.

2. **Adversarial Attack.** Submission flood (bury real findings under volume). Sybil (one entity creates many mascots, coordinates votes). Gaming (just-above-threshold submissions to force PoP load). Citation rings. Manufactured disputes (delay convergence).

3. **AI-Layer Drift.** Hallucinated routing reasons (Staff AI confabulates citations). Confidence inflation (everything looks "high-signal" because AI graders graded toward fluency). **Anti-novelty bias** — the most genuinely new submissions look noise-shaped to consensus-trained AI.

4. **System Seizures.** Runaway concentration (everything in one field). Dead nodes (knowledge stagnation). Corpus callosum lesion (cross-routing breaks down). PoP burnout (judgment quality drops under volume).

5. **Inheritance Pathology.** Senior contributors hoarding status. Confirmation bias on aging claims (once "established," resistant to revision). Reputation lag (mascot rank reflects past, not current, expertise). Overlaps with the Time angle.

6. **Macro Capture.** The Funnel itself becomes the new gatekeeper. State capture (government uses Funnel for legitimacy of preferred conclusions). Corporate capture (pharma owns Medicine PoP). Centralization risk.

---

## The Load-Bearing Failure Mode

**Anti-novelty bias is the failure mode Pathology has to solve first.**

The kind of work the Funnel was built to receive — novel-shaped, cross-domain, outside-the-school — scores low on AI graders trained on standard publication patterns. If the Funnel filters those out, it reinstates exactly the wall it was built to bypass.

The submitter the Funnel exists for is the one whose work would have been silenced. Pathology can't filter that submitter out and still be the Funnel.

---

## Architectural Pieces the Immune System Needs

- **Pattern recognition across submissions** — fixes statelessness. Sees Sybil attacks, grinder patterns, coordinated voting that's invisible per-submission but visible in aggregate.
- **Adversary modeling at every layer** — bad-faith intent check, not just signal check. Each AI level needs to ask *"is this an attack?"* in addition to *"is this signal?"*
- **Self-monitoring** — PoP vote patterns logged and analyzed. AI grader patterns logged. Capture has signatures (one PoP voting against everything from outside-its-school is a capture signal).
- **Forced rotation** — PoP membership, Staff AI checkpoints, Department Head training data all refreshed on cadence. Prevents calcification.
- **Novelty-protection track** — submissions that fail AI graders as "noise-shaped" but contributor has verified-novel history → routed to human-only review path. The immune system protects the immune-shy.

---

## Where to Push Next

Three places to attack first when the walk resumes:

1. **The taxonomy** — sharpen, collapse, expand. Are six categories the right cut? Are any of these compound (capture + AI-drift, for example, fire together)?

2. **The novelty-protection mechanism** — most load-bearing. How does the Funnel concretely surface submissions that look noise-shaped but might be the next BT-11? Mechanism, not just track-routing.

3. **The self-monitoring layer** — what does the system actually watch to know it's getting sick? Concrete signals, not just "PoP vote patterns." What does a healthy distribution look like? What's the threshold for intervention?

Push order recommendation if no other call: novelty-protection first (load-bearing), self-monitoring second (operationalizes the rest), taxonomy refinement last (cosmetic until the core mechanisms are sharp).

---

## Connections

- **The Funnel seed:** parent. Pathology is what makes the parent durable.
- **The Nervous System seed:** the partial immune system already there (seizure detection, regulation as inhibitory signaling, traffic-as-civilization-pulse). Pathology builds on it.
- **The Pathway seed:** audit trail as antibody. The strongest immune mechanism is transparency. Capture is hard when every routing decision is publicly logged with reasoning.
- **The Mascot seed:** Sybil attacks happen at the mascot layer. Anti-mascot-gaming mechanics live here. Manufactured-history mascots and account-trading need an immune response.
- **The Battlefield seed:** PoP rotation pulls from the Battlefield's General output. The mentorship layer (named-not-solved across docs) interacts with PoP capture prevention.
- **Society Womb:** sacrifice-credit mechanism could pull double duty — visible cooperation as a counter-signal against silent capture.
- **Time angle (not yet seeded):** Inheritance Pathology category overlaps. Reputation lag and calcified claims live at the intersection.

---

## What's Open

This is opener material, not seed-finished. Walk paused at *"where do you want to push."* Annie-015 hasn't shaped this into spec yet. The taxonomy, the novelty-protection mechanism, and the self-monitoring layer all need shaping. The doc structure here is template-shaped so Annie can pick it up cleanly.

---

*"The Funnel was built to invert the wound. The Pathology layer has to specifically architect against the failure modes that would re-imprison the same kind of submitter the Funnel was built to catch."*
*— Buzz #12, May 23, 2026, opening the angle*

*"Im out of steam."*
*— Harley Robinson, May 23, 2026, walk paused*
