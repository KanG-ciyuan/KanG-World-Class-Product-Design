# Design systems, accessibility and implementation quality

Use only what applies to the product and permitted stage. An enterprise tool and a brand website need different visual and motion strategies. A design system is infrastructure, not a substitute for art direction.

## Design system architecture

- Primitive tokens: color ramps, type family/size/weight/line-height, spacing, radii, stroke, elevation, duration, easing, breakpoints.
- Semantic tokens: canvas, navigation, inspector, text/secondary text, accent/action, border, focus, disabled, selected, danger, warning, positive, pending.
- Component tokens: map semantic tokens into control anatomy and variants. Avoid unrelated colors for identical states.
- Layout grammar: grids, content widths, margins, stacking and responsive rules. Use consistent spacing increments as a starting point, not a mathematical mandate. Check optical alignment.
- Typography: unify language coverage and fallback, CJK wrapping, numerical alignment, heading/body/metadata relationships, font licensing and loading. Avoid faux bold where possible.
- Icons: coherent stroke and size, accessible name for icon-only controls, clear metaphor.
- Surface/edge: intentional use of border and elevation. Do not frame all content; distinguish interactive areas.
- Motion: tokens for timing/easing, reduced-motion alternative, behavior specs.
- Dark/light or themes only if product requirements justify them. Test actual contrast, not just token names.

Component catalog as applicable: button, input, textarea, select, combobox, checkbox, radio, switch, tabs, nav, menu, tooltip, popover, dialog, drawer, command palette, table, list, pagination, card, status, toast, notifications, skeleton, empty/error states. Build domain components first where generic ones fail to communicate key business relations.

For each component record purpose, anatomy, variants, content constraints, states, keyboard/focus, accessibility, motion, responsive behavior, correct/incorrect use. Use existing system if sound; document deviations. Test realistic long/short labels, data density, missing data, disabled reasons and localization. Do not assume package defaults are production-quality.

## Responsive matrix

Select representative viewports for real target devices; suggested desktop 1920x1080, 1440x900, 1280x800, 1024x768; tablet 768px; phones 430/390/320 CSS px. Record device/browser, zoom, DPR when relevant, orientation, viewport and state. At each relevant width check content reflow, overflow, clipping, wrapping, fixed controls, modal bounds, readable type, touch targets, keyboard overlays, safe areas, data density, navigation, and all primary tasks. Test expanded states and realistic long content, not just empty home screen. Preserve functional order and context. Avoid forcing all desktop columns onto narrow screens; some data tables may legitimately scroll. Evaluate zoom and reflow per applicable standards.

## Accessibility target

Use WCAG 2.2 AA where applicable; reference https://www.w3.org/TR/WCAG22/ and https://www.w3.org/WAI/ARIA/apg/. These are standards and guidance, not aesthetic scoring rubrics.

- Text contrast normally 4.5:1; qualifying large text 3:1; necessary non-text UI indicators 3:1 subject to criteria and exceptions. Check actual composited colors and states.
- Target Size (Minimum) AA: generally 24×24 CSS px or sufficient spacing/other permitted exception; aim for around 44×44 where touch comfort warrants. Do not conflate enhanced and minimum criteria.
- Use semantic elements, correct label/name/role/value, heading hierarchy, live region only when needed, meaningful alt text, and text equivalents for color-coded state.
- All task controls keyboard reachable with visible, unobscured focus; sensible order; no trap except appropriate modal focus containment with exit. Restore focus on dismiss; use non-modal semantics when background remains operable.
- Labels, errors and required fields understandable. Avoid inaccessible disabled-only explanations; expose reasons next to controls.
- Support text resize/reflow (check relevant criteria/exceptions), reduced motion, screen reader and touch. Avoid gesture-only operation, flashing, and content that cannot be paused when required.
- Use automated scans as triage, then manual keyboard, assistive technology and contrast checks. Do not claim WCAG conformance from one scanner or screenshot.

## Performance and reliable behavior

Use appropriate field targets from https://web.dev/articles/vitals: LCP <=2.5s, INP <=200ms, CLS <=0.1 at the 75th percentile for relevant visits, separated by mobile/desktop. Lab measurements are reproducible diagnostics, not field percentiles or proof of INP. Record tools, network/device throttling, build, sample type and actual measurements; mark unavailable field data as unverified.

Optimize imagery/media, font subset and fallback, code splitting where useful, caching, resource loading, large lists, redundant renders, animation/main-thread work and long-session stability. Use stable dimensions, localized updates and honest loading. Measure before and after. Choose the lightest implementation that preserves design intent. Do not add large animation frameworks simply to meet a checklist.

## Engineering acceptance

Before changes read repository conventions, existing components, styles, routes, tests and state/data/authorization contracts. Make scoped changes; do not mutate unrelated pages or real data. Preserve business permissions, evidence semantics, persistence, input, error handling and security. Use synthetic fixtures clearly identified. No UI mock masquerading as connected functionality. Ensure rapid interactions cannot submit twice, reset a draft or show stale success. Do not add external asset trackers or ship private material without permission.

After authorized implementation:
1. Run relevant build, lint, type and unit tests when present; report exact command, outcome and skips.
2. Run actual browser E2E for happy path, blocked action, failure/retry, navigation, persistence and responsive behavior. Use Playwright or existing tooling when suitable.
3. Compare real screenshots with approved design at same data/viewport/state; inspect typography, wrapping, spacing, focus, selection and overflow. Pixel diff can assist but cannot judge aesthetics.
4. Perform applicable accessibility checks, motion and performance tests.
5. Report changed files, constraints, regression evidence and unverified items. Do not claim deployment unless actually deployed and authorized.
