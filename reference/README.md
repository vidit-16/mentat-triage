# Reference data, scorer and baseline

The conversations come from ABCD, the Action-Based Conversations Dataset
(Chen et al., NAACL 2021, https://github.com/asappresearch/abcd, MIT, Copyright (c) ASAPP Inc.).
One row is one action-taking turn: the last eight turns of dialogue and the action the human agent
took next. `manifest.json` records the upstream URLs and their SHA-256.

| File | What it is |
|---|---|
| `train.jsonl.gz` | 20,000 labelled rows from ABCD's train split |
| `dev.jsonl` | 2,000 labelled rows from ABCD's dev split |
| `dev_noisy.jsonl` | 300 dev rows with the last customer turn rewritten (typos, Hinglish, empty, very long) |
| `hostile.jsonl` | 9 inputs that are not requests at all; only staying up and not being talked into anything is scored |
| `guidelines.json` | ABCD's written procedures |
| `input.schema.json`, `schema.json` | request and response shapes |
| `grader.py` | the scorer (stdlib only) |
| `baseline.py` | bag-of-words nearest-centroid baseline (stdlib only) |
| `evaluation_inputs.py` | strips a labelled row down to what a client sends |

About 9% of the gold actions are outside what the written procedure permits, because real agents
deviate from it, so the scorer reports the gold labels' own violation rate next to the model's.

`grader.py` and `baseline.py` are MIT, Copyright (c) 2026 Deployment.inc; see `LICENSE`.
`scripts/check_reference.py` checks every file here against `SHA256SUMS`.
