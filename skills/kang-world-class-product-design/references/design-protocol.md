# Product design and visual craft

Use this reference for original design, redesign, and visual audit. The six ambitions are high-end aesthetics, distinctive design language, intuitive UX, pixel-accurate intent, premium interaction craft, and product personality. Also require functional clarity and honest emotional design. A product can satisfy every component convention and remain visually mediocre.

## 1. Design brief and task model

Record product type, audience, frequency of use, first-use task, core action, outcome, important data and error consequences, brand feeling, required functions, preserved decisions, rejected styles, devices, language, implementation stack, accessibility/performance target and allowed scope. Separate confirmed facts from assumptions.

Map the user's initial question, decisions, necessary evidence and completion signal. Distinguish essential information from optional context. Determine which things must remain visible together versus progressively disclosed. Design around the task, not backend tables or the number of available features. Preserve domain-specific meaning, permissions, provenance and error recovery.

Product types differ:
- Marketing site: narrative, hero composition, distinctive art direction, meaningful visuals, conversion, scroll rhythm; expressive motion may be appropriate.
- SaaS/workbench: task clarity, predictable navigation, efficient density, local feedback, contextual editing, long-session comfort.
- AI app: input-output relationship, interruption/cancellation, honest progress, source boundaries, uncertainty, human control and tool outcomes.
- Analysis: comparable data, units, axes, filter state, provenance, reversible exploration, no misleading scale or color.
- Editor: selected object, canvas, inspector, focus, keyboard shortcuts, undo, persistent context.
- Mobile: reading order, touch, keyboard, safe areas, reachable controls, responsive reorganization.

## 2. Art direction before styling

Choose a visual thesis in operational language: what is the subject, what supports it, what recedes, what makes this task visually recognizable? Name a deliberate constraint and a tradeoff. "Premium/minimal/modern" is not a thesis. For substantial work explore alternatives with materially different composition, information organization, component anatomy or interaction; not three colorways of one layout.

Build a reference board only from accessible artifacts (record URL, exact state, observation, borrow/reject). Design a cohesive product, not a collage. Choose one dominant visual idea; derive a signature from business relationships such as source-to-claim traceability, object editing, or data exploration. Do not invent novelty at the expense of familiar affordances.

For a user-rejected page, start at thumbnail scale and identify focal point, silhouette, blank-space distribution, density and surfaces. If the paradigm is wrong, rebuild the composition without copying rejected geometry. If the user approved the structure but rejected style, retain the task sequence and vary visual language. If the user approved art direction and only rejects a component, fix only that component. Record what is frozen.

## 3. Original 26 design dimensions

| Dimension | What to inspect and change |
| --- | --- |
| 1 Visual Hierarchy / 视觉层级 | Predict first, second, third fixation; ensure task subject outranks secondary action and metadata. Change size, weight, contrast, grouping, not everything at once. |
| 2 Spatial Rhythm / 空间节奏 | Inspect internal/external gaps and repeated patterns; close related content, separate distinct tasks. Blank space must create useful emphasis or reading comfort. |
| 3 Information Density / 信息密度 | Test real long/short data and novice/expert needs. Remove low-value repetition, not critical information; avoid sparse demo data masquerading as elegance. |
| 4 Typography System / 字体系统 | Define type roles, size, weight, line height, line length, paragraph spacing, numeral alignment, multilingual fallback. Chinese sans-serif if specified; no arbitrary mixing. |
| 5 Optical Alignment / 光学对齐 | Inspect baselines, icon optical center, cap-height, glyph side bearings, button labels, and edges at actual scale. Mathematical centering is not always optical centering. |
| 6 Design Language / 设计语言 | Establish consistent visual grammar across navigation, controls, content, status, imagery and motion; maintain an identifiable product voice. |
| 7 Design Tokens / 设计令牌 | Map primitive, semantic and component tokens; avoid arbitrary per-page color/spacing/animation. See systems reference. |
| 8 Micro-interactions / 微交互 | Give purposeful hover, press, select, focus, copy, expand, retry and completion feedback; never rely on hover alone. |
| 9 Motion Design / 动效设计 | Define motion intent, direction, timing, interruption and reduced-motion fallback. See interaction reference. |
| 10 Interaction States / 交互状态 | Design applicable default, hover, pressed, selected, focus-visible, disabled, loading, empty, success, warning, error, partial failure, offline, read-only and unauthorized states. |
| 11 Visual Weight / 视觉重量 | Evaluate size, placement, saturation, contrast, typography and shape. A bright button should not displace the primary business object. |
| 12 Progressive Disclosure / 渐进式披露 | Show what is needed now; expand secondary evidence or tools on demand without hiding prerequisites or forcing redundant clicks. |
| 13 Perceived Performance / 感知性能 | Stable geometry, prompt local acknowledgement, honest loading, progressive content and recoverable errors. Never fake successful completion. |
| 14 Brand Identity / 品牌辨识度 | Mask logo/name; assess recognizable visual grammar and product-specific functional signature. Do not force exotic controls. |
| 15 Visual Polish / 视觉精修 | Review edge radii, icon strokes, optical alignment, borders, spacing, colors, text wrapping and state consistency at target scale. |
| 16 Interaction Craft / 交互工艺 | Review input, navigation, selection, context preservation, reversibility and interruption through actual operation. |
| 17 Design Paradigm / 设计范式 | Choose task-driven, conversation, document, canvas, matrix, editor, workflow or other model because it suits users. Existing columns are not inherently sacred. |
| 18 Visual Composition / 视觉构图 | Consider complete frame, focal balance, margins, content mass, silhouette and proportion. Do not review individual components in isolation. |
| 19 Surface Hierarchy / 界面表面层级 | Give each surface a distinct role via tone, spacing and boundaries. Avoid indiscriminate gray/blue panels and heavy lines. |
| 20 Container Hierarchy / 容器层级 | Only wrap meaningful units; remove nesting, decorative boxes, redundant headings and cards-as-default. |
| 21 Visual Grouping / 视觉分组 | Use proximity, alignment, similarity, enclosure and shared baselines to convey relationships. Avoid suggesting unsupported relationships. |
| 22 Component Anatomy / 组件构成 | Inspect control icon, text, label, helper, status, size, padding, spacing, focus and hit target as one composed unit. |
| 23 Negative Space / 负空间 | Make empty space purposeful; inspect where content clusters and whether the action is connected to its subject. |
| 24 Spatial Balance / 空间平衡 | Balance visual mass across viewport, including sidebar/editor; re-evaluate collapsed and narrow states. |
| 25 Art Direction / 设计艺术指导 | Set overall aesthetic stance, reference boundaries, compositional rules and signature; defend the choices with actual visuals. |
| 26 Native-like Experience / 类原生体验 | Maintain stable context, predictable input, keyboard/focus behavior, scroll, cancel, back and quick feedback. Native-like is not imitation of an OS. |

