# Chapter Brief — Chapter 8: Translating Advisory Needs into Solution Briefs (The W5H1 Framework)

## Identity

- **Chapter:** 8 (Part IV — Translating Advisory Needs into Solutions: W5H1 & Technical Enablers)
- **Content Class:** **CORE** *(NEW chapter established by [ADR 0004](/decisions/0004-executive-first-12-chapter-architecture))*
- **Authoring Status:** **Task 16 Structural Skeleton Only** — Full chapter prose, worked examples, reusable worksheet (`templates/w5h1-solution-brief.md`), Executive Pocket Playbook Card 5 (`playbook/w5h1-solution-brief-card.md`), and non-colliding evidence log (`research/evidence/w5h1-solution-translation-evidence.md`) are reserved for **Task 17**.
- **Purpose:** Equip the Investment Director and AI-IDSS Strategy & Intelligence Advisor with a technology-neutral **W5H1 Solution Translation Framework** (*What, Why, Who, Where, When, How*) to specify required intelligence capabilities, separate business/functional requirements from technical implementation, and evaluate IT or vendor proposals without writing software code.
- **Reader capability improved:** Translate any executive intelligence or decision-support need into an actionable, governance-ready **W5H1 Solution Brief** that IT, vendors, or AI solution providers can build against and leadership can objectively accept or reject.
- **Primary question:** *How does an Investment Director or Strategy Advisor specify a required AI-IDSS capability and evaluate IT or vendor proposals without designing software code?*
- **Related questions:** Where does the executive's responsibility end and IT/vendor technical specification begin? How do we prevent vague AI requests from turning into unused chatbots or unverified black boxes?

## Knowledge

### Canonical concepts
- **W5H1 Solution Translation Framework** (*What, Why, Who, Where, When, How* — seeded from [`foundation/ai-idss-strategic-north-star.md`](/foundation/ai-idss-strategic-north-star) §4)
- **Three-Tier Requirement Separation** (*Business/Decision Requirements* vs. *Functional Solution Requirements* vs. *Technical Implementation Specifications*)
- **W5H1 Solution Brief** (technology-neutral commissioning and evaluation artifact)
- **Handover Bridge Protocol** (connecting approved W5H1 Briefs to ENABLER Ch. 9–10 and HANDOVER specs in [`references/technical-reference-index.md`](/references/technical-reference-index))

### Planned Claims & Evidence Plan *(To Be Verified in Task 17)*
| Claim / Requirement Area | Type | Evidence Plan (Task 17) | Target Evidence Log |
|---|---|---|---|
| Separating business/decision needs and functional behavior from technical implementation reduces specification drift and vendor lock-in | Conceptual / Standards | Systems & requirements engineering standards (ISO/IEC/IEEE 29148) + investment governance sources | `research/evidence/w5h1-solution-translation-evidence.md` (`E-W5H1-01..`, TBD Task 17) |
| Executive acceptance criteria must test decision usefulness, deterministic math reproducibility, staleness handling, and confidentiality boundaries | Operational / Standard | NIST AI RMF, ISO/IEC 42001, and Phase 1 pilot acceptance framing | `research/evidence/w5h1-solution-translation-evidence.md` (`E-W5H1-01..`, TBD Task 17) |

### Mechanism *(Outline for Task 17)*
An executive who hands IT or a vendor a vague AI wish list invites generic demos; an executive who dictates software stacks micromanages engineering and absorbs technical risk. The W5H1 framework structures the boundary: leadership owns **Tier 1 (Business/Decision Requirements)**, co-authors **Tier 2 (Functional Solution Requirements)** via W5H1, and verifies **Tier 3 (Technical Implementation Specifications)** delivered by IT/vendors against explicit governance and acceptance criteria.

### Requirements / constraints
- Keep strictly technology-neutral and vendor-agnostic (CORE executive advisory level; no coding tutorials, database schemas, or API payloads).
- Anchor directly to [`foundation/ai-idss-strategic-north-star.md`](/foundation/ai-idss-strategic-north-star) §4.
- Bridge cleanly into ENABLER Chapters 9–10 and HANDOVER [`references/technical-reference-index.md`](/references/technical-reference-index).

## Evidence boundary
- **Established (Task 16 Skeleton):** Structural role, canonical concept ownership, and W5H1 baseline defined in [`foundation/ai-idss-strategic-north-star.md`](/foundation/ai-idss-strategic-north-star) §4 and [ADR 0004](/decisions/0004-executive-first-12-chapter-architecture).
- **Deferred to Task 17:** Full primary-source evidence verification in `research/evidence/w5h1-solution-translation-evidence.md` (`E-W5H1-01..`), full prose drafting, reusable worksheet, and Pocket Card 5.

## Cross-references
- **Depends on:** Ch. 1 (Decision Framing & Human Authority), Ch. 2 (Epistemic Discipline), Ch. 3–5 (Strategic & Investment Intelligence needs), Ch. 6–7 (Decision Memos, EWS & Red-Teaming)
- **Used by:** Ch. 9 (Architectural Boundaries — ENABLER), Ch. 10 (Knowledge & Confidentiality Governance — ENABLER), Ch. 11 (HITL & Decision Accountability), Ch. 12 (90-Day Capability Rollout)
- **Supporting Handover Bridge:** [`references/technical-reference-index.md`](/references/technical-reference-index)

## Retrieval metadata
- **Questions:** How do I specify an AI-IDSS tool for IT or a vendor without writing code? What is a W5H1 Solution Brief? How do Business, Functional, and Technical requirements differ?
- **Concepts:** W5H1 Solution Translation Framework, Three-Tier Requirement Separation, W5H1 Solution Brief, IT/Vendor Handover Bridge
- **Cases:** Commissioning an Early Warning Intelligence or Deal-Diligence capability from IT or an external vendor
- **Red flags:** Buying vendor AI demos without a target decision; executives specifying databases/LLMs instead of decision outcomes; vendors proposing black-box tools without acceptance criteria

## Chapter gate *(Pending Task 17 Full Authoring)*
- [x] Structural slot & canonical ownership locked (ADR 0004 / Task 16)
- [x] Primary question and CORE scope defined
- [ ] Full prose & worked examples drafted (Task 17)
- [ ] Non-colliding evidence log `w5h1-solution-translation-evidence.md` verified (Task 17)
- [ ] Reusable worksheet `templates/w5h1-solution-brief.md` & Pocket Card 5 published (Task 17)
