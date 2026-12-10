# A-SDLC Provenance

Origin: own (frozen baseline adaptation)

A-SDLC is an independently authored **frozen faithful baseline** (Playbook Edition) built from Anthropic's public playbook to represent its 6-stage pure-software loop faithfully and provide a clean reference alongside the evolving `asdlc-field` edition.

Inspired by: Anthropic / Louis Claxton, [*The AI-native SDLC playbook*](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) (2026-08-21); see [source notes](third-party/anthropic-sdlc.md) for adaptation boundaries.

Full attribution and licensing details live in [SOURCES.md](SOURCES.md) and [LICENSE](LICENSE).

## Release History

- **0.1.0 (2026-12-05, frozen baseline; English single-source & MIT licensed 2026-12-06)**: Distilled directly from the full published article verified on 2026-12-05 into a pure-software executable skill:
  1. Preserves all 6 artifact-driven stages (`Plan`, `Design`, `Build`, `Test`, `Deploy`, `Maintain`), 8 core artifact templates (`intent.md`, `spec.md` prompt, `plan.md`, `CLAUDE.md`, `REVIEW.md`, `verifier`, approval Hook, `bands.yaml`), legacy source-of-truth modes, the two-strikes rule, fail-first bug test commits, separation of duties, and control-band maintenance loops.
  2. Deliberately excludes all non-upstream extensions (no Matt Pocock techniques, no Ponytail review, no non-software generalization, no Reality Impact, no Wedge mode, and no external engine or host coupling).
  3. Maintained as a frozen baseline: revised only if Anthropic materially updates the upstream playbook; field-tested evolution lives in `asdlc-field`.
  4. 2026-12-10, before first public release: wording only, method unchanged. Dropped the "inviolable" heading and in-sentence bold emphasis (neither is in the article), after a prompt audit against current models.
