# Google Interview Strategy: The 4-Step Protocol

At Google, writing correct code is only part of the evaluation. Interviewers assess your **problem-solving process**, **communication**, and **architectural decisions**. Use this protocol during your technical rounds.

---

## 🧭 The 4-Step Communication Protocol

When presented with a coding question, **do not start coding immediately**. Follow these phases:

```
[ Phase 1: Clarify ] ──> [ Phase 2: Design ] ──> [ Phase 3: Code ] ──> [ Phase 4: Test ]
   (Ask Questions)          (Compare Options)       (Clean & Modular)     (Dry Run Trace)
```

### 1. Clarification Phase (3-5 mins)
Before designing a solution, define the boundaries of the problem.
*   **Input/Output Types**: "Are the inputs integers or floats? Can they be negative? Can the input array be empty?"
*   **Scale**: "What is the maximum size of the input? (e.g., $N = 10^5$ helps determine that an $O(N^2)$ solution will Time Limit Exceeded (TLE), meaning we need $O(N)$ or $O(N \log N)$)."
*   **Constraints/Memory**: "Are there memory limits? Can we modify the input array in-place?"
*   **State Assumptions**: Write down a few small example inputs and outputs on the board/doc to confirm your understanding.

### 2. Design Phase (5-10 mins)
Brainstorm and discuss your approach out loud.
*   **Brute Force First**: Briefly state the naive solution (e.g., "The brute force is $O(N^2)$ by checking all pairs, but we can do better..."). This shows you have a baseline.
*   **Propose the Optimal Approach**: Explain the data structures or algorithms you plan to use (e.g., "We can use a hash map to store seen elements to reduce lookup to $O(1)$...").
*   **Analyze Complexity First**: State the Time and Space complexity *before* writing any code. Let the interviewer approve your design. If they ask, "Can we do this in $O(1)$ auxiliary space?", adjust your design.

### 3. Coding Phase (15-20 mins)
Write clean, production-grade code.
*   **Variable Naming**: Use descriptive names (`left_ptr`, `char_freq`) instead of generic single letters (except standard loop variables like `i`, `j`).
*   **Modular Code**: If a helper task is complex (e.g., validating a string format), write a dummy helper call `self.is_valid(s)` and implement it later.
*   **Handle Edge Cases early**: Add input validation at the top of the function:
    ```python
    if not nums:
        return []
    ```

### 4. Testing Phase (5 mins)
Never tell the interviewer "I'm done" without testing your code yourself.
*   **Dry Run Trace**: Pick a small, valid test case. Walk through the code line-by-line, updating the state of your variables in a comment block.
*   **Edge Case Verification**: Walk through extreme inputs:
    *   Empty input (`nums = []`, `s = ""`).
    *   Single element.
    *   All duplicate elements.
    *   Negative values / overflow limits.
*   **Fix Bugs**: If you find a bug during the dry run, explain it to the interviewer, discuss the fix, and update the code.

---

## 💡 Google Interview Tips

1.  **Never stay silent**: If you are thinking, say it: *"I'm thinking if we can optimize the space complexity by using a two-pointer approach instead of a hash map, but that would require sorting the array first..."*
2.  **Listen to hints**: Google interviewers want you to succeed. If they ask, *"What happens if the input has duplicate numbers?"*, it is a gentle hint that your current code might fail or can be optimized for duplicates. Pause, analyze, and adapt.
3.  **Correctness > Optimization**: It is better to have a fully working, clean $O(N \log N)$ solution than a half-written, buggy $O(N)$ attempt. Get a working solution down, then optimize.
