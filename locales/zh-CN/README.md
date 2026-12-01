# cosplay 中文版

本项目包含 **28 个独立职业角色技能 + 1 个角色工坊**。使用 `npx skills` 安装；默认仓库入口发现英文技能，指定中文目录即可安装中文版本。

直接从 GitHub 选择一种语言安装。英文（默认）：

```sh
npx skills add wuyanxin/cosplay-skills --skill '*' -a codex -y
```

或安装中文：

```sh
npx skills add https://github.com/wuyanxin/cosplay-skills/tree/main/locales/zh-CN/skills --skill '*' -a codex -y
```

如果已克隆仓库，也可以在项目根目录从本地安装。英文：

```sh
npx skills add . --skill '*' -a codex -y
```

或安装中文：

```sh
npx skills add ./locales/zh-CN/skills --skill '*' -a codex -y
```

默认安装到当前项目的 `.agents/skills`。加 `-g` 安装到全局 `~/.agents/skills`；也可以只选部分角色或列出可安装技能：

```sh
npx skills add ./locales/zh-CN/skills --skill '*' -g -a codex -y
npx skills add ./locales/zh-CN/skills --skill cosplay --skill cos-designer -a codex -y
npx skills add ./locales/zh-CN/skills --list
```

`npx skills` 没有语言参数，**来源目录就是语言选择参数**。对同名技能安装另一种语言会替换现有安装。CLI 会记录项目安装的 `skills-lock.json`，并复制本地来源技能；修改源码后需要重新安装。Codex 会话若在安装前启动，请新建会话刷新技能清单。

`/cosplay` 等是角色称呼，Codex 中使用 `$cosplay`、`$cos-designer`、`$cos-coder`。斜杠是否为原生命令取决于宿主。角色工坊通过多轮对话定义垂直领域角色，生成独立技能，并可按任务组织虚拟企业协作。

查看[中文角色工坊](skills/cosplay/SKILL.md)、[完整角色目录](skills/cosplay/references/role-catalog.md)、[企业协作流程](skills/cosplay/references/enterprise-workflows.md)和[自定义角色规格](skills/cosplay/references/role-spec.md)。英文说明见[项目首页](../../README.md)。

验证两种语言：

```sh
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

角色设定不代表现实资质或新增操作权限；发送消息、签约、付款、上线等行动仍以用户授权为准。
