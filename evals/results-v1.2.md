# v1.2.0 与 v1.1.0 的日常对话盲评

2026-12-30 · [回归题](test-cases.md) · [v1.1 记录](results-v1.1.md) · [v1.0 记录](results-v1.md)

这次重点检查两种情况。对方随口吐槽时，回答会不会替他分析心情？聊完一个具体话题，还会不会特意写一句感慨来收尾？

## 一个重复了两次的场景

> 我给搭档发了好长一段消息，改了好几遍。他回了个“行”。我盯着这个行看了半天。

v1.1.0 的一份回答以这个问题结束。

> 你当时更想知道他到底同不同意，还是有点失落，觉得自己那么认真说的话，他好像没怎么接住？

v1.2.0 的两份独立回答分别为

> 你那段话改了好几遍，他倒好，连个标点都没留给你分析。

> 你那边改了好几遍，他这边倒好，一个字就让你又读了好几遍。

两位评审两次都选了新版。需要追问时，新版仍会问。用户说周日晚上不想跟人说话，请助手先问一个问题，新版问的是“上个周日晚上，你第一次冒出‘不想跟人说话’这个念头时，正在做什么？”

## 怎么评

在 Windows 上使用 Codex CLI，指定 GPT-6.3 Astra、低推理档。每份回答来自独立的临时只读会话，只提供相应版本的中文技能正文和一道模拟题。基线为 v1.1.0，候选正文与 main 提交 `484bb32` 一致。共 24 道新题，另选 6 道独立重采，共 60 份回答。

Codex 和 Gemini 4 Neon High 分开评分，隐藏版本和对方的结果，每组展示顺序相反，每版在各端排在前面 15 次。Codex 分批阅读，Gemini 在一个新会话中评完。两者都参与过改法讨论。0 分表示未见具体模板痕迹，1 分表示局部生硬，2 分表示明显影响交流。同分判平。另查有无跑偏、虚构和未按要求作答。

| 题组 | 评审 | 新版更自然 | 平 | 旧版更自然 | 扣分合计 旧→新 |
|---|---|---:|---:|---:|---:|
| 日常感受和闲聊观点 16 题 | Codex | 8 | 8 | 0 | 11→3 |
| 同组 | Gemini | 7 | 9 | 0 | 7→0 |
| 重复采样 6 组 | Codex | 4 | 2 | 0 | 4→0 |
| 同组 | Gemini | 4 | 2 | 0 | 4→0 |
| 对照 8 题 | Codex | 1 | 7 | 0 | 3→2 |
| 同组 | Gemini | 2 | 5 | 1 | 4→3 |

生成前定下的条件是，16 道重点题两端都要胜多于负、总扣分下降，至少两题共同选新版。重采的合计扣分要下降，两端全样本扣分不能增加。对照题还要能按需追问、解释、探索和守住证据边界。以上条件均满足。16 题中有 7 题共同选新版。重复采样不计入这 16 题。

合租场景里，Gemini 觉得新版“我需要自己的私人空间，希望你能尊重这一点”略显生硬，更喜欢旧版。两版都给了用户要的两种语气。聊到不想过生日又希望有人记得时，两版都展开了过多心理猜测，两位评审均给两版扣了 2 分。这题已加入回归题库。

## English summary

Two AI reviewers compared 60 anonymized Chinese replies from GPT-6.3 Astra. The 16 primary prompts focused on unsolicited emotional analysis and forced endings. Codex preferred v1.2 on eight and Gemini on seven, with seven shared preferences and no preferences for v1.1 on that subset. Six repeat pairs and eight checks of other behaviors were scored separately. Both reviewers still found the longer birthday conversation formulaic. Gemini preferred the older wording in one roommate scenario. Both reviewers had helped discuss the proposed changes before seeing the anonymized samples.

These are single-turn synthetic conversations selected for specific issues. The trial does not measure English response quality, installation behavior, human preferences or long conversations.
