# 以前收尾时，下一轮拿到了什么？

在 wstack 的 `acad1cf` 上看两个问题。原件还在吗？下次做同一件事，有没有现成入口？

- 前八个 bet 的目录都只剩 `bet.md` 和 `log.tsv`。当时的收尾规则要求删除 `notes/`，对需要重跑的真实检查另有接入验证流程的步骤。仅凭目录里没有原件，无法判断有多少逻辑进入了项目。
- [0004](../../0004-wayne-store/log.tsv) 用 `twomachines.sh` 发现同步时会丢改动。能查到修复和结果，按文件名在这段历史里找不到脚本。[0008](../../0008-parallel-bets/log.tsv) 明确把跨工作区恢复写成了[回归测试](../../../verify/scripts/test_parallel.py)，从 `2a0b03c` 至今可以独立运行。没有证据说明它沿用了 0004 的脚本。
- [0001](../../0001-wayne-language/bet.md)、[0005](../../0005-save-without-mode/log.tsv)、[0008](../../0008-parallel-bets/log.tsv) 都查过文档链接。后两次记下了 56 和 87 个链接。当时的项目脚本和验证流程里没找到这一项。这个任务值得有一个维护者能直接用的命令。

从仓库根目录复核。需要能读到 `acad1cf` 的历史。

```sh
git ls-tree -r --name-only acad1cf .wayne/bets | cut -d / -f4- | sort | uniq -c
git show acad1cf:skills/wayne-bet/rules/close.md
git show acad1cf:skills/wayne-verify/rules/adopt.md
git log --oneline acad1cf -- ':(glob)**/twomachines.sh'
git log --oneline --diff-filter=A acad1cf -- .wayne/verify/scripts/test_parallel.py
git ls-tree -r --name-only acad1cf scripts .wayne/verify/scripts
```

## 另一份工作区能读到 0009 导读引用的内容吗？

在含 `wstack-eval` 提交 `c500c3b` 的仓库中运行 [pilot-links.py](pilot-links.py)。只读那次提交的文件树，忽略页内片段，合并重复目标。它没有检查工作区的实时状态。

```sh
python3 -B .wayne/bets/0010-wayne-store-lifecycle/notes/pilot-links.py
```

实测首行是 `18 targets, 9 present, 9 missing`。9 个缺口都在该 bet 的 `local/` 下。那一轮仍在进行。这个结果说明一份导读可以在作者本机能用，换个工作区却缺一半原件。

把新版 [check-links](../../../../scripts/check-links) 放到只含 `c500c3b` 这条分支的临时克隆里，运行 `scripts/check-links .wayne/bets/0009-wstack-eval/summary.md`。命令退出 1，报告 12 处引用，去重后是同样的 9 个文件。项目命令逐处报错，方便修正导读。这里的分析脚本按文件计数，方便估算怎么找回材料。

## 怎样确认检查器不会因为作者本地有文件就放行？

独立复核发现了两个例外。给链接加单引号或括号标题时，检查器漏掉了目标。另一个例子在 `local/` 放了一条指回已保存文件的符号链接，原实现只检查最终目标。运行 `python3 -B .wayne/verify/scripts/test_links.py -v Links.test_local_links_with_titles_or_symlinks`，`eb0adbc` 的三个样例都错误地退出 0，`ea099c3` 中每个样例都退出 1，测试通过。
