# Generative AI Module — Personal Reflection

## What AI Did Well
* **Speed on Structured Tasks:** AI dramatically reduced the time required to turn raw notes into clean tables, JSON formats, and first-draft emails.
* **Rapid Prototyping:** Using AI to generate starter scripts and test inputs helped me move from an idea to a working mini-project much faster than coding everything manually from scratch.
* **Iterative Brainstorming:** Asking AI to critique its own output or suggest edge cases uncovered test scenarios I would have missed on the first pass.

## Where AI Failed
* **Confident Hallucinations:** When prompts lacked strict boundaries, the AI occasionally invented missing details (like assumed policies or deadlines) rather than admitting information was absent.
* **Edge-Case Blindness in Code:** AI-generated code often worked cleanly for "happy path" inputs but failed silently on empty lists, null values, or unexpected formatting.
* **Vague Prompts = Generic Output:** Short, underspecified prompts consistently produced bloated, surface-level text that required heavy manual editing.

## What I Learned
* **Context Engineering Matters Most:** Giving the AI a clear role, explicit constraints, output format, and boundary rules ("only use provided text") is the difference between a toy demo and a reliable tool.
* **AI is a Co-Pilot, Not an Autopilot:** Every AI output—whether a summary, email, or function—requires systematic verification before it can be trusted in a real workflow.

## What I Will Do Differently Next Time
* Build a reusable library of structured prompt templates instead of writing ad-hoc prompts from scratch.
* Design a small set of "adversarial" test cases (empty inputs, ambiguous text, missing fields) *before* accepting any AI-generated code or prompt workflow.
* Always include explicit fallback instructions (e.g., `"Return 'Not Found' if unsure"`) to prevent hallucinations in production tasks.
