# Numbers
<!-- agent-hint
covers: which number words become digits, the languages, the Hungarian case suffixes
source: ovos_utterance_normalizer/normalizer.py, ovos_utterance_normalizer/hungarian.py, test/unittests/test_numbers.py
generated: no
verify: python3 docs/check_examples.py
see: languages.md
-->

This page shows which number words the normalized candidate writes as digits.

## Examples

Each row is the output of `normalize` for the language of the row. The unit tests assert each row.

<!-- check: examples -->
| Language | Input | Output |
|---|---|---|
| pt-PT | vinte e cinco por cento | 25 por cento |
| pt-PT | quero uma pizza | quero uma pizza |
| pt-PT | o primeiro filme | o primeiro filme |
| pt-PT | custa 1.000 euros | custa 1.000 euros |
| pt-PT | sete e meia | sete meia |
| fr-FR | mets le volume à cinquante pour cent | mets le volume à cinquante pour cent |
| de-DE | stelle einen timer für fünf minuten | stelle einen timer für 5 minuten |
| da-DK | tusind tak | tusind tak |
| ca-ES | vint-i-cinc | 25 |
| ca-ES | un nou enregistrament | un nou enregistrament |
| cs-CZ | nastav časovač na dvacet pět minut | nastav časovač na 25 minut |
| cs-CZ | nastav časovač jednou | nastav časovač jednou |
| en-US | one hundred and two | 102 |
| en-US | half past seven | half past 7 |
| en-US | set a timer for two and a half hours | set a timer for two and a half hours |
| en-US | set a timer for 05 minutes | set a timer for 05 minutes |
| es-ES | tengo treinta y dos años | tengo 32 años |
| fi-FI | laita ajastin kymmeneksi minuutiksi | laita ajastin 10 minuutiksi |
| uk-UA | постав таймер на двадцять п’ять хвилин | постав таймер на 25 хвилин |

The row `sete meia` has no "e" because the Portuguese settings remove stopwords.

## The rule

`numbers_to_digits` calls `numtag.tag_numbers(utterance, lang)` with the full language tag. It writes the value in place of the words only when all of these are true:

- The first subtag of the language tag is in `NUMBER_LANGUAGES`.
- The number is a cardinal. Ordinals, fractions and decimals keep their words.
- The number is not written only in digits. `1.000` and `05` stay as written. A number that mixes digits and words can change: in `pt-PT`, `2 milhões` becomes `2000000`. [Hungarian](#hungarian-case-suffixes) keeps such a number as written.
- numtag does not mark it as an article or as a word with another meaning.

If numtag raises `ValueError` for a language, the text stays unchanged.

numtag decides which words are numbers and what their values are. The package asks for `numtag>=0.12.2a1`, and another numtag release can read a sentence differently.

## Languages

<!-- check: number-languages -->
an, ar, bg, ca, cs, de, en, es, et, fi, gl, he, hr, hu, id, nb, pt, ro, ru, sk, sl, tr, uk

The set holds `nb` for Norwegian Bokmål and not `no`. A language enters the set when a value check over every shipped skill locale finds no new wrong digit.

## Idioms

The plugin has no rule for idioms. numtag decides if a number word in an idiom is a number. Some idioms keep their words. Others get a digit:

<!-- check: examples -->
| Language | Input | Output |
|---|---|---|
| es-ES | mil gracias | 1000 gracias |
| es-ES | desde cero | desde 0 |

## Hungarian case suffixes

Hungarian writes a suffix after a digit with a hyphen (Magyar Tudományos Akadémia 2015, AkH 12, section 265 d). The assimilated form of a suffix stays (AkH 12, section 82 f). numtag reads a numeral together with its suffix, so the plugin separates the two and keeps the suffix of the word.

<!-- check: examples -->
| Language | Input | Output |
|---|---|---|
| hu-HU | ébressz fel tízkor | ébressz fel 10-kor |
| hu-HU | hattal | 6-tal |
| hu-HU | hárommal | 3-mal |
| hu-HU | öttől | 5-től |
| hu-HU | kettőre állítsd be | 2-re állítsd be |
| hu-HU | állíts be öt percet | állíts be 5 percet |
| hu-HU | a gyógyszer nem hat | a gyógyszer nem hat |
| hu-HU | szólj hármat | szólj hármat |
| hu-HU | szólj háromszor | szólj háromszor |
| hu-HU | szólj egykor | szólj egykor |

A numeral with a suffix changes only when the suffix is in this list:

<!-- check: suffixes -->
`ban`, `ba`, `be`, `ben`, `cal`, `cel`, `dal`, `del`, `ért`, `hez`, `hoz`, `höz`, `ig`, `kor`, `mal`, `mel`, `nal`, `nel`, `ra`, `ral`, `re`, `rel`, `ról`, `ről`, `tal`, `tel`, `től`, `tól`, `val`, `vel`, `zal`, `zel`

In Hungarian, a number that mixes digits and words stays as written.

## References

- Magyar Tudományos Akadémia (2015). A magyar helyesírás szabályai, 12th edition (AkH 12). <https://helyesiras.mta.hu/helyesiras/default/akh12>

---
[← Prev](candidates.md) · [Home](index.md) · [Next →](languages.md)
