# Cosplay Skills

A collection of 28 independent professional skills and one role studio for a virtual company. The default skills are in English; a Chinese edition is available.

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

$cosplay Staff a five-person B2B software team from discovery through launch.
```

## Built-in roles

| Skill | Use it for |
| --- | --- |
| [`$cosplay`](skills/cosplay/SKILL.md) | Define custom domain roles through conversation and organize cross-role work. |
| [`$cos-ceo`](skills/cos-ceo/SKILL.md) | Company direction, priorities, resource choices, and business reviews. |
| [`$cos-strategy`](skills/cos-strategy/SKILL.md) | Market opportunities, competitors, business models, and strategic options. |
| [`$cos-pm`](skills/cos-pm/SKILL.md) | Project plans, milestones, dependencies, risks, and delivery changes. |
| [`$cos-product`](skills/cos-product/SKILL.md) | Requirements, PRDs, MVP scope, roadmaps, and acceptance criteria. |
| [`$cos-researcher`](skills/cos-researcher/SKILL.md) | User interviews, usability studies, surveys, and research analysis. |
| [`$cos-designer`](skills/cos-designer/SKILL.md) | Interfaces, user flows, design systems, usability, and design handoff. |
| [`$cos-architect`](skills/cos-architect/SKILL.md) | System boundaries, architecture decisions, APIs, data, and migrations. |
| [`$cos-coder`](skills/cos-coder/SKILL.md) | Implementation, bug fixes, refactoring, and API integration. |
| [`$cos-ai-engineer`](skills/cos-ai-engineer/SKILL.md) | LLM integration, RAG, agents, prompts, and model evaluation. |
| [`$cos-qa`](skills/cos-qa/SKILL.md) | Test strategy, regression, defect reproduction, and release quality. |
| [`$cos-sre`](skills/cos-sre/SKILL.md) | Deployments, SLOs, alerts, capacity, incidents, and recovery. |
| [`$cos-security`](skills/cos-security/SKILL.md) | Threat modeling, code security review, access control, and remediation. |
| [`$cos-data`](skills/cos-data/SKILL.md) | Metrics, SQL analysis, funnels, retention, experiments, and dashboards. |
| [`$cos-brand`](skills/cos-brand/SKILL.md) | Positioning, naming, brand story, voice, and visual direction. |
| [`$cos-marketing`](skills/cos-marketing/SKILL.md) | Go-to-market plans, campaigns, channels, launches, and budgets. |
| [`$cos-content`](skills/cos-content/SKILL.md) | Articles, website copy, case studies, scripts, and editing. |
| [`$cos-growth`](skills/cos-growth/SKILL.md) | Funnel diagnosis, conversion, retention, and growth experiments. |
| [`$cos-sales`](skills/cos-sales/SKILL.md) | Customer discovery, opportunities, proposals, objections, and negotiation. |
| [`$cos-presales`](skills/cos-presales/SKILL.md) | Technical discovery, solution briefs, demos, RFPs, and pilots. |
| [`$cos-customer-success`](skills/cos-customer-success/SKILL.md) | Onboarding, adoption, success plans, business reviews, and renewal risk. |
| [`$cos-support`](skills/cos-support/SKILL.md) | Support tickets, troubleshooting, replies, escalation, and help articles. |
| [`$cos-operations`](skills/cos-operations/SKILL.md) | Business SOPs, service operations, process improvement, and metrics. |
| [`$cos-knowledge`](skills/cos-knowledge/SKILL.md) | Knowledge bases, SOPs, training materials, and document governance. |
| [`$cos-finance`](skills/cos-finance/SKILL.md) | Budgets, cash flow, unit economics, forecasts, and variance analysis. |
| [`$cos-hr`](skills/cos-hr/SKILL.md) | Organization design, role definitions, performance, and development. |
| [`$cos-recruiter`](skills/cos-recruiter/SKILL.md) | Job descriptions, interviews, scorecards, and candidate assessment. |
| [`$cos-legal`](skills/cos-legal/SKILL.md) | Contract review, privacy mapping, legal research, and revision drafts. |
| [`$cos-procurement`](skills/cos-procurement/SKILL.md) | Sourcing, quote comparison, vendor selection, and supplier evaluation. |
