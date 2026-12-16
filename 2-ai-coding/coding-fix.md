# AI-Assisted Coding & Bug Fix

## Task
Generate a Python function to calculate the average score of students from a list of dictionaries while ignoring absent students (`score = None`), and classify whether the class passed (average >= 50).

## 1. Original AI-Generated Code (With Bug)
```python
def evaluate_class(students):
    total = 0
    for s in students:
        if s["score"] is not None:
            total += s["score"]
    avg = total / len(students)
    return {"average": round(avg, 2), "passed": avg >= 50}
```

## 2. The Bug Found
1. **Incorrect Denominator:** `avg = total / len(students)` divides by *all* students in the list instead of only the students who were present (`score is not None`), dragging down the class average.
2. **ZeroDivisionError:** If the input list is empty (`[]`) or all students were absent, the function crashes with a `ZeroDivisionError`.

## 3. How I Found It
I tested the AI's code with an edge-case dataset:
`[{"name": "A", "score": 80}, {"name": "B", "score": None}]`  
The expected average for present students was `80.0`, but the AI's function returned `40.0` (failing the class). Testing with an empty list `[]` then triggered a runtime crash.

## 4. Fixed Code
```python
def evaluate_class(students):
    valid_scores = [s["score"] for s in students if s.get("score") is not None]
    
    if not valid_scores:
        return {"average": 0.0, "passed": False}
        
    avg = sum(valid_scores) / len(valid_scores)
    return {"average": round(avg, 2), "passed": avg >= 50}
```
