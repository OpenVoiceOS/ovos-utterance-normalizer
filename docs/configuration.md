# Configuration
<!-- agent-hint
covers: install, mycroft.conf keys, turning the plugin on and off, order in the transformer chain
source: pyproject.toml, ovos_utterance_normalizer/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: candidates.md
-->

This page shows how to install the plugin, how to set it and where it runs in the transformer chain.

## Install

```bash
uv pip install --prerelease=allow --upgrade ovos-utterance-normalizer
```

The stable release 0.2.3 on PyPI does not read numbers with numtag, so the command installs the prerelease that these pages describe. `--upgrade` replaces a release that is installed.

The package registers this plugin:

<!-- check: entry-point -->
| Entry-point group | Name | Class | Priority |
|---|---|---|---|
| `opm.transformer.text` | `ovos-utterance-normalizer` | `ovos_utterance_normalizer:UtteranceNormalizerPlugin` | 1 |

## Turn the plugin on

The plugin loads when it is installed and the `utterance_transformers` section of `mycroft.conf` names it. The default `mycroft.conf` of [ovos-config](https://github.com/OpenVoiceOS/ovos-config) names it:

```json
{
  "utterance_transformers": {
    "ovos-utterance-normalizer": {}
  }
}
```

## Keys

The plugin reads its own section, `utterance_transformers` then `ovos-utterance-normalizer`.

<!-- check: keys -->
| Key | Default | Effect |
|---|---|---|
| `lang` | `"en-us"` | The language when the call gives no `lang` in its context. `ovos-core` always gives one |
| `fix_encoding_errors` | `true` | Repairs encoding errors with ftfy before the other steps |
| `strip_punctuation` | `true` | Removes ASCII punctuation from the start and the end of each candidate |

The punctuation of `strip_punctuation` is Python `string.punctuation`. It includes `-` and `%`. So the plugin also removes a minus sign at the start of a candidate and a percent sign at its end.

## Turn the plugin off

Set `active` to `false`. The loader reads this key:

```json
{
  "utterance_transformers": {
    "ovos-utterance-normalizer": {
      "active": false
    }
  }
}
```

## Order in the chain

The priority of the plugin is 1, and the plugin reads no `priority` key. The effect of the number depends on the `ovos-core` release:

| `ovos-core` | Order |
|---|---|
| Before 2.5.5a2, stable 2.1.1 included | A higher number runs first, so this plugin runs after the transformers with a higher number. There is no `order` key |
| 2.5.5a2 and later | A lower number runs first. An `order` list in `utterance_transformers` sets another order |

With an `order` list, `ovos-core` 2.5.5a2 and later runs only the plugins in the list:

```json
{
  "utterance_transformers": {
    "order": ["ovos-utterance-cancel-plugin", "ovos-utterance-normalizer"],
    "ovos-utterance-cancel-plugin": {},
    "ovos-utterance-normalizer": {}
  }
}
```

---
[Home](index.md) · [Next →](candidates.md)
