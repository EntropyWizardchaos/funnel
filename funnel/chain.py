"""The Chain — orchestrates a submission's traversal through the Funnel.

Six default-present layers: Mascot → Principal → DH → Professor → Staff → PoP.
Side-structures: Aide (spawned by Staff, reports direct to PoP), Untier (escalations),
Live Tree (visualization), Pathway (audit trail).
"""

from __future__ import annotations

from dataclasses import dataclass, field

from funnel.layers.base import Layer, LayerResult
from funnel.layers.department_head import DepartmentHead
from funnel.layers.mascot import Mascot
from funnel.layers.pop import PoPRoster
from funnel.layers.principal import PrincipalTribunal
from funnel.layers.professor import Professor
from funnel.layers.staff_ai import StaffAI
from funnel.side_structures.aide import Aide, spawn_aide
from funnel.side_structures.untier import UntierTribunal
from funnel.submission import (
    AideReport,
    ConnectionReport,
    ScoreStack,
    Submission,
)


@dataclass
class ChainResult:
    """Final state after a submission traverses the chain."""

    submission: Submission
    score_stack: ScoreStack
    layer_results: list[LayerResult]
    connection_reports: list[ConnectionReport]
    aide_reports: list[AideReport]
    halted_at: str | None = None
    halt_reason: str | None = None


