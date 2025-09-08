Welcome to the ufs-wm-metrics wiki!
This page hosts visual summaries of core-hour and memory usage metrics for each application tested in the UFS regression suite. Plots are generated automatically from parsed regression logs and updated every 3 days via GitHub Actions.

🔍 What You'll Find Here
* Per-app performance trends across recent commits

* Core-hour and memory usage visualized for quick comparison

* Chronological hash progression (left to right) for intuitive tracking

* Automated updates ensure metrics stay current with develop branch

🛠 How It Works
* Metrics are extracted from logs using dump_all_apps_core_mem.py, which:

* Sanitizes malformed entries (e.g., missing quotes, oversized memory values)

* Parses core-hour and memory usage per test

* Generates PNG plots stored in results/by_app/ and mirrored here

## 📁 Regression Metrics by App

Plots are organized by metric type:

- [Walltime Plots](https://github.com/jkbk2004/ufs-wm-metrics/wiki/regression_metrics/by_app/walltime)
- [Memory Usage Plots](https://github.com/jkbk2004/ufs-wm-metrics/wiki/regression_metrics/by_app/memsize)

Each folder contains PNGs for individual apps, updated automatically.
