# Contractions
<!-- agent-hint
covers: the contraction tables and where the plugin uses them
source: ovos_utterance_normalizer/normalizer.py, ovos_utterance_normalizer/res/en/normalize.json, ovos_utterance_normalizer/res/de/normalize.json
generated: no
verify: python3 docs/check_examples.py
see: candidates.md
-->

This page shows which contractions the plugin expands.

`expand_contractions` splits the text into words. It replaces each word that is a key of the `contractions` table. Then it joins the words with spaces.

## Tables

Only English and German have entries.

<!-- check: contraction-counts -->
| Language | Entries |
|---|---|
| de | 15 |
| en | 166 |

Some entries of each table:

<!-- check: contractions -->
| Language | Word | Expansion |
|---|---|---|
| de | `zum` | `zu dem` |
| de | `beim` | `bei dem` |
| de | `ins` | `in das` |
| de | `am` | `an dem` |
| en | `can't` | `can not` |
| en | `it's` | `it is` |
| en | `won't` | `will not` |
| en | `gonna` | `going to` |
| en | `I'm` | `I am` |

The full tables are in [`res/en/normalize.json`](../ovos_utterance_normalizer/res/en/normalize.json) and [`res/de/normalize.json`](../ovos_utterance_normalizer/res/de/normalize.json).

A key matches only a word in the same case. The plugin does not lowercase the text first, so `I'm` matches and `i'm` does not.

## Where the plugin expands

The first candidate of each utterance uses `expand_contractions`. The [normalized candidate](normalized-utterance.md) uses it only when the `expand_contractions` setting is true. That setting is false for Portuguese and Catalan.

---
[← Prev](normalized-utterance.md) · [Home](index.md)
