# Sources and License

A-SDLC Field is an independently authored executable method package.

- **Package license**: All original writing authored in this package is licensed under the [MIT License](LICENSE) (`Copyright (c) 2026 OKFin33`).
- **Upstream rights**: Anthropic's *The AI-native SDLC playbook* remains the property of Anthropic and its author; nothing in this package grants redistribution rights to Anthropic's upstream text. Third-party MIT licenses below cover their respective upstream methods.

## Conceptual Inspiration

Anthropic's AI-native SDLC lifecycle and this package's independent adaptation are documented in [The AI-native SDLC playbook source notes](third-party/anthropic-sdlc.md).

## Absorbed Methods and Third-Party Licenses

The following pinned sources were adapted and integrated into stage references so users do not need to install those skills separately:

| Source | Pinned Commit | Kept & Adapted |
|---|---|---|
| Matt Pocock: [grilling](https://github.com/mattpocock/skills/blob/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/productivity/grilling/SKILL.md), [to-spec](https://github.com/mattpocock/skills/blob/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/to-spec/SKILL.md), [to-tickets](https://github.com/mattpocock/skills/blob/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/to-tickets/SKILL.md) | `c55ee46073ed923f86ce59a5eb3b6d895095d1b7` | Dependency-ordered questioning, scenario-driven specs, deliverable increment slicing; removed fixed installation, rigid approval rounds, and mandatory ticket carriers. See [MIT License](third-party/matt-pocock-LICENSE). |
| DietrichGebert: [Ponytail review](https://github.com/DietrichGebert/ponytail/blob/e3ba2aa6f1e6f0bc4d69eb09c9f0d0a93af56156/skills/ponytail-review/SKILL.md) | `e3ba2aa6f1e6f0bc4d69eb09c9f0d0a93af56156` | Behavior- and consumer-grounded checks for removable complexity; omitted line-count scoring, continuous mode, and treating complexity review as full approval. See [MIT License](third-party/ponytail-LICENSE). |

Both third-party copyright notices and full license texts are preserved verbatim in `third-party/`. Official GitHub documentation links sit inline in [references/github.md](references/github.md). Upstream updates are reviewed manually against concrete diffs rather than tracked automatically.
