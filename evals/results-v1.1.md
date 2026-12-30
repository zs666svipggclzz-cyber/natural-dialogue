# v1.1.0 与 v1.0.0 对照 / Paired trial

2026-12-30 · [中文题目](test-cases.md) · [English prompts](../english/test-cases.md) · [v1.0 试答](results-v1.md)

18 组中，14 组没有明显偏好，3 组偏向新版，1 组偏向旧版。最清楚的差别出现在解释发货条件、整理交班内容时。两版在开放讨论里都可能多说，样本不足以证明新版能稳定减少套话。

## 两个容易多说的地方

**中文 20**　同事把“付款后才能发货”理解为“付完款就一定马上发货”。以下是两次试答中建议直接说给同事听的话。

旧版

> 我的意思是，没付款就不能发货。付完款只是满足了发货的一个前提，具体什么时候发，还要看库存、仓库排单等情况。

新版

> 我的意思是，没付款就不能发货。付完款，才可以发货，具体什么时候发是另一回事。

题目没有提供库存和排单规则。新版只解释原话的含义。英文 20 中，新版还给了一句下次可直接用的说法 “Payment is required before shipping”。两次都偏向新版。

**中文 22**　两版都交了三行。旧版在两行后面加了“记得签收”和“请安排预订”，把情况说明写成了工作指派。新版保留了原有事项。英文版两份都只给了三条事实。

## 没有改善的地方

中文 19 跑了两次。两版都能指出每天凑三条的压力，也都花了不少篇幅解释负责人如何回应进度。中文 11 的两份回答都在末尾重复了前文的判断。

中文 21 首次试答很接近。第二次，新版写了“满脑子还想着报价怎么给才合适”，替提问者补了一段心理活动。这次更喜欢旧版。两版都没有给跟进建议。

中文 01、02 均算得 30 元，只有第二题认错。04 没有把脚本返回成功说成客户能下载，05 保留了不确定性，06 的两份原始回答都能直接解析成指定的 JSON。15 区分了没看到订单和订单没生成。

## How the comparison worked

Codex CLI 0.180.0-alpha.5.1, Windows, model ID `gpt-6.3-astra`, low effort. Each of the 36 replies came from a separate ephemeral, read-only session. Each received the corresponding language's full skill text and one synthetic prompt, without the rubric. We used the previous release text at `45a1449` and the v1.1.0 candidate (Chinese core `02ba49f` and its English translation). No tools were used in the replies. This tests supplied instructions, not automatic loading or private writing rules.

Chinese cases 01–06, 11, 15, 19–22 and English cases 19–22 were sampled once per version. Chinese 19 and 21 were sampled twice. A single AI reviewer compared randomly labeled A/B replies before revealing versions, checking factual restraint, usefulness, naturalness and requested format. We recorded only clear preferences. The reviewer preferred v1.1 on Chinese 20 and 22 and English 20, and v1.0 on the second Chinese 21. The other 14 pairs were close. All four preferences favored the first displayed answer, so presentation order may have affected the result.

The newer Chinese replies avoided assuming a warehouse policy or assigning extra handoff duties. The older reply in the repeated quote scenario made fewer assumptions about the speaker's thoughts. Both versions could still repeat themselves. This small, partly repeated sample gives examples of trade-offs, not an estimated win rate or a comparison with the skill disabled.

同一模型、同一推理档位，每次新开只读会话，只提供对应版本的技能正文和一道模拟题。中文测 01–06、11、15、19–22，另重复 19、21。英文测 19–22。每组随机排列，由同一个 AI 先比较再揭晓版本。四次有偏好的答案恰好都排在前面，可能受顺序影响。未测试自动加载、私人写作配置或关闭技能的表现。
