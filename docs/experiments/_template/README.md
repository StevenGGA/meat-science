---
schema_version: 1
id: experiment-template-readme
title: 实验模板
type: guide
status: published
summary: 新实验目录的说明、操作顺序和文件职责。
citation_ids: []
---

# 实验模板

复制整个目录并重命名为 `EXP-NNN-short-slug`。

- `experiment.yaml`：假设、组别、控制量和计划。
- `results.csv`：每行一个样本或重复，保存原始值与可重算指标。
- `observations.md`：照片、异常、失败、设备变化和感官说明。
- `README.md`：面向读者的实验背景与结论。

不要删除原始质量、温度或失败结果。计算值使用脚本产生或检查。
