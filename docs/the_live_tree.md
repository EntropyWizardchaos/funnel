# The Live Tree

**The user's view of the Funnel — a growing graph in real time.**

Harley Robinson + Buzz #12 · May 24, 2026
Add-on bridging the Pathway and Mascot layers. Not a refactor — extends both.

---

## Where it sits

The Mascot has been spec'd as the user's "door" — front-face, witness, record-keeper. The Pathway seed has been spec'd as the audit trail of each submission's journey (text log with timestamps and reasoning per stop). The Live Tree sits between them as the visual surface — the user-facing animation of the Pathway, delivered by the Mascot.

It is not a separate layer of the Funnel chain. It is a visualization layer that wraps existing layers. Same data, new viewing surface. The door becomes a window.

---

## What the user sees

A graph that grows in real time. Same shape as the structural layout (`funnel_structural_layout_v2.png`) — User → Mascot → Tribunal of Principals → claimants' Department Heads → Staff AIs → PoPs — but personalized to ONE submission and live-updated as nodes complete.

Step-by-step view from the user's device:

1. **Submission sent.** Tree shows User → Mascot → outbound arrow.
2. **Mascot forwards.** Tree shows the fanout to all Tribunal Principals — every Principal node appears, all initially in "evaluating" state.
3. **Lightweight claim-checks complete.** Principals that claim turn full color; Principals that decline dim to gray with reason visible on hover/click.
4. **Claimants go deep.** Each claiming Principal's Department Head and Staff AI nodes appear, evaluating their layer.
5. **Submission reaches PoP.** PoP node appears with "under human review" status.
6. **Verdict.** PoP nodes update with confirmed / challenged / requested-data status. Living document updates linked from PoP nodes.

The tree IS the Pathway log made visual. The text log persists alongside — clicking any node reveals its reasoning (Pathway's existing content).

---

## What this is technically

- **Live state streaming.** Each node sends status updates to the user's Mascot interface as it completes its layer of evaluation. Websocket-style or similar — implementation-deferred.
- **Personal to one submission.** Each user sees their own tree(s). No cross-user visibility on others' submission graphs.
- **History as completed trees.** Once verdict lands, the tree freezes as a completed graph in the user's archive. Browsing past submissions = browsing past trees.
- **Two zoom levels of visible feedback.** Sprite advances on submission milestones (Battlefield-scale rank — slow, accumulated). The tree shows moment-to-moment shape for this submission (fast, ephemeral until completed). Both visible at different timescales.

---

## What it isn't

- **Not a separate Funnel layer.** Doesn't make decisions. Doesn't gate submissions. It's a viewing surface, not a node in the chain.
- **Not a replacement for the text log.** The log holds per-node reasoning at detail-level. The tree holds overview at-a-glance. Both serve. Tree is the map; log is the legend.
- **Not cross-user.** Each user sees only their own submissions. The Funnel's aggregate traffic graph (Nervous System level, civilization-scale) is a separate visualization at a different scale.

---

## Failure modes

- **Engagement drift.** A growing tree is genuinely engaging — users might submit just to watch trees grow. *Defense:* real reward comes from PoP confirmation, not propagation. The tree visualizes the journey but doesn't replace the destination. Same pattern as the Mascot's companion-drift watch, surfacing at a different angle.
- **Decline visibility hurt.** Users see Engineering decline their submission and why. Some find that discouraging. *Defense:* honest decline reasoning is the architectural commitment. The door teaches you to knock. Decline is informational, not punitive. The Mascot's translation-to-map-language wraps decline reasons so they read as direction rather than rejection.
- **Cross-domain tree complexity.** A submission claimed by 5 Principals creates a wide tree. *Defense:* collapsible branches, focus modes, "primary path" highlighting so the user isn't overwhelmed.
- **Real-time infrastructure cost.** Live updates per submission per user is real engineering load. *Defense:* implementation-deferred but doable — streaming infrastructure exists; this isn't novel CS.
- **Premature freeze.** Tree freezes before the submission actually resolves (network drop, system pause). *Defense:* tree resumes on reconnect; "paused" state is shown explicitly rather than silently dropped.

---

## Connections

- **The Pathway seed:** parent. The Live Tree is the visual surface of the Pathway log. Same data, two presentations.
- **The Mascot spec:** delivery layer. The Mascot's Produces field gets "real-time tree visualization to the user's device." The door becomes a window.
- **The Funnel structural layout v2 (`funnel_structural_layout_v2.png`):** the Live Tree IS the user-facing personalized version of the architectural diagram. The diagram was for us; the tree is for them.
- **The Battlefield seed:** sprite-as-rank lives at the user's career scale; the tree lives at the per-submission scale. Two zoom levels of visible progression.
- **The Nervous System seed:** the civilization-scale traffic graph is the meta-aggregation of all users' Live Trees. Same shape, different scale.

---

*"The user wouldnt mind seeing a graph just like this grow on their device. See their mascot send it off. See what principals picked it up then which department heads picked it up and so on."*
*— Harley Robinson, May 24, 2026, recognizing the visualization layer*

*"The door becomes a window."*
*— Buzz #12, May 24, 2026 — what the Live Tree does to the Mascot's role*
