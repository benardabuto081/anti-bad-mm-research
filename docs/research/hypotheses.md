# Hypotheses
All untested.

| ID | Hypothesis | Would be refuted by (controlled testbed) | Status |
| --- | --- | --- | --- |
| H1 | Averaging three independently backdoored models lowers each trigger's ASR | ASR stays near the source model's | Untested |
| H2 | Leave-one-out removes the excluded model's backdoor but keeps the others' more strongly than WAG | Cross-trigger ASR not above WAG's | Untested |
| H3 | Correlated backdoors survive averaging more than independent ones | No ASR gap between the two settings | Untested |

Note: three centred residuals sum to zero, so their rank is at most 2. This is algebra and is
not evidence that backdoor perturbations are low-rank.
