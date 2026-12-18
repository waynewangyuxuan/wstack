# 辩论总结｜价值未明的材料默认留吗

**倾向蓝方，把握约七成。** 对[动议](motion.md)，我偏向安全可存的普通材料随保存入库、收尾不删，批量结果每轮写进少数文件。可确定重算的派生批量要不要例外，把握只有五成。

## 两轮都站得住

- 草稿、提示、脚本和单次失败输出，两个红方都留（[R1 红方反驳](r1-red-codex-rebut.md)、[R2 红方开篇](r2-red-claude-open.md)）。Claude 当蓝方时[撤回](r1-blue-claude-rebut.md)“红方什么都没有”，当红方时[撤回](r2-red-claude-rebut.md)“确定性脚本的单份报错只留脚本”。
- 旧的模型答复重问拿不回，两个红方都认（[R1](r1-red-codex-rebut.md)、[R2](r2-red-claude-rebut.md)）。退役模型的请求[会失败](https://platform.claude.com/docs/en/about-claude/model-deprecations)，OpenAI 的示例固定种子跑五次，[只有两次逐字相同](https://developers.openai.com/cookbook/examples/reproducible_outputs_with_the_seed_parameter)。推到别家厂商仍是推断。
- 安全靠写入时整组分流，扫描[只是兜底](r2-red-claude-rebut.md)。Claude 当蓝方时[承认](r1-blue-claude-open.md)默认留会扩大漏检面。
- 删了再靠历史并不稳。reflog 条目[默认 90 天过期](https://git-scm.com/docs/git-gc)，从当前分支顶端不可达的只有 30 天。Claude 两轮都补正过这一条（[R1](r1-blue-claude-rebut.md)、[R2](r2-red-claude-rebut.md)）。

## 两个红方

R1 红方 Codex 对批量模型答复默认留样，并[承认](r1-red-codex-rebut.md)可能永远错过样本外的漏答。R2 红方 Claude [整批留模型答复](r2-red-claude-open.md)，只省可确定重做的批量产物，归类不明的先不入库。第二轮蓝方 Codex 也[说](r2-blue-codex-rebut.md)上万份答复双方都留，留样没人再主张。

派生批量和归类不明的一组仍有争议。重跑能否逐字还原只有未验证的预测，双方设计的检查都要先全留再比对（[蓝方](r2-blue-codex-rebut.md)、[红方](r2-red-claude-rebut.md)）。红方 Claude 最后一篇问到一轮中途保存怎么打包，没人回应。

## 换边后

Claude 两边都主张模型答复整批留、可确定重跑的批量只留脚本（[R1 蓝方开篇](r1-blue-claude-open.md)、[R2 红方开篇](r2-red-claude-open.md)）。变的是拿不准时的去向。当蓝方时“拿不准有没有用，照留”，当红方时先不入库，理由换成错入库可能带进凭据。

Codex 的批量立场随边翻转。当红方时留样，当蓝方时连确定性脚本的上万份报告也[全留](r2-blue-codex-rebut.md)。它两边都坚持按组分流，也都承认多工作区回写有成本（[R1 红方开篇](r1-red-codex-open.md)、[R2 蓝方开篇](r2-blue-codex-open.md)）。

## 本次独立核查

以下来自 [checks.md](checks.md)，辩手没看到，不属于两轮共识。一万条、约 39 万字节的模拟答复，写成 1 个文件时首次保存中位数 0.18 秒，写成一万个文件要 11.2 秒，无改动再同步 6.8 秒。我的倾向主要靠这组数。测试只有本机一批、无远端，不能推到长期增长。另测得压缩合并后只克隆交付分支，取不回收尾时删掉的原件。

## 只能由你决定

1. 一组材料归类不明时，你更怕少留一份原件，还是多放进一份不该进的东西？
2. 批量结果每轮合写成一份文件，算不算你要的“原样”？
