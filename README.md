<p align="left" >
<a href='https://carbonplan.org'>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://carbonplan-assets.s3.amazonaws.com/monogram/light-small.png">
  <img alt="CarbonPlan monogram." height="48" src="https://carbonplan-assets.s3.amazonaws.com/monogram/dark-small.png">
</picture>
</a>
</p>

# cdr-preprint-rate-analysis

Analysis of preprint publication rates in carbon dioxide removal (CDR) research, plus a survey of CDR preprint authors. Companion data for this repository can be found on Zenodo, DOI: [10.5281/zenodo.21465069](https://doi.org/).

[![CI](https://github.com/carbonplan/cdr-preprint-rate-analysis/actions/workflows/ci.yml/badge.svg)](https://github.com/carbonplan/cdr-preprint-rate-analysis/actions/workflows/ci.yml)
[![lint](https://github.com/carbonplan/cdr-preprint-rate-analysis/actions/workflows/lint.yml/badge.svg)](https://github.com/carbonplan/cdr-preprint-rate-analysis/actions/workflows/lint.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

## Contents

| Path | Description |
| --- | --- |
| `notebooks/process-litmap.ipynb` | Processes the literature map dataset into the tidy form used by the plotting notebook. |
| `notebooks/preprint-rate-plot.ipynb` | Computes and plots CDR preprint rates over time. Consumes the output of `process-litmap`. |
| `notebooks/survey-quickplot.ipynb` | Summary plots of the CDR author survey responses. |
| `src/cdr_preprint_rate_analysis/survey.py` | Column shortnames, valid-response dictionaries, and reshaping helpers the survey notebook uses to normalize free-form answers. |

Notebook outputs are committed so the figures render on GitHub.

Shared analysis code lives in the installable `cdr_preprint_rate_analysis` package under `src/`, so notebooks import it the same way regardless of which directory Jupyter was launched from:

```python
from cdr_preprint_rate_analysis import survey as vr
```

## Getting started

This project uses [uv](https://docs.astral.sh/uv/) for environment and dependency management.

```bash
git clone https://github.com/carbonplan/cdr-preprint-rate-analysis
cd cdr-preprint-rate-analysis
uv sync
uv run jupyter lab
```

`uv sync` creates `.venv` from the committed `uv.lock`, so everyone gets the same resolved dependencies, and installs `cdr_preprint_rate_analysis` in editable mode — edits to `src/` are picked up without reinstalling. To add a dependency, use `uv add <package>` and commit the updated `pyproject.toml` and `uv.lock`.

## Development

Linting and formatting are handled entirely by [ruff](https://docs.astral.sh/ruff/), driven by [prek](https://github.com/j178/prek) — a fast drop-in reimplementation of `pre-commit` in Rust. It reads the same `.pre-commit-config.yaml`, so plain `pre-commit` still works if you prefer it.

```bash
uv sync                        # dev group installs ruff + prek
uv run prek install            # install the git hook (runs on every commit)
uv run prek run --all-files    # run every hook manually
```


CI runs the same hooks in the `lint` workflow, and resolves the environment against Python 3.12, 3.13, and 3.14 in the `CI` workflow.

## license

All the code in this repository is [MIT](https://choosealicense.com/licenses/mit/)-licensed.

## about us

CarbonPlan is a nonprofit organization that uses data and science for climate action. We aim to improve the transparency and scientific integrity of climate solutions with open data and tools. Find out more at [carbonplan.org](https://carbonplan.org/) or get in touch by [opening an issue](https://github.com/carbonplan/cdr-preprint-rate-analysis/issues/new) or [sending us an email](mailto:hello@carbonplan.org).