@dataclass
class Chain:
    """Runs a submission through all six layers + side-structures."""

    mascot: Mascot
    tribunal: PrincipalTribunal
    department_heads: dict[str, DepartmentHead] = field(default_factory=dict)
    professors: dict[str, Professor] = field(default_factory=dict)
    staff_ais: dict[str, StaffAI] = field(default_factory=dict)
    pop_rosters: dict[str, PoPRoster] = field(default_factory=dict)
    untier: UntierTribunal = field(default_factory=UntierTribunal)

    def submit(self, submission: Submission) -> ChainResult:
        """Run a submission through the full chain."""
        score_stack = ScoreStack(submission_id=submission.submission_id)
        layer_results: list[LayerResult] = []
        all_connection_reports: list[ConnectionReport] = []
        aide_reports: list[AideReport] = []
        halted_at: str | None = None
        halt_reason: str | None = None

        # ── Layer 1: Mascot ───────────────────────────────────────────
        result = self.mascot.process(submission, score_stack)
        score_stack.add(result.eval)
        layer_results.append(result)
        all_connection_reports.extend(result.connection_reports)
        if result.halt:
            return ChainResult(
                submission=submission, score_stack=score_stack,
                layer_results=layer_results, connection_reports=all_connection_reports,
                aide_reports=aide_reports, halted_at=self.mascot.name, halt_reason=result.halt_reason,
            )

        # ── Layer 2: Principal Tribunal ───────────────────────────────
        result = self.tribunal.process(submission, score_stack)
        score_stack.add(result.eval)
        layer_results.append(result)
        all_connection_reports.extend(result.connection_reports)

        # Untier escalations
        for esc in result.escalations:
            self.untier.receive_escalation(
                from_layer=self.tribunal.name,
                reason=esc,
                submission_id=submission.submission_id,
                detail={"score_stack_summary": score_stack.summary()},
            )

        if result.halt:
            return ChainResult(
                submission=submission, score_stack=score_stack,
                layer_results=layer_results, connection_reports=all_connection_reports,
                aide_reports=aide_reports, halted_at=self.tribunal.name, halt_reason=result.halt_reason,
            )

        # ── Layers 3-5: For each claiming Principal, walk down DH→Professor→Staff ──
        # In demo, we process all claiming Principals sequentially; in production each
        # claim runs as an independent branch.
        claimed = submission.fields_claimed_by
        for principal_name in claimed:
            dh_key = f"dh:{principal_name}"
            # Pick a DH under this Principal. For demo: route by best DH match.
            best_dh = self._best_dh_for_principal(submission, principal_name)
            if best_dh is None:
                self.untier.receive_escalation(
                    from_layer=self.tribunal.name,
                    reason=f"no DH registered under Principal {principal_name}",
                    submission_id=submission.submission_id,
                )
                continue

            # ── Layer 3: DH ───────────────────────────────────────────
            dh_result = best_dh.process(submission, score_stack)
            score_stack.add(dh_result.eval)
            layer_results.append(dh_result)
            all_connection_reports.extend(dh_result.connection_reports)
            if dh_result.halt:
                halted_at = best_dh.name
                halt_reason = dh_result.halt_reason
                break

            # ── Layer 4: Professor ────────────────────────────────────
            prof_route = dh_result.route_to[0] if dh_result.route_to else None
            if prof_route is None or prof_route not in self.professors:
                self.untier.receive_escalation(
                    from_layer=best_dh.name,
                    reason=f"no Professor registered for route {prof_route}",
                    submission_id=submission.submission_id,
                )
                continue

            prof = self.professors[prof_route]
            prof_result = prof.process(submission, score_stack)
            score_stack.add(prof_result.eval)
            layer_results.append(prof_result)
            all_connection_reports.extend(prof_result.connection_reports)
            if prof_result.halt:
                halted_at = prof.name
                halt_reason = prof_result.halt_reason
                break

            # ── Layer 5: Staff AI ─────────────────────────────────────
            staff_route = prof_result.route_to[0] if prof_result.route_to else None
            if staff_route is None or staff_route not in self.staff_ais:
                self.untier.receive_escalation(
                    from_layer=prof.name,
                    reason=f"no Staff registered for route {staff_route}",
                    submission_id=submission.submission_id,
                )
                continue

            staff = self.staff_ais[staff_route]
            staff_result = staff.process(submission, score_stack)
            score_stack.add(staff_result.eval)
            layer_results.append(staff_result)
            all_connection_reports.extend(staff_result.connection_reports)

            # ── Aide spawning (v2 architecture: Aides report DIRECTLY to PoP) ────
            for aide_request in staff_result.aide_spawn_requests:
                aide = spawn_aide(aide_request)
                report = aide.investigate(submission)
                aide_reports.append(report)
                # In v2 architecture: report routes direct to PoP, Staff only auto-copies
                submission.log_pathway(
                    "aide",
                    "aide_completed",
                    {
                        "aide_id": aide.task.aide_id,
                        "spawning_staff": aide.task.spawned_by_staff,
                        "finding_summary": report.finding[:120],
                        "discovery_opportunities_count": len(report.discovery_opportunities),
                    },
                )

            if staff_result.halt:
                halted_at = staff.name
                halt_reason = staff_result.halt_reason
                break

            # ── Layer 6: PoP ──────────────────────────────────────────
            staff_segments = staff.subdomain
            pop_key = f"pop:{staff_segments}"
            pop = self.pop_rosters.get(pop_key)
            if pop is None:
                # Fallback to a default PoP if none registered for subdomain
                self.untier.receive_escalation(
                    from_layer=staff.name,
                    reason=f"no PoP roster registered for subdomain {staff_segments}",
                    submission_id=submission.submission_id,
                )
                continue

            # PoP also receives Aide reports for this submission via investigation channel
            for ar in aide_reports:
                if ar.submission_id == submission.submission_id:
                    pop.pending_aide_reports.append(ar)

            pop_result = pop.process(submission, score_stack)
            score_stack.add(pop_result.eval)
            layer_results.append(pop_result)
            all_connection_reports.extend(pop_result.connection_reports)
            if pop_result.halt:
                halted_at = pop.name
                halt_reason = pop_result.halt_reason
                # Don't break — let other claiming Principals' branches also process

        return ChainResult(
            submission=submission,
            score_stack=score_stack,
            layer_results=layer_results,
            connection_reports=all_connection_reports,
            aide_reports=aide_reports,
            halted_at=halted_at,
            halt_reason=halt_reason,
        )

    def _best_dh_for_principal(self, submission: Submission, principal_name: str) -> DepartmentHead | None:
        """Pick best-matching DH under a given Principal."""
        candidates = [dh for key, dh in self.department_heads.items() if dh.parent_principal == principal_name]
        if not candidates:
            return None
        from funnel.utils import keyword_score as _ks
        best = None
        best_score = -1.0
        full_text = f"{submission.title} {submission.body}"
        for dh in candidates:
            score = _ks(dh.sub_field_keywords, full_text)
            if score > best_score:
                best_score = score
                best = dh
        return best if best_score > 0 else candidates[0]
