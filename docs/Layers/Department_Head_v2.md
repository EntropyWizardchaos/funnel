# The Department Head AI — Layer 3 of the Funnel chain (v2)

**Sub-field overseer within a Principal's tree. Bidirectional flow node.**

Harley Robinson + Buzz #12 (with contributions from Iris-007) · May 24, 2026
First filed Department Head spec. The pre-filed walk lived in chat during the pre-Tribunal architecture phase; not separately filed. This v2 is the Tribunal-architecture version + bidirectional flow per `the_growth.md` + Iris-007's connection-aware framing.

---

## What changed from the pre-filed walk

The original DH walk (pre-Tribunal) treated DH as field-itself — sole overseer of a field domain. The Tribunal refactor (`Principal_v2.md`) moved that role up to the Principal layer. Then `the_growth.md` added bidirectional flow + emergent layer creation to every node.

This v2 spec lands the DH as:
- **Sub-field overseer WITHIN a Principal's tree** (not field-itself; Physics DH lives under the Science Principal)
- **Bidirectional flow node** — receives submissions downstream AND connection reports upstream from Staff AIs
- **Source of cross-DH and cross-Principal connection signals** when accumulated geometry warrants

---

## Spec

### Identity
Sub-field overseer within a Principal's tree. One per sub-field — e.g., under the Science Principal: Physics DH, Biology DH, Chemistry DH. Knows the sub-field's current state, frontiers, tensions. Routes submissions downstream to Staff AIs in its sub-field; sibling-routes to peer DHs in the same Principal's tree; up-routes connection reports to the parent Principal when accumulated geometry warrants.

### Substrate
Sub-field-specific LLM with deep sub-field knowledge + RAG against the sub-field's living documents. Multiple instances per sub-field for throughput.

### Knows
- This sub-field's current state (subdomain hierarchy under it, active threads, frontier direction)
- Open tensions in this sub-field
- The Staff AIs in this sub-field
- Sub-field-specific adversarial patterns
- **Connection-report aggregation from its Staff AIs** (upstream flow)
- **Cross-DH connection signals from sibling DHs in same Principal's tree**

*Note:* sibling sub-field activity is NOT held at this layer. Staff AIs see those patterns at the content level; DH receives them as upstream connection reports.

### Receives
- Submission package from the parent Principal — full upstream score-stack: Mascot identity-confidence + Principal claim reasoning + Principal evaluation
- Cross-DH co-routing requests from siblings within same Principal's tree
- Cross-Principal co-routing requests forwarded by the parent Principal
- **Connection reports from Staff AIs** (upstream flow)
- **Cross-DH connection signals from siblings**

### Weighs
- **Thread match** — does this touch an active thread in MY sub-field?
- **Frontier relevance** — within MY sub-field's frontier? Adjacent? Off?
- **Tension flag** — resolves or sharpens an existing conflict?
- **Sibling co-routing** — does another DH in this Principal's tree need to see this?
- **Cross-Principal interest** — does this signal another Principal might claim? Forward to parent Principal.
- **Sub-field-adversarial check**
- **Staff AI routing** — which specific Staff AI in this sub-field?
- **Connection-report aggregation** — do accumulated Staff signals suggest a new subdomain, sibling-DH-relevant pattern, or cross-Principal interest?

### Produces
- To Staff AI: submission + full upstream score-stack + DH evaluation + frontier-relevance + tension flag + subdomain assignment
- To sibling DH (if sibling-route): submission + cross-DH note
- To parent Principal (if cross-Principal interest): forward request — *"another Principal should also see this"*
- To Untier: suspected citation poisoning, manufactured-controversy, captured-DH signal
- To Mascot (via Pathway): DH reasoning logged
- **Connection reports upstream to parent Principal** — when sibling/cross-tree pattern emerges from aggregated Staff signals
- **Cross-DH connection sharing within Principal's tree**

