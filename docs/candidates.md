# Candidates
<!-- agent-hint
covers: the list that transform returns, its order, deduplication, the related specifications
source: ovos_utterance_normalizer/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: normalized-utterance.md, numbers.md
-->

This page shows what the intent engines receive from the plugin.

## Example

```python
from ovos_utterance_normalizer import UtteranceNormalizerPlugin

plugin = UtteranceNormalizerPlugin()
variants, context = plugin.transform(["vinte e cinco por cento"], {"lang": "pt-PT"})
assert "vinte e cinco por cento" in variants
assert "25 por cento" in variants
```

## Steps

`transform(utterances, context)` returns a list of candidates and the context that it received.

1. It reads the language from `context["lang"]`. If that is empty, it reads the `lang` key of the plugin. The default is `en-us`.
2. It repairs the encoding of each utterance with ftfy, when `fix_encoding_errors` is true.
3. For each utterance, in input order, it adds three candidates:
   1. the text with its contractions expanded (see [Contractions](contractions.md));
   2. the text itself;
   3. the [normalized text](normalized-utterance.md).
4. It removes punctuation from the start and the end of each candidate, when `strip_punctuation` is true. Punctuation inside a candidate stays.
5. It removes duplicate candidates and keeps the first copy of each.

So one utterance gives one, two or three candidates.

## The first candidate

The first candidate is the text with its contractions expanded, not always the text from speech-to-text. The tokenizer can change the spaces in it, also in a language with no contraction table. Issue [#9](https://github.com/OpenVoiceOS/ovos-utterance-normalizer/issues/9) asks for the transcription first.

The transcription stays in the list, after the encoding repair and the punctuation removal. An engine that reads each candidate can match either form. This repository holds no measurement of the effect on intent matching.

## Specifications

[OVOS-TRANSFORM-1 §3.2](https://github.com/OpenVoiceOS/architecture/blob/dev/transformer.md) lets an utterance transformer add candidates. It says that `utterances[0]` is by convention the primary candidate: the speech-to-text transcription, or the choice of an earlier step in the chain.

[OVOS-INTENT-1 §2](https://github.com/OpenVoiceOS/architecture/blob/dev/intent-1.md) asks for lowercase text with no punctuation at the input of an intent engine. It leaves the method to a separate text-normalization specification, and the architecture repository holds no such document. With its default settings, this plugin does not lowercase the text, and a candidate can keep commas, periods and hyphens.

---
[← Prev](configuration.md) · [Home](index.md) · [Next →](numbers.md)
