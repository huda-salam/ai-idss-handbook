import { defineConfig } from 'vitepress'

export default defineConfig({
  title: 'AI-IDSS Handbook',
  description: 'AI-IDSS Strategy & Intelligence Advisor for the Investment Director — Asia & International Edition.',
  base: '/ai-idss-handbook/',
  head: [
    ['script', {}, "document.documentElement.dataset.bookStyle = 'sky'"]
  ],
  themeConfig: {
    nav: [
      { text: 'North Star', link: '/foundation/ai-idss-strategic-north-star' },
      { text: 'Chapters', link: '/chapters/chapter-01/' },
      { text: 'Pocket Playbook', link: '/playbook/' },
      { text: 'Research', link: '/research/regulatory-and-standards-landscape' },
      { text: 'Technical Reference', link: '/references/technical-reference-index' },
      { text: 'Release v2.0', link: '/releases/release-v2.0' },
      {
        text: 'More',
        items: [
          { text: 'Book Foundation', link: '/foundation/book-foundation' },
          { text: 'Editorial Audit (Task 12)', link: '/reviews/task-12-executive-summary' },
          { text: 'Decision Records', link: '/decisions/0003-v2-academic-and-decision-science-deepening' },
          { text: 'Reviews', link: '/reviews/review-012-v2-academic-deepening' },
          { text: 'Book OS Core', link: '/core/principles' },
          { text: 'Book OS Workflow', link: '/workflow/ai-repository-operating-model' }
        ]
      }
    ],
    sidebar: {
      '/playbook/': [
        {
          text: 'Executive Pocket Playbook (v2.0)',
          items: [
            { text: 'Overview', link: '/playbook/' },
            { text: 'Question Bank', link: '/playbook/ic-question-bank' },
            { text: '1-Page Executive Brief', link: '/playbook/one-page-executive-brief' },
            { text: 'Anti-Hallucination Prompts', link: '/playbook/anti-hallucination-prompt-cheatsheet' },
            { text: 'Framing, VoI & Bayesian Card', link: '/playbook/framing-voi-bayesian-card' }
          ]
        }
      ],
      '/chapters/': [
        {
          text: 'Part I — Mandate, Framing & Reasoning Discipline',
          items: [
            { text: 'Ch. 1: The Advisor Mandate', link: '/chapters/chapter-01/' },
            { text: 'Ch. 1 Brief', link: '/chapters/chapter-01/brief' },
            { text: 'Ch. 2: Epistemic & Probabilistic Discipline', link: '/chapters/chapter-02/' },
            { text: 'Ch. 2 Brief', link: '/chapters/chapter-02/brief' }
          ]
        },
        {
          text: 'Part II — Technical Architecture & Data',
          items: [
            { text: 'Ch. 3: Anatomy of an AI-IDSS', link: '/chapters/chapter-03/' },
            { text: 'Ch. 3 Brief', link: '/chapters/chapter-03/brief' },
            { text: 'Ch. 4: Data Governance & Security', link: '/chapters/chapter-04/' },
            { text: 'Ch. 4 Brief', link: '/chapters/chapter-04/brief' }
          ]
        },
        {
          text: 'Part III — Core Business: Macro-Micro & Investment',
          items: [
            { text: 'Ch. 5: Country Macro, Sector Micro & IDSS', link: '/chapters/chapter-05/' },
            { text: 'Ch. 5 Brief', link: '/chapters/chapter-05/brief' },
            { text: 'Ch. 6: Deal Sourcing & Underwriting', link: '/chapters/chapter-06/' },
            { text: 'Ch. 6 Brief', link: '/chapters/chapter-06/brief' },
            { text: 'Ch. 7: Portfolio, Restructuring & Exit', link: '/chapters/chapter-07/' },
            { text: 'Ch. 7 Brief', link: '/chapters/chapter-07/brief' }
          ]
        },
        {
          text: 'Part IV — Executive Operations & Governance',
          items: [
            { text: 'Ch. 8: Decision Memos & EWS', link: '/chapters/chapter-08/' },
            { text: 'Ch. 8 Brief', link: '/chapters/chapter-08/brief' },
            { text: 'Ch. 9: HITL & Accountability', link: '/chapters/chapter-09/' },
            { text: 'Ch. 9 Brief', link: '/chapters/chapter-09/brief' }
          ]
        },
        {
          text: 'Part V — Risk Resilience & Execution',
          items: [
            { text: 'Ch. 10: Red-Teaming & Bias', link: '/chapters/chapter-10/' },
            { text: 'Ch. 10 Brief', link: '/chapters/chapter-10/brief' },
            { text: 'Ch. 11: 90-Day Roadmap & Evaluation', link: '/chapters/chapter-11/' },
            { text: 'Ch. 11 Brief', link: '/chapters/chapter-11/brief' }
          ]
        }
      ],
      '/research/': [
        {
          text: 'Research & Evidence',
          items: [
            { text: 'Asia & International AI Governance', link: '/research/regulatory-and-standards-landscape' },
            { text: 'Chapter 1 Evidence Review', link: '/research/chapter-01-evidence' },
            { text: 'Chapter 2 Evidence Review', link: '/research/chapter-02-evidence' },
            { text: 'Chapter 3 Evidence Review', link: '/research/chapter-03-evidence' },
            { text: 'Chapter 4 Evidence Review', link: '/research/chapter-04-evidence' },
            { text: 'Chapter 5 Evidence Review', link: '/research/chapter-05-evidence' },
            { text: 'Chapter 6 Evidence Review', link: '/research/chapter-06-evidence' },
            { text: 'Chapter 7 Evidence Review', link: '/research/chapter-07-evidence' },
            { text: 'Chapter 8 Evidence Review', link: '/research/chapter-08-evidence' },
            { text: 'Chapter 9 Evidence Review', link: '/research/chapter-09-evidence' },
            { text: 'Chapter 10 Evidence Review', link: '/research/chapter-10-evidence' },
            { text: 'Chapter 11 Evidence Review', link: '/research/chapter-11-evidence' }
          ]
        }
      ],
      '/reviews/': [
        {
          text: 'Academic & Intellectual Audit (v2.0 Proposals)',
          items: [
            { text: 'Intellectual Foundation Audit', link: '/reviews/intellectual-foundation-audit' },
            { text: 'Academic Discipline Integration', link: '/reviews/academic-discipline-integration' },
            { text: 'Advisory Workflow Gap Analysis', link: '/reviews/advisory-workflow-gap-analysis' },
            { text: 'Architecture Strengthening Proposal', link: '/reviews/architecture-strengthening-proposal' },
            { text: 'Evidence & Reference Integrity Audit', link: '/reviews/evidence-and-reference-audit' },
            { text: 'Recommended v2.0 Structure', link: '/reviews/recommended-handbook-structure' }
          ]
        },
        {
          text: 'Quality Assurance Reviews',
          items: [
            { text: 'Review 001 — Foundation & Ch. 1', link: '/reviews/review-001-foundation-and-ch01' },
            { text: 'Review 002 — Chapter 2', link: '/reviews/review-002-chapter-02' },
            { text: 'Review 003 — Chapter 3', link: '/reviews/review-003-chapter-03' },
            { text: 'Review 004 — Chapter 4', link: '/reviews/review-004-chapter-04' },
            { text: 'Review 005 — ADR 0002 & Ch. 5', link: '/reviews/review-005-chapter-05' },
            { text: 'Review 006 — Chapter 6', link: '/reviews/review-006-chapter-06' },
            { text: 'Review 007 — Chapter 7', link: '/reviews/review-007-chapter-07' },
            { text: 'Review 008 — Chapter 8', link: '/reviews/review-008-chapter-08' },
            { text: 'Review 009 — Chapter 9', link: '/reviews/review-009-chapter-09' },
            { text: 'Review 010 — Chapter 10', link: '/reviews/review-010-chapter-10' },
            { text: 'Review 011 — Chapter 11 & Release v1.0', link: '/reviews/review-011-chapter-11-and-release' },
            { text: 'Review 012 — v2.0 Academic Deepening QA', link: '/reviews/review-012-v2-academic-deepening' }
          ]
        }
      ],
      '/releases/': [
        {
          text: 'Releases',
          items: [
            { text: 'Release v2.0 — Academic & Decision-Science Deepening', link: '/releases/release-v2.0' },
            { text: 'Release v1.1 — Executive Pocket Playbook', link: '/releases/release-v1.1' },
            { text: 'Release v1.0 — Complete Handbook', link: '/releases/release-v1.0' }
          ]
        }
      ],
      '/foundation/': [
        {
          text: 'Foundation & North Star',
          items: [
            { text: 'AI-IDSS Strategic North Star', link: '/foundation/ai-idss-strategic-north-star' },
            { text: 'Book Foundation', link: '/foundation/book-foundation' },
            { text: 'Book Intake', link: '/foundation/book-intake' },
            { text: 'Knowledge Architecture', link: '/foundation/architecture' }
          ]
        }
      ],
      '/references/': [
        {
          text: 'Supporting Technical Reference (HANDOVER)',
          items: [
            { text: 'Technical Reference & IT Handover Index', link: '/references/technical-reference-index' }
          ]
        }
      ],
      '/decisions/': [
        {
          text: 'Decision Records',
          items: [
            { text: '0001 — Bootstrap Architecture', link: '/decisions/0001-bootstrap-decisions' },
            { text: '0002 — Core Business & Macro-Micro Expansion', link: '/decisions/0002-core-business-and-macro-micro-expansion' },
            { text: '0003 — v2.0 Academic & Decision-Science Deepening', link: '/decisions/0003-v2-academic-and-decision-science-deepening' },
            { text: '0004 — Executive-First 12-Chapter Architecture', link: '/decisions/0004-executive-first-12-chapter-architecture' }
          ]
        }
      ],
      '/core/': [{
        text: 'Book OS — Core',
        items: [
          { text: 'Principles', link: '/core/principles' },
          { text: 'Epistemic Model', link: '/core/epistemic-model' },
          { text: 'Reasoning Model', link: '/core/reasoning' },
          { text: 'Knowledge Architecture', link: '/core/knowledge-architecture' },
          { text: 'Canonical Ownership', link: '/core/canonical-ownership' },
          { text: 'Evidence Architecture', link: '/core/evidence' },
          { text: 'Terminology', link: '/core/terminology' },
          { text: 'Retrieval', link: '/core/retrieval' },
          { text: 'Quality Gates', link: '/core/quality-gates' },
          { text: 'Governance', link: '/core/governance' },
          { text: 'Language & Style', link: '/core/language-and-style' }
        ]
      }],
      '/workflow/': [{
        text: 'Book OS — Workflow',
        items: [
          { text: 'AI & Repository Operating Model', link: '/workflow/ai-repository-operating-model' },
          { text: 'AI Quality Assurance', link: '/workflow/ai-quality-assurance' },
          { text: 'Bootstrap Protocol', link: '/workflow/bootstrap-protocol' },
          { text: 'Research & Evidence', link: '/workflow/research-and-evidence' },
          { text: 'Book Development Lifecycle', link: '/workflow/book-development-lifecycle' },
          { text: 'AI Operating Commands', link: '/workflow/ai-operating-commands' },
          { text: 'Repository Contribution Guide', link: '/workflow/repository-contribution-guide' },
          { text: 'Book OS Self-Review', link: '/workflow/book-os-self-review' }
        ]
      }],
      '/schemas/': [{
        text: 'Schemas',
        items: [{ text: 'Knowledge Model', link: '/schemas/' }]
      }],
      '/presentation/': [{
        text: 'Visual Presentation',
        items: [{ text: 'Profiles', link: '/presentation/' }]
      }],
      '/templates/': [{
        text: 'Templates',
        items: [
          { text: 'Overview', link: '/templates/' },
          { text: 'Book Intake', link: '/templates/book-intake' },
          { text: 'Book Foundation', link: '/templates/book-foundation' },
          { text: 'Chapter Brief', link: '/templates/chapter-brief' },
          { text: 'Evidence Review', link: '/templates/evidence-review' },
          { text: 'Decision Record', link: '/templates/decision-record' },
          { text: 'Review Record', link: '/templates/review-record' },
          { text: 'Release Record', link: '/templates/release-record' },
          { text: 'Language & Style Profile', link: '/templates/language-style-profile' },
          { text: 'Development Stage', link: '/templates/book-development-stage' },
          { text: 'Canonical Ownership', link: '/templates/canonical-ownership' },
          { text: 'AI Operation Record', link: '/templates/ai-operation-record' },
          { text: 'Contribution Record', link: '/templates/contribution-record' },
          { text: 'Book OS Self-Review', link: '/templates/book-os-self-review' },
          { text: 'Visual Style Profile', link: '/templates/visual-style-profile' }
        ]
      }]
    }
  }
})
