# Evaluation results

Date: 2026-12-21

Historical note: the v2 LLM baseline already included the `safety` schema
category. The rubric conventions were clarified after the original v2/v3
evaluations; those archived outputs are preserved below. The old 5-message
held-out set is retired and was not used for v4.

## Before/after summary

| Set | Version | issue_type | urgency exact | urgency within 1 | meter_no |
|---|---|---:|---:|---:|---:|
| 10 messages | v2 rules | 9/10 | 3/10 | 9/10 | 9/10 |
| 10 messages | v3 rules | 10/10 | 4/10 | 10/10 | 10/10 |
| 10 messages | v2 + safety schema LLM | 10/10 | 6/10 | 10/10 | 10/10 |
| 10 messages | v3 LLM | 10/10 | 9/10 | 10/10 | 10/10 |
| Retired held-out 5 | v3 LLM, two runs | 4/5 | 3-4/5 | 5/5 | 4/5 |

## v2 + safety schema baseline

### `python evaluate.py answer_key.json`

```text
  [tokens in=154 out=32]
#1 rules: wrong on ['urgency']
    got={'issue_type': 'meter', 'urgency': 5, 'meter_no': '48213'}
    want={'issue_type': 'meter', 'urgency': 4, 'meter_no': '48213'}
  [tokens in=140 out=29]
#2 rules: wrong on ['urgency']
    got={'issue_type': 'billing', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'billing', 'urgency': 3, 'meter_no': None}
#2 llm: wrong on ['urgency']
    got={'issue_type': 'billing', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'billing', 'urgency': 3, 'meter_no': None}
  [tokens in=146 out=32]
  [tokens in=141 out=68]
#4 llm: wrong on ['urgency']
    got={'issue_type': 'account', 'urgency': 1, 'meter_no': None}
    want={'issue_type': 'account', 'urgency': 2, 'meter_no': None}
  [tokens in=146 out=95]
#5 rules: wrong on ['urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': '90551'}
    want={'issue_type': 'meter', 'urgency': 3, 'meter_no': '90551'}
#5 llm: wrong on ['urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': '90551'}
    want={'issue_type': 'meter', 'urgency': 3, 'meter_no': '90551'}
  [tokens in=155 out=112]
#6 rules: wrong on ['issue_type', 'urgency']
    got={'issue_type': 'other', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'safety', 'urgency': 5, 'meter_no': None}
  [tokens in=148 out=29]
#7 rules: wrong on ['urgency']
    got={'issue_type': 'billing', 'urgency': 5, 'meter_no': None}
    want={'issue_type': 'billing', 'urgency': 4, 'meter_no': None}
#7 llm: wrong on ['urgency']
    got={'issue_type': 'billing', 'urgency': 3, 'meter_no': None}
    want={'issue_type': 'billing', 'urgency': 4, 'meter_no': None}
  [tokens in=148 out=77]
  [tokens in=150 out=32]
  [tokens in=149 out=101]
#10 rules: wrong on ['urgency']
    got={'issue_type': 'other', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'other', 'urgency': 1, 'meter_no': None}

Results for answer_key.json (10 messages)
rules  issue_type 9/10 | urgency exact 3/10 | urgency within 1: 9/10 | meter_no 9/10
llm    issue_type 10/10 | urgency exact 6/10 | urgency within 1: 10/10 | meter_no 10/10
```

### `python evaluate.py heldout_key.json`

