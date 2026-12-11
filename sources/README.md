# 参考资料与溯源

检查日期：2026-12-11。以下是方法来源，未复制代码/数据、未重跑论文结果。

## PLCWorld
- [固定论文版本](https://arxiv.org/abs/2610.02982v2)，该版 2026-11-23。
- [核查时固定的源码提交](https://github.com/yunji0516/PLCWorld/tree/85e3537138df77e710fece9e64440b8cdead00bc)；提交时间 2026-11-14T11:29:11Z。论文版本不等于仓库快照。
- 用途：100 synthetic tasks and 473 task-condition pairs; measure task completion and violations separately; execution gap is conditional on upstream acceptance.
- 许可与限制：No repository-wide license verified; cite only. The release documents a one-program smoke and saved-submission replay; we did not run either.

## Agents4PLC
- [固定论文版本](https://arxiv.org/abs/2410.14209v2)，该版 2024-12-25。
- [核查时固定的源码提交](https://github.com/Luoji-zju/Agents4PLC_release/tree/774e640e8c0b254b5d0bac86836e40b233a276a8)；提交时间 2026-08-12T09:50:42Z。论文版本不等于仓库快照。
- 用途：Formal properties and reference ST; dataset releases differ. The release README describes an extended set of 70 medium and 3 hard cases alongside v1.
- 许可与限制：Repository Apache-2.0; dataset upstream rights need separate review. Full original agent implementation not released; compare protocols, not scores.

## AssetOpsBench
- [固定论文版本](https://arxiv.org/abs/2506.03828v4)，该版 2026-08-30。
- [核查时固定的源码提交](https://github.com/ibm-opensource/AssetOpsBench/tree/7f1c092f533c23bab6dc60cfefc2681ae70534cd)；提交时间 2026-11-30T20:30:09Z。论文版本不等于仓库快照。
- 用途：Published benchmark focuses on industrial maintenance workflows; the repo attributes 141 expert-curated scenarios to the study; totals for the ecosystem are a different scope.
- 许可与限制：Repository Apache-2.0; dataset rights and partitions not verified here. Use the simulated data / task-design pattern for Track B, not PLC score rankings.

