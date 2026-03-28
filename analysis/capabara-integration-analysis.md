# Capabara x SME Automation — Integration Analysis

## What Capabara Actually Does (from tech specs + instructional guide)

### Core Capabilities
- **System prompts** — configurable per tool, hidden from end user
- **User prompts** — first message / welcome, guides the interaction
- **Form inputs** — Text Field, Multi-Text Field, Dropdown List → injected as `{field1}`, `{field2}` into prompts
- **Media tags** — YouTube, mp4, images, Google Drive files → `{media1}` placeholders
- **LLM selection** — OpenAI (GPT-4o, 4o Mini, DALLE-3), OpenRouter (Llama, Perplexity, Claude, Gemini, Mistral)
- **Temperature + max token control** per tool
- **Visibility** — Public / Private (Toolkit) / Private (Only Me)
- **Tool library / marketplace** — browseable, taggable, copyable
- **Activity Toolkit** — class management, sharing, onboarding
- **User Tags** — name, language auto-injected

### Available API Integrations
- **Tavily** — web search
- **Firecrawl** — web scraping / content extraction
- **VAPI** — voice AI
- *(room to add more)*

### What Capabara CANNOT Do Natively
1. **No file upload processing** — can't ingest PDFs directly (only Google Drive links via media tags, GPT-4o vision)
2. **No webhook/trigger system** — can't watch Gmail, Google Drive for new files
3. **No workflow orchestration** — no multi-step automation chains
4. **No native PDF text extraction** — relies on LLM vision or external tools
5. **No database/spreadsheet write** — can't push to Google Sheets
6. **No approval routing** — no conditional branching with notifications
7. **No scheduled/automated runs** — user must initiate every interaction
8. **No email sending** — can't notify users (SendGrid is for platform emails only)

## The Gap

| n8n Workflows Need | Capabara Has | Gap |
|---|---|---|
| Event triggers (Gmail, Drive) | Manual user initiation | No automation trigger |
| PDF extraction | LLM vision (GPT-4o) | Partial — works for simple docs |
| Structured data output | Chat text output | No structured export |
| Google Sheets write | Nothing | Need external integration |
| Slack/email notifications | Nothing | Need external integration |
| Approval routing | Nothing | Need external integration |
| Multi-step orchestration | Single chat conversation | Architecture mismatch |

## Integration Strategy: Three Approaches

### Approach A — Capabara as "AI Analyst" (Native, No Extra Infra)
**How:** Rebuild workflows as Capabara capability tools where the user manually provides input via chat/form fields and gets AI analysis back as chat output.

**Works for:** Analysis, review, scoring, summarization tasks where the user is OK copy-pasting or uploading content manually.

**Example — Contract Review Tool:**
- Form input: `{field1}` = Dropdown: "Contract Type" (NDA, Service Agreement, Lease, etc.)
- Form input: `{field2}` = Multi-Text: "Paste contract text here"
- System prompt: "You are a contract review specialist. Analyze the {field1} provided below for risks, unusual clauses, missing protections, and compliance issues. Output a structured risk assessment with severity ratings."
- User pastes contract text → gets risk analysis back in chat

**Limitations:** User must manually copy/paste. No automation. No file processing.

### Approach B — Capabara + n8n Backend (Hybrid)
**How:** Capabara is the user-facing interface. n8n runs in background handling triggers, file processing, and integrations. They connect via webhooks.

**Architecture:**
```
User → Capabara Tool (chat UI) → n8n webhook → process → Google Sheets / Slack / Email
         ↑                                            ↓
    Form inputs                              Results back to user
```

**Works for:** Full automation workflows where you want the Capabara UX but need real orchestration.

**Challenge:** Requires n8n hosting (self-hosted or cloud). Adds infrastructure cost. Webhook integration may need custom development on Capabara side.

### Approach C — Capabara + API Middleware (Recommended)
**How:** Add strategic API integrations to Capabara that unlock the most common workflow patterns. Use existing APIs (Tavily, Firecrawl) plus recommended additions.

**Recommended API additions:**
1. **PDF.co or PDFVector API** — Extract text from uploaded PDFs
2. **Google Sheets API** — Read/write spreadsheet data
3. **SendGrid API** (already in stack) — Send notification emails
4. **Zapier Webhooks** — Trigger external automations from Capabara
5. **Airtable API** — Lightweight database for tracking

**This unlocks:** User uploads PDF via chat → Capabara extracts with API → LLM analyzes → writes to Sheets → sends email notification. All within the Capabara tool.

## Recommended: Tiered Approach

### Tier 1 — "AI Analyst" Tools (Launch Now, Zero Infra)
Pure Capabara capability tools. User provides input, AI analyzes, chat output.
Deploy immediately as MSG pilot deliverables.

**12 tools that work natively:**
1. Contract Review & Risk Analysis
2. Resume Screening & Job Match Scorer
3. Competitor Analysis Generator
4. GDPR/PDPA Compliance Checker (paste policy text)
5. Meeting Notes Summarizer
6. RFP/RFQ Response Drafter
7. SOP Reviewer & Improver
8. NDA Clause Checker
9. Job Description Generator
10. Product Manual Q&A Bot
11. Research Paper Summarizer
12. Expense Categorizer (paste receipt data)

### Tier 2 — "Smart Document" Tools (Add PDF API)
Add one API (PDF extraction) to unlock document-processing tools.
User uploads PDF in chat → extracted → analyzed.

**18 tools unlocked with PDF API:**
1. Invoice Data Extractor
2. Resume Parser (from PDF)
3. Lease Agreement Analyzer
4. Medical Bill Analyzer
5. Bank Statement Analyzer
6. Insurance Claim Reviewer
7. Tax Document Classifier
8. Shipping Document Processor
9. Education Transcript Evaluator
10. Financial Report Analyzer
11. Mortgage Application Reviewer
12. Patent/IP Document Scanner
13. Lab Results Interpreter
14. Whitepaper Summarizer
15. Academic Paper Finder/Reviewer
16. Customs Documentation Checker
17. Supplier Certificate Validator
18. Warranty Document Tracker

### Tier 3 — "Full Automation" Tools (Add Sheets + Email APIs)
Add Google Sheets + email APIs. Now tools can process, store, and notify.

**35 tools unlocked (all remaining workflows):**
- Invoice processing with validation + logging to Sheets
- Expense report with approval routing via email
- PO processing with tracking database
- Insurance pre-auth with notification
- All workflows requiring output storage + notification

## What to Recommend to Kevin/Robin (Strings Interactive)

### Must-Build API Integrations (Priority Order)
1. **PDF/Document extraction API** — Unlocks 18 tools instantly. Cost: ~$0.01-0.05/page. Use PDF.co, PDFVector, or AWS Textract.
2. **Google Sheets API** — Read/write. Unlocks structured data storage. Free (Google API).
3. **Email notification API** — SendGrid already in stack, just expose it to tools. Near-zero cost.
4. **File upload in chat** — Allow users to drag-and-drop files, not just paste text. UX improvement.
5. **Structured output mode** — Option to get JSON/table output instead of prose. Critical for data extraction tools.

### Nice-to-Have
6. **Zapier/Make webhook trigger** — Let Capabara tools trigger external automations
7. **Google Drive API** — Read files directly from user's Drive
8. **Airtable/database API** — More structured than Sheets for tracking
9. **Slack API** — Send notifications to workspace channels
10. **Calendar API** — For scheduling-related tools