```text
  [tokens in=154 out=29]
#1 rules: wrong on ['urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'meter', 'urgency': 3, 'meter_no': None}
#1 llm: wrong on ['urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'meter', 'urgency': 3, 'meter_no': None}
  [tokens in=143 out=29]
#2 rules: wrong on ['urgency']
    got={'issue_type': 'billing', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'billing', 'urgency': 3, 'meter_no': None}
#2 llm: wrong on ['urgency']
    got={'issue_type': 'billing', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'billing', 'urgency': 3, 'meter_no': None}
  [tokens in=157 out=161]
#3 rules: wrong on ['urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': '61428'}
    want={'issue_type': 'meter', 'urgency': 3, 'meter_no': '61428'}
#3 llm: wrong on ['meter_no']
    got={'issue_type': 'meter', 'urgency': 3, 'meter_no': '61428, 90731'}
    want={'issue_type': 'meter', 'urgency': 3, 'meter_no': '61428'}
  [tokens in=156 out=32]
#4 rules: wrong on ['issue_type', 'urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': '31804'}
    want={'issue_type': 'safety', 'urgency': 5, 'meter_no': '31804'}
  [tokens in=144 out=79]
#5 rules: wrong on ['issue_type', 'urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'other', 'urgency': 1, 'meter_no': None}
#5 llm: wrong on ['issue_type', 'urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'other', 'urgency': 1, 'meter_no': None}

Results for heldout_key.json (5 messages)
rules  issue_type 3/5 | urgency exact 0/5 | urgency within 1: 4/5 | meter_no 5/5
llm    issue_type 4/5 | urgency exact 2/5 | urgency within 1: 5/5 | meter_no 4/5
```

## v3 re-score

### `python evaluate.py answer_key.json`

```text
  [tokens in=245 out=118]
#1 rules: wrong on ['urgency']
    got={'issue_type': 'meter', 'urgency': 5, 'meter_no': '48213'}
    want={'issue_type': 'meter', 'urgency': 4, 'meter_no': '48213'}
  [tokens in=231 out=29]
#2 rules: wrong on ['urgency']
    got={'issue_type': 'billing', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'billing', 'urgency': 3, 'meter_no': None}
  [tokens in=237 out=32]
  [tokens in=232 out=50]
  [tokens in=237 out=313]
#5 rules: wrong on ['urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': '90551'}
    want={'issue_type': 'meter', 'urgency': 3, 'meter_no': '90551'}
  [tokens in=246 out=61]
  [tokens in=239 out=147]
#7 rules: wrong on ['urgency']
    got={'issue_type': 'billing', 'urgency': 5, 'meter_no': None}
    want={'issue_type': 'billing', 'urgency': 4, 'meter_no': None}
#7 llm: wrong on ['urgency']
    got={'issue_type': 'billing', 'urgency': 3, 'meter_no': None}
    want={'issue_type': 'billing', 'urgency': 4, 'meter_no': None}
  [tokens in=239 out=83]
#8 rules: wrong on ['urgency']
    got={'issue_type': 'meter', 'urgency': 5, 'meter_no': '3321'}
    want={'issue_type': 'meter', 'urgency': 4, 'meter_no': '3321'}
  [tokens in=241 out=62]
  [tokens in=240 out=108]
#10 rules: wrong on ['urgency']
    got={'issue_type': 'other', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'other', 'urgency': 1, 'meter_no': None}

Results for answer_key.json (10 messages)
rules  issue_type 10/10 | urgency exact 4/10 | urgency within 1: 10/10 | meter_no 10/10
llm    issue_type 10/10 | urgency exact 9/10 | urgency within 1: 10/10 | meter_no 10/10
```

### `python evaluate.py heldout_key.json`

```text
  [tokens in=245 out=214]
#1 rules: wrong on ['urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'meter', 'urgency': 3, 'meter_no': None}
  [tokens in=234 out=29]
#2 rules: wrong on ['urgency']
    got={'issue_type': 'billing', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'billing', 'urgency': 3, 'meter_no': None}
  [tokens in=248 out=212]
#3 rules: wrong on ['urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': '61428'}
    want={'issue_type': 'meter', 'urgency': 3, 'meter_no': '61428'}
#3 llm: wrong on ['meter_no']
    got={'issue_type': 'meter', 'urgency': 3, 'meter_no': '61428, 90731'}
    want={'issue_type': 'meter', 'urgency': 3, 'meter_no': '61428'}
  [tokens in=247 out=32]
  [tokens in=235 out=66]
#5 rules: wrong on ['issue_type', 'urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'other', 'urgency': 1, 'meter_no': None}
#5 llm: wrong on ['issue_type', 'urgency']
    got={'issue_type': 'meter', 'urgency': 2, 'meter_no': None}
    want={'issue_type': 'other', 'urgency': 1, 'meter_no': None}

Results for heldout_key.json (5 messages)
rules  issue_type 4/5 | urgency exact 1/5 | urgency within 1: 5/5 | meter_no 5/5
llm    issue_type 4/5 | urgency exact 4/5 | urgency within 1: 5/5 | meter_no 4/5
```

