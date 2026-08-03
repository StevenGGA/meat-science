---
schema_version: 1
id: numeric-facts
title: 数值事实索引
type: guide
status: published
summary: 集中列出带适用范围、来源和不可外推边界的安全、研究与实践数值。
citation_ids: [fsis-safe-temperature, fsis-leftovers, fda-food-code-2022, fsis-smoking, fsis-food-thermometers, pork-protein-dsc-2006, chicken-salt-dose-2013, brisket-endpoint-hold-2025]
---

# 数值事实索引

本页由 `data/numeric_facts.yaml` 构建。数值不是脱离上下文的答案：
安全底线、研究条件和实践测量必须分开阅读。
公制值是注册表的规范值；显示精度不代表测量准确度。

## 当前概览

- 事实总数：15
- 安全底线：8
- 研究条件：5
- 实践测量：2

## 安全底线

| 事实 | 物种 / 形态 | 规范数值 | 条件与边界 |
| --- | --- | --- | --- |
| [整块牛猪羊最低中心温度](../safety/safe-temperatures.md) | 牛、猪、羊 / `intact-cut` | 62.8 °C；静置 3 分钟 | USDA 家庭即食安全表；在最冷可食位置达到目标后静置。 **不可外推：**仅适用于整块牛、猪、羊肉，不可套用于绞肉、机械嫩化肉或禽肉。 [来源](../references.md#fsis-safe-temperature) |
| [牛猪羊绞肉最低中心温度](../safety/safe-temperatures.md) | 牛、猪、羊 / `ground-meat` | 71.1 °C | USDA 家庭即食安全表；在肉饼或肉馅最冷可食位置测量。 **不可外推：**不可因原料来自整块肉而改用整块肉的较低温度，也不适用于禽肉馅。 [来源](../references.md#fsis-safe-temperature) |
| [禽肉最低中心温度](../safety/safe-temperatures.md) | 鸡、火鸡、鸭 / `poultry` | 73.9 °C | USDA 家庭即食安全表；包括整块、带骨和绞碎禽肉。 **不可外推：**颜色、流汁颜色和肉质触感都不能替代最冷可食位置的温度测量。 [来源](../references.md#fsis-safe-temperature) |
| [剩菜再加热中心温度](../safety/cooling-holding-reheating.md) | 全部 / `cooked-leftovers` | 73.9 °C | USDA 家庭剩菜指南；再加热时检查最冷处和多个位置。 **不可外推：**这是再加热安全底线，不是初次烹调所有整块肉的统一口感终点。 [来源](../references.md#fsis-leftovers) |
| [家庭熟食及时冷藏窗口](../safety/cooling-holding-reheating.md) | 全部 / `cooked-food` | 2 小时 | 熟食离开加热或保温设备后，应在该最长时间内放入冷藏条件。 **不可外推：**这不是允许食物先静置两小时再开始降温；高于约 32.2°C 的环境窗口更短。 [来源](../references.md#fsis-leftovers) |
| [零售餐饮冷却第一阶段](../safety/cooling-holding-reheating.md) | 全部 / `cooked-tcs-food` | 2 小时 | FDA Food Code 2022 的零售餐饮模型要求食品由 57°C 降至 21°C。 **不可外推：**这是零售餐饮监管模型，不是脱离设备、容器和卫生体系后自动适用的家庭法规。 [来源](../references.md#fda-food-code-2022) |
| [零售餐饮完整冷却总时限](../safety/cooling-holding-reheating.md) | 全部 / `cooked-tcs-food` | 6 小时 | FDA Food Code 2022 的零售餐饮模型要求食品由 57°C 降至 5°C。 **不可外推：**总时限包含第一阶段；不可把两个时限相加，也不可替代产品专用验证流程。 [来源](../references.md#fda-food-code-2022) |
| [USDA 家庭烟熏炉空气温度范围](../methods/smoking.md) | 全部 / `smoker-air` | 约 107.2–148.9 °C | USDA 家庭烟熏指南给出的炉内空气运行范围，应由独立炉温计测量。 **不可外推：**炉温不是肉中心温度，也不是烟味、树皮或任一切块的口感最优范围。 [来源](../references.md#fsis-smoking) |

## 研究条件

| 事实 | 物种 / 形态 | 规范数值 | 条件与边界 |
| --- | --- | --- | --- |
| [特定猪肉样品第一 DSC 热峰](../science/heat-and-proteins.md) | 猪 / `research-sample` | 约 54 °C | Bertram 等人的猪肉加热研究报告的三个热分析峰之一。 **不可外推：**DSC 峰是特定样品和实验条件下的热分析信号，不是家庭熟度或安全开关。 [来源](../references.md#pork-protein-dsc-2006) |
| [特定猪肉样品第二 DSC 热峰](../science/heat-and-proteins.md) | 猪 / `research-sample` | 约 65 °C | Bertram 等人的猪肉加热研究报告的三个热分析峰之一。 **不可外推：**DSC 峰是特定样品和实验条件下的热分析信号，不是家庭熟度或安全开关。 [来源](../references.md#pork-protein-dsc-2006) |
| [特定猪肉样品第三 DSC 热峰](../science/heat-and-proteins.md) | 猪 / `research-sample` | 约 77 °C | Bertram 等人的猪肉加热研究报告的三个热分析峰之一。 **不可外推：**DSC 峰是特定样品和实验条件下的热分析信号，不是家庭熟度或安全开关。 [来源](../references.md#pork-protein-dsc-2006) |
| [冻藏鸡胸氯化钠剂量研究范围](../ingredients/salt-brines-injection.md) | 鸡 / `frozen-breast-research-sample` | 0–2 % | Petracci 等人的研究设置 12 个盐量档位，覆盖该完整研究范围。 **不可外推：**样品曾在 -24°C 冻藏三个月后解冻；不可直接当作新鲜鸡胸的家庭配方。 [来源](../references.md#chicken-salt-dose-2013) |
| [商业烟熏牛胸 85°C 后保温组产率](../cuts/brisket.md) | 牛 / `whole-brisket-research-sample` | 59.3 %；保温 3 小时 | 2025 年 96 副 USDA Choice 整副牛胸商业烟熏炉研究中的组间结果。 **不可外推：**这是 85°C 终点后保温三小时的特定商业流程组结果，不是家庭唯一最优终点。 [来源](../references.md#brisket-endpoint-hold-2025) |

## 实践测量

| 事实 | 物种 / 形态 | 规范数值 | 条件与边界 |
| --- | --- | --- | --- |
| [食品温度计冰水校验点](../protocols/measurement.md) | 全部 / `thermometer-check` | 0 °C；等待 30 秒 | 探杆浸入冰水约 50 mm，不接触容器壁或底，并等待读数稳定。 **不可外推：**单点校验不能证明整个量程准确；应保留原始读数并结合具体型号说明书。 [来源](../references.md#fsis-food-thermometers) |
| [USDA 所述食品温度计典型准确度量级](../protocols/measurement.md) | 全部 / `thermometer-specification` | 约 1.1–2.2 °C | USDA Food Thermometers 页面所述典型准确度绝对误差量级。 **不可外推：**这是典型范围而非每支探针的保证值；分辨率也不等于准确度。 [来源](../references.md#fsis-food-thermometers) |

## 使用规则

- `safety` 是明确来源下的安全底线，不与口感终点混写。
- `study` 只描述给定样品、设备和实验设计，不自动生成家庭配方。
- `practice` 是测量或实验起点，必须保留仪器、原始读数和偏差。
- 注册表只保存规范公制值；换算显示不改变原始数据。
