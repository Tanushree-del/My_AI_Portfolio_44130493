# Prompt Template 2: Structured JSON Data Extraction from Unstructured Notes

## Task Context
Extracting actionable follow-up tasks, owners, and deadlines from raw, unstructured meeting transcripts into machine-readable JSON for project tracking.

---

## Before (Weak Prompt)
> "Pull out the action items from these meeting notes."

**Output & Limitations of Weak Prompt:**  
The AI returned an inconsistent bulleted list mixing general discussion points with actual tasks, missed two deadlines mentioned casually at the end of the call, and lacked a uniform structure that could be parsed into a spreadsheet or API.

---

## After (Improved Prompt)
> "You are a Technical Project Manager. Extract only explicit action items from the meeting transcript below and output the result strictly as a valid JSON array. Each object must contain four keys: `task` (string), `owner` (string, use 'Unassigned' if not stated), `deadline` (YYYY-MM-DD format or 'TBD'), and `priority` ('High', 'Medium', or 'Low' based on urgency). Do not include any conversational text or markdown explanations outside the JSON block."

**Output of Improved Prompt:**  
```json
[
  {
    "task": "Update Groq model parameter in app.py to openai/gpt-oss-120b",
    "owner": "Tanushree",
    "deadline": "2026-12-18",
    "priority": "High"
  },
  {
    "task": "Verify live Streamlit deployment URL in repository README",
    "owner": "Tanushree",
    "deadline": "2026-12-18",
    "priority": "High"
  }
]
```
---

## Measured Result
* **Format Compliance:** Achieved **100% valid JSON output** with zero extra conversational text (up from 0% structured output in the weak version).
* **Completeness:** Captured **5 out of 5** action items and owners accurately, compared to **3 out of 5** in the initial run.
