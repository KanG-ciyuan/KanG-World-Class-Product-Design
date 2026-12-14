# KanG World-Class Product Design

**Design with a point of view. Verify with evidence.**

An open, portable Agent Skill for designing, redesigning, auditing and reviewing digital products. It treats visual ambition, usability, motion, accessibility, performance and business correctness as separate quality gates.

[简体中文](README.zh-CN.md) · [Skill entry](skills/kang-world-class-product-design/SKILL.md) · [Reference library](skills/kang-world-class-product-design/references/reference-library.md) · [Evaluation cases](evals/cases.json)

## What it does

- Original design: research, art direction, competing concepts and high-fidelity prototypes.
- Redesign: distinguish an incorrect design paradigm from local polish problems.
- Audit: locate observed defects and propose changes with falsifiable acceptance criteria.
- Independent review: judge the artifact, not the author's model, checklist or previous approval.
- Acceptance: require actual visual, interaction, accessibility and implementation evidence at the appropriate stage.

The skill is not a component library, a fixed visual theme or a claim of world-class results. It does not install dependencies, contact external services, edit production code or publish anything merely by being invoked.

## Install locally

Clone or download this repository. Copy the **entire** `skills/kang-world-class-product-design` folder into the skill directory supported by your host. Do not copy only SKILL.md.

- Codex: user scope `~/.agents/skills/` or project scope `.agents/skills/`.
- Claude Code: user scope `~/.claude/skills/` or project scope `.claude/skills/`.
- Other hosts: consult their current documentation; for a host without native skills, ask the agent to read SKILL.md and its routed references explicitly.

See the [Agent Skills specification](https://agentskills.io/specification), [Codex skill documentation](https://developers.openai.com/codex/skills), and [Claude Code skill documentation](https://code.claude.com/docs/en/skills). Discovery and execution in each host must be checked locally; this repository does not assert tested cross-host compatibility.

Example (from the repository root; choose a destination that does not already contain a skill of the same name):

```sh
mkdir -p ~/.agents/skills
cp -R skills/kang-world-class-product-design ~/.agents/skills/
```

Invoke by name (e.g. `$kang-world-class-product-design` in Codex or `/kang-world-class-product-design` in Claude Code, where supported), or say:

> Use kang-world-class-product-design in independent-review mode. Inspect the current screenshots and prototype. Separate visual quality from functional correctness. Return one decisive blocker if the direction fails. Do not edit code.

## How it works

A compact entry point routes each task to targeted reference modules. A review reports what was observed, inferred and not tested. A user-rejected visual direction cannot pass via an aggregate score.

| Area | Module |
| --- | --- |
| Product reasoning, art direction, visual craft | [Design protocol](skills/kang-world-class-product-design/references/design-protocol.md) |
| Research and component selection | [Reference library](skills/kang-world-class-product-design/references/reference-library.md) |
| Interaction and motion | [Interaction craft](skills/kang-world-class-product-design/references/interaction-motion.md) |
| Tokens, components and engineering | [Systems and engineering](skills/kang-world-class-product-design/references/systems-engineering.md) |
| Execution and scope gates | [Workflows](skills/kang-world-class-product-design/references/workflows.md) |
| Evidence-driven approval | [Acceptance rubric](skills/kang-world-class-product-design/references/acceptance.md) |
| Copyable artifacts | [Templates](skills/kang-world-class-product-design/references/templates.md) |

## Validation and scope

Run `python3 scripts/validate_skill.py` for offline package checks. The evaluation suite contains synthetic task scenarios and expected behavior, not measured model scores. See [evaluation instructions](evals/README.md). No real user study or visual performance guarantee is claimed.

Third-party products and resources are linked as references; their assets and code are not bundled. The repository's original text and code are licensed under [MIT](LICENSE). Third-party materials retain their own rights. This is an independent project, not endorsed by any referenced product.

