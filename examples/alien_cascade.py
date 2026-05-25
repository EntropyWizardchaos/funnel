"""Alien-life submission running through the Funnel.

Demonstrates cross-Principal lateral sharing: a single submission lights up
multiple Principals simultaneously (Biology, Ethics, Environmental, Anthropology,
Philosophy, possibly Engineering for containment protocols).

Each claiming Principal's tree fires independently. The Live Tree blooms.

Run:
    python -m examples.alien_cascade
"""

from __future__ import annotations

import sys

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
from funnel.side_structures.pathway import render_pathway
from funnel.side_structures.untier import UntierMember, UntierTribunal
from funnel.submission import Submission


def build_multi_principal_chain() -> Chain:
    """Build a Funnel with DHs/Professors/Staff under multiple Principals."""
    mascot = Mascot(profile=MockMascotProfile(
        mascot_id="msc_research_consortium",
        user_name="Multi-author research consortium",
        submissions=["prior_001", "prior_002", "prior_003"],
        typical_subdomains=["astrobiology", "ethics"],
    ))

    tribunal = PrincipalTribunal()

    # ── Science tree: Biology DH → Astrobiology Professor → Microbial Life Staff ──
    bio_dh = DepartmentHead(
        parent_principal="Science",
        sub_field="biology",
        domain_areas=["astrobiology"],
        sub_field_keywords=["biology", "organism", "cell", "metabolism", "life", "biosignature"],
        domain_area_keywords={
            "astrobiology": [
                "extraterrestrial", "extremophile", "biosignature", "habitability",
                "microbial", "panspermia", "abiogenesis", "biosphere", "amino acid",
                "chirality", "europa", "subsurface ocean",
            ],
        },
    )
    astrobio_prof = Professor(
        parent_principal="Science", parent_sub_field="biology", domain_area="astrobiology",
        subdomains=["microbial_life", "biosignatures", "habitability"],
        domain_area_keywords=["alien", "extraterrestrial", "extraterrestrial life", "habitable"],
        subdomain_keywords={
            "microbial_life": ["microbial", "microbe", "bacteria", "archaea", "single-cell"],
            "biosignatures": ["biosignature", "methane", "oxygen anomaly", "atmospheric chemistry"],
            "habitability": ["habitability", "liquid water", "temperature range", "atmosphere"],
        },
    )
    microbial_staff = StaffAI(
        parent_principal="Science", parent_sub_field="biology",
        parent_domain_area="astrobiology", subdomain="microbial_life",
        subdomain_keywords=["microbial", "microbe", "bacteria", "single-cell", "extremophile"],
        gap_profile=["chirality reversal", "non-carbon biosignature", "silicon-based"],
        living_document=LivingDocument(subdomain="microbial_life"),
    )
    biosignatures_staff = StaffAI(
        parent_principal="Science", parent_sub_field="biology",
        parent_domain_area="astrobiology", subdomain="biosignatures",
        subdomain_keywords=["biosignature", "methane", "oxygen anomaly", "atmospheric chemistry"],
        gap_profile=["chirality reversal", "disequilibrium signature"],
        living_document=LivingDocument(subdomain="biosignatures"),
    )
    habitability_staff = StaffAI(
        parent_principal="Science", parent_sub_field="biology",
        parent_domain_area="astrobiology", subdomain="habitability",
        subdomain_keywords=["habitability", "liquid water", "temperature range", "atmosphere"],
        gap_profile=["subsurface ocean habitability"],
        living_document=LivingDocument(subdomain="habitability"),
    )

    # ── Ethics tree: Bioethics DH → Contact Ethics Professor → First Contact Staff ──
    bioethics_dh = DepartmentHead(
        parent_principal="Ethics",
        sub_field="bioethics",
        domain_areas=["contact_ethics"],
        sub_field_keywords=["ethics", "moral", "obligation", "harm"],
        domain_area_keywords={
            "contact_ethics": [
                "contact", "first-contact", "extraterrestrial", "communication",
                "interspecies", "consent", "rights", "autonomy", "moral",
                "harm avoidance",
            ],
        },
    )
    contact_eth_prof = Professor(
        parent_principal="Ethics", parent_sub_field="bioethics", domain_area="contact_ethics",
        subdomains=["first_contact_protocols", "communication_ethics"],
        domain_area_keywords=["contact", "first contact", "alien encounter", "interspecies"],
        subdomain_keywords={
            "first_contact_protocols": ["first contact", "protocol", "containment", "quarantine", "exposure"],
            "communication_ethics": ["communication", "language", "translation", "intent"],
        },
    )
    first_contact_staff = StaffAI(
        parent_principal="Ethics", parent_sub_field="bioethics",
        parent_domain_area="contact_ethics", subdomain="first_contact_protocols",
        subdomain_keywords=["first contact", "protocol", "containment", "quarantine"],
        gap_profile=["non-symmetric obligation", "uplift ethics", "interspecies sovereignty"],
        living_document=LivingDocument(subdomain="first_contact_protocols"),
    )
    comm_ethics_staff = StaffAI(
        parent_principal="Ethics", parent_sub_field="bioethics",
        parent_domain_area="contact_ethics", subdomain="communication_ethics",
        subdomain_keywords=["communication", "language", "translation", "intent"],
        gap_profile=["non-human linguistics", "intent ambiguity"],
        living_document=LivingDocument(subdomain="communication_ethics"),
    )

    # ── Environmental tree: Planetary Sciences DH → Habitable Worlds Professor → Atmospheric Staff ──
    planet_dh = DepartmentHead(
        parent_principal="Environmental",
        sub_field="planetary_sciences",
        domain_areas=["habitable_worlds", "atmospheres", "geology_planetary"],
        sub_field_keywords=["planet", "moon", "atmosphere", "geology", "habitable", "biosphere", "ecosystem"],
        domain_area_keywords={
            "habitable_worlds": ["habitable", "habitability", "liquid water", "biosphere", "habitable zone"],
            "atmospheres": ["atmosphere", "atmospheric", "spectroscopy", "gas composition"],
            "geology_planetary": ["geology", "tectonics", "core", "surface", "crust"],
        },
    )
    habitable_prof = Professor(
        parent_principal="Environmental", parent_sub_field="planetary_sciences",
        domain_area="habitable_worlds",
        subdomains=["exoplanet_environments", "subsurface_oceans"],
        domain_area_keywords=["habitable", "habitable zone", "biosphere"],
        subdomain_keywords={
            "exoplanet_environments": ["exoplanet", "transit", "atmosphere", "biosphere"],
            "subsurface_oceans": ["subsurface ocean", "europa", "enceladus", "ice shell"],
        },
    )
    exoplanet_staff = StaffAI(
        parent_principal="Environmental", parent_sub_field="planetary_sciences",
        parent_domain_area="habitable_worlds", subdomain="exoplanet_environments",
        subdomain_keywords=["exoplanet", "transit", "atmosphere", "biosphere"],
        gap_profile=["thermal disequilibrium", "non-stellar energy source"],
        living_document=LivingDocument(subdomain="exoplanet_environments"),
    )
    subsurface_staff = StaffAI(
        parent_principal="Environmental", parent_sub_field="planetary_sciences",
        parent_domain_area="habitable_worlds", subdomain="subsurface_oceans",
        subdomain_keywords=["subsurface ocean", "europa", "enceladus", "ice shell"],
        gap_profile=["hydrothermal microbial", "non-photosynthetic biosphere"],
        living_document=LivingDocument(subdomain="subsurface_oceans"),
    )

    # ── PoP rosters per subdomain ────────────────────────────────────
    def make_pop(subdomain: str, members: list[tuple[str, str, list[str]]]) -> PoPRoster:
        return PoPRoster(
            subdomain=subdomain,
            members=[
                PoPMember(member_id=mid, name=nm, expertise_tags=tags, is_battlefield_general=True)
                for mid, nm, tags in members
            ],
            quorum=3,
        )

    # Make PoPs for each subdomain (using same roster for sibling subdomains in demo)
    bio_members = [
        ("pop_bio_001", "Dr. K. Astrobiologist", ["microbial life", "biosignatures"]),
        ("pop_bio_002", "Dr. L. Extremophile", ["extremophiles", "metabolism"]),
        ("pop_bio_003", "Dr. M. Origin", ["abiogenesis", "primitive cells"]),
    ]
    eth_members = [
        ("pop_eth_001", "Dr. N. Protocol", ["first contact", "containment ethics"]),
        ("pop_eth_002", "Dr. O. Sovereignty", ["interspecies ethics", "uplift"]),
        ("pop_eth_003", "Dr. P. Communication", ["xenolinguistics"]),
    ]
    env_members = [
        ("pop_env_001", "Dr. Q. Atmospheres", ["exoplanet atmospheres"]),
        ("pop_env_002", "Dr. R. Biosphere", ["biosphere models"]),
        ("pop_env_003", "Dr. S. Spectroscopy", ["transit spectroscopy"]),
    ]
    pop_microbial = make_pop("microbial_life", bio_members)
    pop_biosignatures = make_pop("biosignatures", bio_members)
    pop_habitability = make_pop("habitability", bio_members)
    pop_first_contact = make_pop("first_contact_protocols", eth_members)
    pop_comm_ethics = make_pop("communication_ethics", eth_members)
    pop_exoplanet = make_pop("exoplanet_environments", env_members)
    pop_subsurface = make_pop("subsurface_oceans", env_members)

    untier = UntierTribunal(members=[
        UntierMember(member_id="u_001", name="Cross-domain Member A", expertise_areas=["biology", "ethics"]),
        UntierMember(member_id="u_002", name="Cross-domain Member B", expertise_areas=["environmental", "philosophy"]),
        UntierMember(member_id="u_003", name="Cross-domain Member C", expertise_areas=["anthropology", "history"]),
    ])

    return Chain(
        mascot=mascot,
        tribunal=tribunal,
        department_heads={
            "dh:Science:biology": bio_dh,
            "dh:Ethics:bioethics": bioethics_dh,
            "dh:Environmental:planetary_sciences": planet_dh,
        },
        professors={
            "professor:Science:biology:astrobiology": astrobio_prof,
            "professor:Ethics:bioethics:contact_ethics": contact_eth_prof,
            "professor:Environmental:planetary_sciences:habitable_worlds": habitable_prof,
        },
        staff_ais={
            "staff:Science:biology:astrobiology:microbial_life": microbial_staff,
            "staff:Science:biology:astrobiology:biosignatures": biosignatures_staff,
            "staff:Science:biology:astrobiology:habitability": habitability_staff,
            "staff:Ethics:bioethics:contact_ethics:first_contact_protocols": first_contact_staff,
            "staff:Ethics:bioethics:contact_ethics:communication_ethics": comm_ethics_staff,
            "staff:Environmental:planetary_sciences:habitable_worlds:exoplanet_environments": exoplanet_staff,
            "staff:Environmental:planetary_sciences:habitable_worlds:subsurface_oceans": subsurface_staff,
        },
        pop_rosters={
            "pop:microbial_life": pop_microbial,
            "pop:biosignatures": pop_biosignatures,
            "pop:habitability": pop_habitability,
            "pop:first_contact_protocols": pop_first_contact,
            "pop:communication_ethics": pop_comm_ethics,
            "pop:exoplanet_environments": pop_exoplanet,
            "pop:subsurface_oceans": pop_subsurface,
        },
        untier=untier,
    )