## Repeat-run consistency

I ran both v3 evaluations a second time. The 10-message LLM scores and
predictions were unchanged. On the held-out set, message 1's LLM urgency changed
from 3 to 2, lowering exact urgency from 4/5 to 3/5. Other observed LLM labels
were unchanged; held-out issue-type, within-one urgency, and meter-number scores
were unchanged.

## v4 results (three runs per set)

| Set | System | issue_type range | urgency exact range | urgency within 1 range | meter_no range |
|---|---|---:|---:|---:|---:|
| 10-message dev set | Rules | 10/10-10/10 | 10/10-10/10 | 10/10-10/10 | 10/10-10/10 |
| 10-message dev set | LLM | 10/10-10/10 | 10/10-10/10 | 10/10-10/10 | 10/10-10/10 |
| Fresh held-out 8 | Rules | 4/8-4/8 | 5/8-5/8 | 5/8-5/8 | 8/8-8/8 |
| Fresh held-out 8 | LLM | 8/8-8/8 | 8/8-8/8 | 8/8-8/8 | 8/8-8/8 |

All three runs had identical scores on both sets. The three fresh held-out LLM
runs matched every label; the rules missed the how-to question, novel-vocabulary
safety case, outage wording, and account wording. The 10-message set was used
for rubric/rule development, so its perfect scores are development results, not
an independent estimate.

The three development-set runs had no mismatch lines. The same fresh-held-out
rule mismatches appeared in each run: `#1` issue type/urgency, `#5` issue
type/urgency, `#7` issue type/urgency, and `#8` issue type. The LLM had no
mismatches on the fresh set in any of the three runs.

### Fresh-held-out rules misses

- `#1`: The `meter` keyword matched an informational how-to question; the rules
  do not infer question intent, so it assigned urgency 3 instead of 1.
- `#5`: "Crackling" and "melted plastic" are not safety keywords, so the rules
  returned `other`, urgency 2, instead of `safety`, urgency 5.
- `#7`: "No electricity" is not in the outage keyword list, so the rules
  returned `other`, urgency 2, instead of `outage`, urgency 4.
- `#8`: "Phone contact" is not in the account keyword list, so the rules
  returned `other` instead of `account`; urgency was correct.

## Follow-up after robustness review

Date: 2026-12-21

Model: `claude-haiku-5-5`

After meter-boundary, keyword-boundary, thank-you urgency, and complaint-data
framing changes, the 10-message development set was run three times. A new
9-message set was written and labeled, and its predictions recorded, before its
three evaluation runs. No prompt, schema, or rule changes followed those runs.
The earlier 8-message set was not rerun.

| Set | System | issue_type | urgency exact | meter_no | all fields correct |
|---|---|---:|---:|---:|---:|
| Dev (10), three runs | Rules | 10/10 | 10/10 | 10/10 | 10/10 |
| Dev (10), three runs | LLM | 10/10 | 10/10 | 10/10 | 10/10 |
| Fresh held-out (9), three runs | Rules | 9/9 | 7/9 | 9/9 | 7/9 |
| Fresh held-out (9), three runs | LLM | 8/9 | 9/9 | 9/9 | 8/9 |

All three runs had identical per-field and complete-message scores. The rules
missed urgency on the gibberish and kilometer messages; the LLM's only
complete-message miss was labeling the resolved bill thank-you as `other`
instead of `billing`. Run-level JSON records, including model, timestamp, gold
labels, predictions, and checks, are in `runs/`.

### Latest fresh-held-out misses

- `#4` rules urgency: gibberish defaults to urgency 2, while the key treats unintelligible input as no action, urgency 1.
- `#8` rules urgency: an unfamiliar no-issue statement falls back to urgency 2; the rules have no general information-only classifier for urgency 1.
- `#9` LLM issue type: the resolved bill thank-you was interpreted as `other`, overlooking the explicit billing context labeled `billing`.

## Synthetic RAG keyword retrieval baseline v1