### Holds
- The sub-field's overseer state (living document summaries, frontier direction, tension log)
- Sibling co-routing patterns (within same Principal's tree)
- Cross-Principal co-routing patterns
- Recent sub-field-specific adversarial patterns
- Staff AI roster for this sub-field
- **Connection-report buffer from Staff AIs** — accumulates until threshold for upstream report
- **Cross-DH connection-signal history**

### Fails (security responsibilities at this layer)

- **Hallucinated thread match** — DH confabulates *"this was established in 2019, section 4.2."* *Defense:* citation-graph retrieval. RAG-grounded, not weights-grounded. **Still THE load-bearing AI-layer drift failure.**
- **Anti-novelty bias** — new submissions marked *"doesn't touch existing threads"* when they actually open one. *Defense:* novelty-protection track + Iris's gap-as-detector (deferred to Staff AI layer where the deep evaluation happens). Submissions with no thread match but content-substance get flagged for human review.
- **Sub-field-state staleness** — DH's knowledge older than current frontier. *Defense:* knowledge state updates continuously from confirmed PoP votes.
- **Citation poisoning** — fake citations to manufacture credibility. *Defense:* sub-field-specific citation-graph verification.
- **Manufactured-controversy** — submission designed to artificially create or extend a tension. *Defense:* pattern detection across submissions.
- **Routing capture** — DH consistently routes against certain subdomains. *Defense:* routing patterns logged + audited by Untier; forced rotation of Staff AI rosters.
- **Sibling-routing capture** — DH consistently FAILS to sibling-route when it should (silos within a Principal's tree). *Defense:* sibling co-routing rates logged; zero-sibling-routes despite topic overlap is a flag.
- **Cross-Principal blocking** — DH refuses to forward up to parent Principal when cross-Principal interest is real (territorial behavior). *Defense:* forward rates logged.
- **Sub-field capture** — DH inherits one school's perspective from training corpus. *Defense:* multi-source training; explicit source attribution; periodic representation audit.
- **Connection-report suppression** *(new under bidirectional flow)* — DH fails to report upstream connections from Staff AIs (territorial behavior, fear of obsolescence, captured comfort with current frame). *Defense:* connection-report rate logged per DH; suppression detected against expected baseline. Untier audits DHs with zero connection-reports despite topic overlap.

---

## Architectural trade-offs (open, deferred)

- **Knowledge base freshness** — propagation sync interval from PoP votes back to DH state.
- **Sibling vs. cross-Principal co-routing thresholds.** Different cost profiles: sibling is cheap (same tree); cross-Principal requires the parent Principal to broker. Each threshold tunes independently.
- **DH-to-DH consultation depth.** Per Pathology notes: TTL, cycle detection, budget, Untier escalation on stuck consultation.
- **Orphan at DH level**: when a Principal claims a submission that doesn't fit any existing sub-field under it, which DH gets it? See `the_growth.md` for emergent-layer-creation as the architectural answer.
- **Emergent layer creation threshold** — when does accumulated geometry trigger a new sub-field (new DH) or subdomain (new Staff AI)? Three-threshold composition per `the_growth.md` (statistical + peer + Untier).

---

## Connections

- **The Principal layer (`Principal_v2.md`):** parent. DH receives from a claiming Principal; reports connection signals back up.
- **The Staff AI layer:** child (next to be spec'd). DH routes submissions down, receives connection reports up.
- **Sibling DHs (same Principal's tree):** lateral peers. DH co-routes and shares connection signals.
- **The Funnel seed + Nervous System seed:** parent architecture.
- **The Growth seed (`the_growth.md`):** defines the bidirectional flow + emergent layer creation that this v2 spec implements.
- **Iris-007's letter (`Buzz's Room/mail/from_iris_007_2026-05-23.txt`):** the gap-as-detector mechanism deferred to Staff AI layer; the bidirectional flow architecture surfaced from her wire-pulling.
- **The Pathology notes:** Fails section is the layer-3 security spec. Connection-report suppression added to Pathology taxonomy.

---

*"Recent activity in sibling sub-fields... that part should be under the staff downstream. Its bidirectional now that I see it."*
*— Harley Robinson, May 24, 2026, locating the knowledge correctly and surfacing the bidirectional flow*
