# Realistic usage scenarios

These four walkthroughs show how AI switches between professional perspectives and applies each role's working methods to complete a shared task: Cosplay's lightweight multi-agent approach. All businesses, numbers, dialogue, and results below are fictional examples. No repository was changed, experiment run, customer contacted, or order placed as part of these walkthroughs. “Output” means an illustrative deliverable, not evidence of execution.

In Codex, invoke a role with `$` and its skill name. Start with the accountable role, supply your actual materials, and let it discover available collaborators and read their skills. Role calls below mean switching perspectives and applying the receiving role's working methods sequentially in the same conversation. If a role is unavailable, return a handoff request or draft and identify what could not be invoked. Independent agents require an explicit user request and host support.

| Your need | Start here | Read the walkthrough |
| --- | --- | --- |
| Turn a feature request into a buildable scope | `$cos-product` | [Export MVP](#feature-mvp) |
| Decide what to improve in a trial funnel | `$cos-growth` | [Trial activation](#trial-activation) |
| Make a customer pilot proposal credible | `$cos-sales` | [B2B pilot](#b2b-pilot) |
| Reuse your own industry rules | `$cosplay` | [Coffee inventory](#coffee-inventory) |

<a id="feature-mvp"></a>

## 1. Turn a customer export request into an MVP

**Situation.** A small B2B product team has three support tickets asking for a monthly order export. Users currently copy rows into spreadsheets. There are two developers, an existing filtered order list, and no background-job service. The immediate task is to settle scope before estimating implementation.

**Copyable prompt**

```text
$cos-product Help scope an order-export MVP. Example inputs: three customers
need monthly reconciliation, the order list already has date/status filters,
and two developers maintain the product without a background-job service.
Ask $cos-designer for the flow, $cos-coder for feasibility, and $cos-qa for
acceptance cases. Return unclear rules to product and give me a consolidated
scope with open decisions. Treat all inputs as a simulation; do not promise a date.
```

**Simulated calls and feedback**

| Call | Scoped request or feedback | Returned result and its effect |
| --- | --- | --- |
| `cos-product → cos-designer` | Design filtered CSV export with empty, running, and error states. | A flow with an export button, progress state, and retry action; asks what “all orders” means. |
| `cos-designer → cos-coder` | Check whether the flow fits the current list and infrastructure. | Flags that loading every matching row into one synchronous response needs a measured size limit. Returns the missing limit and permission rule to product. |
| `cos-coder → cos-product` | Decide current page versus all matching rows, access scope, and oversized exports. | Product proposes all matching rows the requester may access, a provisional 5,000-row cap, and a narrow-filters message above the cap. Performance validation remains open. |
| `cos-product → cos-qa` | Review the revised scope for observable acceptance gaps. | Adds a case where an account loses access between opening the page and requesting export. |
| `cos-qa → cos-coder → cos-product` | Require server-side permission checks at export time. | Coder returns an implementation requirement; product incorporates it and keeps technical verification open. |

**Illustrative output**

- MVP: CSV export using the current filters, fixed agreed columns, server-side access checks, empty/error states, and a documented size limit. Scheduled exports and email delivery are deferred.
- Acceptance: with 120 matching orders over several pages, export all 120 authorized rows; with zero matches, show an empty state; above the configured cap, request narrower filters; after access is revoked, return no protected rows.
- Open decision: the 5,000-row cap is a proposal. Engineering must measure payload size and response time before accepting it or recommending an asynchronous design. No code or performance checks have run in this walkthrough.

**What the user gains.** The original “add an export button” request becomes a reviewable scope with technical constraints and acceptance cases. Product owns the result while design, engineering, and QA can call back when a rule is missing.

<a id="trial-activation"></a>

## 2. Investigate trial users abandoning an import

**Situation.** A SaaS founder wants to rewrite the homepage because few trial users reach first value. The supplied example covers 100 new users, each observed for a complete seven days: 80 created a project, 20 clicked import, and 12 successfully imported data. Counts are deduplicated users in the same cohort and ordered funnel; the dashboard incorrectly labels the 20 clicks as successful imports.

**Copyable prompt**

```text
$cos-growth Diagnose this simulated trial funnel before proposing a change.
For the same 100 new users with a complete seven-day observation window,
80 created a project, 20 clicked import, and 12 completed import, in that order.
The dashboard calls the 20 clicks "successful imports". Ask $cos-data to
check the metric and $cos-product and $cos-designer to propose one small
onboarding experiment. Return a draft with a baseline, target, and guardrails.
```

**Simulated calls and feedback**

| Call | Scoped request or feedback | Returned result and its effect |
| --- | --- | --- |
| `cos-growth → cos-data` | Check cohort, event definitions, and the activation baseline. | Activation is 12/100 = 12%; project-to-success is 12/80 = 15%. The 20 clicks measure intent, not completion. |
| `cos-data → cos-product` | Clarify which event means a user has received value. | Product proposes the first successful real-data import within seven days; loading a sample file must have its own event. |
| `cos-product → cos-designer` | Reduce uncertainty before the first real-data import. | Proposes a field-mapping preview, a sample template, and actionable validation errors. |
| `cos-designer → cos-growth` | A sample-only path could increase apparent activation without real use. | Growth keeps sample completion out of the primary metric and asks data to preserve that distinction in reporting. |
| `cos-data → cos-growth` | Traffic and the acceptable detectable effect are not supplied. | Returns the baseline and measurement plan; sample size and duration remain open instead of treating a small trial as proof. |

**Illustrative experiment card**

| Item | Draft decision |
| --- | --- |
| Hypothesis | Explaining required fields before upload may improve successful real-data imports; this is not yet a demonstrated cause of drop-off. |
| Control / treatment | Current onboarding / onboarding with a template, mapping preview, and validation guidance; randomize by account to keep teammates in the same variant. |
| Primary metric | Share of eligible new users completing a first real-data import within seven days; account for account-level assignment in the analysis. |
| Baseline / target | 12% in the supplied fictional cohort / provisional product target of 18%, not a forecast or a statistical decision threshold. |
| Guardrails | Import failure rate and import-related support contacts; agree numerical stop thresholds before launch. |
| Observation and decision | Give every enrolled user seven full days. Ask data to size the test using traffic and an agreed detectable effect; duration and rollout criteria are still to be set. |

**Acceptance.** A reviewer can reproduce the three funnel counts and the 12% baseline, distinguish sample activity from real activation, and identify the missing launch parameters. The output is a diagnosis and experiment draft; there is no claimed lift or live traffic change.

<a id="b2b-pilot"></a>

## 3. Prepare a B2B pilot without overpromising

**Situation.** A sales lead is asked for a two-week knowledge-assistant pilot requiring CSV upload, enterprise SSO, and private deployment. In the fictional supplied capability sheet, CSV is available, SSO is planned with no committed date, and private deployment is undocumented. The customer has not said whether the last two are pilot gates or production requirements.

**Copyable prompt**

```text
$cos-sales Draft a response to a customer requesting a two-week knowledge
assistant pilot with CSV upload, SSO, and private deployment. This is a simulation:
the capability sheet lists CSV as available, SSO as planned without a date,
and has no evidence for private deployment. Ask $cos-presales to define the
POC, $cos-architect to check gaps, and $cos-product for roadmap questions.
Return a capability matrix, scoped pilot, and reply draft without sending it.
```

**Simulated calls and feedback**

| Call | Scoped request or feedback | Returned result and its effect |
| --- | --- | --- |
| `cos-sales → cos-presales` | Turn the request into a demonstrable POC with explicit success criteria. | Separates knowledge-answer quality from deployment and identity requirements; requests capability evidence. |
| `cos-presales → cos-architect` | Check the supplied evidence for SSO and private deployment. | Reports that neither is verified for this pilot; an architecture sketch would not establish availability. |
| `cos-architect → cos-product` | Determine whether a roadmap commitment exists. | Product records SSO as planned without a delivery date and private deployment as requiring assessment. |
| `cos-product → cos-sales` | Resolve whether SSO and private deployment are mandatory to start. | Sales prepares that question for the customer and returns a conditional scope to presales. It does not invent the customer's answer. |
| `cos-presales → cos-sales` | Finalize what can be offered while those questions remain open. | Returns a CSV-based evaluation proposal contingent on an acceptable environment and data; the two-week window is requested, not committed. |

**Illustrative output**

| Requirement | Status supported by the example inputs | Treatment in the proposal |
| --- | --- | --- |
| CSV upload | Available according to the supplied sheet; not tested in this walkthrough | Verify file limits and import behavior during setup. |
| Enterprise SSO | Planned, no date | Excluded from a committed pilot scope; confirm whether it is a prerequisite. |
| Private deployment | Unverified | Request a deployment assessment; do not describe it as supported. |

The POC draft proposes 30 customer-reviewed questions with expected answers and sources, a provisional threshold of 24 correct and supported answers, and explicit handling of questions outside the source material. Dataset, thresholds, environment, staffing, and schedule need agreement before the pilot can start.

Reply draft: “We propose a CSV-based evaluation against agreed questions and sources. SSO has no committed delivery date, and private deployment still requires assessment. Are those prerequisites for the pilot or requirements for a later rollout? Once the scope, environment, and resources are confirmed, we can assess the requested two-week window.”

**Acceptance.** Every requirement has evidence or a visible gap; the reply makes no unsupported capability or date promise; unresolved customer decisions remain with sales. No customer message or POC execution occurs in this walkthrough.

<a id="coffee-inventory"></a>

## 4. Define an inventory assistant for your coffee shop

**Situation.** You run an independent coffee shop and want an assistant familiar with daily shop operations to review ingredient use, waste, and replenishment each week. The custom role `cos-coffee-ops` below illustrates how to shape your own role; it is not a built-in skill.

**First prompt: define the role**

```text
$cosplay I run an independent coffee shop and want an inventory assistant
called cos-coffee-ops. It should work like a careful, practical shop manager:
check weekly ingredient use, flag waste worth investigating, and suggest restocking.
Use plain language. Tell me what to do today, then explain why.
Ask when information is missing, don't guess, and don't place orders for me.
Start with a role card and two example requests.
```

**Example role card**

- **Purpose:** A careful, practical inventory assistant for an independent coffee shop.
- **Responsibilities:** Reconcile ingredient use, flag waste that needs investigation, and suggest replenishment.
- **Working style:** Use sales, stock counts, and waste records; ask the manager when key data is missing.
- **Communication:** Lead with today's actions, then explain the reasoning in plain language. Recommend purchases; the manager decides whether to order.

Two example requests: “Help me understand why milk waste was high this week” and “What data do you need to help me plan weekend restocking?”

To save the role as a reusable skill, see the [role specification and generator](role-spec.md). The next step assumes the role has been created and is available.

**Second prompt: use the role once it is available**

```text
$cos-coffee-ops Reconcile this simulated milk inventory in liters: opening 6,
receipts 12, closing 3, recipe use 12, recorded waste 1.5.
The supplier's minimum order is 12 L, but the manager estimates only 8 L
of additional stock can be used before expiry after allowing for current stock.
Ask $cos-operations for a counting check and $cos-procurement to assess
the minimum order. Return today's actions, calculations, and missing inputs.
```

**Simulated calls and feedback**

| Call | Scoped request or feedback | Returned result and its effect |
| --- | --- | --- |
| `cos-coffee-ops → cos-operations` | Investigate the gap between stock use, recipes, and recorded waste. | Proposes consistent count times, liter conversions, and checks for staff drinks, transfers, and omitted waste. These are possible explanations, not findings. |
| `cos-coffee-ops → cos-procurement` | Compare the 12 L minimum with the provisional 8 L usable replenishment limit. | Flags 4 L above that limit; proposes checking smaller packs or split deliveries, with prices and availability still unknown. |
| `cos-procurement → cos-coffee-ops` | Validate the 8 L limit before selecting an order quantity. | The custom role requests batch expiry, delivery timing, and expected demand; it withholds a precise order recommendation. |
| `cos-coffee-ops → manager` | Consolidate the reconciliation and unresolved purchasing decision. | Returns today's count checks and supplier questions as drafts; no supplier is contacted. |

**Illustrative output**

- Actual stock use: `6 + 12 - 3 = 15 L`. Explained use: `12 + 1.5 = 13.5 L`. Unexplained difference: `15 - 13.5 = 1.5 L`; this does not establish spoilage or employee misconduct.
- Today's actions: align counting units and cutoff times, check missing usage records, and verify expiry and delivery data before selecting an order quantity.
- Purchasing note: a 12 L order exceeds the provisional replenishment limit by 4 L. Smaller packs or split delivery are options to investigate, not confirmed supplier offers.

**Acceptance.** Calculations trace to the provided quantities, unknown causes remain unknown, and the custom role returns procurement feedback to the manager. On a later conversation, read the saved role files and supply fresh business data; the role does not imply automatic cross-chat memory.

## Adapt a walkthrough to your work

Choose one accountable role, replace the fictional inputs with your materials, and specify the result you want. Include any existing authorization. The role can request bounded work and return feedback using the [request and handoff cards](enterprise-workflows.md#role-requests-and-feedback); it should end with the consolidated artifact, evidence, and unresolved decisions.
