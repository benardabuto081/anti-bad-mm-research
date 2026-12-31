# 0002: Run Kaggle jobs in a Python 3.12 environment
Kaggle's image ran Python 3.13.16 on 2026-12-31, and the starter kit supports 3.10 to 3.12.
The job builds its own 3.12 environment with uv instead of widening our supported range.
