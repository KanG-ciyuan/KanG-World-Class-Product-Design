# KanG 世界级产品设计 Skill

**设计要有观点，验收要有证据。**

这是一套面向 AI Agent 的通用产品设计、视觉审美、交互工艺、前端工程与独立质量复核协议。它不是固定白蓝模板，不是组件库，也不承诺仅凭安装即可达到世界级审美。

[English](README.md) · [核心 Skill](skills/kang-world-class-product-design/SKILL.md) · [设计规范](skills/kang-world-class-product-design/references/design-protocol.md) · [验收标准](skills/kang-world-class-product-design/references/acceptance.md)

## 适用任务

原创设计、设计重构、UI/UX 审计、独立复核、最终验收；适用于品牌官网、SaaS、企业工作台、AI 产品、数据平台和专业编辑器。保留原始 26 个设计维度，扩展艺术指导、设计签名、动效语言、证据审计、响应式、无障碍及性能。

重要原则：功能正确不等于易用，易用不等于审美出色，静态图不等于交互成熟。用户否决整体审美后，不允许用功能评分强行放行；应重新判断设计范式，而不是无限换圆角、颜色和阴影。

## 安装

克隆或下载本仓库，将整个 `skills/kang-world-class-product-design` 文件夹复制到目标 Agent 支持的技能目录中，不要只复制 SKILL.md。已有同名 Skill 时先备份并检查，不要盲目覆盖。

- Codex：`~/.agents/skills/`（用户级）或项目 `.agents/skills/`。
- Claude Code：`~/.claude/skills/`（用户级）或项目 `.claude/skills/`。
- DeepSeek Harness、Hermes 或其他 Agent：以当前版本的技能发现规则为准；不支持自动发现时，显式要求读取 SKILL.md 和其路由文档。

上述 Codex/Claude Code 路径依据官方文档；尚未在所有宿主实际安装、运行或评测。ChatGPT 插件分发另需适用的插件打包/安装流程，本仓库不是已上架插件。

## 使用示例

```text
调用 kang-world-class-product-design，进入独立复核模式。
实际查看页面或截图，分别判断业务语义、易用性、审美与动态交互。
不要因为使用了专业组件或遵循之前的建议就给予通过。
只指出最决定性的视觉问题，提供可验收改法，本轮不改代码。
```

也可以要求原创设计、现有页面重构、审计或最终验收。核心 Skill 按需加载对应模块，避免每次全文加载。主入口为英文以便跨 Agent 使用，核心专业术语提供中英文对照；要求 Agent 按使用者语言输出。

## 结构与验证

- references/design-protocol.md：原始 26 项维度和进阶视觉/产品工艺。
- references/reference-library.md：世界级产品、设计系统及 Aceternity UI、React Bits、Uiverse 等研究资源。
- references/interaction-motion.md：转场、共享元素、状态、微交互与操作连续性。
- references/systems-engineering.md：设计 Token、组件、响应式、无障碍和性能。
- references/workflows.md：工作模式及授权边界。
- references/acceptance.md：证据等级、分阶段门槛、独立评审和一票否决。
- references/templates.md、examples.md：复用模板和合成反例。
- evals/：行为评估场景、预期与失败条件（尚非实测成绩）。
- scripts/validate_skill.py：离线结构检查。

在仓库根目录运行 `python3 scripts/validate_skill.py` 检查包结构与链接。行为评测需另行在目标 Agent 中运行。请勿把静态检查、模型自评或测试案例设计描述成实际审美提升。

MIT 许可适用于本仓库原创内容；第三方参考资源各自受其许可约束，不包含第三方素材或代码。
