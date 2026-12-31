# anti-bad-mm-research

Research and competition code for the Anti-BAD-MM Challenge (IJCNN 2027), on removing
backdoors from multimodal models.

Working paper title: *The Limits of Checkpoint-Only Backdoor Purification in Multimodal
Models: A Multi-Checkpoint Study*

**Question.** Given three independently compromised checkpoints of one task, can their
parameter relationships remove backdoors without clean reference weights or labelled
training data? When does this succeed or fail?

No method here is assumed to work. Claims require evidence
(see `docs/paper/claims_and_evidence.md`).

## Layout
| Path | Contents |
| --- | --- |
| `src/antibadmm/` | Reusable code |
| `scripts/` | Command-line entry points |
| `configs/` | Our settings and the starter-kit pin |
| `docs/` | Research record, rules, decisions, experiment logs |
| `tests/` | pytest suite |
| `external/` | Official starter kit (fetched, not committed) |
| `artifacts/` | Generated outputs (not committed) |

## Setup
Python 3.10 to 3.12 (the starter kit's range).

    python3 -m venv .venv
    source .venv/bin/activate           # Colab/Kaggle: skip the venv
    pip install -r requirements-dev.txt
    python scripts/fetch_starter_kit.py
    pytest

GPU work also needs `pip install -r external/anti-bad-mm-challenge/requirements.txt`.
