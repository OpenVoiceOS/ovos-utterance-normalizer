# ovos-utterance-normalizer
<!-- agent-hint
covers: what the plugin does, install, configuration, one example, the page list
source: ovos_utterance_normalizer/__init__.py, ovos_utterance_normalizer/normalizer.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

`ovos-utterance-normalizer` is an utterance transformer plugin for [OpenVoiceOS](https://github.com/OpenVoiceOS). It runs after speech-to-text and before the intent engines. It gives the intent engines extra candidate utterances, and in some languages one candidate writes number words as digits.

For each utterance, the plugin builds these candidates in this order:

1. the utterance with its contractions expanded;
2. the utterance itself;
3. the normalized utterance, with the settings of the language applied.

It repairs text encoding errors first. Then it removes punctuation from the ends of each candidate and drops duplicates.

## Install

```bash
uv pip install --prerelease=allow --upgrade ovos-utterance-normalizer
```

The stable release 0.2.3 on PyPI does not read numbers with numtag, so the command installs the prerelease that these pages describe. Run it in the environment that runs OpenVoiceOS, then restart OpenVoiceOS. The `plugins` extra of `ovos-core` also depends on this package.

## Configuration

The default `mycroft.conf` of [ovos-config](https://github.com/OpenVoiceOS/ovos-config) holds this entry, which turns the plugin on:

```json
{
  "utterance_transformers": {
    "ovos-utterance-normalizer": {}
  }
}
```

<!-- check: keys -->
| Key | Default | Effect |
|---|---|---|
| `lang` | `"en-us"` | The language when the call gives no `lang` in its context. `ovos-core` always gives one |
| `fix_encoding_errors` | `true` | Repairs encoding errors with [ftfy](https://github.com/rspeer/python-ftfy) |
| `strip_punctuation` | `true` | Removes ASCII punctuation from the start and the end of each candidate |

See [Configuration](docs/configuration.md) to turn the plugin off or to set its place in the transformer chain.

## Example

```python
from ovos_utterance_normalizer import UtteranceNormalizerPlugin

plugin = UtteranceNormalizerPlugin()
variants, context = plugin.transform(["vinte e cinco por cento"], {"lang": "pt-PT"})
assert "vinte e cinco por cento" in variants
assert "25 por cento" in variants
```

## Numbers

The plugin reads numbers with [numtag](https://github.com/TigreGotico/numtag). It changes whole numbers written in words. Outside Hungarian, it can also change a number written in digits and words together: in `pt-PT`, `2 milhões` becomes `2000000`. Ordinals, fractions and decimals keep their words. Only the languages of `NUMBER_LANGUAGES` change:

<!-- check: number-languages -->
an, ar, bg, ca, cs, de, en, es, et, fi, gl, he, hr, hu, id, nb, pt, ro, ru, sk, sl, tr, uk

The plugin keeps the number words of each other language. See [Numbers](docs/numbers.md) and [Languages](docs/languages.md).

## Documentation

| Page | What you get there |
|---|---|
| [Configuration](docs/configuration.md) | Install, keys, on and off, order in the chain |
| [Candidates](docs/candidates.md) | The list that the intent engines receive, and its order |
| [Numbers](docs/numbers.md) | Which number words become digits, with examples |
| [Languages](docs/languages.md) | What each language tag selects |
| [Normalized candidate](docs/normalized-utterance.md) | The steps, the settings of each language, use from Python |
| [Contractions](docs/contractions.md) | The contraction tables |
| [OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/utterance-transformers/) | How utterance transformers work in OpenVoiceOS |

## Credits

The `Normalizer` class comes from `lingua_franca`. [numtag](https://github.com/TigreGotico/numtag) finds the numbers and their values.

## License

Apache-2.0. See [LICENSE](LICENSE).
