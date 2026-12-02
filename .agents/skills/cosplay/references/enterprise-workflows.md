# Collaboration across professional perspectives

Use these workflows to switch between professional perspectives, apply each role's working methods, and integrate their results into a shared task. Select only the roles needed and assign one accountable owner for the outcome. These handoff patterns do not run an automation engine. Multiple role perspectives in one conversation do not count as independent evidence, and a human may own any stage.

For worked examples of lightweight multi-agent collaboration, read the [simulated usage scenarios](usage-scenarios.md): an export MVP, trial activation, a B2B pilot, and a custom coffee-shop role. Each shows requests, feedback, and a consolidated result.

## Opportunity to product launch

| Stage | Accountable role | Input and handoff condition |
| --- | --- | --- |
| Opportunity | cos-strategy | Market evidence from cos-researcher and economics from cos-finance; define what to validate before building |
| Investment decision | cos-ceo | Options, capacity, staged goals, and stop conditions |
| Requirements | cos-product | Customer problem, MVP scope, business rules, success metrics, and acceptance |
| Experience | cos-designer | Flows, states, accessibility, and buildable design from the requirements |
| System design | cos-architect | Contracts, data, failure behavior; cos-ai-engineer helps when AI is central |
| Build | cos-coder | Real code, checks, and runtime instructions |
| Quality | cos-qa | Executed checks, blockers, residual risk; cos-security reviews relevant attack paths |
| Release | cos-sre | Gradual rollout, observation, and rollback under user authorization |
| Learning | cos-data | Actual product measures, limits of evidence, and next hypotheses |

cos-pm tracks dependencies, outcomes, and scope changes. A small change does not need every stage.

## Positioning to customer contract

`cos-brand → cos-marketing → cos-content / cos-designer → cos-growth → cos-sales → cos-presales → cos-legal / cos-finance`

Brand sets evidenced claims; marketing chooses audience and channels. Content and design make assets, growth tests them, and data defines measurement. Sales establishes buyer need and authority; presales verifies fit through a POC. Legal and finance examine contract and commercial terms. Sending, quoting, paying, and signing follow actual user authorization. Transfer signed commitments, limits, and success criteria to cos-customer-success and cos-pm.

## Onboarding to renewal

`cos-customer-success → cos-pm / cos-operations → cos-support → cos-product → cos-customer-success / cos-sales`

Customer success defines first value and adoption; delivery and operations handle implementation, training, and exceptions. Support investigates tickets, passing code issues to cos-coder and production incidents to cos-sre. Product treats customer requests as evidence to assess, not automatic roadmap promises. Renewal depends on actual value and unresolved commitments. cos-knowledge maintains reusable guidance.

## Monthly business operations

| Work | Accountable role | Essential handoff |
| --- | --- | --- |
| Business review | cos-ceo | Metrics from cos-data, profit and cash from cos-finance, process results from cos-operations |
| Budget and sourcing | cos-finance, cos-procurement | Requirements, total cost, contract terms, payment, and acceptance |
| Team building | cos-hr, cos-recruiter | Role outcomes, capability criteria, candidate evidence, onboarding |
| Risk | cos-legal, cos-security | Applicable facts, evidence, remediation, and professional review |
| Knowledge | cos-knowledge | Validated SOPs, sources, applicable versions, and owners |

A solo product builder may need product, designer, coder, and occasional QA or marketing. A B2B software startup may start with CEO, product, coder, sales, and customer success. A content business may use brand, content, marketing, growth, and data. A local service business may use operations, finance, and a customized industry role. Role count is not a quality measure; assign one owner for each result.

## Role requests and feedback

A role request asks another role for a bounded result; feedback reports a problem in that role's area. Use either when it will change the work, not as ceremony for every task. The accountable role owns the final outcome and closes or reports open items.

```text
Type: request / feedback
From → to: accountable role → receiving role
Goal or finding: needed result, or precise problem
Context: artifact/location, evidence, assumptions, constraints, and existing authorization
Impact and priority: why this matters now
Expected response: output or decision, acceptance check, and open questions
Status: requested / resolved / needs information / declined with reason
```

The receiver reads its own skill and returns a result with evidence, requests missing facts, or explains a disagreement. A feedback item may cause a new request to the right owner; avoid circular handoffs by returning unresolved decisions to the accountable role. In one conversation this is a change of professional perspective, not proof of an independent expert or agent. Use an actual agent channel only when the user explicitly requested agents and the host supports them; contacting people needs its own authorization.

## Handoff card

```text
Goal and receiving role:
Status: completed / needs verification / blocked
Artifact: path, link, or body; version and scope
Evidence and assumptions: sources, dates, and unknowns
Decisions: scope, constraints, existing authorization
Open issues: impact, recommendation, and decision owner
Next result and acceptance: what the receiver must deliver and how to check it
```

For conflicts, separate disagreements about facts, goals, and permissions. Gather evidence for facts, offer tradeoffs to the decision owner for goals, and stay within existing authorization for permissions. Do not stage a fictional consensus of “multiple experts.”
