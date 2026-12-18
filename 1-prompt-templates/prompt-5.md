# Prompt Template 5: Executive Slide Deck Outlining with Visual Cues

## Task Context
Creating a structured 5-slide stakeholder status presentation that communicates project progress, risks, and decisions needed without text overload.

---

## Before (Weak Prompt)
> "Make a presentation outline for my monthly project update."

**Output & Limitations of Weak Prompt:**  
The AI generated 10 unfocused slides filled with wall-of-text paragraphs, generic filler headings (*"Introduction"*, *"Conclusion"*), and no guidance on data visualizations or stakeholder action items.

---

## After (Improved Prompt)
> "Act as a Management Consultant. Create a 5-slide executive presentation outline for a monthly software project status update. Structure the deck as: Slide 1 (Executive Health Summary), Slide 2 (Completed Milestones), Slide 3 (Next 30-Day Sprint Plan), Slide 4 (Risks & Mitigations), and Slide 5 (Decisions Needed). For every slide, provide a clear title, exactly 3 concise bullet points (under 15 words each), and a specific visual recommendation (e.g., Gantt chart, RAG badge, or risk matrix)."

**Output of Improved Prompt:**  
* **Slide 1: Title & Executive Health Summary** — Overall status On Track; Phase 1 complete (100%); Phase 2 at 65%. *Visual: RAG status scorecard badge.*
* **Slide 2: Completed Milestones & Metrics** — Auth module delivered early; 42 API endpoints tested (98% pass); latency reduced 28%. *Visual: Horizontal milestone timeline.*
* **Slide 3: Next 30-Day Sprint Plan** — Weeks 1–2 frontend QA; Week 3 stakeholder UAT; Week 4 production launch. *Visual: 4-week Gantt chart.*
* **Slide 4: Risks & Mitigation Strategy** — API rate limits mitigated via caching; 48-hour UAT SLA; backup deployment coverage. *Visual: 2x2 Risk Matrix.*
* **Slide 5: Decisions Needed & Q&A** — Approve 15 UAT pilot users by Friday; confirm end-of-month maintenance window. *Visual: Owner/Due-Date action table.*

---

## Measured Result
* **Slide Discipline:** Hit the exact **5-slide target** with **15 crisp bullets** (average 11 words per bullet), down from 10 bloated slides.
* **Actionability:** Added **5 concrete visual layout suggestions** and an explicit stakeholder decision table that were completely absent in the weak prompt output.