## 4. Advanced craft dimensions

| Dimension | Applied criterion |
| --- | --- |
| Color System / 色彩系统 | Brand, neutral and semantic palettes have explicit jobs. Avoid equal use of accent blue everywhere. |
| Tonal Hierarchy / 色调层级 | Separate surfaces via perceptible luminance/contrast, not mere hex differences. Check grayscale. |
| Art Direction Consistency | Adjacent pages look designed by the same team while adapting to the task. |
| Layout Grammar | Shared grid, max widths, margins and rules; coherent asymmetric arrangements when appropriate. |
| Design Signature | A recognizable, useful visual relation or operation, not a logo or decoration. |
| Editorial Design | Intentional headline, body, source, quote and paragraph rhythm; avoid document dump. |
| Visual Storytelling | Lead attention through the subject, reasoning and action; marketing narrative is not an approval workflow. |
| Iconography | Consistent stroke, size and metaphor; text where icon meaning is ambiguous. |
| Materiality | Subtle, coherent surface and depth cues; not obligatory shadows, glass or skeuomorphism. |
| Affordance / 可供性 | Editable, clickable and static content visually distinguishable; placeholder-shaped evidence is not an input. |
| Action Hierarchy | Primary action adjacent to relevant object; secondary and dangerous actions distinct, disabled reason accessible. |
| Information Architecture | Match mental model, relationships and tasks; simplify navigation without losing domain distinctions. |
| Navigation Design | Current location, next/back, section scope, search and index discoverable. Index numbers are not automatically progress. |
| Cognitive Load | Reduce memory burden, visual scanning and repeated context switches. |
| Discoverability | Expose high-value actions at the moment they are needed. |
| Learnability | Novices can identify task, first action and outcome without coaching. |
| Consistency and Standards | Honor established interaction conventions; purposeful exceptions documented. |
| Error Prevention and Recovery | Guard destructive/conflicting actions; provide undo/retry and preserve user input. |
| Feedback Design | Acknowledge, execute, confirm or explain failure; honest status. |
| Trust and Transparency | Distinguish evidence, assertion, inference, missing information, data age, authorization and execution result. |

## 5. Practical visual composition procedure

1. Screenshot at actual viewport and as a small thumbnail. Locate strongest contrast, largest shapes, and where the gaze lands. Identify whether headline/object or a random button wins.
2. Draw a hierarchy map: subject, context, evidence, action, secondary information. Remove repetitive headers, generic wrappers and decorative separators that add no meaning.
3. Define surfaces with roles (navigation, primary canvas, inspector, editing surface). Consider neutral backgrounds, selective accent and whitespace; do not assume a new gray tint fixes poor composition.
4. Choose a type scale and grid suited to content, not a universal size. Example workbench starting scale 20/16/15/13 CSS px; validate line heights, CJK line breaks and actual density. A marketing hero can be larger for a reason.
5. Design one signature component that expresses the business relationship; test it with short/long/empty content. Compare it with common alternatives. Remove anything that only signals "custom UI" without aiding interpretation.
6. Inspect component shapes and affordances, then full-page balance again. Evaluate default, expanded, editing and result states at same scale.
7. If the result still looks generic, isolate the highest-impact art-direction decision. Do not iterate indefinitely on padding, radius, shade or numbering. A different concept is often cheaper than ten rounds of local fixes.

## 6. Anti-patterns and conditional exceptions

Default admin-template look, excessive card nesting, indiscriminate badges, pill overload, heavy dividers, decoration-only rails, overused gradients/glass/glow/shadows, huge headings in work tools, mixed icons/fonts, uniform visual weight, accidental blank space, fake content, unrelated animations, cloned reference products, unverified status, approval-by-checklist.

Expressive sites can legitimately use gradients, imagery, 3D, asymmetry or large type when tied to a clear narrative and tested for performance and accessibility. Do not ban creativity globally. Equally, not every professional interface must be sparse or monochrome. Visual excellence is contextual and must be judged against actual artifacts and user taste.
