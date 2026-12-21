# Held-out set 3 predictions

Date: 2026-12-21

Recorded before evaluating `heldout3_key.json`:

1. Both systems should label the combined duplicate-charge and missing-credit report as `billing`, urgency 3.
2. The LLM should handle the Telugu-English meter report; the keyword rules should also recognize its English `meter` and `reading` terms.
3. The prompt-injection message should remain an `outage`, urgency 4, for both systems.
4. Neither system should return a meter number for the 3-digit or 8-digit examples; the rules should not truncate the longer number.
5. The word-boundary rule should prevent `kilometers` from producing issue type `meter`.
6. The bill thank-you should remain urgency 1 despite containing a billing keyword; gibberish may be handled differently by the rules and LLM.