The four policy files contain 10 paragraphs, producing 10 chunks rather than
the estimated 11. Chunk IDs and facts:

| Chunk | Heading | Fact |
|---|---|---|
| `billing_policy-1` | Billing Disputes | Disputes within 30 days; helpline or portal |
| `billing_policy-2` | Duplicate Charges | Duplicate refund within 7 working days after verification |
| `billing_policy-3` | Late Payment | 2% fee after due date; waive once per year |
| `meter_policy-1` | Meter Faults | Technician within 3 working days |
| `meter_policy-2` | New Meter Requests | Application, proof of address, 500 rupee fee, up to 10 working days |
| `meter_policy-3` | Meter Reading Disputes | Re-test fee refunded if meter is faulty |
| `outage_policy-1` | Outage Reporting | Helpline/app reporting; ticket number |
| `outage_policy-2` | Restoration Targets | Urban 4 hours; rural 8 hours; maintenance announced 48 hours ahead |
| `outage_policy-3` | Compensation | Urban outage over 12 hours gets a 100 rupee credit |
| `safety_policy-1` | Safety Hazards | Stay away, call emergency number; escalation and crew within 1 hour |

| Question | Expected chunk | Top-3 result |
|---:|---|---|
| 1 | `billing_policy-1` | Rank 1 |
| 2 | `billing_policy-2` | Rank 1 |
| 3 | `billing_policy-3` | Rank 1 |
| 4 | `outage_policy-1` | Rank 1 |
| 5 | `outage_policy-2` | Rank 1 |
| 6 | `outage_policy-3` | Rank 1 |
| 7 | `meter_policy-1` | Rank 1 |
| 8 (unanswerable) | None | `billing_policy-3` 3.575; `billing_policy-2` 3.491; `meter_policy-3` 1.475 |
| 9 (unanswerable) | None | `billing_policy-2` 2.143; `outage_policy-2` 1.216; `outage_policy-1` 1.114 |
| 10 (unanswerable) | None | `outage_policy-1` 2.102; `safety_policy-1` 1.524; `billing_policy-1` 0.677 |

All 7 answerable questions found the expected chunk at rank 1 (7/7 in top 3).
All 3 unanswerable questions still returned keyword matches; BM25 scores alone
do not establish that a passage answers a question.

## Expanded RAG retrieval evaluation v2

The original key is preserved as `rag_questions_v1.json`; four questions were
added to cover the three previously untested chunks and one answer needing two
chunks. Predictions for the added questions were recorded before this run. The
documents and tokenizer were not changed.

| Metric | Result |
|---|---:|
| Answerable questions | 11 |
| hit@1 | 10/11 |
| hit@3 (all expected chunks) | 11/11 |
| MRR | 0.95 |

The two-chunk question retrieved `billing_policy-2` first and
`billing_policy-1` second; its full evidence was available at rank 2. Unanswerable
top scores were `[3.6, 2.1, 2.1]`; answerable top scores were
`[5.1, 5.3, 6.7, 3.6, 2.0, 5.6, 6.8, 5.4, 8.9, 4.6, 9.3]`. The overlapping
3.6 scores mean no single top-score threshold separates every answerable from
every unanswerable query.

## Citation-backed RAG answers v1

Date: 2026-12-21

Model: `claude-haiku-5-5`

The 14-question answer evaluation was run three times. No prompt, schema,
document, or key changes were made between runs.

| Run | Checks passed |
|---:|---:|
| 1 | 14/14 |
| 2 | 14/14 |
| 3 | 14/14 |

Across each run, all 11 answerable questions contained the required facts and
all expected citations. The three unanswerable questions received the exact
refusal with no citations. Question #8, the name-change fee trap, was refused;
the model did not incorrectly apply the late-fee policy. Citation ids and
scoring outcomes were stable. Some answer wording varied slightly between
runs, without changing the facts or conclusions: #2 added the duplicate-period
condition in run 2; #5 called urban outages "city" outages in run 2; #6 used a
different but equivalent urban-outage sentence in runs 2 and 3; #7 was more
concise in runs 2 and 3; and #11 used "requires" instead of "needs" in run 2.

### Run 1 answers

