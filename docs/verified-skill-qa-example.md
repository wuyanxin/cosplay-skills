# A real skill-collection QA check

This is a reproducible use of `cos-qa` on this repository, recorded on 2026-12-04. It is for maintainers of Agent Skills collections who need a quick release check. The result below comes from commands run against this repository; it is not a customer story or a simulated conversation.

## Try it in a compatible agent

Install the collection as described in the [README](../README.md), open a checkout of this repository, and ask:

> Use the `cos-qa` skill to assess whether this Agent Skills collection is ready to publish. Check the English and Chinese skill bundles, metadata, and local documentation links. Run the repository's validator and tests. Report executed checks, results, and what remains unverified. Do not claim that a passing local check proves installation in every agent.

The way to invoke a skill differs by host. This prompt names the skill in plain language; in Codex, `$cos-qa` is also supported.

## What was actually checked

The release risk here is that a user installs an incomplete or malformed skill bundle, or follows a broken local documentation link. Following `cos-qa`'s risk-based workflow, I checked the stable repository invariants before making a recommendation:

| Check | Command or source | Observed result |
| --- | --- | --- |
| English and Chinese bundle parity, skill names, YAML metadata, unfilled placeholders, local Markdown links | `python3 scripts/validate_skills.py` | Pass: 58 skills total, 29 in each language |
| Role creation and repository regression tests | `python3 -m pytest -q` | Pass: 8 tests and 15 subtests |

These checks ran successfully on 2026-12-04. The validator's exact output was:

```text
Passed: 58 skills across English and Chinese; names, metadata, parity, placeholders, and local links
```

The assessment is **pass for the checked repository invariants**. The commands do not test installation or invocation inside Claude Code, Codex, Cursor, Gemini CLI, or OpenCode. Those host-specific paths should be checked separately before claiming an end-to-end install result.

To repeat the check after editing a skill, run both commands from the repository root and compare the new output. A failure should include the affected skill or link, the command output, and a reproduction step before assigning a release blocker.
