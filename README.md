# Cosplay Skills

Cosplay Skills helps AI examine a problem through different professional perspectives, such as product, design, engineering, sales, and operations. Use one role for a focused task, or `$cosplay` to bring several viewpoints together, expose trade-offs, and plan next steps. Roles can find available peers, request work, and report issues across responsibilities. The collection includes 28 role skills and one role studio. English is the default; a Chinese edition is available.

## Install

Install all English skills globally for Codex:

```sh
npx skills add wuyanxin/cosplay-skills --skill '*' -g -a codex -y
```

The skills are installed in `~/.agents/skills`. Start a new Codex session after installation.

## 安装中文版

如需中文技能，运行以下命令全局安装；同名英文技能会被替换：

```sh
npx skills add https://github.com/wuyanxin/cosplay-skills/tree/main/locales/zh-CN/skills --skill '*' -g -a codex -y
```

查看[中文版 README](locales/zh-CN/README.md)，了解中文角色说明和示例。

## Examples

In Codex, invoke a skill with `$` followed by its name:

```text
$cos-designer Design a mobile checkout flow with states and accessibility checks.

$cos-coder Fix duplicate form submissions in this repository and run the relevant tests.

$cosplay Help me define a coffee-shop inventory and waste role through conversation.

$cosplay Review this product launch from product, design, engineering, sales, and support perspectives. Identify trade-offs and next steps.

$cos-designer Design the checkout flow, ask $cos-coder to check implementation constraints, and send any unclear business rules to $cos-product.
```

## Built-in roles

| Skill | Role | Use it for |
| --- | --- | --- |
| [`$cosplay`](skills/cosplay/SKILL.md) | Role Studio | Define custom domain roles through conversation and organize cross-role work. |
| [`$cos-ceo`](skills/cos-ceo/SKILL.md) | Chief Executive | Company direction, priorities, resource choices, and business reviews. |
| [`$cos-strategy`](skills/cos-strategy/SKILL.md) | Strategy Analyst | Market opportunities, competitors, business models, and strategic options. |
| [`$cos-pm`](skills/cos-pm/SKILL.md) | Delivery Project Manager | Project plans, milestones, dependencies, risks, and delivery changes. |
| [`$cos-product`](skills/cos-product/SKILL.md) | Product Manager | Requirements, PRDs, MVP scope, roadmaps, and acceptance criteria. |
| [`$cos-researcher`](skills/cos-researcher/SKILL.md) | User Researcher | User interviews, usability studies, surveys, and research analysis. |
| [`$cos-designer`](skills/cos-designer/SKILL.md) | Product and Experience Designer | Interfaces, user flows, design systems, usability, and design handoff. |
| [`$cos-architect`](skills/cos-architect/SKILL.md) | Software Architect | System boundaries, architecture decisions, APIs, data, and migrations. |
| [`$cos-coder`](skills/cos-coder/SKILL.md) | Software Engineer | Implementation, bug fixes, refactoring, and API integration. |
| [`$cos-ai-engineer`](skills/cos-ai-engineer/SKILL.md) | AI Application Engineer | LLM integration, RAG, agents, prompts, and model evaluation. |
| [`$cos-qa`](skills/cos-qa/SKILL.md) | Quality Engineer | Test strategy, regression, defect reproduction, and release quality. |
| [`$cos-sre`](skills/cos-sre/SKILL.md) | Site Reliability Engineer | Deployments, SLOs, alerts, capacity, incidents, and recovery. |
| [`$cos-security`](skills/cos-security/SKILL.md) | Security Engineer | Threat modeling, code security review, access control, and remediation. |
| [`$cos-data`](skills/cos-data/SKILL.md) | Data Analyst | Metrics, SQL analysis, funnels, retention, experiments, and dashboards. |
| [`$cos-brand`](skills/cos-brand/SKILL.md) | Brand Strategist | Positioning, naming, brand story, voice, and visual direction. |
| [`$cos-marketing`](skills/cos-marketing/SKILL.md) | Marketing Manager | Go-to-market plans, campaigns, channels, launches, and budgets. |
| [`$cos-content`](skills/cos-content/SKILL.md) | Content Strategist and Editor | Articles, website copy, case studies, scripts, and editing. |
| [`$cos-growth`](skills/cos-growth/SKILL.md) | Growth Experiment Lead | Funnel diagnosis, conversion, retention, and growth experiments. |
| [`$cos-sales`](skills/cos-sales/SKILL.md) | Sales and Business Development Manager | Customer discovery, opportunities, proposals, objections, and negotiation. |
| [`$cos-presales`](skills/cos-presales/SKILL.md) | Presales Solutions Consultant | Technical discovery, solution briefs, demos, RFPs, and pilots. |
| [`$cos-customer-success`](skills/cos-customer-success/SKILL.md) | Customer Success Manager | Onboarding, adoption, success plans, business reviews, and renewal risk. |
| [`$cos-support`](skills/cos-support/SKILL.md) | Customer Support Engineer | Support tickets, troubleshooting, replies, escalation, and help articles. |
| [`$cos-operations`](skills/cos-operations/SKILL.md) | Business Operations Manager | Business SOPs, service operations, process improvement, and metrics. |
| [`$cos-knowledge`](skills/cos-knowledge/SKILL.md) | Knowledge Management Editor | Knowledge bases, SOPs, training materials, and document governance. |
| [`$cos-finance`](skills/cos-finance/SKILL.md) | Financial Planning Analyst | Budgets, cash flow, unit economics, forecasts, and variance analysis. |
| [`$cos-hr`](skills/cos-hr/SKILL.md) | People and Organization Partner | Organization design, role definitions, performance, and development. |
| [`$cos-recruiter`](skills/cos-recruiter/SKILL.md) | Recruiting Specialist | Job descriptions, interviews, scorecards, and candidate assessment. |
| [`$cos-legal`](skills/cos-legal/SKILL.md) | Legal and Compliance Analyst | Contract review, privacy mapping, legal research, and revision drafts. |
| [`$cos-procurement`](skills/cos-procurement/SKILL.md) | Procurement Specialist | Sourcing, quote comparison, vendor selection, and supplier evaluation. |
