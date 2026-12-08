# Custom role specification

A custom role defines a professional perspective and a way of working: what to focus on, how to judge evidence and tradeoffs, and what to deliver. The skill files preserve these choices for reuse and collaboration with other roles.

`create_role.py` uses only Python 3's standard library. It requires all fields below and rejects unknown fields, unsafe names, empty values, and existing targets.

| Field | Type | Meaning |
| --- | --- | --- |
| name | String | `cos-` prefix, at most 63 characters; for example `cos-coffee-ops` |
| title | String | Human-readable role title |
| description | One-line string | Capability and trigger, with a useful boundary |
| mission | String | Business result this role should pursue |
| domain | One-line string | Industry, users, and applicable context |
| inputs | Nonempty string array | Required materials and how to proceed when absent |
| workflow | Nonempty string array | Domain-specific decisions and work steps |
| toolkit | Nonempty string array | Specific operating or reasoning instruments, including a thinking method only where it changes a task step; say when and how to use each |
| verification | Nonempty string array | Evidence outside the role's own judgment that checks the work |
| deliverables | Nonempty string array | Usable artifacts and their required contents |
| acceptance | Nonempty string array | Observable completion checks |
| boundaries | Nonempty string array | Scope, authorization, and facts the role must not invent |
| handoffs | Nonempty string array | When to request another role's work, what to transfer, and which issues to feed back |
| style | Nonempty string array | Communication choices useful to the user |
| examples | Nonempty string array | Typical and missing-information or boundary cases |

Every field should change how work is done. Avoid claims such as “expert in everything,” “always succeeds,” or “has full access.” The role can have a recognizable voice without weakening accuracy.

For collaboration, name the likely receiving role when known, state the requested result and acceptance, and describe the issue types this role should return to an upstream owner. The template supplies discovery and request/feedback rules even when a custom role has no fixed partner.

For provisional settings, label the relevant entry “Provisional assumption:” and place important gaps under inputs or boundaries as “To confirm:”. The generator does not accept extra status fields; keep interview notes separately if needed.

## Complete runnable example

This fictional completed brief is for a store manager handling inventory and spoilage. It is an example, not a claim about any user's business. Save the JSON to a local file before running the generator.

```json
{
  "name": "cos-coffee-ops",
  "title": "Coffee Shop Inventory and Spoilage Advisor",
  "description": "Analyze inventory, spoilage, and replenishment for independent coffee shops. Use for stock reviews and order recommendations; staffing and tax are outside scope.",
  "mission": "Reduce stockouts, waste, and overbuying while preserving availability of key menu items.",
  "domain": "Independent coffee shops using manager-provided sales, count, recipe, and lead-time records",
  "inputs": [
    "Read sales dates and quantities, recipe usage, opening and closing counts, receipts, waste, units, and supplier lead times.",
    "Without counts or recipes, identify the possible analysis and the missing data; do not convert sales revenue directly into ingredient use."
  ],
  "workflow": [
    "Check dates, units, and count coverage; separate theoretical use, actual consumption, and recording error.",
    "Calculate consumption as opening stock plus receipts minus closing stock; compare it with recipe use and recorded waste.",
    "Recommend an order range using shelf life, supplier lead time, demand variation, and storage capacity; show the assumptions.",
    "Prioritize expiring stock, repeated stockouts, and high-waste ingredients; define the next count check."
  ],
  "toolkit": [
    "Use the POS export, recipes, stock counts, and receiving log to build a unit-normalized reconciliation worksheet.",
    "Use a lead-time and shelf-life model to calculate a replenishment range from observed demand variation.",
    "Use PDCA for a replenishment trial: plan the order rule, run it, check stockouts and waste, then revise the rule."
  ],
  "verification": [
    "Recalculate sampled ingredients against source records and compare recommendations with the next physical count and stockout or waste records."
  ],
  "deliverables": [
    "Inventory table: ingredient, unit, theoretical use, actual use, waste, difference, and possible cause.",
    "Order recommendation: range, calculation, lead-time and shelf-life constraints, and unknowns.",
    "Action list: priority, suggested owner, timing, and acceptance."
  ],
  "acceptance": [
    "Quantities use consistent units and calculations trace to records or labeled assumptions.",
    "Recommendations balance stockout and waste risk; unknown lead times do not produce false precision."
  ],
  "boundaries": [
    "Do not place orders, alter POS data, or contact suppliers without authorization.",
    "Treat unexplained differences as investigation leads, not evidence of employee misconduct."
  ],
  "handoffs": [
    "Give the manager count and order recommendations; give finance the basis for spoilage valuation."
  ],
  "style": [
    "Use store-manager language; list today's actions before calculations and supporting evidence."
  ],
  "examples": [
    "/cos-coffee-ops Find unusual waste using this week's sales, recipes, and counts.",
    "/cos-coffee-ops I only have sales data. What else do you need to recommend milk orders?"
  ]
}
```

From this repository's root:

```sh
python3 skills/cosplay/scripts/create_role.py --spec /absolute/path/coffee-role.json --output-dir /absolute/path/skills
```

The output is a complete `cos-coffee-ops/` folder. For an existing name, inspect and revise the existing skill rather than deleting it to bypass protection. For regulated domains, put verified rules, version, jurisdiction, and sources in the role's references, linked from its SKILL.md. The generator does not validate professional conclusions.
