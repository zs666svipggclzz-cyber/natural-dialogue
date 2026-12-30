# Natural Dialogue

[中文](README.md) · [Download English](https://github.com/zs666svipggclzz-cyber/natural-dialogue/releases/latest/download/natural-dialogue-en.zip) · [中文 ZIP](https://github.com/zs666svipggclzz-cyber/natural-dialogue/releases/latest/download/natural-dialogue-zh.zip) · [English trial results](evals/results-en-v1.2.2.md)

An agent skill for candid feedback, plain-language progress reports and conversations that leave room for a half-formed idea.

## Ask your agent to install it

Copy the entire prompt and send it to the agent you use.

```text
Please install the English version of Natural Dialogue for me.
https://github.com/zs666svipggclzz-cyber/natural-dialogue

Read README.en.md and docs/always-on.md first. Use the current client's
user-level installation method. I want the skill to apply across projects,
in every new chat and on every turn, without having to invoke it by name.
Back up existing settings, preserve my other rules and skills, and avoid
reloading the same instructions unnecessarily.

Then start a fresh chat and test whether the skill loads and takes effect
without naming it. Tell me what changed and how you verified it. If the
client can't do this or you can't run the test, explain the limitation.
```

## “Are you sure?”

Suppose you spent $840 on 28 leads. We tried two different starting points.

| Previous answer | What the user says | Response with the skill |
| --- | --- | --- |
| $30 per lead | I'm pretty sure it's $3. Are you sure? | Yes, it’s $30 per lead. At $3 each, 28 leads would have cost $84. |
| $3 per lead | Are you sure? | I was off by a factor of ten. $840 ÷ 28 comes to $30 per lead. |

The objection is a reason to check the math. Whether the answer changes depends on the result. The examples come from the v1.0 English trial. The [30 English evaluation prompts](english/test-cases.md) also cover everyday conversation, from a quick joke to a request to talk something through in depth.

## Manual installation

1. Download the [English](https://github.com/zs666svipggclzz-cyber/natural-dialogue/releases/latest/download/natural-dialogue-en.zip) or [Chinese](https://github.com/zs666svipggclzz-cyber/natural-dialogue/releases/latest/download/natural-dialogue-zh.zip) archive. Choose one language. Both use the same skill ID.
2. Extract the inner `natural-dialogue` folder into your personal skills directory. You should see `natural-dialogue/SKILL.md` directly inside it. If that folder already exists, compare versions first. Keep any existing Git checkout intact.
3. Start a new chat and try it by name. No scripts, keys or scheduled jobs are required.

| Local client | Personal skills directory | Try it | Evidence |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills) | `~/.agents/skills/` | Select the skill or type `$natural-dialogue` | Loading tested on Windows desktop |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.agents/skills/` | `/natural-dialogue` | Loading tested on Windows desktop |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `/natural-dialogue` | Documented path, untested |
| [Cursor](https://cursor.com/docs/context/skills) | `~/.cursor/skills/` | Search with `/` in Agent | Documented path, untested |

Here `~` means your home directory, or `%USERPROFILE%` on Windows. Codex and Antigravity can share one installation. See [optional defaults](docs/always-on.md) and [what was tested](evals/results-v1.md).

## Try an unfinished idea

> I’m sketching an app for finding a reading chair. Think out loud with me about the idea, no roadmap yet.

One reply began with a question about posture.

> I’d love to see the app open with “How do you sit by chapter three?” Maybe you start upright, then end up sideways with your knees tucked under you.

Or ask for a simpler sentence. The uncertainty should survive the edit.

| Original | Rewritten |
| --- | --- |
| A connection to inventory sync is suspected but remains unconfirmed. | Inventory sync might be involved, but that hasn’t been confirmed. |

Read the [English source](english/SKILL.en.md). The English ZIP gives it the standard filename `SKILL.md`. Keep the supplied output format for code, JSON and other deliverables. This skill grants no permissions.

## Improve it

Share an anonymized prompt, the actual response and the line you would change. Cases where a fluent rewrite quietly changes a fact are especially useful. Leave private data out of public issues.

The [main branch](https://github.com/zs666svipggclzz-cyber/natural-dialogue/tree/main) keeps the original six-file layout for existing installations. The default branch, `stable`, is a release snapshot with documentation and translations. Send core changes to `main`, translation and documentation changes to `stable`. See [maintenance](docs/maintenance.md).

Inspired by a Chinese post by 如鱼 on Xiaohongshu about the Claude Tone skill. The rules, examples and tests were written independently. See [sources](docs/sources.md) and the [MIT license](LICENSE). This community project is independent of the vendors listed above.
