# Prompt Template 4: Python Code Debugging & Root-Cause Explanation

## Task Context
Diagnosing and fixing a runtime API failure in a Python Streamlit application calling Groq's chat completions endpoint.

---

## Before (Weak Prompt)
> "My Python Groq code is giving an error. Fix it."

**Output & Limitations of Weak Prompt:**  
Because no error traceback, model name, or code context was provided, the AI guessed wildly—suggesting unrelated fixes like reinstalling Python, changing indentation, or rewriting the entire script from scratch.

---

## After (Improved Prompt)
> "Act as a Senior Python Developer. Analyze the Streamlit code snippet and API error below:
> - **Error:** `BadRequestError: Error code: 400 - {'error': {'message': 'The model llama-3.3-70b-versatile has been decommissioned'}}`
> - **Code:** `client.chat.completions.create(model='llama-3.3-70b-versatile', messages=messages)`
>
> Provide: (1) a 2-sentence explanation of the root cause, (2) the exact corrected Python line using `openai/gpt-oss-120b`, and (3) one defensive coding tip to make the model name configurable via environment variables."

**Output of Improved Prompt:**  
1. **Root Cause:** Groq deprecated and shut down `llama-3.3-70b-versatile` for free-tier API keys, causing the API endpoint to reject requests with a `400 BadRequestError`.
2. **Corrected Code:**  
   ```python
   model_name = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
   response = client.chat.completions.create(model=model_name, messages=messages)

   3. **Defensive Tip:** Storing the model name in `os.getenv()` allows you to swap models in Streamlit Secrets without modifying application code.

---

## Measured Result
* **Resolution Time:** Fixed the broken API call on the **first attempt** (1 iteration vs. 4 failed follow-up prompts with the vague query).
* **Code Quality:** Preserved 100% of existing application logic while adding environment-variable fallback protection.

