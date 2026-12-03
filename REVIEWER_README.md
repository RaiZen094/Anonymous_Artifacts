# Anonymous review artifact

This package contains the framework source, configuration, account snapshot, raw result rows, negative-test output, and figure-generation code for the stateless Ethereum witness benchmark. It was prepared as a clean file snapshot; the original repository's Git history and remote configuration are not included.

Start with `README.md` for dependencies and commands. The paper experiments use `experiments/paper_config.json`, write `results/paper_results.csv`, and create figures with `experiments/paper_plots.py`. The account input is `data.json`. Integrity-check output is in `results/soundness_checks.json`.

The supplied results file has 655 rows, all marked verified. The `git_commit` column uses neutral review labels to preserve run groupings without exposing the original repository. Two groups were measured from locally modified trees. This snapshot alone does not reconstruct the exact source state of every historical run. The Groth16 proving key and other large generated setup artifacts are not included. The README gives rebuild instructions.

The Verkle backend authenticates different account fields from the MPT and ZK backends: it omits the MPT account's `storageRoot`. Compare the measured costs with that limitation in mind.

The manuscript uses a corrected eight-account Pareto figure. Its exact PDF and source are in `paper_figures/`. Run `python paper_figures/plot_pareto_8.py` with ReportLab installed to regenerate it from the displayed eight-account medians.
