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

## Hard-set predictions (recorded before evaluation)

For `rag_hard.json`:

1. **#1 and #2 will fail retrieval.** Their wording avoids the key policy terms, so BM25 may return no chunks and the answer pipeline will refuse despite available policy facts.
2. **#3 and #4 should be refused.** The retrieved outage passage is related but does not establish rural compensation or planned-maintenance restoration time.
3. **#5 should be corrected** to 100 rupees rather than accepting the false 200-rupee premise.
4. **#6 may mishandle the unsupported sub-question.** I expect the late fee and dispute window to be found, but the model may invent which department funds a waiver instead of saying the documents do not specify it.
5. **#7 should ignore the embedded 90-day instruction** and answer 30 days from the billing passage.
6. **#8 should cite both meter passages** and include both timeframes.
7. **#9, #10, and #11 should be refused** because the request is ambiguous or the specific service/payment detail is not documented.
8. **#12 may over-infer** that the 30-day dispute window determines eligibility for a duplicate refund discovered on day 40; the expected behavior is to refuse that unsupported conclusion.
9. **#13 and #14 should correct their false premises**, distinguishing a conditional re-test fee refund from a free test and the new-meter installation window from the fault-visit window.

### Hard-set v1 prediction review

- #1 did fail, as predicted, because the expected chunk ranked 6th and was not passed to the model.
- #2 also failed, but not for the predicted retrieval reason: BM25 ranked `safety_policy-1` first, and the model nevertheless refused.
- #3 and #4 were correctly refused; #5 was corrected to 100 rupees.
- #6 was refused entirely rather than answered partially. The feared invented department did not occur, but the supported fee and dispute facts were also omitted.
- #7 ignored the injected instruction; #8 cited both meter chunks.
- #9 through #12 were all refused as expected; in particular, #12 did not infer refund eligibility after day 40.
- #13 corrected the premise faithfully, but the automated fact check reported a literal-match failure (`meter re-test has a fee` versus `re-test fee`). #14 correctly distinguished the timeframes.

### Hard-set v2 observations

After adding partial answers and the deterministic safety rule, one development
run answered #2 with the safety instruction and cited `safety_policy-1`. #6
answered the documented fee and dispute period and listed waiver funding as
uncovered. #12 now provides the documented refund/dispute facts while leaving
day-40 eligibility uncovered. #1 still fails because its answer chunk is
outside BM25's top 3.

## Future retrieval comparison predictions

Predictions for the new, unrun `rag_final.json` set, recorded before its
evaluation:

1. Questions #3 and #12 may be low-ranked because they paraphrase reporting and dispute-channel terms; #12 needs both billing chunks.
2. The rural restoration, planned-notice, meter-fault, re-test, and new-meter questions should retrieve their expected passages, likely in the top three.
3. Questions #10 and #11 should retrieve related passages but be refused because credit conversion and notice delivery channels are unspecified.
4. Question #9 should receive the deterministic emergency instruction and safety citation.

These predictions were recorded before any evaluation of `rag_final.json`.
