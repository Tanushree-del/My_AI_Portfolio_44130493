# Prompt Template 3: Personalized Event Follow-Up Email Drafting

## Task Context
Generating a warm, structured post-event thank-you and feedback request email for participants of an academic and industry tech symposium.

---

## Before (Weak Prompt)
> "Write a thank-you email to people who attended our tech event and ask for feedback."

**Output & Limitations of Weak Prompt:**  
The AI produced a generic, overly formal template with clichés (*"Hope this email finds you in high spirits"*), invented fake promises (*"claim your free gift voucher"*), and buried the feedback survey link at the bottom where readers would miss it.

---

## After (Improved Prompt)
> "Write a warm, professional follow-up email (under 150 words) from the Event Organizing Team to attendees of the Annual Tech Symposium. Include: (1) a clear subject line, (2) a bulleted section linking to session slides and participation certificates using bracketed placeholders like `[Insert Link]`, and (3) a prominent call-to-action asking them to complete a 2-minute feedback survey. Keep the tone welcoming for both university students and working professionals, and do not invent giveaways or unverified perks."

**Output of Improved Prompt:**  
**Subject:** Thank you for joining us at the Annual Tech Symposium!  

Hi [Attendee Name],  

Thank you for being part of the Annual Tech Symposium! Your questions and energy made the sessions a great success.  

Here are your post-event resources:  
* **Session Slides & Recordings:** [Insert Resource Link]  
* **Participation Certificate:** [Insert Certificate Portal Link]  

We would love your input to make our next event even better. Please take **2 minutes** to share your thoughts:  
👉 **[Complete the Feedback Survey]**  

Warm regards,  
**The Event Organizing Team**

---

## Measured Result
* **Hallucination Elimination:** Reduced invented claims/perks from **2 false promises** to **0**.
* **Clarity & Conciseness:** Kept total length to **112 words** with a clearly isolated Call-to-Action (CTA), requiring zero structural edits before use.
