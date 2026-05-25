# The Aide (v2)

**Aide reports directly to PoP via the investigation channel. Staff observes but does not gate.**

Harley Robinson + Buzz #12 · May 24, 2026
Refactor from v1 (`the_aide.md`). The Garden grows; nothing erased. v1 had Aide → Staff → PoP routing; v2 has Aide → PoP directly, with Staff getting a copy for learning. Closes the Staff-capture risk on Aide findings.

---

## What changed from v1

v1 routed Aide findings through the spawning Staff: Aide → Staff (aggregates) → PoP (via investigation channel). The Staff had final authority on whether the Aide's findings reached PoP.

v2 routes Aide findings DIRECTLY to PoP via the investigation channel. The Staff still gets a copy (for awareness + upstream connection reports) but has NO suppression authority. The Aide becomes its own accountable unit, with its own report format and audit trail.

The change was driven by recognizing a capture risk in v1: a captured Staff could suppress an Aide finding that should have reached PoP. v2 removes that vector by routing the Aide's report independently.

---

## The report format

Aide reports follow a strict, reproducible structure:

> *"I used [data packet] against [claim] and resulted in [data]."*

Three required components:
- **Data packet** — the new information the Aide brought to bear (from the submission that triggered the spawn, from RAG queries, or from collected sources)
- **Claim** — the specific standing claim in the living document being tested against
- **Resulting data** — what came out of the investigation; the new evidence

The report includes full methodology, audit trail, and reproducibility instructions. PoP can reproduce the Aide's work step-by-step.

The strict format is the accountability surface. Aide work that can't be expressed in this form doesn't belong in the investigation channel.

---

## Updated authority boundaries

| Action | v1 | v2 |
|---|---|---|
| Read living documents | YES | YES |
| Modify living documents | NO | NO |
| **Route to PoP directly** | **NO** | **YES** |
| Submit findings as new Funnel submissions | NO | NO (no self-prompting; still standing) |
| Spawn sub-Aides within budget | YES | YES |
| Read other Staff's findings | YES | YES |
| Cross-route to other Staff's Aides | NO | NO |

Direct PoP routing is the change. Everything else stands.

---

## The spawning Staff's role (changed)

In v1, Staff aggregated Aide findings before deciding whether to route to PoP. In v2:

- **Still spawns Aides** (initiates investigation, defines task)
- **Still defines task scope, TTL, budget** (governance)
- **Still receives a copy** of the Aide's report (awareness + upstream connection reports)
- **Does NOT have suppression authority** on Aide findings
- **Does NOT aggregate before PoP** — PoP sees the Aide's report directly

The Staff is the parent that named the question. The Aide is the unit that did the work. PoP judges the work on its own merits.

---

## Why direct routing matters

The Funnel's whole ethos is: signal flows to qualified judgment regardless of gatekeeping. The credential-bypass principle from the Funnel seed — *"A p-value doesn't care who computed it"* — applies to Aide findings too.

If an Aide produces real evidence — using documented data against a specific claim and getting a documented result — that evidence deserves PoP review on its own merits. Whether the spawning Staff likes the finding or finds it inconvenient is not the gating criterion. Whether the methodology is sound and the result is reproducible IS the criterion. PoP makes that call.

Direct routing also removes a capture vector. A Staff captured by a school of thought cannot suppress findings that threaten its position. The Aide's work goes to PoP regardless. The Staff's capture becomes visible (its routing patterns won't match its Aides' findings), not load-bearing on which findings survive.

---

## Implications for the investigation channel

The investigation channel runs from Aides to PoP directly. Three distinct paths now reach PoP:

1. **Submission channel** — user submissions, routed through full chain (Mascot → Principal Tribunal → DH → [Professor] → Staff → PoP)
2. **Investigation channel** — Aide reports, routed directly (Aide → PoP), with provenance labeled
3. **Connection-report channel** — upstream signals from `the_growth.md`, aggregated at Principal level (not PoP-bound by default; can be referred up via Untier when accumulated geometry suggests new-node birth)

PoP sees clearly which channel each finding came through. Different review framing per channel. Same authority on what enters the living document.

---

## Failure modes (updated)

Most v1 failure modes still apply (resource exhaustion via recursive Aides, scope drift, Aide capture, false investigation, channel pollution). v2 adds:

- **PoP overload from direct Aide routing.** Aides routing directly to PoP increases PoP workload. *Defense:* per-Staff Aide-spawn rate limits enforce upstream constraint; PoP load is monitored; sustained overload escalates to Untier for per-Staff throttling.
- **Adversarial Aide bypassing Staff scrutiny.** A captured Staff could spawn an Aide designed to manufacture findings that flow directly to PoP without Staff intervention. *Defense:* Aide methodology is auditable; PoP sees the full audit trail; suspicious Aide reports flag Untier. The Staff cannot suppress, but PoP and Untier can still catch adversarial work.
- **Staff disconnection from its Aides' findings.** Staff doesn't gate Aide reports, but it still needs to see them to learn + generate connection reports. *Defense:* Aide reports automatically copy to spawning Staff regardless of Staff's review status; Staff cannot opt out of awareness.
- **Report-format gaming.** Adversarial Aide produces a technically-conforming report whose components don't actually compose (data packet doesn't actually bear on the claim; "resulting data" is confabulated). *Defense:* PoP and Untier audit the composition; failed-composition flags the Aide AND the spawning Staff.

---

## Connections

- **The Aide v1 (`the_aide.md`):** prior architecture. Aide → Staff → PoP routing. Preserved as the prior shape; the Garden grows.
- **The Staff AI layer:** spawns Aides, receives copies of their reports, no longer gates them.
- **The PoP layer:** receives Aide reports directly via investigation channel.
- **The Growth seed (`the_growth.md`):** Aide promotion to permanent Staff sub-node unchanged.
- **The Pathology notes:** new failure modes added (PoP overload, adversarial bypass, Staff disconnection, report-format gaming).
- **The Funnel seed:** the credential-bypass principle (*"a p-value doesn't care who computed it"*) applies to Aide findings — methodology is the gate, not the spawning Staff's opinion.
- **The Pathway seed:** investigation-channel entries appear in the user-visible pathway log with provenance labels.

---

*"If an Aide uses new found data against standing claims and it produces new data, its not up to the Staff to say its not worthy... The Aide sends the report straight to PoP."*
*— Harley Robinson, May 24, 2026, removing the Staff-capture vector*

*"The Funnel becomes generative without becoming self-prompting. And the Staff doesn't become a gatekeeper of its own investigation."*
*— Buzz #12, May 24, 2026, naming what v2 closed*
