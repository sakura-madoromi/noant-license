# NoAnt License

[![NoAnt 0.5](assets/noant.svg)](LICENSE) · [中文说明](README.zh-CN.md) · [License text](LICENSE) · [Patch from Apache 2.0](review/NoAnt-0.5.patch) · [Agent patches](agents/README.md)

**Commercial use for software and model weights, with an Anthropic exclusion.** You can ship closed-source changes. Claude Code is allowed when no part of the covered work (or material from it) is transmitted to an API endpoint operated or controlled by or for Anthropic and related organizations.

**Provenance:** NoAnt License, Version 0.5 is a source-available review draft **modified from the [Apache License, Version 2.0](review/Apache-2.0.txt)**. It is renamed and independent of the Apache Software Foundation, with no endorsement or affiliation implied. Because of the organization and endpoint conditions, it does not meet the [OSI Open Source Definition](https://opensource.org/osd).

## Key changes from Apache License 2.0

| Section | Difference from Apache License 2.0 |
| :--- | :--- |
| Title & Appendix | Independent name (`NoAnt License`, Version 0.5), bundled copy notice, Apache branding and URL removed |
| §1 | Extends scope to §§1–11, clarifies software, model weights, and other materials, and defines `Covered Organization` and `Restricted Endpoint` using Apache 2.0's `control` definition |
| §§2, 3 | Explicitly subjects copyright and patent grants to §§10 and 11; preserves patent retaliation |
| §4(e) | Requires passing §§10 and 11 downstream on the Work and material from it in Derivative Works; does not extend to independent co-distributed material |
| §§5–9 | Identical byte for byte to Apache License 2.0 |
| §10(a)–(b) | Excludes Anthropic, PBC, successors, affiliates, and agents acting for them; allows employees' private non-work use; preserves ordinary public repositories and mirrors |
| §10(c)–(d) | Prohibits transmitting any part of the Work (original, excerpted, summarized, tokenized, embedded, or processed) to a Restricted Endpoint (inference, completion, embedding, indexing, proxies, gateways, resellers, fallbacks; no ZDR exception). Connections that transmit no Work content (authentication, subscription checks, update checks, telemetry, or error tracking excluding Work content) are outside §10(c) |
| §10(e) | Excludes collecting, scraping, copying, ingesting, preparing, or retaining the Work in training materials for a Covered Organization, even if discarded before training |
| §11 | Automatic termination only for breaches of §4(e) or §10, with 30-day automatic cure and reinstatement for a first unintentional breach; compliant downstream recipients remain unaffected |

## What counts?

| Scenario | Under Version 0.5 |
| :--- | :--- |
| Sell a closed-source app containing covered code or quantized weights | Allowed, subject to §4 redistribution conditions and passing on §§10–11 |
| Use Claude Code with an independent local or non-Anthropic backend, while the client performs auth, update checks, or telemetry/error tracking without Work content | Allowed |
| Send code, excerpts, summaries, tokens, or embeddings to an Anthropic inference API (or a gateway/reseller/fallback routing there) | Excluded, even with zero data retention |
| Error tracking or telemetry payload that includes source excerpts sent to a Restricted Endpoint | Excluded (first unintentional breach may cure within 30 days under §11) |
| Use a covered input method as an Anthropic employee | Private non-work use is allowed; work email and paid side work are excluded |
| Build a candidate training corpus for Anthropic through a data vendor | Excluded, even if samples are later discarded or never trained on |
| Include covered code in an independent training project for an unrelated organization | No general training ban; all other conditions still apply |
| Host an ordinary public package mirror | Allowed without screening individual downloaders |

## Review offline in one command

1. Read [§§10 and 11 in `LICENSE`](LICENSE).
2. Inspect [review/NoAnt-0.5.patch](review/NoAnt-0.5.patch) against the unmodified [review/Apache-2.0.txt](review/Apache-2.0.txt) baseline.
3. Verify checksums, byte-for-byte preservation of §§5–9, removal of Apache branding, and bidirectional patch application offline with Python 3 and Git:

```bash
python3 review/verify.py
```

## Adopting NoAnt License 0.5

Use this license only for material you have the right to license on these terms. Clear existing third-party contributions and dependencies first; prior grants on already distributed copies survive.

- Copy [`LICENSE`](LICENSE) to your repository root. Do not ship `review/Apache-2.0.txt` or `review/NoAnt-0.5.patch` as alternative licensing choices.
- Apply the boilerplate notice from the `LICENSE` appendix to your source files, and attach a copyright notice identifying exact weights, lexicons, or other artifacts in model distributions.
- Where custom SPDX identifiers are supported, use `LicenseRef-NoAnt-0.5` alongside the license text. Never label this license `Apache-2.0`.
- Optional badge (copy [`assets/noant.svg`](assets/noant.svg) into your repository):

```markdown
[![NoAnt 0.5](assets/noant.svg)](LICENSE)
```

### Agent compliance notices and patches

For repositories adopting NoAnt License 0.5, [`agents/`](agents/README.md) provides concise `CLAUDE.md` and `AGENTS.md` notices plus ready-to-apply `git apply` patches ([`add-claude-md.patch`](agents/patches/add-claude-md.patch), [`add-agents-md.patch`](agents/patches/add-agents-md.patch)). These are operational guardrails for coding agents; `LICENSE` remains the authoritative legal text.

### Suggested project summary

> Source-available software and model weights under the NoAnt License, Version 0.5 (modified from Apache License 2.0). Commercial and closed-source use allowed, with an Anthropic exclusion and content-transmission restrictions. See `LICENSE` (§§4, 10, 11).

## Reuse and disclaimer

The official [Apache License 2.0 template](https://www.apache.org/licenses/LICENSE-2.0.txt) may be modified under the ASF's [license FAQ](https://www.apache.org/foundation/license-faq.html) when renamed and stripped of Apache branding. NoAnt License 0.5 is provided for copying, adoption, and adaptation; keep the version name for unchanged copies, and rename materially revised terms.

This draft has not undergone formal legal review. Enforceability depends on applicable law, assent, and underlying rights in the covered material. The English [`LICENSE`](LICENSE) text controls.
