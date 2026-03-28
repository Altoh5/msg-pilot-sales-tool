# Capabara Revised Capabilities — Post ToolSense, Tool Chain & Wizard

## REVISED: What Capabara CAN Do (as of Capabara 2.0)

### Core Platform (Unchanged)
- System prompts + User prompts per tool
- Form inputs: Text Field, Multi-Text Field, Dropdown List → `{field1}` placeholders
- Media tags: YouTube, mp4, images, Google Drive → `{media1}` placeholders
- User Tags: name, language
- Multi-LLM: OpenAI (GPT-4o, 4o Mini, DALLE-3) + OpenRouter (Llama, Perplexity, Claude, Gemini, Mistral)
- Temperature + max token control
- Visibility: Public / Private (Toolkit) / Private (Only Me)
- Marketplace + Activity Toolkit
- APIs: Tavily (search), Firecrawl (scraping), VAPI (voice)
- Enterprise security: Cloudflare WAF, AWS, ISO 27001, SOC 2, AES-256

### NEW: ToolSense — Intelligent Router Layer
- User types natural language query → LLM analyzes intent
- Scans organization's **entire tool library** (internal + external tools)
- Recommends the most relevant tool with description
- User clicks to launch recommended tool
- **Impact:** Users don't need to know which tool to use. Like a "concierge" for the tool library.
- **For automation:** ToolSense can route "I need to process this invoice" → Invoice Analyzer tool automatically

### NEW: Tool Chain — Sequential Workflow Orchestration
- Tool A completes → `{{next_tool}}` triggers auto-transition to Tool B
- **Full context retention** — conversation history merges across tools
- Toggle controls:
  - Restrict direct launch (force sequential flow)
  - Lock inputs during transition (clean handover)
  - Pass full history OR last message only
  - Skip Tool UI for seamless transition
- Configured at Toolkit level (Activity Toolkit)
- **Impact:** This IS multi-step orchestration. Closes the biggest gap from earlier analysis.
- **For automation:** Chain: Intake Tool → Analysis Tool → Report Tool → Notification Tool

### NEW: Capability Tool Builder Wizard (Capabara 2.0)
- **6 app types:** Tools, Tutors, Mentors, Roleplays, Assessments, + "AI App & Chatbot Creator"
- Non-technical users can build AI apps in minutes
- Template-based creation with guided wizard
- **Impact:** SME staff can create their own tools without developer help

### NEW: AI Governance Checker / Lifecycle Optimizer
- Evaluates every AI app against ISO 5338 (AI Lifecycle) + ISO 42001 (AI Management Systems)
- Categories: Risk & Governance, Transparency & Trust, Performance & Cost
- **Impact:** Built-in compliance — huge differentiator for regulated industries and PDPA/GDPR use cases

### NEW: Reasoning-Aware AI
- Patent-pending feature
- +14% accuracy improvement via embedded explainability and reasoning logic
- **Impact:** Better extraction accuracy for document processing tools

### NEW: Integrated Audio Interface
- Voice + sound capabilities via VAPI
- Conversational realism for roleplays and learning
- **Impact:** Enables voice-based interactions (phone-style customer service, voice data entry)

## REVISED Gap Analysis

### Previously "Missing" — Now Available
| Gap | Status | How |
|-----|--------|-----|
| Multi-step orchestration | **CLOSED** | Tool Chain with `{{next_tool}}` |
| Intelligent routing | **CLOSED** | ToolSense recommender |
| App types beyond chat | **CLOSED** | Wizard: Tutors, Mentors, Roleplays, Assessments |
| Governance/compliance | **CLOSED** | AI Lifecycle Optimizer (ISO 5338/42001) |
| Voice interface | **CLOSED** | VAPI audio integration |

### Still Missing
| Gap | Impact | Workaround |
|-----|--------|------------|
| Background triggers (Gmail/Drive watch) | Can't auto-process incoming docs | User initiates manually; acceptable for SMEs |
| PDF text extraction API | Can't parse uploaded PDFs beyond vision | GPT-4o vision works; request API from Kevin |
| Google Sheets write | Can't persist structured data | Manual export; request API from Kevin |
| Email notifications from tools | Can't alert approvers | Use Tool Chain to create "summary for email" step |
| Batch processing | One doc per conversation | Acceptable for SME volumes (5-20/day) |
| Scheduled runs | No cron-style automation | Manual trigger; n8n for premium clients only |

## Answer: Do We Need n8n?

**Short answer: Not for most MSG pilots. Only for premium/enterprise clients.**

With Tool Chain + ToolSense, Capabara can handle:
- Multi-step document processing (chain: intake → extract → analyze → report)
- Intelligent routing (ToolSense picks the right tool)
- Context retention across steps (conversation history)
- 6 different app types (not just chat)

**When you DO need n8n:**
- Client needs fully autonomous processing (no human trigger)
- Client processes 100+ docs/day (batch volume)
- Client needs real-time Gmail/Drive monitoring
- Client needs direct ERP/CRM integration

**Recommendation:** Position n8n as "Capabara Enterprise Add-On" for $500/mo extra. Only offer to clients who exhaust their 3 MSG pilots and need full automation.

## Revised Tool Count by Tier

| Tier | Tools | Needs | Timeline |
|------|-------|-------|----------|
| **Tier 1: AI Analyst + Tool Chain** | 30 | Nothing — build today with Tool Chain | Week 1-2 |
| **Tier 2: Smart Document** | +20 = 50 | PDF extraction API + file upload | Month 2-3 |
| **Tier 3: Full Automation** | +15 = 65 | Sheets + Email + n8n backend | Month 4-6 |

Tool Chain alone moves 18 tools from "needs API" to "build today" — because you can chain simple tools into complex workflows.
