# Cosplay Skills 中文版

Cosplay 是一种**轻量级 multi-agent 协作方式**：让 AI 切换不同职业角色的视角，运用各自的工作方法，共同完成任务。产品、设计、研发、销售、运营等**角色之间可以互相调用**，提出工作请求、返回结果，并把问题反馈给对应角色处理。

这些角色采用可复用的 [Agent Skills](https://agentskills.io/) 格式。可以从单个职业角色的视角完成具体任务，也可以用 `cosplay` 技能定制角色、组织协作。技能文件保存各角色关注的问题、工作方法和职责，方便重复使用。本项目包含 28 个职业角色和一个角色工坊。

默认在同一对话中顺序切换角色视角，共享当前上下文和产物，无需额外部署编排服务。独立并行 agent 需要用户明确要求，并由宿主提供支持；单纯切换角色不会创建独立 agent。

## 安装

全局安装英文版。安装工具会让你选择支持的 Agent，例如 Claude Code、Codex、Cursor、Gemini CLI 或 OpenCode：

```sh
npx skills add wuyanxin/cosplay-skills --skill '*' -g
```

如需非交互安装，可用 `-a` 指定一个或多个 Agent，例如 `-a codex -a claude-code -y`。安装目录和技能调用方式依赖具体 Agent，参见安装工具的[支持列表](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)。若安装后没有立即出现技能，请新开一个 Agent 会话。

## 安装中文版

需要中文技能时，改用以下命令全局安装；同名英文技能会被替换：

```sh
npx skills add https://github.com/wuyanxin/cosplay-skills/tree/main/locales/zh-CN/skills --skill '*' -g
```

中文版与英文版使用相同的技能名称；安装中文版会替换目标 Agent 中对应的英文技能。

## 使用案例

在兼容的 Agent 中，可以用自然语言指定角色；具体调用语法取决于所用 Agent：

```text
使用 cos-designer 技能设计一个移动端结账流程，列出页面结构、交互状态和可访问性检查。

使用 cos-coder 技能修复这个项目中表单重复提交的问题，完成实现并运行相关测试。

使用 cosplay 技能帮我定义一个独立咖啡店的库存与损耗分析角色。请通过多轮对话完成角色设定。

使用 cosplay 技能从产品、设计、研发、销售和客服视角评估这次产品发布，找出取舍并提出下一步行动。

使用 cos-designer 技能设计结账流程，从 cos-coder 视角检查实现约束，并把不清楚的业务规则反馈给 cos-product。
```

在 Codex 中，也可以用 `$` 明确调用技能，例如 `$cos-designer 设计移动端结账流程。`

## 角色如何互相调用

从对结果负责的角色开始即可，每一步都可以直接协作，无需统一经过 `$cosplay` 转发。

1. 主责角色发现可用的 `cos-*` 技能，读取接收角色的 `SKILL.md`。
2. 交接明确的请求：目标、输入、证据与假设、约束、期望交付物和验收条件。
3. 接收角色返回成果、补问缺失信息，或向相关角色反馈问题。例如设计可以请研发检查可实现性，研发也可以把不清楚的业务规则交回产品。
4. 主责角色整合结果并跟踪未决事项。目标技能或工具不可用时，说明缺口并交付可继续使用的交接材料或草稿。

这里的“调用”指助手按交接协议切换到另一职业角色的视角，运用其技能文件中记录的工作方法。实际执行依赖宿主提供的工具和用户已有授权。详见[需求与反馈格式](skills/cosplay/references/enterprise-workflows.md#角色需求与问题反馈)。

## 贴近实际工作的模拟场景

以下均为**模拟演练**，输入和输出用于说明使用方法，包含可复制的提示词、角色协作、问题反馈和验收条件，不代表真实客户案例或已执行的生产操作。

| 使用情境 | 从哪个角色开始 | 演练交付物 |
| --- | --- | --- |
| [把客户的导出需求变成 MVP](skills/cosplay/references/usage-scenarios.md#feature-mvp) | `$cos-product` | 需求范围、界面状态、技术反馈和验收用例 |
| [排查试用用户在导入环节流失](skills/cosplay/references/usage-scenarios.md#trial-activation) | `$cos-growth` | 修正后的漏斗口径与可衡量的实验草案 |
| [为 B2B 客户准备可验证的试点](skills/cosplay/references/usage-scenarios.md#b2b-pilot) | `$cos-sales` | 能力矩阵、POC 范围和客户回复草稿 |
| [创建咖啡店库存专属角色](skills/cosplay/references/usage-scenarios.md#coffee-inventory) | `$cosplay`，随后使用自定义角色 | 角色定义、库存核对和供应商约束 |

## 全部角色与用途

| 技能 | 角色名 | 用途 |
| --- | --- | --- |
| [`$cosplay`](skills/cosplay/SKILL.md) | 角色工坊 | 通过对话定义职业视角和工作方法，组织角色协作。 |
| [`$cos-ceo`](skills/cos-ceo/SKILL.md) | 企业经营负责人 | 公司方向、经营优先级、资源配置和经营复盘。 |
| [`$cos-strategy`](skills/cos-strategy/SKILL.md) | 战略与商业分析师 | 市场机会、竞品、商业模式和战略选项。 |
| [`$cos-pm`](skills/cos-pm/SKILL.md) | 项目交付经理 | 项目计划、里程碑、依赖、风险和变更管理。 |
| [`$cos-product`](skills/cos-product/SKILL.md) | 产品经理 | 需求、PRD、MVP 范围、路线图和产品验收。 |
| [`$cos-researcher`](skills/cos-researcher/SKILL.md) | 用户研究员 | 用户访谈、可用性研究、问卷和研究分析。 |
| [`$cos-designer`](skills/cos-designer/SKILL.md) | 产品与体验设计师 | 界面、交互流程、设计系统、可用性和设计交付。 |
| [`$cos-architect`](skills/cos-architect/SKILL.md) | 软件架构师 | 系统边界、架构决策、接口、数据和迁移方案。 |
| [`$cos-coder`](skills/cos-coder/SKILL.md) | 软件工程师 | 代码实现、缺陷修复、重构和接口集成。 |
| [`$cos-ai-engineer`](skills/cos-ai-engineer/SKILL.md) | AI 应用工程师 | LLM 集成、RAG、Agent、提示词和模型评测。 |
| [`$cos-qa`](skills/cos-qa/SKILL.md) | 质量与测试工程师 | 测试策略、回归、缺陷复现和发布质量。 |
| [`$cos-sre`](skills/cos-sre/SKILL.md) | 可靠性与交付工程师 | 部署、SLO、告警、容量、事故和恢复。 |
| [`$cos-security`](skills/cos-security/SKILL.md) | 安全工程师 | 威胁建模、代码安全审查、权限和整改。 |
| [`$cos-data`](skills/cos-data/SKILL.md) | 数据分析师 | 指标、SQL 分析、漏斗、留存、实验和看板。 |
| [`$cos-brand`](skills/cos-brand/SKILL.md) | 品牌策略师 | 品牌定位、命名、故事、语气和视觉方向。 |
| [`$cos-marketing`](skills/cos-marketing/SKILL.md) | 市场营销经理 | 市场进入、营销战役、渠道、发布和预算。 |
| [`$cos-content`](skills/cos-content/SKILL.md) | 内容策划与编辑 | 文章、官网文案、案例、脚本和内容编辑。 |
| [`$cos-growth`](skills/cos-growth/SKILL.md) | 增长实验负责人 | 漏斗诊断、转化、留存和增长实验。 |
| [`$cos-sales`](skills/cos-sales/SKILL.md) | 销售与商务经理 | 客户发现、商机、销售方案、异议和谈判。 |
| [`$cos-presales`](skills/cos-presales/SKILL.md) | 售前解决方案顾问 | 售前技术交流、方案、演示、RFP 和试点。 |
| [`$cos-customer-success`](skills/cos-customer-success/SKILL.md) | 客户成功经理 | 客户上线、采用、成功计划、复盘和续约风险。 |
| [`$cos-support`](skills/cos-support/SKILL.md) | 客户支持工程师 | 工单、故障排查、回复、升级和帮助文档。 |
| [`$cos-operations`](skills/cos-operations/SKILL.md) | 业务运营经理 | 业务 SOP、服务运营、流程改进和运营指标。 |
| [`$cos-knowledge`](skills/cos-knowledge/SKILL.md) | 知识管理与培训编辑 | 知识库、SOP、培训材料和文档治理。 |
| [`$cos-finance`](skills/cos-finance/SKILL.md) | 财务规划与分析师 | 预算、现金流、单位经济、预测和差异分析。 |
| [`$cos-hr`](skills/cos-hr/SKILL.md) | 组织与人才发展伙伴 | 组织设计、岗位职责、绩效和人才发展。 |
| [`$cos-recruiter`](skills/cos-recruiter/SKILL.md) | 招聘与人才评估专员 | 招聘需求、职位描述、面试和候选人评估。 |
| [`$cos-legal`](skills/cos-legal/SKILL.md) | 法务与合规分析助手 | 合同审阅、隐私合规梳理、法律研究和修订草稿。 |
| [`$cos-procurement`](skills/cos-procurement/SKILL.md) | 采购与供应商管理专员 | 询价、供应商比较、选择和履约评估。 |

## 许可证

本项目采用 [MIT 许可证](../../LICENSE)。

[返回英文首页](../../README.md)。
