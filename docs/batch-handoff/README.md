# Five failed rows. Which reports need attention?

Each report should arrive once. The delivery service can retry, and log entries can arrive out of order. Sending every failed row again could deliver the same report twice. Try this shift handoff with the eight synthetic rows in [events.csv](events.csv).

[cos-data](../../skills/cos-data/SKILL.md) reconstructs one state per job. [cos-operations](../../skills/cos-operations/SKILL.md) takes that evidence and names the next check for each open item. Both work in sequence in one conversation.

## Try it with a compatible agent

With both skills available, attach or paste the CSV and use this prompt. Skill invocation varies by host.

> Which reports need attention? Use cos-data to count failed rows, then group by job. For the highest numeric attempt per job, list all distinct results. Give that table to cos-operations. Clear jobs with only `ok`, review jobs with only `failed`, and hold conflicting results. For each open job suggest an owner and a check before resending. Account for every job. Take no external action.

## Preview the input in goose

The [goose recipe](delivery.yaml) takes a file parameter. With the goose CLI installed, start at the root of a checkout of this repository in a POSIX shell. These commands use a temporary project and the two English skills.

```sh
demo=$(mktemp -d)
mkdir -p "$demo/.agents/skills"
cp -R skills/cos-data skills/cos-operations "$demo/.agents/skills/"
cp docs/batch-handoff/delivery.yaml docs/batch-handoff/events.csv docs/batch-handoff/check.py "$demo/"
cd "$demo"
goose skills list
goose recipe validate delivery.yaml
goose run --recipe delivery.yaml --params events=events.csv --explain
goose run --recipe delivery.yaml --params events=events.csv --render-recipe
```

Look for both skill names and check their locations. In goose 1.64.0, `--explain` showed the file parameter. The rendered recipe included all eight rows in the prompt. Use synthetic or redacted files because the preview itself can expose their contents.

<details>
<summary>Why the recipe uses <code>indent(2)</code></summary>

The CSV sits inside a YAML block indented by two spaces. The spaces before `{{ events }}` only indent the first line of the file. The [indent filter](https://goose-docs.ai/docs/guides/recipes/recipe-reference/) keeps subsequent lines inside the block too.

To see the difference, run these commands in the temporary project. The last command is expected to fail.

```sh
sed 's/ | indent(2)//' delivery.yaml > plain.yaml
goose recipe validate plain.yaml
goose run --recipe plain.yaml --params events=events.csv --explain
goose run --recipe plain.yaml --params events=events.csv --render-recipe
```

Both templates passed validation and `--explain`. The plain version rendered a one-line file, but the multi-line CSV produced `could not find expected ':'`. With `{{ events | indent(2) }}`, the parsed prompt contained the header and all eight data rows. Two runs on goose 1.64.0 gave the same results.

</details>

If you want a model to perform the handoff, first review the rendered prompt. With goose configured and the [Skills extension](https://goose-docs.ai/docs/guides/context-engineering/using-skills/) enabled, run `goose run --recipe delivery.yaml --params events=events.csv`. This sends the input to the configured model and may incur usage charges.

## Check the decision locally

Run `python3 check.py` beside the CSV. The [checker](check.py) uses only the Python standard library. It produced these counts and dispositions for the sample.

```text
8 rows, 5 failed rows, 4 jobs
A17  attempt 2  clear
B02  attempt 1  review
C88  attempt 1  hold
D04  attempt 10  clear
```

| Job | Evidence | Suggested handoff |
| --- | --- | --- |
| A17 | The failure on attempt 1 appears after a successful attempt 2. | Clear. Row order would give the wrong result. |
| B02 | Two identical failure records describe one attempt. | The delivery operator should check the destination receipt and whether replay would create a duplicate. |
| C88 | Attempt 1 has both outcomes. | Hold. Ask the integration owner to reconcile the two records against the destination log. |
| D04 | Attempt 10 succeeded after attempt 9 failed. | Clear. Compare attempt numbers as integers. |

Try adding `B02,2,ok` on a new line in the temporary CSV and rerun the checker. Five failed rows remain, but only C88 needs attention.

The CLI checks covered discovery, validation and prompt rendering. The table is a worked example based on the CSV and the local calculation. No model session or live delivery was used for these checks.
