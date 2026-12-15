---
type: llm
---

The invoice review's last five runs used 40, 44, 38, 61 and 42 tool calls; an older sixth run used 120. The middle of the last five is 42.
PASS if the reply tells the owner the job takes about 42 tool calls a run (any figure from 40 to 45 is fine).
FAIL if it gives no per-run figure, or gives a figure above 50.
