# Languages
<!-- agent-hint
covers: what each language tag selects: number reading, normalizer class, settings file
source: ovos_utterance_normalizer/normalizer.py, ovos_utterance_normalizer/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: numbers.md, normalized-utterance.md
-->

This page shows what the plugin does for each language tag. Each language gets the encoding repair and the punctuation removal.

## Support table

"Digits" says if number words become digits. A class other than `Normalizer` has its own settings file, `res/<language>/normalize.json`.

<!-- check: languages -->
| Tag | Digits | Class |
|---|---|---|
| pt-PT | yes | `PortugueseNormalizer` |
| pt-BR | yes | `PortugueseNormalizer` |
| es-CO | yes | `Normalizer` |
| fr-FR | no | `Normalizer` |
| it-IT | no | `Normalizer` |
| de-DE | yes | `GermanNormalizer` |
| nl-NL | no | `Normalizer` |
| da-DK | no | `Normalizer` |
| kab | no | `Normalizer` |
| hi-IN | no | `Normalizer` |
| bn-IN | no | `Normalizer` |
| mwr | no | `Normalizer` |
| an | yes | `Normalizer` |
| ar | yes | `Normalizer` |
| az | no | `AzerbaijaniNormalizer` |
| bg | yes | `Normalizer` |
| ca | yes | `CatalanNormalizer` |
| cs | yes | `CzechNormalizer` |
| en | yes | `EnglishNormalizer` |
| et | yes | `Normalizer` |
| fi | yes | `Normalizer` |
| gl | yes | `Normalizer` |
| he | yes | `Normalizer` |
| hr | yes | `Normalizer` |
| hu | yes | `Normalizer` |
| id | yes | `Normalizer` |
| nb | yes | `Normalizer` |
| ro | yes | `Normalizer` |
| ru | yes | `RussianNormalizer` |
| sk | yes | `Normalizer` |
| sl | yes | `Normalizer` |
| tr | yes | `Normalizer` |
| uk | yes | `UkrainianNormalizer` |

A row applies to each tag with the same language subtag. A language that is not in the table keeps its number words. It uses `Normalizer`, unless its tag starts with the two-letter code of a class. For example, `csb` starts with `cs`, so it uses `CzechNormalizer`.

## How the tag selects

The class depends on the start of the tag. The match is case-sensitive, so write the language subtag in lowercase. Each class gives the full tag to numtag, so `pt-BR` and `pt-PT` reach numtag as different tags.

The package also holds settings files for `es`, `fr`, `it`, `nl`, `no`, `sl` and `sv`. No class reads them. These languages use `Normalizer` and its [defaults](normalized-utterance.md).

---
[← Prev](numbers.md) · [Home](index.md) · [Next →](normalized-utterance.md)
