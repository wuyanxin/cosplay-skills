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

If OpenCode loads an unexpected language for a skill, see the [bilingual skill troubleshooting guide](docs/opencode-bilingual-skill-check.md). It verifies which file OpenCode 1.19.6 loads in an isolated project.

## Examples

[Which reports still need attention after retries?](docs/batch-handoff/README.md) Try a shift handoff with `cos-data` and `cos-operations`. The example includes a CSV, a plain-language prompt, a goose recipe and a local Python check.

### How much context do two roles use in Claude Code?

For a support escalation, start with `cos-support` to summarize a redacted ticket and `cos-sre` to identify the service metrics needed to check it. If you only need those roles, how much context does the rest of the collection add?

Claude Code 2.1.332 estimated **~100 always-on tokens for the pair** and **~1,560 for all 29 skills**. Both checks used the English skills at [83f2bfa](https://github.com/wuyanxin/cosplay-skills/tree/83f2bfa/skills) and the same temporary plugin name.

<details>
<summary>Compare the two sets without a global install</summary>

Run from the repository root in a POSIX shell with Claude Code available. This copies the skills into temporary directories.

```sh
demo=$(mktemp -d)
mkdir -p "$demo/pair/demo/skills" "$demo/all/demo"
cp -R skills/cos-support skills/cos-sre "$demo/pair/demo/skills/"
cp -R skills "$demo/all/demo/"
for pack in pair all; do
  CLAUDE_CONFIG_DIR="$demo/config" claude --bare --plugin-dir "$demo/$pack/demo" plugin details demo
done
```

Check `Skills (2)` and `Skills (29)`, then compare the two `Always-on` lines. The smaller set omits the other roles, including the role studio. The estimates exclude the additional cost of invoking a skill. No model session ran. Actual usage and billing can vary.

</details>

### Should we roll back the signup page?

Try this with a compatible agent that has [cos-data](skills/cos-data/SKILL.md) and [cos-growth](skills/cos-growth/SKILL.md). Copy the whole prompt. The counts are synthetic.

```text
We redesigned signup between two weeks. Should we roll it back?
Each new visitor counts once, by device at first visit. Each had
24 hours to sign up. These are signups / visitors, with no A/B test.

             Before    After
Desktop      64/80     17/20
Mobile        4/20     20/80

Use cos-data to compare overall and device signup rates. Recalculate
the second week using the first week's device mix. Pass the numbers
to cos-growth for a recommendation, a test and one guardrail.
```

<details>
<summary>Check the math and the decision</summary>

**Overall signup fell from 68% to 37%.** Desktop rose from 80% to 85% and mobile from 20% to 25%. Mobile visitors made up 80% of week two, up from 20%. At the original mix, week two would yield `0.8 × 85% + 0.2 × 25% = 73%`.

The shift toward mobile explains the reversal. The comparison cannot isolate the redesign's effect. Before rolling back on these numbers alone, randomly assign new visitors within each device group to the old or new page. Keep each visitor on one version. Compare 24-hour signup rates and watch the share of visitors seeing a form error.

</details>

[Build a CLI documentation reviewer](docs/cli-docs-review.md) from a reusable JSON specification. The example checks the English and Chinese role creation commands against the scripts and their help output.

For an executed, reproducible example, see [a real QA check of this skill collection](docs/verified-skill-qa-example.md). It shows a copyable `cos-qa` prompt, the commands run, their results, and the limit of the conclusion.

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

## Thinking tools in practice

Use a thinking tool when it improves a specific decision or work product. It structures inquiry and communication; it does not supply missing facts or independently validate a result.

| Method | Use it for | Check the result |
| --- | --- | --- |
| STAR (Situation, Task, Action, Result) | Ask for concrete past behavior in interviews or document a customer outcome. | Verify the action and result against notes, work samples, or customer records. |
| KISS (Keep It Simple) | Remove unnecessary steps or complexity from a workflow, design, or implementation. | Confirm the simpler version still meets requirements, edge cases, and user needs. |
| Pyramid Principle | Lead a memo, proposal, or brief with the decision, then group supporting arguments and evidence. | Check that every claim has support and the reader can act on the conclusion. |
| RACI | Clarify who does work, owns a decision, advises, and is informed at a handoff. | Confirm ownership with the people involved; a chart alone does not assign authority. |
| PDCA (Plan, Do, Check, Act) | Run a measured process or growth improvement cycle. | Compare results with a baseline and decide whether to adopt, change, or stop. |
| 5 Whys | Investigate successive causes of a reproduced issue or incident. | Test each causal link against logs, observations, or a reproduction. |
| MECE | Structure segments or cost drivers without overlap or gaps. | Check coverage and double counting against the underlying records. |
| IRAC (Issue, Rule, Application, Conclusion) | Structure a legal issue analysis. | Verify current rules and facts before drawing a conditional conclusion. |
| STRIDE | Examine applicable threat types at each system trust boundary. | Confirm plausible paths in real code and configuration within authorized scope. |

## Built-in roles

The instruments below are examples of how each role works, not a claim that a connected tool or source is available. The role should inspect accessible primary records, use fitting methods, preserve execution evidence, and check results against an external signal. When a tool is unavailable, it should provide a runnable plan and label unexecuted steps.

| Skill | Role | Use it for | Tools or reasoning methods |
| --- | --- | --- | --- |
| [`$cosplay`](skills/cosplay/SKILL.md) | Role Studio | Define professional perspectives and working methods through conversation, and coordinate role collaboration. | Role interview, tool work card, evidence and acceptance map, and scoped handoff |
| [`$cos-ceo`](skills/cos-ceo/SKILL.md) | Chief Executive | Company direction, priorities, resource choices, and business reviews. | Driver-based operating model, cash runway scenarios, option and opportunity-cost matrix; Pyramid Principle: lead a decision memo with the recommendation, then evidence and tradeoffs |
| [`$cos-strategy`](skills/cos-strategy/SKILL.md) | Strategy Analyst | Market opportunities, competitors, business models, and strategic options. | Market sizing worksheet, competitor evidence table, unit-economics model, and assumption register; MECE: partition market options without overlap before sizing; use the Pyramid Principle to present the decision |
| [`$cos-pm`](skills/cos-pm/SKILL.md) | Delivery Project Manager | Project plans, milestones, dependencies, risks, and delivery changes. | Dependency graph, milestone plan, risk and decision logs, and acceptance checklist; RACI: clarify who executes, owns the decision, advises, and needs updates at disputed handoffs |
| [`$cos-product`](skills/cos-product/SKILL.md) | Product Manager | Requirements, PRDs, MVP scope, roadmaps, and acceptance criteria. | Problem evidence log, opportunity map, priority matrix, PRD, and acceptance cases; KISS: reduce an MVP to the smallest flow that tests the core user problem |
| [`$cos-researcher`](skills/cos-researcher/SKILL.md) | User Researcher | User interviews, usability studies, surveys, and research analysis. | Recruiting criteria, neutral interview guide, observation notes, and evidence map; STAR: when examining a past user event, ask for situation, task, action, and observed result without suggesting an answer |
| [`$cos-designer`](skills/cos-designer/SKILL.md) | Product and Experience Designer | Interfaces, user flows, design systems, usability, and design handoff. | Task flows, wireframes or prototypes, component inventory, and accessibility inspection; KISS: remove steps and states that do not help users finish the task, while keeping necessary feedback and accessibility |
| [`$cos-architect`](skills/cos-architect/SKILL.md) | Software Architect | System boundaries, architecture decisions, APIs, data, and migrations. | System context and data-flow diagrams, architecture decision records, capacity and failure models; KISS: prefer the simplest design meeting measured constraints and record when added complexity becomes necessary |
| [`$cos-coder`](skills/cos-coder/SKILL.md) | Software Engineer | Implementation, bug fixes, refactoring, and API integration. | Repository search, debugger, version-control diff, test runner, and runtime logs; KISS: choose the smallest maintainable change that covers the real failure path and edge cases |
| [`$cos-ai-engineer`](skills/cos-ai-engineer/SKILL.md) | AI Application Engineer | LLM integration, RAG, agents, prompts, and model evaluation. | Evaluation datasets, retrieval diagnostics, trace logs, and cost/latency measurements; KISS: first test a simple deterministic or single-model baseline before adding agents or retrieval stages |
| [`$cos-qa`](skills/cos-qa/SKILL.md) | Quality Engineer | Test strategy, regression, defect reproduction, and release quality. | Risk matrix, test cases, test runner, defect reproductions, and result log; 5 Whys: investigate a reproduced failure with evidence at each causal step, then test the proposed cause |
| [`$cos-sre`](skills/cos-sre/SKILL.md) | Site Reliability Engineer | Deployments, SLOs, alerts, capacity, incidents, and recovery. | SLO and error-budget model, logs/metrics/traces, runbook, and deployment timeline; 5 Whys: trace incident causes without blame; use PDCA to validate corrective actions after recovery |
| [`$cos-security`](skills/cos-security/SKILL.md) | Security Engineer | Threat modeling, code security review, access control, and remediation. | Threat model, data-flow diagram, code/config review, and minimal safe reproduction; STRIDE: inspect trust boundaries and trace plausible paths |
| [`$cos-data`](skills/cos-data/SKILL.md) | Data Analyst | Metrics, SQL analysis, funnels, retention, experiments, and dashboards. | SQL or scripts, metric dictionary, data-quality checks, and statistical models; MECE: make segment definitions mutually exclusive and collectively cover the intended population before comparison |
| [`$cos-brand`](skills/cos-brand/SKILL.md) | Brand Strategist | Positioning, naming, brand story, voice, and visual direction. | Positioning map, message hierarchy, name comparison matrix, and claim inventory; Pyramid Principle: put the core promise above supporting benefits and proof in the message hierarchy |
| [`$cos-marketing`](skills/cos-marketing/SKILL.md) | Marketing Manager | Go-to-market plans, campaigns, channels, launches, and budgets. | Buyer-journey map, channel plan, campaign brief, attribution and funnel model; Pyramid Principle: lead a campaign brief with the audience decision and supporting evidence |
| [`$cos-content`](skills/cos-content/SKILL.md) | Content Strategist and Editor | Articles, website copy, case studies, scripts, and editing. | Source ledger, editorial outline, fact-check list, and channel-specific drafts; Pyramid Principle: state the reader-facing conclusion, then organize supporting points and source evidence |
| [`$cos-growth`](skills/cos-growth/SKILL.md) | Growth Experiment Lead | Funnel diagnosis, conversion, retention, and growth experiments. | Event schema, funnel and cohort queries, experiment design, and guardrail dashboard; PDCA: plan a falsifiable experiment, run it, check the measured effect, and adapt the next iteration |
| [`$cos-sales`](skills/cos-sales/SKILL.md) | Sales and Business Development Manager | Customer discovery, opportunities, proposals, objections, and negotiation. | Discovery guide, stakeholder map, value model, opportunity record, and mutual action plan; STAR: turn a claimed customer success into a concrete situation, task, action, and verified result |
| [`$cos-presales`](skills/cos-presales/SKILL.md) | Presales Solutions Consultant | Technical discovery, solution briefs, demos, RFPs, and pilots. | Requirements traceability matrix, architecture sketch, demo script, and POC scorecard; Pyramid Principle: lead a proposal with the customer outcome, then map requirements to proof and gaps |
| [`$cos-customer-success`](skills/cos-customer-success/SKILL.md) | Customer Success Manager | Onboarding, adoption, success plans, business reviews, and renewal risk. | Success plan, adoption cohort, usage records, commitment log, and health-signal model; STAR: document a customer outcome with its starting situation, agreed task, actions, and measured result |
| [`$cos-support`](skills/cos-support/SKILL.md) | Customer Support Engineer | Support tickets, troubleshooting, replies, escalation, and help articles. | Ticket timeline, error logs, reproduction steps, knowledge base, and escalation packet; 5 Whys: after restoring service, test successive cause hypotheses against logs and reproduction evidence |
| [`$cos-operations`](skills/cos-operations/SKILL.md) | Business Operations Manager | Business SOPs, service operations, process improvement, and metrics. | Process map, SOP, exception log, queue and cycle-time measures; RACI: assign process handoffs; PDCA: pilot a change and compare measured results before standardizing it |
| [`$cos-knowledge`](skills/cos-knowledge/SKILL.md) | Knowledge Management Editor | Knowledge bases, SOPs, training materials, and document governance. | Source inventory, document map, search-term list, and task-based article template; KISS: make each procedure the shortest complete path, then test whether a user can follow it |
| [`$cos-finance`](skills/cos-finance/SKILL.md) | Financial Planning Analyst | Budgets, cash flow, unit economics, forecasts, and variance analysis. | Reconciliation worksheet, driver model, cash-flow forecast, and sensitivity analysis; MECE: separate price, volume, mix, and timing drivers so a variance is not counted twice |
| [`$cos-hr`](skills/cos-hr/SKILL.md) | People and Organization Partner | Organization design, role definitions, performance, and development. | Responsibility map, decision-rights matrix, role scorecard, and bias review; RACI: specify decision rights and handoffs; STAR: gather concrete behavior before performance judgments |
| [`$cos-recruiter`](skills/cos-recruiter/SKILL.md) | Recruiting Specialist | Job descriptions, interviews, scorecards, and candidate assessment. | Job scorecard, structured interview guide, work sample, and calibrated rubric; STAR: ask for a past situation, task, action, and result, then score evidence with the same rubric |
| [`$cos-legal`](skills/cos-legal/SKILL.md) | Legal and Compliance Analyst | Contract review, privacy mapping, legal research, and revision drafts. | Clause matrix, obligation and data-flow maps, redline, and authoritative-source register; IRAC: state the issue, verified rule, application to facts, and conditional conclusion |
| [`$cos-procurement`](skills/cos-procurement/SKILL.md) | Procurement Specialist | Sourcing, quote comparison, vendor selection, and supplier evaluation. | Comparable quote matrix, total-cost model, supplier risk register, and acceptance plan; MECE: separate purchase, implementation, operation, renewal, and exit costs before comparing total cost |

## License

[MIT License](LICENSE).
