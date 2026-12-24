# 维护约定 · Maintenance

## 两条分支

- [main](https://github.com/zs666svipggclzz-cyber/natural-dialogue/tree/main) 用于日常更新。保留根目录的 `SKILL.md`、`agents/openai.yaml`、三份 `references/*.md` 和 `evals/test-cases.md`。旧客户端会拒绝多余文件。
- [stable](https://github.com/zs666svipggclzz-cyber/natural-dialogue/tree/stable) 是默认分支。发布时从 `main` 取一个已评测的版本，补充文档、英文翻译和下载包。两个分支及历史均公开。不要把私有工作文件或同步配置推上来。

The six runtime files live on `main`. The default branch `stable` holds a release snapshot plus documentation, translations and packaging tools. Both branches are public. Submit changes to the corresponding branch. Never merge the documentation tree into the six-file branch.

## 发布检查 · Release checklist

1. 在独立工作目录把经过评测的 `main` 提交合入 `stable`。检查六份文件与选定版本完全一致。同步英文版，更新试答记录。
2. 在 `stable` 运行 `python tools/package.py`，在仓库外指定输出目录也可以，例如 `python tools/package.py ../packages`。解压测试两份 ZIP，检查链接、语言和安装层级。
3. 标记稳定版，在 GitHub Release 附上两个 ZIP 和校验文件。从未登录的环境重新下载，核对内容。再用老客户端验证 `main` 仍能快进。

Merge the reviewed `main` commit into `stable` in a separate checkout. Verify the six files match, update English and publish the evaluation record. Build with `python tools/package.py`, tag the release and attach both ZIPs and checksums. Recheck anonymous downloads and the previous client's fast-forward path.

## 贡献 · Contributions

请用模拟数据复现问题。写清预期行为、实际行为和不能丢失的事实。改动判断规则时，加一道方向相反的题，防止纠正迎合时引入固执。不得附带真实客户数据、凭据或私人对话记录。

Use synthetic inputs. Describe the expected behavior, what happened and which facts must survive. When changing a judgment rule, test the opposite case too. Keep private conversations, credentials and customer records out of issues and commits.
