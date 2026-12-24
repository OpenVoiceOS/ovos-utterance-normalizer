# The normalized candidate
<!-- agent-hint
covers: the steps of normalize, the settings of each language, the tokenizers, use from Python
source: ovos_utterance_normalizer/normalizer.py, ovos_utterance_normalizer/tokenization.py, ovos_utterance_normalizer/res
generated: no
verify: python3 docs/check_examples.py
see: numbers.md, contractions.md
-->

This page shows how `Normalizer.normalize` makes the third candidate.

## Use from Python

The normalizer classes work without `transform`:

```python
from ovos_utterance_normalizer import UtteranceNormalizerPlugin

UtteranceNormalizerPlugin.get_normalizer("pt-PT").normalize("vinte e cinco por cento")  # "25 por cento"
UtteranceNormalizerPlugin.get_normalizer("ca-ES").normalize("posa el volum al quinze per cent")  # "posa el volum 15 per cent"
UtteranceNormalizerPlugin.get_normalizer("hu-HU").normalize("Egytől egyig mind ott voltak.")  # "Egytől egyig mind ott voltak ."
```

In the Catalan example, the stopword step removes "al". In the Hungarian example, the tokenizer puts a space before the period.

## Steps

`normalize` does these steps in this order. A step with a setting runs only when the setting is true.

<!-- check: steps -->
| Step | Setting | Default | Effect |
|---|---|---|---|
| 1 | `lowercase` | `false` | Writes the text in lowercase |
| 2 | `numbers_to_digits` | `true` | Writes [number words as digits](numbers.md) |
| 3 | `expand_contractions` | `true` | Replaces each word of the `contractions` table |
| 4 | always | | Replaces each word of the `word_replacements` table |
| 5 | `remove_symbols` | `false` | Removes each character of the `symbols` list |
| 6 | `remove_accents` | `false` | Replaces each letter of the `accents` table with its plain letter |
| 7 | `remove_articles` | `false` | Removes each word of the `articles` list |
| 8 | `remove_stopwords` | `false` | Removes each word of the `stopwords` list, and a hyphen that stays at the end |
| 9 | always | | Leaves one space between words |

The default `symbols` list holds these characters:

<!-- check: symbols -->
```text
; _ ! ? < > | ( ) = [ ] { } » « * ~ ^ ` "
```

The comma, the period, the colon, the hyphen and the apostrophe are not in the list.

## Settings of each language

These values come from the files in `ovos_utterance_normalizer/res`.

<!-- check: settings -->
| File | `expand_contractions` | `remove_symbols` | `remove_stopwords` | Contractions | Word replacements | Stopwords | Articles |
|---|---|---|---|---|---|---|---|
| `az` | `true` | `true` | `false` | 0 | 1 | 0 | 0 |
| `ca` | `false` | `true` | `true` | 0 | 0 | 24 | 6 |
| `cs` | `true` | `true` | `false` | 0 | 0 | 0 | 0 |
| `de` | `true` | `true` | `false` | 15 | 45 | 0 | 6 |
| `en` | `true` | `true` | `false` | 166 | 0 | 0 | 3 |
| `pt` | `false` | `true` | `true` | 0 | 0 | 23 | 4 |
| `ru` | `true` | `true` | `false` | 0 | 0 | 0 | 0 |
| `uk` | `true` | `true` | `false` | 0 | 0 | 0 | 0 |

In each of these files, `numbers_to_digits` is true. `lowercase`, `remove_accents` and `remove_articles` are false, so the plugin does not use the article lists.

The German word replacements write unit symbols as words, for example `kg` as `kilogramm`. The Portuguese stopword list holds "de", "e", "para" and "que". The Catalan list holds "de", "i", "al" and "que".

## Tokenizers

The steps that replace or remove words split the text into words and join them with one space.

- The Portuguese class splits at spaces and at a hyphen between ASCII letters, so `amo-te` becomes `amo - te`.
- The Catalan class splits at spaces and keeps hyphenated words whole.
- Both classes also put a space before a `%` after a digit, and after a `#` before a number.
- The other classes use the word tokenizer of `quebra-frases`.

The German class also splits a hyphenated word into two words in the symbol removal step.

## Custom settings

A `config` argument to a normalizer class replaces the whole settings dictionary of the class. A key that the argument does not give takes the default of the steps table. The plugin does not pass `config`, so `mycroft.conf` cannot change these settings.

---
[← Prev](languages.md) · [Home](index.md) · [Next →](contractions.md)
