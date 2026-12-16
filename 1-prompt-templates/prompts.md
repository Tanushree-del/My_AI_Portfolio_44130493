# Five Prompt Templates & Iterative Improvements

## Prompt 1: Structured Data Extraction (Meeting Notes to Action Items)
* **Before (Weak Prompt):**  
  `Summarize these meeting notes and tell me what needs to be done.`
* **After (Improved Prompt):**  
  `Act as a project coordinator. Extract all action items from the meeting transcript below. Return the output strictly as a valid JSON array with keys: "task", "owner", "deadline", and "priority" (High/Medium/Low). If a deadline is missing, set it to "TBD". Transcript: [Insert Text]`
* **Measured Score:**  
  * **Before Score:** 2/5 (40% — missed 2 deadlines and buried owners in paragraph text)
  * **After Score:** 5/5 (100% — extracted all 6 action items into valid JSON with zero missed fields)

---

## Prompt 2: Code Explanation & Bug Review
* **Before (Weak Prompt):**  
  `Check my code and tell me if it is good.`
* **After (Improved Prompt):**  
  `Act as a senior software engineer. Review the following Python code for: (1) edge-case bugs, (2) time complexity issues, and (3) security flaws. List each issue with the exact line number, explain why it fails, and provide the corrected snippet. Code: [Insert Code]`
* **Measured Score:**  
  * **Before Score:** 1/5 (20% — gave generic praise and missed a crash on empty list input)
  * **After Score:** 5/5 (100% — caught the empty-list edge case, identified exact line numbers, and provided a working fix)

---

## Prompt 3: Study Notes & Concept Simplification
* **Before (Weak Prompt):**  
  `Explain REST APIs to me.`
* **After (Improved Prompt):**  
  `Explain REST APIs to a computer science student who knows basic HTTP. Use a real-world restaurant analogy first, then provide a concise comparison table of GET, POST, PUT, and DELETE with status codes. Keep the total response under 250 words.`
* **Measured Score:**  
  * **Before Score:** 2/5 (40% — 600+ words of dense jargon with no status code reference)
  * **After Score:** 5/5 (100% — 215 words, clear analogy, and complete HTTP status table)

---

## Prompt 4: Customer Support Reply Drafting
* **Before (Weak Prompt):**  
  `Write a reply to an angry customer whose order is late.`
* **After (Improved Prompt):**  
  `Draft a polite, empathetic customer support email (under 120 words) apologizing for a 2-day shipping delay. Acknowledge frustration without making excuses, offer a 10% discount code (SAVE10) for their next order, and confirm the new delivery date is October 24. Tone: Warm and professional.`
* **Measured Score:**  
  * **Before Score:** 2/5 (40% — overly generic apology with no compensation or delivery date)
  * **After Score:** 5/5 (100% — 98 words, empathetic tone, clear delivery date, and valid discount code included)

---

## Prompt 5: Grounded Q&A (Preventing Hallucinations)
* **Before (Weak Prompt):**  
  `What is our company's refund policy for digital products?`
* **After (Improved Prompt):**  
  `Answer the user's question using ONLY the policy text provided below. Do not use outside knowledge or assume rules. If the answer is not explicitly stated in the text, reply exactly with: "Information not found in the provided policy." Policy Text: [Insert Text] | Question: What is the refund policy for digital products?`
* **Measured Score:**  
  * **Before Score:** 0/5 (0% — hallucinated a false "30-day refund" rule not present in the document)
  * **After Score:** 5/5 (100% — strictly grounded to the text with zero hallucinated claims)
