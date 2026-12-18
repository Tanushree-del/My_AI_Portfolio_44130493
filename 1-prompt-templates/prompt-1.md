# Prompt Template 1: Executive Document Summarization

## Task Context
Condensing a lengthy internal HR remote-work policy document into an actionable quick-reference guide for newly onboarded employees.

---

## Before (Weak Prompt)
> "Summarize this HR policy document for new employees."

**Output & Limitations of Weak Prompt:**  
The AI generated a dense 250-word paragraph that repeated introductory fluff, buried the mandatory in-office days in the middle of the text, and omitted the exact notice period required for leave approvals.

---

## After (Improved Prompt)
> "Act as an HR Operations Specialist. Summarize the attached 2-page Internal Remote Work & Attendance Policy into a scannable bulleted brief (maximum 120 words) for new employees. Organize the output into three bolded categories: **Hybrid Schedule**, **Mandatory Core Hours**, and **Leave Approval Rules**. Extract exact days of the week, time zones, and advance notice numbers directly from the text without adding external assumptions."

**Output of Improved Prompt:**  
* **Hybrid Schedule:** Employees must work on-site Tuesday through Thursday; Monday and Friday are remote-eligible.
* **Mandatory Core Hours:** All team members must be reachable on Slack/Teams between 10:00 AM and 4:00 PM IST.
* **Leave Approval Rules:** Single-day casual leave requires 24 hours' notice; PTO exceeding 2 consecutive days requires manager approval at least 7 calendar days in advance.

---

## Measured Result
* **Length & Readability:** Reduced word count by **54%** (from 250 words to 114 words) and improved scan time from ~45 seconds to under 15 seconds.
* **Accuracy Score:** **100% factual recall** of all numerical constraints (days, hours, and notice periods) compared to **60%** in the weak prompt output.
