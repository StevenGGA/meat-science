---
schema_version: 1
id: common-experiments
title: 十二个可复现实验
type: example
status: published
summary: 用家庭设备验证盐、酸、酶、糖、MSG、静置、切片和烹饪环境的常见说法。
citation_ids: [resting-beef-2025, bromelain-2015, vinegar-marinade-2022, searing-beef-2020]
---

# 十二个可复现实验

| 实验 | 唯一主要变量 | 至少测量 |
| --- | --- | --- |
| [0.6% / 0.9% / 1.2% 盐](../ingredients/salt-brines-injection.md) | 盐百分比 | 腌后质量、熟重、咸度、多汁感 |
| [干腌 vs 湿腌](../science/water-salt-ph.md) | 腌制方式 | 总盐、腌后增重、成品率 |
| [酱油 vs 等盐 NaCl](../ingredients/umami-fermented-sauces.md) | 调味来源 | 咸度、鲜味、颜色、嫩度 |
| [鲜菠萝 vs 加热菠萝](../ingredients/enzymes.md) | 活性酶 | 表层/中心质构、糊软程度 |
| [醋 vs 等 pH 柠檬酸](../ingredients/acids-dairy-alcohol.md) | 酸来源 | 表层 pH、熟重、酸味、剪切 |
| [0% / 0.2% / 0.4% 小苏打](../ingredients/alkaline-velveting.md) | 碱剂量 | pH、褐变、碱味、质构 |
| [盐 vs 盐+MSG](../ingredients/umami-fermented-sauces.md) | MSG | 鲜味、盐度、嫩度分别评分 |
| [0% / 1% / 3% 糖](../ingredients/sugar-browning.md) | 表面糖 | 上色时间、苦味、质量损失 |
| [每 30 秒翻面 vs 只翻一次](../methods/dry-heat.md) | 翻面频率 | 总时间、过熟层、表面颜色 |
| [带盖 vs 不带盖](../methods/compound-strategies.md) | 蒸发环境 | 空气温度、熟重、表面、汁液 |
| [静置 0 / 5 / 10 分钟](../science/browning-resting.md) | 静置时间 | 静置液、切片液、总损失、温度 |
| [顺纹 / 45° / 逆纹](../science/muscle-and-tenderness.md) | 切片角度 | 咀嚼次数、嫩度评分 |

## 最小实验规则

- 相邻样本也不是真正独立动物重复，结论需写明范围。
- 处理组随机分配，避免把厚的一块总给同一组。
- 对感官样本使用随机三位编码；能盲测就不透露处理。
- 先确定主要结果，例如成品率，而不是看到什么就挑什么。
- 保存原始值，不只保存平均数。

## 示例：酱油是否“嫩肉”

错误设计：一组只放盐，另一组酱油+糖+油+小苏打，最后比较“好吃”。

更好设计：根据标签钠含量让两组总盐接近；其他条件一致；分别评估鲜味、咸度、剪切/嫩度、颜色和成品率。这样即使酱油组更受欢迎，也不会把鲜味误叫作嫩化。

正式记录前先读[对照实验设计](../protocols/controlled-experiments.md)和[质量、尺寸与温度测量](../protocols/measurement.md)。

## 示例：静置是否“锁汁”

称量静置盘和切片盘液体，再计算肉的最终质量。只拍切开瞬间的视频会漏掉静置期间已经流出的液体。
