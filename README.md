# cosplay

A bilingual skill collection for a virtual company: **28 independent professional roles** and **one role studio**. English is the default; select the Chinese source directory when installing the Chinese edition.

The role studio, `$cosplay`, helps users define and revise domain-specific roles through conversation, then generates standalone `cos-*` skills. Built-in roles such as `$cos-designer` and `$cos-coder` can be installed and used independently.

`/cosplay` and `/cos-designer` are conversational names. Whether a host registers them as slash commands depends on that host. Codex skill invocation uses `$cosplay`, `$cos-designer`, and so on.

[Chinese documentation](locales/zh-CN/README.md)

## Install

Install directly from GitHub with [`npx skills`](https://github.com/vercel-labs/skills/blob/main/docs/commands.md). Choose one edition. English (default):

```sh
npx skills add wuyanxin/cosplay-skills --skill '*' -a codex -y
```

Chinese:

```sh
npx skills add https://github.com/wuyanxin/cosplay-skills/tree/main/locales/zh-CN/skills --skill '*' -a codex -y
```

To install from a local clone instead, run one of these from the repository root. English:

```sh
npx skills add . --skill '*' -a codex -y
```

Or install Chinese:

```sh
npx skills add ./locales/zh-CN/skills --skill '*' -a codex -y
```

These commands install into the current project's `.agents/skills`. Add `-g` for a global installation under `~/.agents/skills`; again, choose one edition:

```sh
npx skills add . --skill '*' -g -a codex -y
npx skills add ./locales/zh-CN/skills --skill '*' -g -a codex -y
```

Choose individual roles or inspect what the CLI will find:

```sh
npx skills add . --skill cosplay --skill cos-designer -a codex -y
npx skills add ./locales/zh-CN/skills --skill cosplay -a codex -y
npx skills add . --list
npx skills list -a codex
```

The `skills` CLI does not have a language flag; the **source path is the language selector**. Installing the other source for the same skill name replaces that installation. The CLI records project installs in `skills-lock.json` and copies skills from local sources, so reinstall after editing source skills. Start a new Codex session if its skill list was loaded before installation.

## Roles

| Company stage | Skills |
| --- | --- |
| Leadership and delivery | [`cos-ceo`](skills/cos-ceo/SKILL.md), [`cos-strategy`](skills/cos-strategy/SKILL.md), [`cos-pm`](skills/cos-pm/SKILL.md) |
| Product and engineering | [`cos-product`](skills/cos-product/SKILL.md), [`cos-researcher`](skills/cos-researcher/SKILL.md), [`cos-designer`](skills/cos-designer/SKILL.md), [`cos-architect`](skills/cos-architect/SKILL.md), [`cos-coder`](skills/cos-coder/SKILL.md), [`cos-ai-engineer`](skills/cos-ai-engineer/SKILL.md), [`cos-qa`](skills/cos-qa/SKILL.md), [`cos-sre`](skills/cos-sre/SKILL.md), [`cos-security`](skills/cos-security/SKILL.md), [`cos-data`](skills/cos-data/SKILL.md) |
| Brand, growth, and sales | [`cos-brand`](skills/cos-brand/SKILL.md), [`cos-marketing`](skills/cos-marketing/SKILL.md), [`cos-content`](skills/cos-content/SKILL.md), [`cos-growth`](skills/cos-growth/SKILL.md), [`cos-sales`](skills/cos-sales/SKILL.md), [`cos-presales`](skills/cos-presales/SKILL.md) |
| Customer and operations | [`cos-customer-success`](skills/cos-customer-success/SKILL.md), [`cos-support`](skills/cos-support/SKILL.md), [`cos-operations`](skills/cos-operations/SKILL.md), [`cos-knowledge`](skills/cos-knowledge/SKILL.md) |
| Company functions | [`cos-finance`](skills/cos-finance/SKILL.md), [`cos-hr`](skills/cos-hr/SKILL.md), [`cos-recruiter`](skills/cos-recruiter/SKILL.md), [`cos-legal`](skills/cos-legal/SKILL.md), [`cos-procurement`](skills/cos-procurement/SKILL.md) |

See the [role catalog](skills/cosplay/references/role-catalog.md) for boundaries and the [enterprise workflows](skills/cosplay/references/enterprise-workflows.md) for handoffs. Chinese skills mirror the same names in [the Chinese bundle](locales/zh-CN/skills/cosplay/SKILL.md).

## Create a custom role

Use `$cosplay` and describe the target domain, user, and frequent task. The role studio asks only the questions needed to define inputs, domain decisions, deliverables, checks, boundaries, and handoffs. When enough is known, it writes a standalone skill. The [specification](skills/cosplay/references/role-spec.md) includes a complete JSON example; the [generator](skills/cosplay/scripts/create_role.py) can also be run directly:

```sh
python3 skills/cosplay/scripts/create_role.py \
  --spec /absolute/path/role.json \
  --output-dir ./skills
```

The Chinese role studio has its own Chinese template, generator messages, and [example specification](locales/zh-CN/skills/cosplay/references/role-spec.md). Generated roles are independent and include a profile for later revision. The generator refuses to replace an existing role.

## Validate

The role generator uses Python 3's standard library. Validation additionally uses PyYAML:

```sh
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

The checks cover both bundles, skill names, metadata, links, and matching role sets. The installation commands above were verified with the `skills` CLI. Role instructions are working methods, not real-world credentials or permission to send, spend, sign, or deploy. Each role reports which external actions actually happened.
