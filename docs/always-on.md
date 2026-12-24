# 默认加载 · Optional defaults

先按 [README](../README.md) 安装，确认手动调用可用。以下示例只适用于希望每轮都采用此风格的用户。先备份已有指令，已有同类规则时合并，避免重复加载。

Try [explicit invocation](../README.en.md) first. Back up existing instructions and merge these snippets only if you want the skill active by default. Leave project policies and output contracts in place.

## Codex

把下面一段追加到当前生效的全局指令。默认路径是 `~/.codex/AGENTS.md`。如设置了 `CODEX_HOME`，请使用该目录。如果已有非空 `AGENTS.override.md`，它优先。把占位符替换为本机安装的 **绝对路径**。不要复制别人的用户名。

Append one snippet to the active global instruction file, normally `~/.codex/AGENTS.md`. Respect a custom `CODEX_HOME` and the precedence of a nonempty `AGENTS.override.md`. Replace the placeholder with the **absolute path** of your installed file.

```text
新会话开始时读取 <绝对路径>/natural-dialogue/SKILL.md。每轮与用户交流时沿用其中的规则，正文缺失或已知有更新时再读。继续尊重任务要求、授权和指定格式。
```

```text
At the start of each chat, read <absolute-path>/natural-dialogue/SKILL.md. Apply it to user-facing conversation throughout the chat. Reread it if the text is missing or known to have changed. Preserve task instructions, permissions and output formats.
```

这是要求模型读文件的指令。新会话可能多一次文件读取。可在对话执行记录里核对实际路径和读取结果。[Codex 全局指令](https://developers.openai.com/codex/guides/agents-md)

This relies on the agent following the instruction and may add one file read. Check the path and result in the activity log. [Codex instructions](https://developers.openai.com/codex/guides/agents-md)

## Antigravity

新建 `~/.gemini/config/rules/natural-dialogue-default.md`。以下写法适用于共享安装目录，使用其他目录请同步调整两处路径。

Create `~/.gemini/config/rules/natural-dialogue-default.md`. Adjust both paths if you installed elsewhere.

```markdown
---
trigger: always_on
description: "Apply Natural Dialogue to conversation while respecting task requirements."
---

Resolve relative references from ~/.agents/skills/natural-dialogue/.
@[Natural Dialogue](~/.agents/skills/natural-dialogue/SKILL.md)
```

在新对话中让助手仅凭已有内容列出末尾三份参考文件，核对相对路径。避免把回答语气当作已加载的唯一证据。[Antigravity 规则](https://antigravity.google/docs/rules/)

In a fresh conversation ask for the three reference paths using only existing context. Check the paths and any tool activity. Tone alone doesn't establish that the file loaded. [Antigravity rules](https://antigravity.google/docs/rules/)

## 停用 · Undo

只移除自己新增的片段或独立规则文件，开新会话。保留技能目录即可继续手动使用。

Remove only the snippet or standalone rule you added. Start a fresh chat. Keep the skill folder for manual use.
