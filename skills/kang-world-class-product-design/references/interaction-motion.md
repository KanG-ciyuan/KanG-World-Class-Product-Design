# Interaction craft and motion design

Motion should explain what happened, where an object went, and whether the user's action succeeded. Distinguish premium interactive craft from decoration. A beautiful still is not evidence of a fluid transition.

## Model states before animation

Identify object identity, selected item, read/edit mode, async task state, permissions, persistent draft and recovery. For each meaningful transition record trigger, old state, next state, immediate feedback, what remains visible, focus destination, scroll behavior, error handling and interruption. Do not use color or motion to imply approval, persistence or execution that has not occurred.

Design applicable states: default, hover, press, focus-visible, selected, disabled with reason, pending, loading, empty, partial result, error, retry, offline, read-only, permission denied, success, cancel. Keep keyboard semantics and touch support; do not hide essential controls behind hover.

## Motion vocabulary

- Motion Language: consistent timing, direction, easing, and character. Define a small set of reusable transitions.
- Shared Element Transition: preserve identity between states (e.g. selected object to detail); avoid animating unrelated things as if equivalent. Use when it reduces disorientation.
- Spatial Continuity: maintain orientation, selection, and scroll/read anchor when switching views or resizing a panel.
- Choreographed Motion: coordinate selection, content, contextual panel and feedback; prioritize user action rather than staggered entrances.
- Interaction Fluidity: prompt, interruptible, reversible, stable under rapid inputs.
- Layout Animation: preserve position of critical text and controls; do not slide a target out from under a pointer.
- State Transition: meaningful before/after relationship; success only after confirmed response.
- Motion Hierarchy: primary feedback clear, secondary movement quiet, repeated routine motions shorter.
- Loading Choreography: skeleton if layout predictable, inline progress, honest streaming/cancel, localized retry; do not fabricate progress.
- Gesture Design: touch/drag if valuable; provide alternatives and announce state.
- Native-like Experience: focus, keyboard, scrolling, input, undo and back work predictably.
- Motion Accessibility: respect prefers-reduced-motion; ensure immediate non-motion path.

## Motion planning table (initial tuning, not a normative standard)

| Pattern | Initial duration | Design test |
| --- | --- | --- |
| Press / direct feedback | 80–150 ms | immediately perceivable, no delay before action |
| Hover / selected highlight | 120–180 ms | no jitter when moving rapidly |
| Local content transition | 160–250 ms | stable title/anchor; no flash |
| Panel expand / collapse | 200–320 ms | context remains visible, focus logical, rapid open/close stable |
| Shared-element transition | 250–400 ms | same object identity, interruptible, no misleading transformation |

Choose easing based on action: quick response, soft deceleration for arrival, no excessive bounce for operational tools. Use consistent tokens. For frequent workflows use shorter or zero animation. Avoid serial transitions that block task input. Actual duration varies with distance, device and context. Do not count exact milliseconds as aesthetic quality.

## Examples of purposeful transitions

- Navigation: retain shell, update selected affordance and detail without full reload where architecture allows. On new content, announce appropriate title or restore expected focus.
- Evidence/source jump: locate exact cited fragment, highlight temporarily and maintain scroll; indication means semantic mapping only, not independently verified fact.
- Inspector: selected object stays identifiable, main canvas reflows or inspector overlays only if task/device benefits. Preserve draft, selection and read anchor. On dismiss restore focus to opener.
- Submission: show pending, prevent duplicate actions, report actual result; error preserves input and provides retry; successful request does not imply downstream business completion.
- Responsive editor: change layout by task, not just shrink it; provide narrow-screen path back to source without losing edits.

## Implementation choices

Start with existing stack and CSS; consider Web Animations API, View Transition API with feature detection and fallback, Motion layout transitions, or GSAP if warranted. No mandatory dependency. Check license, bundle impact, reduced motion, layout/reflow and accessibility. Transform/opacity often avoid expensive layout work, but profiling is necessary. Keep real DOM semantics. Respect the user's authorization before installing or editing.

## Real interaction verification

Capture full path and state before/after; run rapid consecutive switches, close/reopen, keyboard traversal, cancellation, slow response, failed response and retry. Check loss of focus, jumps, accidental double submit, stale state, misleading progress, clipping during transitions and scroll traps. At target viewport verify text remains readable during panel open/close. Test reduced motion and at least one constrained device/browser when relevant.

Record observed result, environment, build/ref, steps, video or screenshot if available and remaining limits. Video demonstrates recorded behavior; it does not replace keyboard, failure, or performance tests. A screenshot proves none of the timings or input behavior. User research is a separate test.
