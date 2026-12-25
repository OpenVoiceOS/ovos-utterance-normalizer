# AGENTS.md

`ovos-utterance-normalizer` is an OpenVoiceOS utterance transformer plugin. It turns each utterance into up to three candidates before intent matching.

## Map

| Path | Content |
|---|---|
| `ovos_utterance_normalizer/__init__.py` | `UtteranceNormalizerPlugin`: `transform`, `get_normalizer`, the plugin keys |
| `ovos_utterance_normalizer/normalizer.py` | `NUMBER_LANGUAGES`, `Normalizer` and the class of each language |
| `ovos_utterance_normalizer/hungarian.py` | Digits with a Hungarian case suffix |
| `ovos_utterance_normalizer/tokenization.py` | Word tokenizers |
| `ovos_utterance_normalizer/res/<lang>/normalize.json` | Settings and word tables of a language |
| `ovos_utterance_normalizer/version.py` | Version. The release workflows write it: do not edit it |
| `test/unittests/test_numbers.py` | Number reading and candidate tests |
| `docs/` | User pages, and `check_examples.py`, which compares them with the source |

## Setup and tests

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e . pytest ruff
.venv/bin/pytest test/unittests -v
.venv/bin/ruff check . --exclude _gh_automations
python3 docs/check_examples.py
```

- `.github/workflows/build-tests.yml` builds the package, installs it and runs `pytest test/unittests` on each Python version that it lists.
- `.github/workflows/lint.yml` runs `ruff check` with the `ruff` release that the shared workflow of `OpenVoiceOS/gh-automations` pins.
- `.github/workflows/opm-check.yml` checks the `opm.transformer.text` entry point.
- `license_check.yml`, `pip_audit.yml` and `repo-health.yml` check dependency licenses, vulnerabilities and required files.

## Rules

- A language enters `NUMBER_LANGUAGES` only when a value check over every shipped skill locale finds no new wrong digit.
- The tests assert that `az`, `fr`, `it` and `da` keep their number words.
- A new language class needs a branch in `get_normalizer` and a file in `res/`.
- A row of a table marked `check: examples`, and a `normalize` or `transform` output in a Python block, must be an assertion of the unit tests. `docs/check_examples.py` fails otherwise. It does not check an example inside a sentence.
- A change of a key, a default, a language or a table needs the same change in `docs/` and `README.md`.
- Pull requests target `dev`. A merge to `dev` publishes an alpha release (`release_workflow.yml`), unless it changes only documentation. For this rule, a `.py` file in `docs/` is not documentation.
