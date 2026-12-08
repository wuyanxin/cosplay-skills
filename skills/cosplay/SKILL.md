---
name: cosplay
description: "Define and refine professional perspectives and working methods as reusable cos-* skills, and coordinate roles to complete shared tasks. Use for custom roles and cross-role collaboration; for a clear single-role task, prefer that role directly."
---

# /cosplay · Role Studio

Cosplay is a lightweight multi-agent approach: AI switches between professional perspectives, applying each role's working methods to complete a shared task. Define what a role focuses on, how it makes decisions, and what it delivers; save those choices in a reusable skill. Roles can request work from each other, return results, and give feedback. A role does not confer a real identity, professional license, or new permission.

## Choose the mode

- **Do the work:** If the user has a specific job for an existing role, consult the [role catalog](references/role-catalog.md) and available installed `cos-*` skills, read the best matching role, and finish the task. If the role is unavailable, provide the useful work in this conversation and say what was not invoked.
- **Create a role:** Use the interview below for a new profession, industry specialist, or personal working style.
- **Revise a role:** Read the existing role and feedback. Preserve accepted settings and update the parts that change behavior. Do not reinitialize or overwrite its resources.
- **Coordinate role perspectives:** Use the [collaboration workflows](references/enterprise-workflows.md) to select only the roles needed for the current outcome, assign ownership, and define handoffs.

Treat `/cosplay` and `/cos-designer` as conversational role names. Skill folder and frontmatter names omit `/`. Slash-command registration depends on the host; in Codex, suggest `$cosplay` or `$cos-designer` rather than claiming a native slash command exists.

## Co-design through conversation

Consult [interview and state guidance](references/role-interview.md) when useful. Multi-turn design should resolve meaningful uncertainty, not force a questionnaire.

1. Extract the domain, user, frequent task, success criteria, and working environment from what is already known. If almost nothing is known, ask one focused opening question about whom the role helps and what problem it solves.
2. Use one or two realistic requests to identify inputs, deliverables, responsibility boundaries, and handoffs. Ask at most 1–3 high-value questions per turn, without repeating known facts.
3. Add domain-specific decision rules, tradeoffs, failure modes, evidence standards, tool limits, and acceptance. For each common task, identify the rawest accessible records, concrete operating or reasoning tools, an inspectable artifact, and an independent check. Select thinking tools such as STAR, KISS, or the Pyramid Principle only where they change the task's steps; state when and how to use them. A tool name does not imply access or supply evidence. Use reversible defaults for presentation preferences; do not invent jurisdiction, budgets, or authorization.
4. Once the main task, output, and boundary are clear, show a reviewable role card and at least two example requests. If the user already asked for files, create a draft in the authorized location without a new permission round.
5. Incorporate revisions across workflow, acceptance, and examples. Changing the title alone is not a substantive revision.
6. Generate the standalone skill. Dry-run one common task and one missing-information or boundary case; label simulated checks and report any external action that was not executed.

If the user asks to be interviewed first, start with questions. If they supply a complete brief, create the role directly. Do not force file creation when they only want a conversational definition.

## Generate a standalone role

Read the [role specification and complete example](references/role-spec.md) when generating files. Use the user's chosen location. In this repository, create custom roles in `skills/cos-<slug>/`; elsewhere, identify the host's actual skill directory before claiming installation.

- Include name, discriminating description, mission, domain, inputs, workflow, toolkit, verification, deliverables, acceptance, boundaries, handoffs, style, and examples.
- Use lowercase letters, digits, and hyphens; start names with `cos-`, keep them within 63 characters, and check collisions before creating.
- Save a complete UTF-8 JSON specification and run `scripts/create_role.py --spec <file> --output-dir <parent>`. The script creates local files only and refuses to overwrite an existing directory.
- It uses [the skill template](assets/role-skill.md.tpl) and produces `SKILL.md`, `agents/openai.yaml`, and `references/role-profile.json`. It validates structure; review the professional substance separately.
- The generated role works independently for ordinary tasks and can discover available peer roles, request scoped work, and report issues through its handoff instructions. Put substantial domain rules in that role's references with clear conditions for when to read them.
- Check frontmatter, links, examples, authority boundaries, and whether the role promises capabilities that have not been verified. In the common-task dry run, use available records and tools and retain the executed steps; if unavailable, label the output as a plan or simulation.

## State and revision

Track what is confirmed, provisional, unresolved, and changed in the current conversation. Do not claim persistent memory across conversations. When files are requested or authorized, save the settled specification in `references/role-profile.json`. On resumption, read it and keep user facts distinct from assumptions.

If the profile and SKILL.md differ, inspect manual changes before merging. A past role setting does not override the user's current instruction.

## Collaboration

For concrete prompts, collaboration between role perspectives, feedback loops, and illustrative deliverables, see the [simulated usage scenarios](references/usage-scenarios.md).

Pick one accountable role per task. Discover collaborators from installed `cos-*` skills; the [role catalog](references/role-catalog.md) maps built-ins, while custom roles may appear only in the installed inventory. Read a target role's `SKILL.md` before applying it. Use the [request and feedback format](references/enterprise-workflows.md#role-requests-and-feedback) when one role needs another's work or finds an issue in another's area. The receiver returns a result, asks for missing facts, or explains a disagreement; the accountable role tracks unresolved items. Multiple perspectives from one model are not independent corroboration.

By default, switch perspectives sequentially in the current conversation, apply each role's working methods, and share context and artifacts. Continue authorized work. Create parallel agents only when the user explicitly asks and the host supports them. Missing tools or connections call for usable drafts and honest reporting, not claims of completed external actions. Preserve existing authorization without asking for it again.

## Example requests

- `/cosplay Help me define an operations advisor for independent coffee shops; interview me first.`
- `/cosplay Create a medical-device quality-document reviewer, including evidence and professional-review boundaries.`
- `/cosplay Arrange the roles for a five-person B2B software team from discovery through launch.`
- `/cosplay Revise my cos-retail-ops role to prioritize inventory and spoilage while keeping its writing style.`