def build_alien_submission() -> Submission:
    """An alien-life submission — touches Biology, Ethics, and Environmental Principals."""
    return Submission(
        title=(
            "Detection of probable microbial life in subsurface ocean of Europa: "
            "biosignature, habitat, and first-contact ethics"
        ),
        body=(
            "We report the detection of organic biosignature, methane-oxygen "
            "atmosphere disequilibrium, and chirality-reversed amino acid traces "
            "in samples from a subsurface ocean of Europa. Methodology: drone-based "
            "ice-shell sample collection (n=40 samples), mass spectrometry, control "
            "comparison with sterile Earth samples. Statistical significance: "
            "p<0.001 against the null hypothesis of abiotic chemistry. The "
            "biosignature is robust across bootstrap resampling (n=10000), chirality "
            "bias tests, and contamination controls. We argue these constitute the "
            "first reproducible evidence of microbial life beyond Earth, and raise "
            "questions that span multiple Principal fields: "
            "BIOLOGY: the organism is microbial, with chirality-reversed amino "
            "acid biosignatures. The species-level diversity in the sample suggests "
            "an ecosystem, not a single isolated event. Independent origin of life "
            "contradicts panspermia. "
            "ETHICS: first-contact moral obligations and consent frameworks need "
            "urgent formalization. The rights of microbial life, harm avoidance, "
            "and the value of autonomy under interspecies contact are open questions. "
            "ENVIRONMENTAL: the subsurface ocean habitat is confirmed habitable. "
            "The atmosphere is methane-rich; the habitat hosts a biosphere with "
            "biodiversity. Geology of the ice shell is consistent with hydrothermal "
            "activity. Pollution from sampling must be controlled. "
            "We present data, methodology, and analysis code as public materials. "
            "Statistical tests: bootstrap resampling, chirality bias tests, "
            "contamination controls. Citations include prior Europa habitability "
            "reviews and panspermia debates."
        ),
        authors=["Multi-author research consortium"],
        citations=[
            "Hand et al. 2009 Europa habitability",
            "Davies et al. 2018 panspermia models",
            "Schwieterman et al. 2018 biosignatures",
            "Bertka 2009 contact ethics",
        ],
        data_url="https://example.com/europa-detection-data",
    )