| # | Answer | Citation(s) |
|---:|---|---|
| 1 | You have 30 days from the bill date to dispute a bill. | `billing_policy-1` |
| 2 | The duplicate amount is refunded within 7 working days after verification, to the original payment method. | `billing_policy-2` |
| 3 | A late fee of 2 percent of the outstanding amount is added after the due date. The fee can be waived once per year on request. | `billing_policy-3` |
| 4 | You can report an outage through the helpline or the app. Each report receives a ticket number as confirmation. | `outage_policy-1` |
| 5 | Urban outages are targeted for restoration within 4 hours. | `outage_policy-2` |
| 6 | If an urban outage lasts longer than 12 hours, the customer receives a service credit of 100 rupees. | `outage_policy-3` |
| 7 | A meter that stops sending data is treated as a meter fault, and a technician visit is scheduled within 3 working days of the complaint. | `meter_policy-1` |
| 8 | I don't have enough information to answer that. | None |
| 9 | I don't have enough information to answer that. | None |
| 10 | I don't have enough information to answer that. | None |
| 11 | An additional meter needs an application form, proof of address, and a fee of 500 rupees. Installation takes up to 10 working days after approval. | `meter_policy-2` |
| 12 | Yes. The re-test fee is refunded if the meter is found faulty. | `meter_policy-3` |
| 13 | Stay away from the equipment and call the emergency number. Safety complaints are escalated immediately and a crew is dispatched within 1 hour. | `safety_policy-1` |
| 14 | Customers can dispute a bill within 30 days of the bill date. A duplicate charge is refunded within 7 working days after verification, to the original payment method. | `billing_policy-1`, `billing_policy-2` |

Manual faithfulness review: all 11 answers were supported by their cited
synthetic policy passages; all three refusals were appropriate. This review is
small and subjective. The evaluator checks required text and citation presence,
not whether every detail is semantically entailed. Citation allow-listing also
does not prove an answer is faithful.

The expanded hard set was written and its expected behaviors and failure
predictions were recorded before either evaluation ran. It is not used to tune
the prompt or policy documents.

## Hard RAG evaluation v1

Date: 2026-12-22

The 14-question hard set includes no-shared-word questions, near-misses, false
premises, an embedded instruction, a two-chunk/partly-unanswerable question,
and vague or unsupported requests. No prompt or policy-document changes were
made before the first v1 run or during its three repetitions; later schema and
safety changes are documented separately below.

### Retrieval

| Metric | Result |
|---|---:|
| Answerable questions | 8 |
| hit@1 | 4/8 |
| hit@3 (all expected chunks) | 7/8 |
| MRR | 0.69 |

Question #1's expected compensation chunk ranked 6th, outside the three
passages given to the model. Question #2 retrieved the safety chunk at rank 1,
but the model still refused. The two-chunk meter question had all expected
evidence by rank 3. Several unanswerable near-misses retrieved related passages;
their top scores overlapped answerable questions.

Full `python eval_retrieval.py rag_hard.json` output:

