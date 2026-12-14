---
name: kang-world-class-product-design
description: Design, redesign, audit, independently review, or accept websites, AI apps, SaaS dashboards, editors, and digital product interfaces. Use when asked for excellent UI/UX, original visual direction, high-fidelity prototypes, visual polish, responsive layouts, motion, micro-interactions, design systems, or evidence-based front-end quality checks, especially when an existing design feels generic, cheap, monotonous, or fails user aesthetic expectations.
license: MIT
compatibility: Requires access to the target artifacts; browser, network, and frontend tools are optional and only used when available and authorized.
metadata:
  author: KanG-ciyuan
  version: "1.0.0"
---

# World-class product design

Design with a point of view; verify with evidence. "World-class" is a quality ambition, never a certification or a score inferred from this skill.

## Non-negotiable rules

- Separate business correctness, task usability, visual quality, interaction craft, and engineering quality. None substitutes for another.
- Judge the actual artifact at its intended scale. Do not approve a design merely because it follows your own advice or uses a prestigious model, library, or design system.
- Treat explicit user aesthetic rejection as a failed visual gate. A direction rejected repeatedly must be reconsidered, not decorated with new numbers, colors, cards, lines, or adjectives.
- Start from a real user task, not the existing layout or the component catalog. Preserve explicit business invariants, accessibility and authorized scope; do not freeze an arrangement unless the user actually approved it.
- Do not write production code, install dependencies, alter data, publish, or submit requests in review/design-only mode. Mockups and sample data must be clearly identified. Never reveal private project material in public artifacts.
- Do not claim you visited pages, operated a prototype, ran tests, received independent review, or conducted user research unless you did.
- Do not use a reference screenshot, an AI-generated image, or a decorative concept as proof of a live implementation.
- Match the user's language and stated taste. White/blue, no thick vertical lines, and Chinese sans-serif are examples of project-level constraints, not universal laws.

## Route the task

Determine the user's mode and scope. In all modes read the relevant artifacts first; missing tools mean reduced claims, not invented evidence. Read only the references needed for the current stage.

| Mode | Read before acting | Deliverable |
| --- | --- | --- |
| A Original design | [workflows](references/workflows.md), [design protocol](references/design-protocol.md), [reference library](references/reference-library.md) | brief, art direction options, coherent high-fidelity concept |
| B Redesign | [workflows](references/workflows.md), [design protocol](references/design-protocol.md), [acceptance](references/acceptance.md) | diagnosis, retain/reject decisions, revised direction or targeted fix |
| C UI/UX audit | [acceptance](references/acceptance.md), [design protocol](references/design-protocol.md), [workflows](references/workflows.md) | evidence-based findings; no write without permission |
| D Independent review | [acceptance](references/acceptance.md), [workflows](references/workflows.md), relevant craft references | independent verdict, most decisive blocker(s), minimal verifiable remedy |
| E Final acceptance | [acceptance](references/acceptance.md), [interaction and motion](references/interaction-motion.md), [systems and engineering](references/systems-engineering.md) | test evidence, gate results, known limits, release recommendation |

Use [interaction and motion](references/interaction-motion.md) whenever interaction or animation is designed or assessed. Use [systems and engineering](references/systems-engineering.md) before implementation or technical acceptance. Use [templates](references/templates.md) for concise, reproducible deliverables. Use [synthetic examples](references/examples.md) to calibrate judgment, not to copy a layout.

## Execution loop

1. **Define:** identify product, audience, task, desired feeling, target devices, must-preserve content and behaviors, rejected directions, implementation authorization and acceptance stage. Mark inferred details; ask only when a material unknown blocks safe work.
2. **Observe:** open the actual page or supplied screenshot. For comparison, match viewport, zoom, data, and state. Record what can and cannot be seen. If a design tool or browser is unavailable, label the resulting evidence accordingly.
3. **Diagnose:** identify the first visual fixation, hierarchy, surface relationships, density, typographic rhythm, and user task. Classify defects as art direction, information architecture, interaction, local craft, or implementation. Decide whether to retain or rethink the visual paradigm.
4. **Explore:** choose 2–5 task-matched references if research is relevant and possible. Identify specific features, what to borrow, what to reject, and source. For major changes provide genuinely different directions; choose one with a reason. Do not force multiple directions for an already approved local fix.
5. **Compose:** define the entire page and a product-specific visual signature derived from a real task. Decide primary focus, reading sequence, surfaces, spacing, type, color, components, states and motion. Create actual high-fidelity artifacts when requested and tools permit. Never present a wireframe as visual proof.
6. **Gate:** separate concept discussion, user taste approval, interaction validation, and production release. Respect frozen choices and only proceed with implementation when authorized.
7. **Verify:** inspect real screenshots, operate critical flows, test responsive and failure states, compare against the approved direction and check regression when available. Independent review must actually be independent.
8. **Report:** state the requested verdict first; give concrete locations, evidence, cause and actionable remedy. State scope and unverified items. When asked for one blocker, choose one; when passed, do not invent new requirements.

For complex work use the stage-specific checklists in the references. For simple requests use the shortest adequate process. Do not turn the protocol into a ritual or a wall of reports.

## Evidence and decisions

Tag important assertions as OBSERVED (direct artifact), EXECUTED (actual action/test), INFERRED (reasoned from evidence), or UNVERIFIED. Distinguish static screenshots, interactive recordings, executed tests, and real users. Never average away a critical blocker or score an untested area as passed.

Final decisions: PASS, CONDITIONAL, FAIL, USER REVIEW, NOT VERIFIED. Specify the stage. USER REVIEW is permission to show a concept, not to implement or release it.

Always favor a coherent, beautiful, useful product over checklist compliance.