def main() -> None:
    print("=" * 78)
    print("FUNNEL DEMO - Alien life cascade")
    print("Demonstrates cross-Principal lateral sharing on a single submission")
    print("=" * 78)
    print()

    chain = build_multi_principal_chain()
    submission = build_alien_submission()

    print(f"Submission: {submission.title}")
    print()
    print("Running through chain...")
    print()

    result = chain.submit(submission)

    # The interesting thing: how many Principals claimed?
    tribunal_eval = next(e for e in result.score_stack.evals if e.layer == "principal_tribunal")
    claimed = tribunal_eval.extras.get("claims", [])
    print("=" * 78)
    print("PRINCIPAL TRIBUNAL RESULT")
    print("=" * 78)
    print(f"  Claimed by {len(claimed)} Principal(s): {[p[0] for p in claimed]}")
    print(f"  Each claiming Principal's tree processes the submission independently.")
    print(f"  The Live Tree blooms across all claiming trees.")
    print()

    print("=" * 78)
    print("FULL SCORE STACK")
    print("=" * 78)
    print(result.score_stack.summary())
    print()

    print("=" * 78)
    print("CONNECTION REPORTS (cross-Principal lateral sharing + upstream flow)")
    print("=" * 78)
    if not result.connection_reports:
        print("  (none)")
    for cr in result.connection_reports:
        print(f"  [{cr.from_layer} -> {cr.to_layer}] pattern={cr.pattern} severity={cr.severity:.2f}")
        print(f"    {cr.description}")
    print()

    print("=" * 78)
    print("PER-SUBDOMAIN VERDICTS")
    print("=" * 78)
    pop_evals = [e for e in result.score_stack.evals if e.layer.startswith("pop:")]
    for pe in pop_evals:
        print(f"  {pe.layer}")
        print(f"    verdict: {pe.extras.get('verdict')}")
        print(f"    reasoning: {pe.reasoning}")
    print()

    print("=" * 78)
    print("UNTIER ESCALATIONS")
    print("=" * 78)
    if not chain.untier.escalation_log:
        print("  (none — chain ran clean)")
    for esc in chain.untier.escalation_log:
        print(f"  [{esc.from_layer}] {esc.reason}")
    print()

    print("=" * 78)
    print("SUMMARY")
    print("=" * 78)
    print(f"  Total layers processed: {len(result.layer_results)}")
    print(f"  Connection reports generated: {len(result.connection_reports)}")
    print(f"  Aide reports generated: {len(result.aide_reports)}")
    print(f"  Final verdicts: {len(pop_evals)} PoP rosters voted")
    print()
    print("  The alien-life submission cascaded across multiple Principal trees")
    print("  simultaneously. Each tree's PoP votes independently. The architecture")
    print("  shows how a genuinely cross-domain submission triggers parallel review")
    print("  in every field that claims it — without any single field gatekeeping.")


if __name__ == "__main__":
    main()
