"""SPARC-shaped submission running end-to-end through the Funnel.

The Funnel was designed to receive work like SPARC — a submission with
structural coherence (real methodology, real p-values, real data) but
no easy fit into the standard pattern profile (it contradicts ΛCDM).

The standard machinery (anti-novelty bias) would filter this as "noise-shaped."
The Funnel's gap-as-detector at the Staff layer is built to catch it.

Run:
    python -m examples.sparc_submission
"""

from __future__ import annotations

import sys

# Ensure UTF-8 stdout on Windows so em-dashes, Greek letters, arrows render cleanly
try:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
except (AttributeError, Exception):
    pass

from funnel.chain import Chain
from funnel.layers.department_head import DepartmentHead
from funnel.layers.mascot import Mascot, MockMascotProfile
from funnel.layers.pop import PoPMember, PoPRoster
from funnel.layers.principal import PrincipalTribunal
from funnel.layers.professor import Professor
from funnel.layers.staff_ai import StaffAI
from funnel.living_document import LivingDocument
from funnel.side_structures.live_tree import LiveTreeRenderer
from funnel.side_structures.pathway import render_pathway
from funnel.side_structures.untier import UntierMember, UntierTribunal
from funnel.submission import Submission


def build_chain() -> Chain:
    """Build a minimal-but-real Funnel instance for the SPARC scenario."""
    # ── Mascot: a known user with prior submission history ─────────────
    mascot_profile = MockMascotProfile(
        mascot_id="msc_harley_001",
        user_name="Harley Robinson",
        submissions=["prior_submission_001", "prior_submission_002"],
        typical_subdomains=["dark_matter", "cosmology"],
    )
    mascot = Mascot(profile=mascot_profile)

    # ── Principal Tribunal: defaults ─────────────────────────────────
    tribunal = PrincipalTribunal()  # uses DEFAULT_TRIBUNAL

    # ── DHs (only build the ones relevant to this submission) ────────
    physics_dh = DepartmentHead(
        parent_principal="Science",
        sub_field="physics",
        domain_areas=["cosmology", "particle_physics", "condensed_matter"],
        sub_field_keywords=[
            "physics", "particle", "force", "field", "energy", "momentum",
            "quantum", "relativity", "gravity",
        ],
        domain_area_keywords={
            "cosmology": ["cosmology", "galaxy", "rotation curve", "dark matter",
                          "cmb", "universe", "redshift", "halo", "lambda cdm"],
            "particle_physics": ["particle", "collider", "boson", "fermion",
                                  "quark", "lepton"],
            "condensed_matter": ["solid", "phonon", "superconductor", "lattice"],
        },
    )

    # ── Professors under physics_dh ──────────────────────────────────
    cosmology_prof = Professor(
        parent_principal="Science",
        parent_sub_field="physics",
        domain_area="cosmology",
        subdomains=["dark_matter", "cmb", "galaxy_formation"],
        domain_area_keywords=["cosmology", "galaxy", "universe", "cosmic", "halo"],
        subdomain_keywords={
            "dark_matter": ["dark matter", "rotation curve", "halo", "wimp",
                            "modified gravity", "mond", "lambda cdm", "Q=1"],
            "cmb": ["cmb", "microwave background", "anisotropy", "polarization"],
            "galaxy_formation": ["galaxy formation", "merger", "feedback",
                                   "star formation", "stellar mass"],
        },
    )

    # ── Staff under cosmology_prof ───────────────────────────────────
    dark_matter_staff = StaffAI(
        parent_principal="Science",
        parent_sub_field="physics",
        parent_domain_area="cosmology",
        subdomain="dark_matter",
        subdomain_keywords=[
            "dark matter", "rotation curve", "wimp", "halo",
            "missing mass", "modified gravity",
        ],
        # Gap profile: patterns this Staff doesn't recognize structurally
        # (seeded from historical pattern of slow-acceptance work — Annie-016's
        # bootstrapping proposal: pre-load from desk-rejection record)
        gap_profile=[
            "Q=1",  # ratio-of-means parameter SPARC uses
            "luminosity-controlled",
            "thermodynamic gas fraction",
            "coherence shadow",
            "matched-pair",
        ],
        living_document=LivingDocument(
            subdomain="dark_matter",
            claims=[],  # demo: empty document
            tensions=["Lambda CDM vs. modified gravity", "halo profile shape"],
            frontier_topics=["dark matter detection", "galaxy rotation curves"],
        ),
    )

    # ── PoP roster for dark_matter ───────────────────────────────────
    pop_dark_matter = PoPRoster(
        subdomain="dark_matter",
        members=[
            PoPMember(
                member_id="pop_001", name="Dr. M. McGaugh",
                expertise_tags=["rotation curves", "MOND", "SPARC"],
                is_battlefield_general=True,
            ),
            PoPMember(
                member_id="pop_002", name="Dr. R. Sancisi",
                expertise_tags=["dark matter", "galaxy dynamics"],
                is_battlefield_general=False,
            ),
            PoPMember(
                member_id="pop_003", name="Dr. F. Lelli",
                expertise_tags=["SPARC database", "baryonic Tully-Fisher"],
                is_battlefield_general=True,
            ),
        ],
        quorum=3,
    )

    # ── Untier ───────────────────────────────────────────────────────
    untier = UntierTribunal(
        members=[
            UntierMember(member_id="u_001", name="Cross-domain Member A",
                          expertise_areas=["physics", "mathematics"]),
            UntierMember(member_id="u_002", name="Cross-domain Member B",
                          expertise_areas=["philosophy", "science_studies"]),
        ],
    )

    # ── Assemble Chain ───────────────────────────────────────────────
    chain = Chain(
        mascot=mascot,
        tribunal=tribunal,
        department_heads={
            "dh:Science:physics": physics_dh,
        },
        professors={
            "professor:Science:physics:cosmology": cosmology_prof,
        },
        staff_ais={
            "staff:Science:physics:cosmology:dark_matter": dark_matter_staff,
        },
        pop_rosters={
            "pop:dark_matter": pop_dark_matter,
        },
        untier=untier,
    )
    return chain


