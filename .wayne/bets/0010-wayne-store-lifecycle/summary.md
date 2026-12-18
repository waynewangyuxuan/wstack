# 换一份工作区，还能看懂和复用这轮工作吗？

0009 想回答一个实际问题。模型选择受限时，Wayne 能放心把哪些任务交给 agent？两份错解一度都拿了满分。要复查评分哪里漏了，就得看到当时的回答、操作和判分依据。我们从另一份工作区检查试评导读，18 个文件里有 9 个只在作者的 `local/`。再跑一次也拿不回那次回答。

[三个方案](../../debates/0003-bet-work-history/brainstorm.md)和[两轮辩论](../../debates/0003-bet-work-history/summary.md)之后，Wayne 明确了主要顾虑是 Git 的存储成本。获准保存的笔记、草稿、提示、脚本和小结果随手存到 `notes/`，收尾时原样留下。模型权重、大型数据集、应用构建包等留在 `local/`，把取得它们的办法存在外面。[同步机制](../../../skills/wayne-store/SKILL.md)已经支持这个分工。

## 下一轮可以直接用什么？

[过去的收尾记录](notes/close-review.md)显示，三轮都查过文档链接，却没留下同一个可用命令。这次把检查做成了 [`scripts/check-links`](../../../scripts/check-links)，接进 [README](../../../README.md) 和[日常验证](../../verify/recipe.md)。恢复实验则扩充了[已有测试](../../verify/scripts/test_parallel.py)。两者都能脱离本 bet 运行。[收尾规则](../../../skills/wayne-bet/rules/close.md)要求先找项目已有入口，必要时一起调整相关代码、目录和调用方，验证新旧用法。原始脚本可以继续留在这里。

## 如何复核

以下命令从仓库根目录运行。这轮没有要清理的 `local/`。临时仓库、构建包和批量样本由实验创建并清理。

| 要复查的材料 | 从哪里取或怎么运行 | 能找回什么 |
|---|---|---|
| 0009 试评导读 | 有 `c500c3b` 的仓库运行 `python3 -B .wayne/bets/0010-wayne-store-lifecycle/notes/pilot-links.py`。[当时的结果](notes/close-review.md) | 能复核 9 个缺口。单独克隆 0010 没有那段分支历史，也没有 0009 的私有材料 |
| 讨论和模型回答 | [原始动议](../../debates/0003-bet-work-history/motion.md)和[提示、八份发言与复跑步骤](../../debates/0003-bet-work-history/checks.md) | 可以读原文。重问会产生新回答 |
| 覆盖、删除、合并、批量保存 | [四项实验及命令](../../debates/0003-bet-work-history/checks.md) | 重建临时仓库和一万条模拟记录。原始计时留在实验页，重跑时间会变 |
| 关闭后的记录与构建包 | `python3 -B .wayne/verify/scripts/test_parallel.py -v Worktrees.test_recover_closed_bet_in_fresh_clones` | 两份新克隆取回原件，按固定提交重新生成相同的 ZIP |
| 漏存结果或误存构建包 | `python3 -B .wayne/bets/0010-wayne-store-lifecycle/notes/try-exclusions.py` | 在临时副本中重现两次失败和一次通过 |

更多取舍见[决策记录](log.tsv)。[验证步骤](../../verify/features/bet-records.md)覆盖文件和命令。下一次实际收尾还要看 agent 能否主动识别到值得复用的逻辑。
