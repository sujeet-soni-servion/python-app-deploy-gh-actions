# CI implementation notes

## Workflow: `.github/workflows/ci.yml`

**Triggers:** push to `main`, pull requests targeting `main`, and manual runs.

| Job | What it does | Fails when |
| --- | --- | --- |
| `Lint` | `ruff check` and `ruff format --check` | Any lint or formatting issue |
| `Test` | Pytest on Python 3.11, 3.12, 3.13 with coverage | A test fails or coverage is below 80% |
| `Dependency vulnerability check` | `pip-audit` on both requirements files | A known vulnerability is found |
| `CI success` | Aggregates the three jobs above | Any of them did not succeed |

**Design choices**

- `permissions: contents: read` gives the job token read access only.
- `concurrency` cancels superseded runs on the same branch or pull request.
- Tool versions are pinned in `requirements-dev.txt` for repeatable runs.
- Test, coverage and audit reports are uploaded as run artifacts, also on failure.
- Audit results are written to the run summary page.
- This repository uses SHA-256 object IDs, so `actions/checkout` must be v6.0.3 or later (`@v7` here).
- Actions are pinned to major version tags. Pin to commit SHAs if your policy requires it.

## Local verification (2026-12-25, Windows, Python 3.12.10)

These are local results, **not** a GitHub Actions run.

| Check | Result |
| --- | --- |
| `ruff check .` | All checks passed |
| `ruff format --check .` | 15 files already formatted |
| `pytest` with coverage | 6 passed, 89% coverage |
| `pip-audit` | No known vulnerabilities found |
| `actionlint` on `ci.yml` | No errors |

Python 3.11 and 3.13 and the Ubuntu runner have not been tested.

## Evidence still to collect from GitHub

| Evidence | Status | Where to capture it |
| --- | --- | --- |
| Green run | Pending | Actions tab, the CI run with all jobs passed |
| Pull request validation | Pending | The pull request's Checks section |
| Dependency check results | Local only | Run summary and `dependency-audit-report` artifact |

### Steps

1. Commit the changes on `main` and push, which starts a CI run.
2. For pull request evidence, open a pull request into `main` from any other branch.
3. Screenshot the green run, the pull request checks and the run summary. Record the links:
   - Green run URL:
   - Pull request URL:
4. Optional: in branch protection for `main`, require the `CI success` check.

## Using this with an existing project

Copy `ci.yml`, then replace `--cov=app` with your package name, list your runtime
dependencies in `requirements.txt`, and adjust the Python versions and coverage threshold.
