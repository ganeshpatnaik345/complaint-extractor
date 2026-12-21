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
