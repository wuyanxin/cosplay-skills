# Cosplay Skills

一套供 Codex 使用的虚拟企业角色技能：28 个独立职业角色，以及用于创建自定义角色的 `$cosplay`。技能内容默认是英文，也提供中文版。

## 安装

在终端运行以下命令，**默认全局安装英文版**：

```sh
npx skills add wuyanxin/cosplay-skills --skill '*' -g -a codex -y
```

如需中文版，改用这条命令：

```sh
npx skills add https://github.com/wuyanxin/cosplay-skills/tree/main/locales/zh-CN/skills --skill '*' -g -a codex -y
```

两条命令选一条执行。全局技能安装在 `~/.agents/skills`；切换语言时，重新运行对应命令即可。安装后新开一个 Codex 会话使用。

## 使用案例

在 Codex 对话中输入技能名和任务，例如：

```text
$cos-designer 设计一个移动端结账流程，列出页面结构、交互状态和可访问性检查。

$cos-coder 修复这个项目中表单重复提交的问题，完成实现并运行相关测试。

$cosplay 我经营一家独立咖啡店，想创建库存与损耗分析角色。请通过多轮对话帮我完成角色设定。

$cosplay 为一个五人 B2B 软件团队安排从需求调研到上线的角色分工与交接。
```

查看[全部内置角色](locales/zh-CN/skills/cosplay/references/role-catalog.md)和[虚拟企业协作流程](locales/zh-CN/skills/cosplay/references/enterprise-workflows.md)。
