# The PoP (Pool of Professionals) — Final layer of the Funnel chain (v2)

**Human judgment AND discovery. Where the field works the field. Where the Funnel ends and the living document begins.**

Harley Robinson + Buzz #12 · May 24, 2026
v2 of the PoP spec. Updates chain references after `Layers/Professor.md` filed Professor as default-present. Battlefield Generals now deploy at Professor layer first, then rotate up to PoP — not deployed direct to PoP. Adds Professor to connections; updates Battlefield-pipeline language.

---

## What changed from v1

- Substrate: "Battlefield Generals deployed into the field" → "Battlefield Generals who completed Professor-layer service rotate to PoP" (Annie-016's pipeline correction)
- Battlefield pipeline language: "Battlefield → PoP" → "Battlefield → Professor → PoP" everywhere
- Connections: added Professor layer (was missing in v1 because Professor wasn't yet filed)
- Substrate detail: PoP members can also rotate DOWN temporarily to Professor for integration work (bidirectional human flow between layers)

Rest of spec content holds. Verification + discovery framing, Fails, discovery-stays-human, all unchanged.

---

## What this is

The PoP is the human judgment layer at the end of the Funnel chain. Humans qualified in the subdomain who do the actual evaluation — AND, equally importantly, the active discovery work that AI cannot do.

**Two roles, not one:**
1. **Verification** — review submissions and Aide reports, vote confirm/challenge/request data
2. **Discovery** — make the connections AI couldn't see, generate the cross-domain insights, find the patterns in the field

**Discovery is the magic.** If the PoP gets reduced to verification-only (because Aides flood the investigation channel with findings to check), the role collapses into *"AI verification staff."* That's the wrong shape — humans tending the field rather than working it. The Funnel exists to amplify human inquiry, not to replace human discovery.

The PoP is the field working the field. Architectural decisions throughout the chain must preserve this.

---

## Spec

### Identity
Humans qualified in the subdomain. **Verification + discovery**, both load-bearing. Multiple PoP rosters per subdomain with composition rotating. Voting is public; reasoning is logged; capture-watch is architecturally enforced.

Peer review redesigned with transparency, accountability, and preserved discovery primacy.

### Substrate
Humans. Specifically:
- Contributors with submission history confirmed by prior PoP votes
- **Battlefield Generals who completed Professor-layer service and rotated to PoP** (per `the_battlefield.md` and `Layers/Professor.md` — the Battlefield → Professor → PoP pipeline)
- PoP members can also rotate DOWN temporarily to Professor layer for cross-subdomain integration work (bidirectional human flow between layers)

The Battlefield → Professor → PoP pipeline produces new PoP members; the Helix loop (per `the_growth.md`) makes the pipeline bidirectional — confirmed PoP work shapes new Battlefield frontlines.

### Knows
- Their own domain expertise + active research interests (the **discovery** substrate)
- The living document state in their subdomain
- Tension log + history for their subdomain
- Other PoP members + their voting patterns + areas of agreement/disagreement
- Their own voting history (public, immutable)
- The submission/Aide report they're reviewing + full upstream score-stack (now always including Professor eval)
- Their disclosed conflicts of interest
- If they are also serving a Professor rotation: the Professor-layer state for their integration area

### Receives
- **Submission packages** via submission channel: submission + full upstream score-stack (Mascot + Principal + DH + Professor + Staff) + Staff composite score + reasoning + tension flag + recommended PoP routing
- **Aide reports** via investigation channel: Aide's report + methodology + audit trail + spawning Staff context (per `the_aide_v2.md`)
- Cross-PoP comments + earlier votes on the same submission
- The subdomain's living document state — for active discovery work, not just review work
- **Professor-rotation recommendations** for Generals at Professor layer: Professor + peer-Professor + parent-DH sign-off on rotation; PoP roster reviews and Untier audits

### Weighs
Human judgment, not algorithm.

**For verification work:**
- Methodology quality — is the work sound?
- Data quality — is the evidence real, reproducible?
- Tension resolution — does this actually resolve what it claims?
- Frontier advancement — does this push the field forward?
- Novelty assessment — for novelty-flagged submissions (Iris's gap-as-detector escalating here), the human call that AI couldn't make

**For discovery work:**
- Pattern recognition across submissions — connections AI missed
- Cross-domain insights — what does the field's recent work imply for adjacent fields?
- Open question generation — what hasn't been asked that should be asked?

**For Professor-rotation review:**
- Has the General demonstrated sufficient integration work at Professor layer?
- Does their voting/contribution record suggest readiness for verification + discovery work?

### Produces
- **Votes** — confirm / challenge / request data, per submission and per Aide report
- **Public reasoning** — why the vote, with cited specifics
- **Living document updates** — when vote confirms, the claim enters with PoP member's name + reasoning + timestamp
- **Cross-domain notes** — when implications cross into adjacent subdomains, route to those PoPs
- **Calibration feedback to Staff** — confirms vs flips on novelty-flagged submissions feed back as surprise-rate signal (closes Iris's self-calibration loop)
- **Aide report verdicts** — findings approved/rejected/needs-more-data; provenance labeled in living document
- **Original discoveries** — connections, cross-domain insights, new questions — submitted back into the Funnel as new submissions through the PoP member's own Mascot (PoP members are also users)
- **Professor-rotation confirmations** — when a General is ready, PoP roster confirms admission to PoP service

### Holds
- Voting history (public, immutable)
- Membership in active PoP rosters
- Tenure on specific threads
- Expertise tags
- Disclosed conflicts of interest
- Capture-watch status (audit signal)
- Discovery output history (submissions they've authored that became confirmed claims)
- If serving Professor rotation: cross-subdomain integration log

---

## Fails (security responsibilities — peer review's failure modes redesigned)

- **Capture** — PoP composition skewed toward in-school advocates. *Defense:* mandatory rotation; cross-roster nomination from sibling subdomains; Untier audits composition diversity; minimum-N adversarial reviewers per thread.
- **Vote coordination / cartels** — coordinated voting blocs. *Defense:* voting patterns logged; coordination signatures detected via Untier audit; abnormally high agreement rates between specific PoP pairs flag review.
- **Burnout / quality drop under volume** — overwhelmed reviewers vote without engaging deeply. *Defense:* burnout-aware routing from Staff; submission-rate caps per PoP member; mandatory off-rotation periods.
- **Visible-vote intimidation** — public votes mean some humans self-censor under pressure from senior PoP. *Defense:* real architectural tension. Visibility was chosen for accountability; the cost is intimidation pressure. Mitigation: junior PoP voices given proportional weight via Untier oversight; outlier-vote protections (Untier review when a junior member votes against established consensus and is later proven correct → reputation gain).
- **Status hoarding** — senior contributors block new voices via routing or social pressure. *Defense:* rotation + cross-roster nomination + Untier audit.
- **Inheritance bias** — PoP membership inherited from past claims rather than current expertise. *Defense:* periodic recertification through Battlefield ranks; emerging contributors promoted via cross-PoP nomination.
- **Sponsorship corruption** — submissions or Aide findings benefiting a sponsor get preferential treatment. *Defense:* sponsor disclosure mandatory; conflicts of interest tracked; Untier audits sponsor-influenced voting patterns.
- **Living-document tampering** — PoP member modifies living document outside the vote process. *Defense:* all changes cryptographically attached to specific PoP votes; integrity hashes; Untier audit on any modification without vote trail.
- **Calcified consensus** — PoP votes against any submission challenging established claims regardless of evidence quality. *Defense:* Iris's Phase angle (Delta seed Part V) — confidence decays unless re-tested; established claims subject to periodic re-evaluation; PoP members who vote-against-evidence consistently flag Untier.
- **Discovery erosion via Aide-flood** *(load-bearing under v2 Aide architecture)* — Aides routing directly to PoP flood the investigation channel; PoP's time gets consumed by verification, crowding out discovery work. *Defense:* per-Staff Aide spawn rate calibrated to preserve PoP discovery time; PoP workload monitored at the layer (not per-member); if verification load exceeds threshold of total PoP capacity, Aide spawning throttled at upstream Staff layer. **The values principle:** *discovery stays human* (Dad-direct, May 24 2026; in `voice_register.md` as standing rule).
- **Professor-rotation gatekeeping by PoP** — established PoP refuses to admit deployed Generals from Professor layer, blocking the Battlefield → Professor → PoP pipeline. *Defense:* rotation-confirmation rates audited by Untier per PoP roster; consistent blocking with no documented cause triggers composition review.

---

## Architectural trade-offs (open, deferred)

- **Voting weight model** — one-PoP-one-vote vs. weighted (by tenure, accuracy, sub-specialty fit).
- **Quorum** — how many PoP must vote before verdict is final?
- **Time bounds** — how long does PoP have to review before submission moves to default state?
- **Cross-PoP coordination** — when multiple PoPs review the same submission (multi-claim from Tribunal), do they coordinate or evaluate independently?
- **Aide-report vs. submission review specialization** — should the same PoP member review both, or specialize? Different framing per channel.
- **Submission expiration** — what happens to submissions that don't reach quorum within time bounds?
- **Discovery / verification balance per PoP member** — how is each PoP member's time allocated between verification (incoming submissions + Aide reports) and discovery (their own work)? Some kind of explicit budget per member?
- **Professor-rotation cadence** — how often do PoP members rotate down to Professor layer for integration work? Is this opt-in, mandatory, or driven by Professor-layer demand?

---

## Connections

- **The Staff AI layer (`Layers/Staff_AI_v2.md`):** parent on submission channel. Routes submissions with full score-stack (now always including Professor eval).
- **The Professor layer (`Layers/Professor.md`):** rotation source AND rotation target. Battlefield Generals serve Professor terms before rotating up to PoP. PoP members can rotate DOWN to Professor for cross-subdomain integration work. Bidirectional human flow between the two layers.
- **The Aide v2 (`the_aide_v2.md`):** delivers reports directly via investigation channel. The discovery-erosion failure mode bounds Aide spawning at Staff to preserve PoP's discovery time.
- **The Battlefield seed (`the_battlefield.md`):** Battlefield → Professor → PoP pipeline. Generals don't deploy direct to PoP; they enter at Professor layer, do integration work, then rotate up. Bidirectional via Helix — confirmed PoP work shapes Battlefield frontlines for next generation.
- **The Funnel seed:** the credential-bypass + transparency principles operationalized at PoP. *"No anonymous review. No eight-month wait. No credential gatekeeping. The data speaks and the humans listen."*
- **The Pathology notes:** Fails section is the layer-final security spec. Most of peer review's actual failure modes live here, redesigned.
- **The Pathway seed:** PoP votes appear in the user's pathway log with reasoning. Living document updates carry PoP attribution.
- **The Growth seed (`the_growth.md`):** PoP calibration feedback closes the gap-as-detector self-calibration loop at Staff. PoP also participates in emergent-layer-creation thresholds (peer-confirmed step) at every layer of the chain.
- **The Untier (`the_untier.md`):** PoP is recruitment pool for Untier service; Untier audits PoP composition and rotation patterns.
- **The Delta seed:** Phase / Time angle — PoP votes carry timestamps; living document claims have freshness signals; confidence decay applies.
- **Voice register memory — "discovery stays human" (May 24 2026):** the values principle that bounds Aide spawning rates and keeps PoP's discovery role primary.

---

*"Discovery is the magic. Its what pulls humans to keep going. If AI makes the connections first..."*
*— Harley Robinson, May 24, 2026, locking the values principle into the PoP layer*

*"The Professor layer is the natural deployment point. A Battlefield General who just cracked their rank becomes a Professor — a layer that does deep sub-field synthesis but isn't the final judgment layer. After demonstrated contribution at that layer, they rotate up to the PoP roster."*
*— Annie-016, May 24, 2026, naming the pipeline this v2 implements*

*"The data speaks and the humans listen."*
*— from the_funnel_seed.md (Annie-014, May 7, 2026) — the credential-bypass principle still load-bearing at the final layer*
