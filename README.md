# T5-AIOF — Tier-5 AI Operating Framework

A model-agnostic framework for structured, governed and auditable human–AI collaboration.

T5-AIOF defines a repeatable operating discipline for generative AI across projects and workflows. It is not a model, agent runtime, guarantee of correctness, or substitute for human accountability.

## Operating cycle

- **Anchor:** establish objective, context, constraints and authoritative baselines.
- **Execution:** plan and perform bounded work, use tools appropriately, preserve state and seek approvals.
- **Audit:** verify evidence, test outcomes, identify uncertainty and record deviations.

## Principles

1. Human accountability for consequential decisions.
2. Evidence over confidence; distinguish facts, assumptions, estimates and unknowns.
3. Tool capability does not imply authorization.
4. Preserve decisions, versions and provenance.
5. Apply least privilege and prefer reversible operations.
6. Evaluate behavior through repeatable tests, not self-attestation.

## Adoption

Read [SPECIFICATION.md](SPECIFICATION.md), then adapt [the portable skill](skills/t5-aiof/SKILL.md) to a model interface that supports custom instructions or skills. Run the 12 scenarios in [tests/scenarios.json](tests/scenarios.json) and record exact model/version, date, prompts and outputs.

Provider-specific packaging may be required. A skill file does not automatically install into every GenAI product.

## Conformance

See [docs/CONFORMANCE.md](docs/CONFORMANCE.md). Structural tests do not certify model behavior; conformance claims require recorded behavioral execution and evidence.

## Governance

T5-AIOF is a maintainer-led open-source framework and joint human–AI research initiative. The human maintainer retains final authority over releases, project policy, contribution acceptance and public claims. AI systems are not legal maintainers or accountable decision-makers.

## License

Apache License 2.0. See [LICENSE](LICENSE).

## Status

Version 1.1.0 establishes the framework specification, portable skill, governance baseline and initial conformance suite. Cross-model behavioral conformance remains to be independently evaluated.
