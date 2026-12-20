# NoAnt License

[![NoAnt 0.5](assets/noant.svg)](LICENSE) · [中文说明](README.zh-CN.md) · [中文译文](NoAnt-0.5-zh-CN.md) · [Review the patch](review/NoAnt-0.5.patch) · [Agent patches](agents/README.md)

**Commercial use for software and model weights, with an Anthropic exclusion.** You can ship closed-source changes. Claude Code is allowed when no part of the covered work (or derived material from it) is transmitted to an API endpoint operated or controlled by or for Anthropic and related organizations.

Version 0.5 is a review draft. This source-available license differs from the Apache License, Version 2.0. The organization and endpoint conditions rule out OSI open-source status. No endorsement or affiliation is implied.

**Updated in 0.5 (§10(c)–(d))** — Endpoint restrictions now apply only when a session or component transmits any part of the Work (or material from it, including excerpts, summaries, tokens, or embeddings) to a Restricted Endpoint, such as a model inference, completion, embedding, or indexing API. Connections that do not transmit Work content — including authentication, subscription checks, update checks, telemetry, or error tracking excluding such content — are outside §10(c). Section 10(e) (training materials exclusion) remains unchanged.

## What counts?

| Example | Under this draft |
|---|---|
| Sell a closed-source app containing covered code or quantized weights | Allowed subject to redistribution conditions, including notices and passing on the restrictions |
| Use Claude Code with an independent local or third-party model backend | Allowed, even if the client contacts Anthropic for update checks, authentication, or telemetry/error tracking that does not transmit Work content |
| Send code, excerpts, summaries, tokens, or embeddings to an Anthropic inference API (or a gateway/fallback routing there) | Excluded, even with zero data retention |
| Use a third-party client that sends Work content to the same restricted endpoint | Also excluded |
| Use a covered input method as an Anthropic employee | Private correspondence is allowed. Work email and paid side projects are excluded |
| Build a candidate training corpus for Anthropic through a data vendor | Excluded even if no training run occurs |
| Include code in an independent training project for an unrelated organization | No general training ban. All other conditions still apply |
| Host an ordinary public package mirror | Allowed without screening individual downloaders |

The actual request path matters. An unrelated session on the same computer is outside the endpoint rule. The license does not grant rights to a third-party tool or override its terms.

## Review in five minutes

1. Read [§10 and §11 in LICENSE](LICENSE). They set the exclusions, conditions, termination and cure rules.
2. Check [the patch](review/NoAnt-0.5.patch). The title, appendix and §§1–4 change. §§5–9 match the [reference text](review/Apache-2.0.txt) byte for byte. Contribution defaults, trademarks, warranty, liability and additional obligations stay in place.
3. Rebuild the text offline with `python3 review/verify.py` using Python 3 and Git. The checker works in temporary directories. It verifies the baseline, applies the patch and checks the result in both directions.

## Adopting a reviewed version

Use only for material you can license on these terms. Clear existing contributions and dependencies first. Do not replace someone else's license notice. Existing grants survive. For an existing project, [read the migration checklist](README.zh-CN.md).

- Copy **LICENSE** to the release root. The bundled reference license and patch are review materials. Do not offer them as licensing choices.
- Add the English notice from the appendix to your own source files. Attach a copyright notice identifying the exact weights and other covered artifacts to each model distribution. Keep required third-party files and notices. Mark altered files prominently.
- Where user-defined SPDX references are supported, use `LicenseRef-NoAnt-0.5` and provide the matching text. It is a local reference. Never label this draft `Apache-2.0`.
- To add the optional badge, copy [the SVG](assets/noant.svg) into `assets/` and use the snippet below. No external badge server is needed.

```markdown
[![NoAnt 0.5](assets/noant.svg)](LICENSE)
```

### Suggested project description

> Source-available software and model weights. Commercial use allowed with an Anthropic exclusion and API restrictions. See sections 4, 10 and 11 of the NoAnt License.

## Provenance and reuse

The [official template](https://www.apache.org/licenses/LICENSE-2.0.txt) may be modified under the foundation's [published guidance](https://www.apache.org/foundation/license-faq.html). NoAnt is an independent, renamed license. Its text is provided for copying, adoption, translation and adaptation. Keep the version name for unchanged copies. Give materially revised terms a distinct name and identify modifications. The reference file stays unchanged. Copying the license text alone gives no rights in projects that use it.

This draft has not received legal review. Enforceability depends on applicable law, assent and rights in the material. The English text controls this proposal. Translations and examples are explanatory.
