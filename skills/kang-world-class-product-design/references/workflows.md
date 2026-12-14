# Stage-specific workflows and scope gates

## Entry contract

Determine the requested mode, artifact, constraints and allowed changes. Read actual available sources; don't fabricate missing project context. Capture a baseline where possible. Keep an explicit decision log: user requirement, observed fact, proposal, approval status, frozen choices, rejected direction. Use the shortest adequate workflow; don't make a focused review into a large research exercise.

## A: original design

1. Complete brief and core task map. Identify essential simultaneous context, optional information, failure and completion.
2. Research specific comparable states and component patterns, noting what not to transfer.
3. Develop two or three distinct art directions for major projects. For each specify dominant subject, first glance, space distribution, typography, palette roles, signature component, interaction model, representative states, risk and tradeoff.
4. Choose a direction with reason; produce low-fidelity only if needed to resolve structure, then high-fidelity with actual content. Provide full viewport, not just isolated buttons. Show desktop and mobile if in scope.
5. Seek user confirmation of art direction and layout before production implementation unless authorized. Static assets are design evidence only.

## B: redesign

1. Inspect baseline and user feedback. Separate what works (business semantics, reading order, accepted layout) from rejected aesthetics.
2. Classify: paradigm/composition failure vs local craft vs implementation drift vs task failure.
3. If entire direction was rejected, propose genuinely different compositions/art direction; do not recycle the screenshot as a template. If only one component failed, freeze accepted parts.
4. Choose decisive changes, predict visibly different outcomes, produce same-scale comparisons, keep data/states constant. Avoid extra changes unrelated to feedback.
5. Re-evaluate whole composition after local changes. Compare with appropriate mature reference, not solely old draft. User rejects direction => visual gate fails. After repeated failure stop micro-adjustment, revisit assumptions or seek a human design decision.

## C: audit

1. Read requested sources and inspect pages/states. Identify viewport, data, browser and revision where available.
2. Assess whole-page design, task, components, motion/interaction, responsive, accessibility and engineering at appropriate depth. Only claim what was actually tested.
3. Rank issues by consequence; report observed location, symptom, reason, suggested remedy, scope and measurable acceptance.
4. No write/implementation unless explicitly allowed. If user asks for one blocker, prioritize one actionable cause.

## D: independent review

1. Judge actual artifact before reading author rationale, when practical. Record first visual fixation, mass/surface relationships, type and product-specific signal.
2. Then check constraints and task semantics. Separate aesthetics, readability, usability, interaction and implementation. Avoid approval bias from authorship/model names or checklists.
3. Compare same viewport/state/fixture and credible references. Explicitly address user dissatisfaction; adoption of your earlier suggestion is not evidence of success.
4. If only concept quality is requested, state USER REVIEW or FAIL; don't imply implementation authority. For a pass don't invent a new blocking requirement. If user rejected the style, don't give aesthetic pass.
5. Use independent reviewer if actually available; otherwise label self-review or expert walk-through, never fabricate independence.

## E: final acceptance

1. Confirm version of approved design, requirements and authorized environment.
2. Check static fidelity, critical task flows, feedback/errors, state and navigation, responsive, accessibility, performance, and business regression; use appropriate tools.
3. Produce evidence matrix with test method/result, artifact links, unresolved risk and blocker. No unsupported global pass.
4. Gate release independently from visual sign-off. User approval of taste is not consent for unrelated writes, deployment or publication.

## From approved design to engineering (only authorized)

Translate visual intent into token/component specs and behavior state matrix. Reuse suitable primitives, avoid default styling. Implement smallest coherent slice, compare in real browser and refine before scaling. Verify any design/implementation divergence and business regression. Keep a rollback path. Do not change unrelated routes, deploy or send real business requests without permission.

## First-use research

Define target users and a realistic task, not instructions for clicking. Ask unbiased post-task questions about what was known, evidence, action and outcome. Collect first click, task success, time, errors, help needed, confidence and satisfaction. A pilot of 5 can expose issues; not statistical proof. For high-risk decisions require no critical misunderstanding; choose time/success criteria in advance, e.g. 4/5 independent success and 5/5 correct domain boundary, not universal thresholds. Observe rather than coach. If no participants are available, write the test plan and label any walkthrough as expert assessment.

## Reference selection / external dependencies

Use references relevant to task type, open actual pages or credible dated screenshots. Never mix marketing screenshot, concept and live UI without labeling. For Aceternity UI, React Bits, Uiverse or any library, identify exact component, why its behavior matters, style adaptation, accessibility/interaction/compatibility, license and maintenance. It is acceptable to reject every candidate. No external package installation simply from invoking this skill.

## Deliverables proportional to stage

Design: brief, decisions, reference evidence, coherent direction, actual states, open risks.
Implementation: runnable scoped artifact, token/component changes, tests, behavior and limits.
Review: verdict, strongest improvement, blocker(s), specific remedy and evidence level.
Acceptance: same-scale screenshots, optional recording, actual test results, remaining issues and stage-specific decision.

See [templates](templates.md) and [acceptance](acceptance.md).
