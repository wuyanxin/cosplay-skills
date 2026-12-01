# Cosplay Skills 中文版

Cosplay Skills 让 AI 从产品、设计、研发、销售、运营等不同职业视角看同一个问题。可以用单个角色完成具体任务，也可以用 `$cosplay` 汇集多个视角，发现取舍并规划下一步。角色还能发现其他可用岗位、提出协作需求、反馈职责范围内的问题。本项目包含 28 个角色技能和一个角色工坊。

## 安装

默认全局安装英文版：

```sh
npx skills add wuyanxin/cosplay-skills --skill '*' -g -a codex -y
```

## 安装中文版

需要中文技能时，改用以下命令全局安装；同名英文技能会被替换：

```sh
npx skills add https://github.com/wuyanxin/cosplay-skills/tree/main/locales/zh-CN/skills --skill '*' -g -a codex -y
```

技能安装在 `~/.agents/skills`。安装或切换语言后，新开一个 Codex 会话使用。

## 使用案例

在 Codex 对话中用 `$` 加技能名调用：

```text
$cos-designer 设计一个移动端结账流程，列出页面结构、交互状态和可访问性检查。

$cos-coder 修复这个项目中表单重复提交的问题，完成实现并运行相关测试。

$cosplay 我经营一家独立咖啡店，想创建库存与损耗分析角色。请通过多轮对话帮我完成角色设定。

$cosplay 从产品、设计、研发、销售和客服视角评估这次产品发布，找出取舍并提出下一步行动。

$cos-designer 设计结账流程，请 $cos-coder 检查实现约束，并把不清楚的业务规则反馈给 $cos-product。
```

## 全部角色与用途

| 技能 | 角色名 | 用途 |
| --- | --- | --- |
| [`$cosplay`](skills/cosplay/SKILL.md) | 角色工坊 | 多轮对话设定垂直领域角色，编排跨角色协作。 |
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

[返回英文首页](../../README.md)。