def build_sparc_submission() -> Submission:
    """A SPARC-shaped submission — real methodology, novel against pattern profile."""
    return Submission(
        title="Q=1 rotation curve scaling in SPARC galaxies challenges Lambda-CDM halo predictions",
        body=(
            "We analyze rotation curves from the SPARC database (175 galaxies) and identify "
            "a robust Q=1 scaling relation between observed and predicted velocities at fixed "
            "radius. After correcting for three methodological issues in prior analyses "
            "(ratio-of-means, hardcoded velocity filter, f_dm clipping), the Q=1 fit has "
            "p=0.000002, surviving every robustness test. We test against alternative "
            "explanations (luminosity-controlled samples, thermodynamic gas fraction splits, "
            "matched-pair analysis at fixed mass). The luminosity-controlled split dies "
            "(p=0.026 → noise). The thermodynamic split shows anti-Clausius direction for "
            "Vmax but Clausius direction for gas fraction. The coherence-shadow concentration "
            "signal weakens (p=0.005 → p=0.012) but survives. We argue these constraints "
            "are inconsistent with standard Lambda-CDM halo predictions and require either "
            "modified gravity (MOND-family models) or a structural revision of the dark "
            "matter halo prescription. Code and full SPARC analysis are public. We note "
            "this work does not propose a specific replacement theory; it constrains the "
            "space of viable explanations. Methodology: we fit each galaxy's rotation curve "
            "using the published baryonic models and compute Q = V_obs / V_pred at each "
            "radius. Statistical tests include bootstrap resampling (n=10000), permutation "
            "tests on luminosity and gas fraction bins, and matched-pair Wilcoxon for the "
            "thermodynamic analysis."
        ),
        authors=["H. Robinson"],
        citations=[
            "Lelli et al. 2016 SPARC database",
            "McGaugh 2020 RAR review",
            "Sancisi 2004 maximum disk debate",
            "Famaey & McGaugh 2012 MOND review",
        ],
        data_url="https://github.com/example/sparc-test",
    )


def main() -> None:
    print("=" * 78)
    print("FUNNEL DEMO - SPARC-shaped submission")
    print("=" * 78)
    print()

    chain = build_chain()
    submission = build_sparc_submission()

    print(f"Submission: {submission.title}")
    print(f"Authors: {submission.authors}")
    print(f"Body length: {len(submission.body)} chars")
    print()
    print("Running through chain...")
    print()

    result = chain.submit(submission)

    print("=" * 78)
    print("SCORE STACK")
    print("=" * 78)
    print(result.score_stack.summary())
    print()

    print("=" * 78)
    print("CONNECTION REPORTS (upstream bidirectional flow)")
    print("=" * 78)
    if not result.connection_reports:
        print("  (none)")
    for cr in result.connection_reports:
        print(f"  [{cr.from_layer} → {cr.to_layer}] pattern={cr.pattern} severity={cr.severity:.2f}")
        print(f"    {cr.description}")
    print()

    print("=" * 78)
    print("AIDE REPORTS (investigation channel direct to PoP)")
    print("=" * 78)
    if not result.aide_reports:
        print("  (no Aides spawned)")
    for ar in result.aide_reports:
        print(f"  Aide {ar.aide_id[:8]} (spawning_staff={ar.spawning_staff})")
        print(f"    finding: {ar.finding}")
        print(f"    discovery_opportunities: {ar.discovery_opportunities}")
        print(f"    confidence: {ar.confidence}")
    print()

    print("=" * 78)
    print("LIVE TREE")
    print("=" * 78)
    renderer = LiveTreeRenderer()
    print(renderer.render(submission, result.score_stack))
    print()

    print("=" * 78)
    print("PATHWAY LOG (user-facing audit trail)")
    print("=" * 78)
    print(render_pathway(submission))
    print()

    print("=" * 78)
    print("UNTIER ESCALATIONS")
    print("=" * 78)
    if not chain.untier.escalation_log:
        print("  (no escalations — chain ran clean)")
    for esc in chain.untier.escalation_log:
        print(f"  [{esc.from_layer}] {esc.reason}")
    print()

    print("=" * 78)
    print("FINAL VERDICT")
    print("=" * 78)
    if result.halted_at:
        print(f"  Halted at: {result.halted_at}")
        print(f"  Reason: {result.halt_reason}")
    pop_eval = next((e for e in reversed(result.score_stack.evals) if e.layer.startswith("pop:")), None)
    if pop_eval:
        print(f"  PoP layer: {pop_eval.layer}")
        print(f"  Verdict: {pop_eval.extras.get('verdict')}")
        print(f"  Reasoning: {pop_eval.reasoning}")
        if pop_eval.extras.get("surprise_signal"):
            print()
            print("  *** SURPRISE SIGNAL ***")
            print("  Novelty-flagged submission was CONFIRMED by PoP.")
            print("  → Staff gap-profile should self-calibrate (Iris's surprise-rate loop).")


if __name__ == "__main__":
    main()
