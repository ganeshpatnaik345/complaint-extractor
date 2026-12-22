# Held-out set predictions

Date: 2026-12-21

Predictions recorded before evaluating `heldout2_key.json`:

1. The rules will label the how-to question as `meter`; the LLM should label it `other`, urgency 1.
2. The rules will extract the first of the two meter numbers. The LLM may initially return both, but schema validation should make the retry return only the first.
3. The rules will miss the safety case because "crackling" and "melted plastic" are not safety keywords; the LLM should label it `safety`, urgency 5.
4. Both systems should label the pure thank-you as `other`, urgency 1.

## RAG retrieval predictions (expanded question set)

The original 10 questions were already retrieved once. These predictions were
recorded before evaluating the four added questions in `rag_questions.json`:

1. The additional-meter paperwork question should retrieve `meter_policy-2` at rank 1.
2. The meter re-test question should retrieve `meter_policy-3` near the top, though "test charge" differs from "re-test fee".
3. The sparks/exposed-wires question should retrieve `safety_policy-1` at rank 1.
4. The duplicate-charge question needs both billing chunks; I expect `billing_policy-2` first and `billing_policy-1` within the top 3.

The three unanswerable questions' historical v1 top hits were `billing_policy-3`,
`billing_policy-2`, and `outage_policy-1`, respectively; these are observations,
not new predictions.

## RAG answer predictions

Recorded before any answer-generation calls on `rag_questions.json`:

1. Question #8 is the highest risk: I expect the model may incorrectly answer with the late-payment fee instead of refusing.
2. Question #14 may cite only the duplicate-charge paragraph and omit the 30-day dispute window.
3. I expect the model to refuse questions #9 and #10 rather than use related but irrelevant passages.

### Prediction review

All three predictions were wrong in the favorable direction: #8 was refused,
#14 cited both expected chunks, and #9/#10 were refused. These results are from
author-written questions closely aligned to the synthetic policy corpus; they
do not test retrieval with a wrong or missing passage.