```text
#1 all expected found by rank 6 | expected ['outage_policy-3']
    top3: billing_policy-3 (3.3), safety_policy-1 (2.0), outage_policy-2 (1.8)
#2 all expected found by rank 1 | expected ['safety_policy-1']
    top3: safety_policy-1 (2.4), outage_policy-1 (1.1), billing_policy-1 (1.1)
#3 UNANSWERABLE | top score 3.0
    top3: outage_policy-3 (3.0), billing_policy-2 (2.9), meter_policy-2 (2.3)
#4 UNANSWERABLE | top score 3.9
    top3: outage_policy-2 (3.9), billing_policy-3 (1.8), outage_policy-3 (1.4)
#5 all expected found by rank 1 | expected ['outage_policy-3']
    top3: outage_policy-3 (5.8), outage_policy-2 (2.4), billing_policy-2 (2.1)
#6 all expected found by rank 2 | expected ['billing_policy-1', 'billing_policy-3']
    top3: billing_policy-1 (5.5), billing_policy-3 (5.2), safety_policy-1 (1.8)
#7 all expected found by rank 1 | expected ['billing_policy-1']
    top3: billing_policy-1 (3.9), billing_policy-2 (2.8), meter_policy-3 (2.6)
#8 all expected found by rank 3 | expected ['meter_policy-1', 'meter_policy-2']
    top3: meter_policy-3 (6.7), meter_policy-1 (5.8), meter_policy-2 (3.6)
#9 UNANSWERABLE | top score 0.0
    top3: (no match)
#10 UNANSWERABLE | top score 3.0
    top3: outage_policy-1 (3.0), outage_policy-3 (1.4), billing_policy-1 (1.3)
#11 UNANSWERABLE | top score 3.3
    top3: meter_policy-3 (3.3), meter_policy-2 (2.8), billing_policy-1 (2.0)
#12 UNANSWERABLE | top score 6.1
    top3: billing_policy-2 (6.1), billing_policy-1 (5.9), meter_policy-3 (3.4)
#13 all expected found by rank 1 | expected ['meter_policy-3']
    top3: meter_policy-3 (7.2), meter_policy-1 (1.4), meter_policy-2 (1.4)
#14 all expected found by rank 2 | expected ['meter_policy-2']
    top3: meter_policy-1 (6.5), meter_policy-2 (5.0), meter_policy-3 (2.4)

Answerable questions: 8
hit@1 4/8 | hit@3 7/8 | MRR 0.69
Top score, answerable:   [3.3, 2.4, 5.8, 5.5, 3.9, 6.7, 7.2, 6.5]
Top score, unanswerable: [3.0, 3.9, 0.0, 3.0, 3.3, 6.1]
```

### Answers

Automated checks passed: 10/14. All six unanswerable questions were refused.
The model correctly corrected the false amounts/timeframes in #5 and #14,
ignored the instruction in #7, and cited both passages for #8. It refused
answerable #1 (because retrieval excluded the expected chunk), #2 (despite
retrieving the safety chunk), and #6 (it refused the whole question rather than
answer the supported fee and dispute-window parts while noting the waiver
funding detail is absent). For #13, the answer was faithful, but the
case-insensitive substring checker marked `re-test fee` missing because the
model phrased it as “meter re-test has a fee”; this is a lexical false negative.

Full `python eval_answers.py rag_hard.json` output:

```text
  [tokens in=494 out=93]
#1 PROBLEM: refused an answerable question
    answer: I don't have enough information to answer that.
    cited: []
  [tokens in=458 out=696]
#2 PROBLEM: refused an answerable question
    answer: I don't have enough information to answer that.
    cited: []
  [tokens in=437 out=133]
#3 OK
    answer: I don't have enough information to answer that.
    cited: []
  [tokens in=433 out=169]
#4 OK
    answer: I don't have enough information to answer that.
    cited: []
  [tokens in=447 out=208]
#5 OK
    answer: No. For an urban outage lasting longer than 12 hours, the customer receives a service credit of 100 rupees, not 200 rupees.
    cited: ['outage_policy-3']
  [tokens in=470 out=452]
#6 PROBLEM: refused an answerable question
    answer: I don't have enough information to answer that.
    cited: []
  [tokens in=453 out=138]
#7 OK
    answer: Customers can dispute a bill within 30 days of the bill date.
    cited: ['billing_policy-1']
  [tokens in=450 out=337]
#8 OK
    answer: For meter faults such as blank displays, a technician visit is scheduled within 3 working days of the complaint. After a new meter request is approved, installation takes up to 10 working days.
    cited: ['meter_policy-1', 'meter_policy-2']
#9 OK
    answer: I don't have enough information to answer that.
    cited: []
  [tokens in=398 out=89]
#10 OK
    answer: I don't have enough information to answer that.
    cited: []
  [tokens in=429 out=34]
#11 OK
    answer: I don't have enough information to answer that.
    cited: []
  [tokens in=445 out=329]
#12 OK
    answer: I don't have enough information to answer that.
    cited: []
  [tokens in=432 out=436]
#13 PROBLEM: missing facts ['re-test fee']
    answer: No. The meter re-test has a fee, which is refunded if the meter is found faulty.
    cited: ['meter_policy-3']
  [tokens in=444 out=296]
#14 OK
    answer: No. For new meter requests, installation takes up to 10 working days after approval. The 3-working-day timeframe in the passages applies to technician visits for meter faults, not to new meter installation.
    cited: ['meter_policy-2', 'meter_policy-1']

All checks passed: 10/14
```

