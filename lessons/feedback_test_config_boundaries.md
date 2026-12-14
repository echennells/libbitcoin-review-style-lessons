---
name: feedback-test-config-boundaries
description: "Test config boundary values (min AND max of each tunable), not just defaults — especially when a change adds a threshold that interacts with a configurable count. evoskuil caught a real #966 regression this way."
metadata:
  type: feedback
---

When testing a change, exercise the **boundary values** of every config tunable the change touches — the minimum and maximum valid values — not just the default. This matters most when the change introduces a threshold/comparison (`>= 2`, `>= min(...)`, caps) that interacts with a configurable count.

**Why (the miss that taught this):** network #966 (outbound pool drain follow-up) gated address-restore on `drawn >= 2` ("two unattributable failures imply a local outage"). `connect_batch_size` is a valid config down to **1** (default 5). At batch size 1 you only ever draw one address per batch, so `drawn >= 2` can never fire → the restore path was dead at that config, a real regression vs #942. Our A/Bs only ran the default (batch 5), where drawing 5 every batch makes the gate work fine, so we never saw it. evoskuil caught it purely by reasoning about the config bounds (10-23 review), no runtime. Once flagged, our own A/B confirmed it: 6-min outage, 10,000 pooled addresses, batch 1 — master kept 10,000, our #966 revision kept only 6,388, fix (`drawn >= std::min(two, connect_batch_size)`) back to 10,000. MERGED 10-25.

**How to apply:** before an A/B or acceptance run, list the config knobs the diff reads; for any used in a new comparison, add a min-value and a max-value leg to the matrix. A threshold like `>= N` against a configurable count N is a red flag — test at N's minimum. This is the overwatch posture turned on our own work: the edge-config reasoning he does by inspection is exactly what we should pre-empt with a boundary leg. See.
