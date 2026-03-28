# SME AI Automation Use Cases

Straits Interactive's playbook for deploying AI document automation workflows to ASEAN SMEs, funded via ITE Mentorship Support Grant (MSG) and delivered on the Capabara platform.

## Project Structure

```
.
├── sources/                    # Raw inputs — drop files here
│   ├── research/               # Market research, industry reports
│   ├── competitor-intel/       # Competitor analysis, pricing benchmarks
│   ├── msg-grant-docs/         # MSG program guidelines, ITE templates
│   └── client-briefs/          # Prospect notes, meeting summaries
│
├── analysis/                   # Our analysis outputs
│   ├── (category rankings, pricing models, market sizing)
│
├── workflows/                  # 65 n8n automation templates (submodule)
│   ├── n8n-workflows/          # 65 JSON workflow files
│   ├── make-workflows/         # Coming soon
│   └── zapier-workflows/       # Coming soon
│
├── pilots/                     # MSG pilot packages by industry
│   ├── manufacturing/          # 3-pilot bundle for manufacturing SMEs
│   ├── professional-services/  # 3-pilot bundle for law/accounting firms
│   ├── healthcare/             # 3-pilot bundle for healthcare/insurance
│   └── general-sme/            # Universal 3-pilot bundle
│
├── capabara/                   # Platform integration planning
│   ├── platform-specs/         # Architecture, tier specs, API design
│   └── integration-notes/      # How workflows map to Capabara features
│
├── presentations/              # Slide decks and visuals
│   ├── decks/                  # HTML/PPTX presentations
│   └── assets/                 # Images, diagrams
│
└── docs/                       # Project documentation
```

## Key Numbers

| Metric | Value |
|--------|-------|
| Total workflows | 65 |
| Industry verticals | 9 |
| MSG pilot value | $15K each |
| Max pilots per company | 3 |
| Max grant per company | $45K |
| Target gross margin | 59% |

## Industries Covered

1. **Finance & Accounting** (13 workflows) — Highest demand
2. **Healthcare** (8 workflows) — High demand
3. **Legal & Compliance** (8 workflows) — High demand
4. **Supply Chain & Procurement** (8 workflows) — Medium demand
5. **Real Estate & Property** (7 workflows) — Medium demand
6. **HR & Recruitment** (6 workflows) — Medium demand
7. **Research & Education** (7 workflows) — Niche
8. **Sales & Marketing** (4 workflows) — Niche
9. **Operations** (4 workflows) — Niche

## Platform

**Capabara 2.0** (capabara.com) — AI tool harness with ToolSense routing, Tool Chain orchestration, Wizard builder, AI Governance (ISO 5338/42001), and multi-LLM support.

**Key decision:** n8n NOT needed for MSG pilots. Tool Chain handles multi-step workflows for SME volumes. n8n reserved as premium add-on ($500/mo) for enterprise clients (100+ docs/day).

## Quick Links

### Presentations & Decks
- **Strategy deck:** `presentations/decks/sme-ai-automation-strategy.html`
- **Capabara integration:** `presentations/decks/capabara-integration-strategy.html`
- **Sales playbook deck:** `presentations/decks/sales-playbook-and-hero-apps.html`

### Interactive Sales Tools
- **🎯 Sales Qualification Tool:** `presentations/apps/sales-qualification-tool.html` — Industry dropdown, discovery questions, ROI calculator, scoring dashboard, proposal generator, case studies
- **🚀 Hero App Prototypes:** `presentations/apps/hero-app-prototypes.html` — 6 hero apps with Tool Chain diagrams, chat simulations, sample outputs, demo scripts

### Analysis
- **Capabara capabilities:** `analysis/capabara-revised-capabilities.md`
- **Wizard competitive analysis:** `analysis/wizard-competitive-analysis.md`
- **Integration analysis:** `analysis/capabara-integration-analysis.md`

### Source Data
- **Workflow templates:** `workflows/n8n-workflows/` (65 JSON files)
- **Capabara docs:** `sources/research/` (5 PDFs)
- **Pilot bundles:** `pilots/`