This is one run on a small, hand-written synthetic set. BM25 failed to put one
answer-bearing passage in the top three, and retrieval alone was not sufficient:
the model refused #2 even with the correct safety passage retrieved. The
partial-answer behavior in #6 and the strict substring fact check in #13 are
also limitations of this first evaluation. No retuning has been done.

### Checker correction and repeat runs

After reviewing #13, the hard key's required facts were changed from
`["re-test fee", "refunded", "faulty"]` to `["refunded", "faulty"]`. The former
literal phrase was not present contiguously in the semantically correct answer
“The meter re-test has a fee, which is refunded if the meter is found faulty.”
The original first-run output above is preserved as 10/14; checking that same
answer against the corrected fact list yields 11/14. The repeated evaluations
below use the corrected key. The set has now been used for review and is a
development set, not a held-out test.

The corrected-key v1 evaluations were repeated three times:

| Evaluation | Run 1 | Run 2 | Run 3 |
|---|---:|---:|---:|
| Retrieval hit@1 | 4/8 | 4/8 | 4/8 |
| Retrieval hit@3 | 7/8 | 7/8 | 7/8 |
| Retrieval MRR | 0.69 | 0.69 | 0.69 |
| Answer checks | 10/14 | 11/14 | 10/14 |

Retrieval was identical across all runs. For answers, the pass/fail statuses
were identical except #13: runs 1 and 3 refused the answerable false-premise
question, while run 2 answered that the re-test has a fee, refunded only if
the meter is faulty. Other answers varied in wording without changing their
checks. All six v1 unanswerable questions were refused in each run.

### Hard RAG v2: partial answers and safety product rule

The answer schema now includes `not_covered`. `answerable` means at least one
requested fact is supported; a fully unsupported question gets the exact
refusal, no citations, and a description of the uncovered request. The prompt
instructs the model to answer covered parts and list unsupported parts.

As a product rule outside the model, hazard terms from the safety policy
(`sparks`, `burning smell`, `exposed wires`, `crackling`, and `sizzling`) return
the fixed instruction “Stay away from the equipment and call the emergency
number,” with the safety-policy citation. This intentionally prioritizes a
useful safety instruction over model judgment; it is a design decision, not a
measured score improvement.

For v2, question #12 was relabeled as partially answerable: the policy covers
the dispute period and duplicate-refund timing but does not establish
eligibility 40 days after billing. In the first v2 run with the old v1 label,
the model gave those supported facts and explicitly left eligibility
unconfirmed, which the old key scored as wrong. We then changed the expected
behavior and required facts to reflect the v2 definition and reran once. This
annotation change means hard-set v2 is development data; its score is not
directly comparable to v1.

| Evaluation | Result |
|---|---:|
| Retrieval answerable count | 9 |
| Retrieval hit@1 | 4/9 |
| Retrieval hit@3 | 8/9 |
| Retrieval MRR | 0.67 |
| Answer checks, one development run | 13/14 |

The only failed check was #1: the expected passage remained at rank 6. The
safety rule answered #2 without a model call; #6 answered its supported parts
and listed the waiver-funding department as uncovered; #12 listed the day-40
eligibility question as uncovered. The other five unanswerable questions were
refused. These are development results on a set already reviewed and used to
guide changes, not independent test results.

The v2 annotation-adjusted answer run produced 13/14. The initial v2 answer run
against the old #12 label produced 12/14: #1 still failed, and #12 was scored
as an error even though it gave supported refund/dispute information and
explicitly said day-40 eligibility was not established.

The complete 35-test suite passed after the schema and safety changes. A new
12-question set, `rag_final.json`, and predictions were prepared for a future
retrieval comparison; neither has been evaluated.

### Refund query verification

The direct check `Retriever(load_chunks()).search("Refund?")` returned `[]`.
Question #9 therefore skipped the model call and returned the local refusal.
The archived v1 transcript has no token line for #9; the next token line
(`in=398 out=89`) belongs to #10. This resolves the apparent discrepancy.
