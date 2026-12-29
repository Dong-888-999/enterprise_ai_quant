#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ ! -s data/processed/ff3_monthly.csv ]]; then
    python scripts/download_ff3.py
fi
python scripts/prepare_history.py
python scripts/prepare_ch3.py
for region in us china; do
    if [[ "$region" == china ]]; then
        python scripts/merge_ff3_panel.py --china --jieba dict_score
        python scripts/run_ff3_regressions.py --china
    else
        python scripts/merge_ff3_panel.py --jieba dict_score
        python scripts/run_ff3_regressions.py
    fi
done
python scripts/compare_factor_sets.py
python scripts/robustness_checks.py
python scripts/make_figures.py
