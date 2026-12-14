# Independent quality assurance and acceptance

No self-awarded world-class certification. Assess each stage using actual evidence, not a total score. Scope the decision: a concept worth seeing, a user-approved design, an interaction-ready prototype and a production-ready implementation are different milestones.

## Evidence ladder

- E0: stated intent or source code only — no visual claim.
- E1: screenshot/static artifact at known state — visible hierarchy, styling, copy, affordance and clipping only.
- E2: recorded interaction — observed recorded path, not arbitrary user input, keyboard or error coverage.
- E3: executed tests/manual operation — actual tested states and environment; not real-user research.
- E4: observed representative users or real field measurements — only the sampled people/traffic, not universal claims.

Label assertions OBSERVED, EXECUTED, INFERRED or UNVERIFIED. Separate visual taste from objectively checkable issues. Do not invent eye-tracking data, scores, elapsed times, license reviews, "independent" review, or user tests. Screenshots must be actual target artifacts, not image-search substitutes.

## Gate matrix

| Gate | Minimum evidence / pass condition |
| --- | --- |
| Domain correctness | Real requirements and state mapping; no false meaning, missing prerequisites, wrong actions or unauthorized outcomes. Static audit can assess wording, not underlying enforcement. |
| Visual direction | Full-size high-fidelity target states; distinct, coherent visual language and intentional focal point; acceptable to user where approval required. |
| Task understanding | Static discoverability assessment labeled as inference; for actual usability pass observe representative tasks or explicit agreed expert evaluation scope. |
| Interaction and motion | Operate important transitions, verify fast input, context, keyboard, failure, interruption and reduced motion as applicable. |
| Responsive/accessibility | Actual relevant viewport/zoom/state checks and applicable WCAG tests. |
| Design system/implementation | Real artifact vs approved intent, component states, token consistency, no regression. |
| Performance | Recorded lab diagnostics or field measurements distinguished; agreed targets and scope. |
| Release | Prior applicable gates passed, authorized scope, known limits acknowledged; no unverified mandatory blocker. |

Use PASS, CONDITIONAL, FAIL, USER REVIEW, NOT VERIFIED for each applicable gate; NOT APPLICABLE with rationale for out-of-scope. Do not mark untested criteria PASS. A static design may be worthy of USER REVIEW even when not visually approved; say explicitly. User confirmation of one gate does not imply others.

## Visual audit sequence

1. First glance: where does gaze land subjectively? If a secondary button dominates, identify its actual position, contrast and scale. Do not claim eye-tracking.
2. Thumbnail: evaluate whole-page silhouette, occupied vs empty space, surface separation, density, alignment and visual mass. Compare old/new at matched scale/zoom/data/state.
3. Grayscale when useful: verify hierarchy not solely hue-dependent; preserve readable contrast.
4. Mask logo/name: assess functional signature, visual grammar and recognizable purpose; don't reward artificial novelty.
5. Full-size polish: inspect type, line-length, multilingual wrapping, component anatomy, icons, border radii, affordances, layout states.
6. Compare relevant real references: exact artifact, purpose, visual difference, why transferable. User explicitly rejected appearance => visual FAIL until a new accepted direction, regardless of other success.
7. State most valuable improvement and decisive defect(s). If request limits to one, choose one and provide minimum verifiable fix. If issue is art direction, state structural/visual alternative rather than cosmetic patch. Stop once agreed scope passes; do not invent new demands.

## Quality rubric (optional, internal calibration only)

Do not compute global scores from partial evidence. For each criterion use anchored ratings 0 (broken/contradictory), 1 (major deficiency), 2 (usable but generic/inconsistent), 3 (coherent and strong), 4 (exceptional within reviewed scope). Use N/V if unverified and N/A if out of scope; supply evidence and rationale, not fabricated decimals.

| Dimension | Weight (if full evaluation explicitly requested) | Rating 3 anchor | Rating 4 anchor |
| --- | ---: | --- | --- |
| Visual/art direction | 30 | coherent focus, surfaces, type, visual consistency | distinctive task-derived composition and refined details, accepted aesthetic direction |
| UX/information architecture | 25 | clear task and paths, low confusion | representative users independently succeed, domain semantics understood |
| Motion/interaction | 20 | responsive predictable transitions and states | continuity, interruption, recovery and detail demonstrably excellent |
| Design system | 10 | coherent tokens and components | documented, flexible system with consistent variations |
| Responsive/accessibility | 10 | tested relevant devices and applicable criteria | inclusive, robust layouts and behavior beyond happy path |
| Performance/implementation | 5 | stable and within agreed measured scope | high fidelity, robust behavior and measured quality under constraints |

Score only when all required dimensions verified: sum weight × rating/4. A 90/100 internal ambition is optional and not an industry standard. Mandatory gates and vetoes override any score. Do not label a design "world-class" as fact simply because it scores high.

## Vetoes by relevant stage

- User rejects visual direction; major generic/default/low-fidelity result misses agreed quality.
- Core domain misunderstanding, unsafe action, incorrect evidence/status, fabricated data or outcome, unauthorized scope.
- Essential task blocked, critical inaccessible operation, serious responsive clipping, lost drafts, duplicate submission, wrong permission.
- Critical design/implementation drift or materially failed performance target.
- Missing evidence for mandatory gate, fabricated review or tests.

A visually rejected concept can still be reported as structurally useful; that is not a pass. Unverified is not failed by itself, but blocks a mandatory acceptance claim.

## Reporting a finding

Severity (blocker/major/minor), screenshot/state or reproduction steps, observed region, symptom, cause, effect, smallest adequate change, protected scope, acceptance condition and evidence type. Distinguish opinion ("feels generic because...") from measured fact. Use concrete location and consequence, not slogans such as "more premium".

## Blind test and comparison protocol

For a pilot recruit representative first-time users, not the design team. Give a task with goal only. Do not show intended path or teach terms. Record first click, task completion, erroneous interpretations, help, time, and post-task confidence. For sensitive semantics include questions such as "what does this source establish?" and "what does submitting this request change?" Predefine thresholds and critical veto. 5/5 semantic safety plus 4/5 independent task success is an example pilot threshold, not statistical generalization. Run baseline and revised version in balanced order or independent groups when feasible; same task/data. Record real evidence only.

## Evidence output template

Artifact/ref, viewport/browser, mode, source type, gate, method, observed result, evidence path, status, limitations. Final verdict and scope. See [templates](templates.md).
