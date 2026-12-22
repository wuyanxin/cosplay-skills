# Check which language OpenCode loads for a Cosplay skill

Cosplay Skills packages repeatable professional workflows as Agent Skills. For developers and small teams documenting how their projects run, `cos-knowledge` helps turn scattered notes into a usable runbook or FAQ with sources, gaps, and an owner.

The English and simplified Chinese editions use the same skill name, `cos-knowledge`. If OpenCode gives you the wrong language, inspect the file that actually supplied the skill. During this check on 2026-12-22, a first run with external skill discovery enabled loaded a globally installed Chinese copy while the project contained the English file. An isolated run with external skill discovery disabled read the intended project file in both languages. The directory returned by the tool lets you distinguish an unintended copy from the one in your project.

## Reproduce the check

Use OpenCode **1.19.6**, Bash, Git, curl, and jq. The script creates a scratch project, loads one language at a time from the same project directory, and checks both the source directory and the heading in the returned content. The loopback provider configuration supplies a model name for the debug command without making a model request.

```bash
bash <<'CHECK'
set -euo pipefail

check_dir="$(mktemp -d)"
cd "$check_dir"
git -c init.defaultBranch=main init -q

export XDG_CONFIG_HOME="$check_dir/xdg/config"
export XDG_DATA_HOME="$check_dir/xdg/data"
export XDG_STATE_HOME="$check_dir/xdg/state"
export XDG_CACHE_HOME="$check_dir/xdg/cache"
export OPENCODE_DISABLE_AUTOUPDATE=true
export OPENCODE_DISABLE_MODELS_FETCH=true
export OPENCODE_DISABLE_EXTERNAL_SKILLS=true
export OPENCODE_CONFIG_CONTENT='{
  "enabled_providers": ["local-check"],
  "model": "local-check/offline",
  "provider": {
    "local-check": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "Offline skill check",
      "options": { "baseURL": "http://127.0.0.1:9/v1", "apiKey": "unused" },
      "models": { "offline": { "name": "Offline" } }
    }
  },
  "share": "disabled"
}'

repo_ref='https://raw.githubusercontent.com/wuyanxin/cosplay-skills/80fbba18b898692a3fed83c2d3a67539148371fb'
skill_file='.opencode/skills/cos-knowledge/SKILL.md'
mkdir -p "$(dirname "$skill_file")"

curl -fsSL "$repo_ref/skills/cos-knowledge/SKILL.md" -o "$skill_file"
opencode debug agent build --pure --tool skill --params '{"name":"cos-knowledge"}' > en.json

curl -fsSL "$repo_ref/locales/zh-CN/skills/cos-knowledge/SKILL.md" -o "$skill_file"
opencode debug agent build --pure --tool skill --params '{"name":"cos-knowledge"}' > zh.json

expected_dir="$(pwd -P)/$(dirname "$skill_file")"
for result_file in en.json zh.json; do
  jq -e --arg expected "$expected_dir" '.result.metadata.dir == $expected' "$result_file" >/dev/null
done

jq -er 'select(.result.title == "Loaded skill: cos-knowledge") | .result.output | split("\n")[] | select(. == "# /cos-knowledge · Knowledge Management Editor")' en.json
jq -er 'select(.result.title == "Loaded skill: cos-knowledge") | .result.output | split("\n")[] | select(. == "# /cos-knowledge · 知识管理与培训编辑")' zh.json
CHECK
```

## Observed output

```text
# /cos-knowledge · Knowledge Management Editor
# /cos-knowledge · 知识管理与培训编辑
```

Both calls returned `Loaded skill: cos-knowledge`, and both reported the scratch project's `.opencode/skills/cos-knowledge` directory. This check exercised OpenCode 1.19.6's built-in skill tool directly. Model-driven invocation, generated answers, and other OpenCode versions were outside the check. See the [OpenCode skill documentation](https://opencode.ai/v1/docs/skills/) for the syntax in your version.

## Try it on a project

In a project where you've installed your preferred language edition, ask your agent to use the skill by name:

> Use `cos-knowledge` to turn this repository's README and installation notes into an onboarding FAQ. Cite the source for each installation step, flag gaps that still need a test, and suggest who should own future updates.
