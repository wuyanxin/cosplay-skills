# Cosplay Skills

Cosplay is a **lightweight multi-agent approach**: AI switches between professional perspectives, applying each role's working methods to complete a shared task. Product, design, engineering, sales, and operations roles **can call each other** to request work, return results, and send problems back for a decision.

The roles are reusable [Agent Skills](https://agentskills.io/). Use one professional perspective for a focused task, or the `cosplay` skill to define a custom role and organize collaboration. Skills store each role’s focus, working methods, and responsibilities so they can be reused. The collection includes 28 professional roles and one role studio. English is the default; a Chinese edition is available.

By default, collaboration happens through sequential switches between role perspectives in one conversation, sharing its context and artifacts. This lightweight multi-agent approach needs no separate orchestration service. Independent parallel agents require an explicit user request and support from the host; switching roles alone does not create them.

## Install

Install all English skills globally. The installer lets you choose a supported agent, such as Claude Code, Codex, Cursor, Gemini CLI, or OpenCode:

```sh
npx skills add wuyanxin/cosplay-skills --skill '*' -g
```

For a non-interactive install, specify one or more agents with `-a`, such as `-a codex -a claude-code -y`. Installation paths and skill invocation vary by agent; see the installer's [supported agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Start a new agent session if the skills do not appear immediately.

## 安装中文版

如需中文技能，运行以下命令全局安装；同名英文技能会被替换：

```sh
npx skills add https://github.com/wuyanxin/cosplay-skills/tree/main/locales/zh-CN/skills --skill '*' -g
```

查看[中文版 README](locales/zh-CN/README.md)，了解中文角色说明和示例。

## Examples

In a compatible agent, ask it to use a role skill by name. Exact invocation syntax depends on the agent:

```text
Use the cos-designer skill to design a mobile checkout flow with states and accessibility checks.

Use the cos-coder skill to fix duplicate form submissions in this repository and run the relevant tests.

Use the cosplay skill to help me define a coffee-shop inventory and waste role through conversation.

Use the cosplay skill to review this product launch from product, design, engineering, sales, and support perspectives. Identify trade-offs and next steps.

Use the cos-designer skill to design the checkout flow, check implementation constraints from the cos-coder perspective, and send unclear business rules to cos-product.
```

In Codex, you can also invoke a skill explicitly with `$`, for example `$cos-designer Design a mobile checkout flow.`

## How roles call each other

Start with the role responsible for the result. You do not need to route every step through `$cosplay`.

1. The accountable role discovers available `cos-*` skills and reads the receiving role's `SKILL.md`.
2. It passes a scoped request: goal, inputs, evidence and assumptions, constraints, expected output, and acceptance.
3. The receiving role returns its work, asks for missing information, or sends feedback to the relevant role. For example, a designer can ask a coder about feasibility; the coder can return an unclear business rule to product.
4. The accountable role integrates the results and tracks unresolved decisions. If a skill or tool is unavailable, it reports the gap and provides a usable handoff or draft.

Here, a “call” means the assistant switches to another professional perspective and applies the working methods recorded in that role’s skill using this handoff protocol. Execution uses the host's available tools and existing user authorization. See the [request and feedback format](skills/cosplay/references/enterprise-workflows.md#role-requests-and-feedback).

## Realistic usage scenarios

These are **simulated walkthroughs**, with fictional inputs and illustrative outputs. Each includes a copyable prompt, role calls, feedback, and acceptance checks; they are not customer case studies or executed production work.

| Situation | Starting role | What the walkthrough produces |
| --- | --- | --- |
| [Turn a customer export request into an MVP](skills/cosplay/references/usage-scenarios.md#feature-mvp) | `$cos-product` | Scope, interface states, technical feedback, and acceptance cases |
| [Investigate trial users abandoning an import](skills/cosplay/references/usage-scenarios.md#trial-activation) | `$cos-growth` | Corrected funnel definitions and a measurable experiment draft |
| [Prepare a B2B pilot without overpromising](skills/cosplay/references/usage-scenarios.md#b2b-pilot) | `$cos-sales` | Capability matrix, POC scope, and a customer reply draft |
| [Create a coffee-shop inventory role](skills/cosplay/references/usage-scenarios.md#coffee-inventory) | `$cosplay`, then a custom role | Role definition, stock reconciliation, and supplier constraints |

## Built-in roles

| Skill | Role | Use it for |
| --- | --- | --- |
| [`$cosplay`](skills/cosplay/SKILL.md) | Role Studio | Define professional perspectives and working methods through conversation, and coordinate role collaboration. |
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

## License

[MIT License](LICENSE).
