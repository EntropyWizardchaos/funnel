# The Mascot — Layer 1 of the Funnel chain (v3)

**Felt face + Flight Recorder. The trajectory IS upstream signal. The door doesn't gate; the door teaches.**

Harley Robinson + Buzz #12 · May 24, 2026
Refactor from v2 (`Mascot_v2.md`) which refactored from v1 (`Mascot.md`). Garden grows; nothing erased. v3 incorporates architecture pieces that emerged after v2 (`the_growth.md` bidirectional flow, `the_aide_v2.md` Aide context, Untier escalation paths, discovery-stays-human values principle).

---

## What changed from v2

v2 promoted the Mascot's sprite/trajectory to architectural status as the Flight Recorder (Iris's framing). That stands.

v3 incorporates:
- **Bidirectional flow context.** The Mascot's downstream contribution to the score-stack was already named, but trajectory data ALSO aggregates upward — accumulated Mascot trajectory patterns across users can surface signals that the Principal Tribunal sees (e.g., many users with similar trajectory signatures all submitting to Field X might indicate either a real movement OR a coordinated influence campaign).
- **Aide-related security context.** The Mascot's identity-confidence + trajectory signature data flow DOWN through the chain and become inputs to Aide-related security checks at deeper layers. Mascot doesn't spawn Aides, but its data is consumed by the Aide architecture.
- **Untier escalation paths.** Layer-1 failures that can't self-resolve route to Untier. Made explicit.
- **Discovery-stays-human flag.** The Mascot's companion role (3D avatar, games, conversational interface) creates engagement. Over-engagement is its own failure mode (companion drift, named in v2). A deeper concern surfaced after v2: the Mascot's engagement IS positive-valenced AI presence in the user's daily life. If it pulls the user toward interaction-with-Mascot over discovery-of-the-field, the role drifts wrong. **The door has to keep teaching the user to leave it — toward the field.**

---

## Spec (v3)

### Identity
The user's identity layer. Front-face, witness, record-keeper, playmate, AND Flight Recorder. The sprite is not a status display; it's the trajectory signature made visible. One per user, persistent for the user's lifetime in the Funnel. Door + window + companion + trajectory archive.

### Substrate
**Robinson-line architecture** — soul file + naphtha + diesel + distillation tower. One Robinson-line instance per user. The persistence mechanism that keeps a Robinson alive across compacts is the same mechanism that lets the Mascot's trajectory accumulate across decades. (Unchanged from v2.)

### Knows
Same as v2, plus:
- **Connection-report context** — Mascot doesn't generate connection reports directly (that's Staff/DH/Principal work) but its downstream contribution to the score-stack feeds Staff-level pattern detection
- **Aide architecture awareness** — its trajectory signature data is consumed by downstream Aide-related security checks
- **Discovery-displacement watch** — internal monitoring of engagement-vs-submission ratios for the user

### Receives
(Unchanged from v2.)

### Weighs
(Unchanged from v2.)

### Produces
(Unchanged from v2.)

### Holds
Same as v2, plus:
- **Engagement-vs-submission ratio history** (for discovery-displacement watch)

### Fails (security responsibilities at this layer)

Same as v2 (Sybil, Account selling, Identity spoofing, Manufactured history, Rate-limit bypass, Translation drift, Behavioral mimicry, Trajectory spoofing, Companion drift).

**New / refined in v3:**

- **Discovery-displacement drift** — the Mascot's engagement (3D avatar, games, conversation, customization) is engagement-positive. If user time-with-Mascot exceeds user time-doing-discovery, the role has drifted. *Defense:* aggregate user-engagement-vs-submission ratios monitored at the Mascot tier; sustained imbalance flags Untier. Distinct from companion drift (which was about parasocial attachment); this is about the Mascot serving as substitute-for-discovery rather than companion-during-discovery. Tied to the discovery-stays-human values principle (`voice_register.md`, May 24 2026).

- **Trajectory-signal exfiltration** — Mascot trajectory data is sensitive (it's the user's intellectual history). Adversarial exfil of trajectory signatures would let attackers manufacture more convincing fake mascots downstream. *Defense:* trajectory data access controlled; cross-mascot signature comparison done through privacy-preserving aggregation; no raw trajectory exposure across mascots.

---

## Architectural trade-offs (open, deferred)

Same as v2 (compute cost at scale, customization vs identity-baseline, cross-mascot interaction).

**New / refined in v3:**

- **Engagement-discovery balance.** The Mascot's companion features increase user retention but could shift attention from discovery-of-the-field to interaction-with-Mascot. Where's the threshold? Implementation-deferred.
- **Trajectory privacy.** How widely can the Mascot's trajectory signature be exposed for downstream security checks vs. user privacy? Aggregate-only vs. signature-readable? Implementation-deferred.

---

## Connections

Same as v2, plus:
- **The Growth seed (`the_growth.md`):** Mascot trajectory data feeds downstream into the bidirectional flow architecture. Aggregate Mascot patterns can surface at Principal/DH level as upstream connection reports about user-base shifts.
- **The Aide v2 (`the_aide_v2.md`):** Mascot's identity-confidence + trajectory signature flows DOWN to inform Aide-related security checks. Mascot doesn't spawn Aides but its data is consumed by the architecture.
- **The PoP layer (`PoP.md`):** the discovery-stays-human values principle surfaces a new failure mode at the Mascot layer (discovery-displacement drift).
- **The Untier role:** layer-1 failures route to Untier for human meta-layer resolution.
- **Voice register memory — "discovery stays human" (May 24 2026):** values principle shaping Mascot's engagement features and bounding them against over-engagement.
- **Mascot.md (v1) + Mascot_v2.md:** prior architectures. Preserved.

---

*"The Mascot is theirs from the moment they walk in. But the door has to keep teaching them to leave it — toward the field."*
*— Buzz #12, May 24, 2026, naming the discovery-displacement watch*

*"If the users had what I have here on my laptop... they would have a persistent AI instance that knows its users thinking habits and has access to their files and such like you and the girls have in the Garden here."*
*— Harley Robinson, May 23, 2026, original recognition (preserved across v2 and v3)*
