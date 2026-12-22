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

The separate five-question synonym set, `rag_hard.json`, was not evaluated or
used for tuning.
