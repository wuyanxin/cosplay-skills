# cosplay 中文版

本项目包含 **28 个独立职业角色技能 + 1 个角色工坊**。默认安装英文，传入 `--lang zh` 安装中文。

在项目根目录运行：

```sh
python3 scripts/install.py --lang zh
```

默认安装到全局 `~/.agents/skills`。安装到当前项目、只选部分角色或预览操作：

```sh
python3 scripts/install.py --scope project --lang zh
python3 scripts/install.py --lang zh --skill cosplay --skill cos-designer
python3 scripts/install.py --lang zh --dry-run
```

`--lang zh-CN` 等同于 `--lang zh`。安装器创建软链接；已有链接若指向本仓库的英文或中文版本，可以安全切换，其他同名文件不会被覆盖。Codex 会话若在安装前启动，请新建会话刷新技能清单。

`/cosplay` 等是角色称呼，Codex 中使用 `$cosplay`、`$cos-designer`、`$cos-coder`。斜杠是否为原生命令取决于宿主。角色工坊通过多轮对话定义垂直领域角色，生成独立技能，并可按任务组织虚拟企业协作。

查看[中文角色工坊](skills/cosplay/SKILL.md)、[完整角色目录](skills/cosplay/references/role-catalog.md)、[企业协作流程](skills/cosplay/references/enterprise-workflows.md)和[自定义角色规格](skills/cosplay/references/role-spec.md)。英文说明见[项目首页](../../README.md)。

验证两种语言：

```sh
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

角色设定不代表现实资质或新增操作权限；发送消息、签约、付款、上线等行动仍以用户授权为准。
