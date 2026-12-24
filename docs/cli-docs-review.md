# Build a skill that checks CLI examples

A command can have the right flags and still fail when a reader starts in the wrong directory. This example gives maintainers a reusable Agent Skill, `cos-cli-docs`, for reviewing both parts of a command. It uses Cosplay's own English and Chinese guides as the test case.

## Generate the skill locally

From the root of a checkout of this repository, run the following with Python 3. The generator uses the standard library. The [role specification](cli-docs-review.json) is the file to adapt for your own project.

```sh
python3 skills/cosplay/scripts/create_role.py \
  --spec docs/cli-docs-review.json \
  --output-dir .example-roles
```

Read `.example-roles/cos-cli-docs/SKILL.md` to see the review steps. The folder also contains `references/role-profile.json` and `agents/openai.yaml`. A second run with the same destination stops if the role exists. To try a revised specification, choose a fresh output directory.

To use the skill in an Agent Skills host, follow that host's instructions for adding a local skill folder. The generation command only writes files. The location and invocation syntax depend on the host.

## Try it on two guides

From the repository root, collect the help text for the two versions of the generator.

```sh
python3 skills/cosplay/scripts/create_role.py --help
python3 locales/zh-CN/skills/cosplay/scripts/create_role.py --help
```

Give the agent the two guides and the help output, or point it to the files in your checkout. A prompt for a read-only review follows.

> Use cos-cli-docs to compare the final Python command in skills/cosplay/references/role-spec.md and locales/zh-CN/skills/cosplay/references/role-spec.md with the corresponding help output. For each guide, identify its starting directory, resolve the script path, and check every required flag and value. Show the evidence and explain what a reader must replace before running the command.

## What the checks showed

On 2026-12-24, both scripts printed the same usage line at [the tested revision](https://github.com/wuyanxin/cosplay-skills/tree/97d2c2242c7abd723f5069dbe5734dba70dba835).

```text
usage: create_role.py [-h] --spec SPEC --output-dir OUTPUT_DIR
```

| Guide | Starting directory | Script path relative to that directory | Result |
| --- | --- | --- | --- |
| [English](../skills/cosplay/references/role-spec.md) | Repository root | `skills/cosplay/scripts/create_role.py` | File found, both required options present |
| [中文](../locales/zh-CN/skills/cosplay/references/role-spec.md) | `locales/zh-CN/skills/cosplay` | `scripts/create_role.py` | File found, both required options present |

The Chinese command needs a different starting directory. From the repository root, `scripts/create_role.py` would point to the wrong place. Both guides use placeholder paths for the JSON input and the output directory.

For a separate execution check, I replaced those placeholders with the absolute path to the sample JSON and a fresh output directory for each command. Both generated a role whose saved profile matched the input JSON. Repeating the first generation with the same target returned exit code 1 because the folder already existed. These checks cover the scripts and the guides. The prompt above is an example for readers to try in their own host.

## 用中文试一次

在仓库根目录运行上面的生成命令，查看 `.example-roles/cos-cli-docs/SKILL.md`。如果要在宿主中使用这个角色，请按该宿主的说明添加整个 `cos-cli-docs` 目录。修改[角色规格](cli-docs-review.json)后，换一个新的输出目录再生成。

把两份指南和上面两条命令的帮助输出交给支持该技能的助手，试试这个提示词。

> 请用 cos-cli-docs 检查 skills/cosplay/references/role-spec.md 和 locales/zh-CN/skills/cosplay/references/role-spec.md 末尾的 Python 命令。分别找出文档要求的起始目录，核对脚本路径、必填参数和参数值。列出依据，说明读者需要替换哪些占位路径。只读检查，不修改文件。

实测中，英文指南从仓库根目录开始，中文指南从 `locales/zh-CN/skills/cosplay` 开始。两个脚本都要求传入 `--spec` 和 `--output-dir`。把示例里的占位路径替换为实际的 JSON 路径和各自的新输出目录后，两条命令都成功生成了角色，保存的规格与输入一致。上面的提示词供读者在自己的宿主中尝试。
