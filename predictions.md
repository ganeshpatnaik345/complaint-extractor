# Held-out set predictions

Date: 2026-12-21

Predictions recorded before evaluating `heldout2_key.json`:

1. The rules will label the how-to question as `meter`; the LLM should label it `other`, urgency 1.
2. The rules will extract the first of the two meter numbers. The LLM may initially return both, but schema validation should make the retry return only the first.
3. The rules will miss the safety case because "crackling" and "melted plastic" are not safety keywords; the LLM should label it `safety`, urgency 5.
4. Both systems should label the pure thank-you as `other`, urgency 1.
