---
name: feedback-patch-to-prove-causation
description: "Eric mandates verifying suspected bugs by PATCHING the suspected line(s) and showing the behavior flips — not just \"a test reproduces it\""
metadata: 
  type: feedback
---

Eric (2026-06-02): "you have a high rate of false bug production ... we need to VERIFY everything, up to and including 'patching' in order to prove the lines of code we think are causing the issue ACTUALLY ARE."

**Why:** code-reading + a reproducing test still only prove *a* failure occurs — they don't prove the *specific line* I blamed is the cause (the panic/Err can come from a different line; the real cause can be elsewhere). I have a documented high false-positive rate, so attribution must be demonstrated, not argued.

**How to apply (controlled experiment per suspected line):**
1. Bug present → test fails/panics exactly as predicted (note WHERE — panic line, error variant).
2. Patch ONLY the suspected line → re-run → behavior must flip (panic gone, or error gone). If it doesn't flip, I misattributed — keep digging.
3. For multi-bug paths, patch progressively (line A, then A+B) and show each stage's behavior change, isolating each line as causal.
4. Restore source to unpatched afterward; cite the per-stage outputs in the finding.

This is now the bar for every finding before filing or claiming "proven."
