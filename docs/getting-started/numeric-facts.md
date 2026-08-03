---
schema_version: 1
id: numeric-facts
title: 数值事实索引
type: guide
status: published
summary: 集中列出带适用范围、来源和不可外推边界的安全、研究与实践数值。
citation_ids: [fsis-safe-temperature, fsis-mechanically-tenderized-beef, fsis-leftovers, fda-food-code-2022, fsis-ground-beef-safety, fsis-smoking, fsis-food-thermometers, pork-protein-dsc-2006, heat-chicken-proteins-2021, chicken-sous-vide-2023, sous-vide-beef-2018, pork-sodium-diffusion-2007, chicken-salt-dose-2013, pork-air-steam-2010, pork-freeze-thaw-2014, brisket-endpoint-hold-2025, lamb-leg-cooking-2023]
---

# 数值事实索引

本页由 `data/numeric_facts.yaml` 构建。数值不是脱离上下文的答案：
安全底线、研究条件和实践测量必须分开阅读。
公制值是注册表的规范值；显示精度不代表测量准确度。

## 当前概览

- 事实总数：48
- 安全底线：15
- 研究条件：31
- 实践测量：2

## 安全底线

| 事实 | 物种 / 形态 | 规范数值 | 对应条件 | 条件与边界 |
| --- | --- | --- | --- | --- |
| [整块牛猪羊最低中心温度](../safety/safe-temperatures.md) | 牛、猪、羊 / `intact-cut` | 62.8 °C；静置 3 分钟 | — | USDA 家庭即食安全表；在最冷可食位置达到目标后静置。 **定位：**Beef Pork Veal and Lamb Steaks Chops Roasts 行 **不可外推：**仅适用于完整整肌，不可套用于绞肉、机械嫩化肉、注射肉或禽肉。 [来源](../references.md#fsis-safe-temperature) |
| [牛猪羊绞肉最低中心温度](../safety/safe-temperatures.md) | 牛、猪、羊 / `ground-meat` | 71.1 °C | — | USDA 家庭即食安全表；在肉饼或肉馅最冷可食位置测量。 **定位：**Ground Meats 行 **不可外推：**不可因原料来自整块肉而改用整肌的较低温度，也不适用于禽肉馅。 [来源](../references.md#fsis-safe-temperature) |
| [禽肉最低中心温度](../safety/safe-temperatures.md) | 鸡、火鸡、鸭 / `poultry` | 73.9 °C | — | USDA 家庭即食安全表；包括整只、带骨、去骨和绞碎禽肉。 **定位：**All Poultry 行 **不可外推：**颜色、流汁颜色和肉质触感都不能替代最冷可食位置的温度测量。 [来源](../references.md#fsis-safe-temperature) |
| [机械嫩化牛肉最低中心温度](../safety/intact-ground-injected.md) | 牛 / `mechanically-tenderized` | 62.8 °C；静置 3 分钟 | — | USDA 家庭处理针刺或刀片嫩化牛肉的最低时间温度；应先查看标签。 **定位：**How should mechanically tenderized beef be cooked 段 **不可外推：**不能按表面可杀菌的完整整肌模型处理，针或刀片可能把表面细菌带入内部。 [来源](../references.md#fsis-mechanically-tenderized-beef) |
| [剩菜再加热中心温度](../safety/cooling-holding-reheating.md) | 全部 / `cooked-leftovers` | 73.9 °C | — | USDA 家庭剩菜指南；再加热时检查最冷处和多个位置。 **定位：**Reheating Leftovers 段 **不可外推：**这是再加热安全底线，不是初次烹调所有整块肉的统一口感终点。 [来源](../references.md#fsis-leftovers) |
| [家庭熟食及时冷藏窗口](../safety/cooling-holding-reheating.md) | 全部 / `cooked-food` | 2 小时 | — | 熟食离开加热或保温设备后，应在该最长时间内放入冷藏条件。 **定位：**Keep Food out of the Danger Zone 段 **不可外推：**这不是允许食物先静置两小时再开始降温；高于约 32.2°C 的环境窗口更短。 [来源](../references.md#fsis-leftovers) |
| [高温环境熟食冷藏窗口](../safety/cooling-holding-reheating.md) | 全部 / `cooked-food` | 1 小时 | 环境温度高于 32.2 °C | USDA 家庭剩菜指南针对环境温度高于约 32.2°C 时的最长室外暴露窗口。 **定位：**Keep Food out of the Danger Zone 段 **不可外推：**这不是所有温度下的通用冷却曲线，也不表示在一小时内微生物风险为零。 [来源](../references.md#fsis-leftovers) |
| [家庭熟食冷藏期限](../safety/cooling-holding-reheating.md) | 全部 / `cooked-leftovers` | 72 小时–96 小时 | — | USDA 家庭剩菜指南对及时冷却并持续冷藏的熟食给出的储存窗口。 **定位：**Store Leftovers Safely 段 **不可外推：**仅在前处理、冷却、容器和冷藏温度均受控时适用；不能凭气味延长窗口。 [来源](../references.md#fsis-leftovers) |
| [零售餐饮冷却第一阶段](../safety/cooling-holding-reheating.md) | 全部 / `cooked-tcs-food` | 2 小时 | 起始温度 57 °C；阶段终温 21 °C | FDA Food Code 2022 的零售餐饮模型要求食品由 57°C 降至 21°C。 **定位：**§3-501.14 Cooling **不可外推：**这是零售餐饮监管模型，不是脱离设备、容器和卫生体系后自动适用的家庭法规。 [来源](../references.md#fda-food-code-2022) |
| [零售餐饮完整冷却总时限](../safety/cooling-holding-reheating.md) | 全部 / `cooked-tcs-food` | 6 小时 | 起始温度 57 °C；最终温度 5 °C | FDA Food Code 2022 的零售餐饮模型要求食品由 57°C 降至 5°C。 **定位：**§3-501.14 Cooling **不可外推：**总时限包含第一阶段；不可把两段时限相加，也不可替代产品专用验证流程。 [来源](../references.md#fda-food-code-2022) |
| [零售餐饮热保温下限](../safety/cooling-holding-reheating.md) | 全部 / `hot-held-tcs-food` | 57 °C | — | FDA Food Code 2022 对需要时间温度控制食品的热保温基准。 **定位：**§3-501.16 Hot and Cold Holding **不可外推：**这是零售餐饮模型下限，不是所有肉类的初次烹调终点或最佳保温品质温度。 [来源](../references.md#fda-food-code-2022) |
| [零售餐饮冷藏上限](../safety/cooling-holding-reheating.md) | 全部 / `cold-held-tcs-food` | 5 °C | — | FDA Food Code 2022 对需要时间温度控制食品的冷藏基准上限。 **定位：**§3-501.16 Hot and Cold Holding **不可外推：**这是零售餐饮模型的产品温度上限，不等于冰箱设定值，也不能补救缓慢冷却。 [来源](../references.md#fda-food-code-2022) |
| [零售餐饮再加热热保温时间温度](../safety/cooling-holding-reheating.md) | 全部 / `reheated-for-hot-holding` | 74 °C；保持 15 秒 | 完成加热窗口 2 小时 | FDA Food Code 2022 对煮熟、冷却后再加热并进入热保温的食品模型。 **定位：**§3-403.11 Reheating for Hot Holding **不可外推：**不等于所有家庭剩菜的唯一流程，也不适用于原包装商业加工食品的另一套条款。 [来源](../references.md#fda-food-code-2022) |
| [处理生绞肉后的洗手时长](../safety/cross-contamination-thermometer-hygiene.md) | 全部 / `raw-ground-meat-handling` | 20 秒 | — | USDA 绞牛肉家庭安全页面要求用肥皂和温水清洗双手。 **定位：**How should raw ground beef be handled 段 **不可外推：**洗手不能替代表面清洁、器具分离、温度计探针清洗和安全加热。 [来源](../references.md#fsis-ground-beef-safety) |
| [USDA 家庭烟熏炉空气温度范围](../methods/smoking.md) | 全部 / `smoker-air` | 约 107.2–148.9 °C | — | USDA 家庭烟熏指南给出的炉内空气运行范围，应由独立炉温计测量。 **定位：**Use Two Thermometers 段 **不可外推：**炉温不是肉中心温度，也不是烟味、树皮或任一切块的口感最优范围。 [来源](../references.md#fsis-smoking) |

## 研究条件

| 事实 | 物种 / 形态 | 规范数值 | 对应条件 | 条件与边界 |
| --- | --- | --- | --- | --- |
| [特定猪肉样品第一 DSC 热峰](../science/heat-and-proteins.md) | 猪 / `research-sample` | 约 54 °C | — | Bertram 等人的猪肉加热研究报告的三个热分析峰之一。 **定位：**Results 的 DSC peak temperatures **不可外推：**DSC 峰是特定样品和实验条件下的热分析信号，不是家庭熟度或安全开关。 [来源](../references.md#pork-protein-dsc-2006) |
| [特定猪肉样品第二 DSC 热峰](../science/heat-and-proteins.md) | 猪 / `research-sample` | 约 65 °C | — | Bertram 等人的猪肉加热研究报告的三个热分析峰之一。 **定位：**Results 的 DSC peak temperatures **不可外推：**DSC 峰是特定样品和实验条件下的热分析信号，不是家庭熟度或安全开关。 [来源](../references.md#pork-protein-dsc-2006) |
| [特定猪肉样品第三 DSC 热峰](../science/heat-and-proteins.md) | 猪 / `research-sample` | 约 77 °C | — | Bertram 等人的猪肉加热研究报告的三个热分析峰之一。 **定位：**Results 的 DSC peak temperatures **不可外推：**DSC 峰是特定样品和实验条件下的热分析信号，不是家庭熟度或安全开关。 [来源](../references.md#pork-protein-dsc-2006) |
| [鸡胸研究讨论的肌球蛋白变性起始温度](../science/heat-and-proteins.md) | 鸡 / `breast-research-sample` | 约 40 °C | — | Bowker 与 Zhuang 的鸡胸终点温度研究在讨论中解释蛋白与失水变化。 **定位：**Discussion 的 protein denaturation 段 **不可外推：**这是变化区间的起点解释，不是所有鸡肉、升温速率和盐 pH 条件下的瞬时开关。 [来源](../references.md#heat-chicken-proteins-2021) |
| [鸡胸研究讨论的肌球蛋白主要完成温度](../science/heat-and-proteins.md) | 鸡 / `breast-research-sample` | 约 53 °C | — | 同一研究讨论指出肌球蛋白在 53°C 以上已完成其所述变性过程。 **定位：**Discussion 的 protein denaturation 段 **不可外推：**不能把此值解释为安全完成、整块均温或水分损失结束。 [来源](../references.md#heat-chicken-proteins-2021) |
| [鸡胸研究讨论的胶原明显收缩起点](../science/connective-tissue.md) | 鸡 / `breast-research-sample` | 约 57 °C | — | 同一研究用该温区解释 57°C 处理后组织空间与水迁移的变化。 **定位：**Discussion 的 collagen shrinkage 段 **不可外推：**胶原收缩不等于胶原已经转化成明胶，且鸡胸不能代表高胶原牛胸或羊腱。 [来源](../references.md#heat-chicken-proteins-2021) |
| [鸡胸研究讨论的肌动蛋白与肌原纤维强收缩区间](../science/heat-and-proteins.md) | 鸡 / `breast-research-sample` | 约 66–73 °C | — | 研究讨论把该区间与肌动蛋白变性、肌原纤维收缩及更多水分损失联系起来。 **定位：**Discussion 的 actin and myofibril shrinkage 段 **不可外推：**区间来自特定鸡胸研究及其文献解释，不是所有肉种共同的精确边界。 [来源](../references.md#heat-chicken-proteins-2021) |
| [鸡肉低温慢煮研究最低蒸煮损失](../methods/sous-vide.md) | 鸡 / `breast-and-thigh-research-sample` | 9.79 % | 水浴温度 55 °C；保温时间 3 小时 | Park 等人的鸡胸与鸡腿低温慢煮矩阵中，55°C 三小时组报告最低蒸煮损失。 **定位：**Results 的 cooking loss 段与 Figure 1 **不可外推：**这是研究样品合并结果，不是家庭禽肉在 55°C 三小时即可安全的证明。 [来源](../references.md#chicken-sous-vide-2023) |
| [鸡肉低温慢煮 55°C 三小时组含水量](../methods/sous-vide.md) | 鸡 / `breast-and-thigh-research-sample` | 72.45 g/100g | 水浴温度 55 °C；保温时间 3 小时 | Park 等人的近似组成分析结果，鸡胸和鸡腿作为模型因素同时分析。 **定位：**Table 2 Moisture 行 **不可外推：**含水量不是入口多汁感，也不能单独代表成品率、嫩度或安全性。 [来源](../references.md#chicken-sous-vide-2023) |
| [鸡肉低温慢煮 65°C 六小时组含水量](../methods/sous-vide.md) | 鸡 / `breast-and-thigh-research-sample` | 68.49 g/100g | 水浴温度 65 °C；保温时间 6 小时 | Park 等人的近似组成分析结果，在该研究矩阵中低于 55°C 三小时组。 **定位：**Table 2 Moisture 行 **不可外推：**两组差异同时包含温度和时间，不能只归因于其中一个变量。 [来源](../references.md#chicken-sous-vide-2023) |
| [牛半腱肌 45°C 三小时组剪切力](../science/muscle-and-tenderness.md) | 牛 / `semitendinosus-research-sample` | 31.49 N | 处理温度 45 °C；处理时间 3 小时 | Ismail 等人的低温长时研究报告 Warner Bratzler 剪切力均值。 **定位：**Table 2 Warner Bratzler shear force 行 **不可外推：**低剪切力不等于完成烹调、安全或感官最佳；45°C 组的结构状态必须按原研究解释。 [来源](../references.md#sous-vide-beef-2018) |
| [牛半腱肌 65°C 三小时组剪切力](../science/muscle-and-tenderness.md) | 牛 / `semitendinosus-research-sample` | 75.54 N | 处理温度 65 °C；处理时间 3 小时 | Ismail 等人的低温长时研究报告 Warner Bratzler 剪切力均值。 **定位：**Table 2 Warner Bratzler shear force 行 **不可外推：**单个三小时温度点不能代表更长时间的胶原转化，也不能跨切块外推。 [来源](../references.md#sous-vide-beef-2018) |
| [牛半腱肌 45→65°C 顺序组剪切力](../methods/compound-strategies.md) | 牛 / `semitendinosus-research-sample` | 63.57 N | 总处理时间 6 小时；第一阶段温度 45 °C；第二阶段温度 65 °C | Ismail 等人的顺序温度组总处理六小时，报告 Warner Bratzler 剪切力均值。 **定位：**Table 2 SV45-65 组 **不可外推：**这是特定顺序和总时长，不证明任意两阶段程序都优于单阶段。 [来源](../references.md#sous-vide-beef-2018) |
| [牛半腱肌 75°C 三十分钟对照组剪切力](../science/muscle-and-tenderness.md) | 牛 / `semitendinosus-research-sample` | 63.08 N | 处理温度 75 °C；处理时间 30 分钟 | Ismail 等人的常规高温短时对照组 Warner Bratzler 剪切力均值。 **定位：**Table 2 CON75 组 **不可外推：**与顺序组数值接近不表示内部机制、失水或感官结果相同。 [来源](../references.md#sous-vide-beef-2018) |
| [猪肉中钠的一维扩散系数量级](../science/water-salt-ph.md) | 猪 / `cylindrical-research-sample` | 5e-10–7e-10 m²/s | 实验温度 21 °C | Vestergaard 等人用 22Na 示踪和规定圆柱几何从单端扩散得到的系数范围。 **定位：**Abstract 的 diffusion coefficients **不可外推：**这是规定几何与单向扩散实验的数量级；真实肉块受纤维、脂肪、膜、温度和个体差异影响。 [来源](../references.md#pork-sodium-diffusion-2007) |
| [冻藏鸡胸氯化钠剂量研究范围](../ingredients/salt-brines-injection.md) | 鸡 / `frozen-breast-research-sample` | 0–2 % | 冻藏温度 -24 °C | Petracci 等人的研究设置 12 个盐量档位，覆盖该完整研究范围。 **定位：**Materials and Methods 的 NaCl treatments **不可外推：**样品曾冷冻三个月后解冻；不可直接当作新鲜鸡胸的家庭配方。 [来源](../references.md#chicken-salt-dose-2013) |
| [猪里脊 100°C 干空气中心到 75°C 时间](../science/heat-and-proteins.md) | 猪 / `loin-research-sample` | 4698 秒 | 烤箱温度 100 °C；相对湿度约 5.1 %；样品短边 30 mm；样品长边 60 mm；中心终温 75 °C | Rinaldi 等人的强制对流烤箱研究；表中平均时间与相对湿度对应同一处理。 **定位：**Table 1 FC 100°C 行 **不可外推：**只适用于该尺寸、初温、风速、设备和终点；不是每 30 mm 猪肉的通用时间表。 [来源](../references.md#pork-air-steam-2010) |
| [猪里脊 100°C 蒸汽组合中心到 75°C 时间](../science/heat-and-proteins.md) | 猪 / `loin-research-sample` | 618 秒 | 烤箱温度 100 °C；相对湿度约 87.8 %；样品短边 30 mm；样品长边 60 mm；中心终温 75 °C | 同一研究的强制对流加蒸汽组；高湿与干空气组样品几何和中心终点相同。 **定位：**Table 1 FC/S 100°C 行 **不可外推：**蒸汽组的快速升温依赖高湿、冷凝和特定风速设备，不能外推为普通家用烤箱蒸盘效果。 [来源](../references.md#pork-air-steam-2010) |
| [猪里脊 140°C 干空气中心到 75°C 时间](../methods/dry-heat.md) | 猪 / `loin-research-sample` | 1194 秒 | 烤箱温度 140 °C；相对湿度约 2.1 %；中心终温 75 °C | 同一研究的强制对流 140°C 组，样品仍为 30×30×60 mm。 **定位：**Table 1 FC 140°C 行 **不可外推：**时间同时受形状、初温、表面换热和风速控制，不能只凭炉温缩放。 [来源](../references.md#pork-air-steam-2010) |
| [猪里脊 140°C 蒸汽组合中心到 75°C 时间](../methods/moist-heat.md) | 猪 / `loin-research-sample` | 588 秒 | 烤箱温度 140 °C；相对湿度约 20.9 %；中心终温 75 °C | 同一研究的强制对流加蒸汽 140°C 组，样品仍为 30×30×60 mm。 **定位：**Table 1 FC/S 140°C 行 **不可外推：**研究中的蒸汽注入和风速是设备条件，不能把相同炉温视为相同热通量。 [来源](../references.md#pork-air-steam-2010) |
| [特定冷冻猪肉解冻损失范围](../science/freezing-thawing.md) | 猪 / `belly-and-ham-research-sample` | 0.63–1.38 % | 样品厚度 50–70 mm；样品质量约 500 g | Ku 等人对约 500 g、厚 50–70 mm 猪腹与猪腿样品比较两种冷冻和四种解冻方法。 **定位：**Abstract 与 Table 1 thawing loss **不可外推：**范围混合了部位、冷冻设备和解冻方法，不能证明微波对所有肉块品质最佳或最安全。 [来源](../references.md#pork-freeze-thaw-2014) |
| [商业烟熏牛胸 85°C 后保温组产率](../cuts/brisket.md) | 牛 / `whole-brisket-research-sample` | 59.3 %；保温 3 小时 | 中心终点 85 °C | 2025 年 96 副 USDA Choice 整副牛胸商业烟熏炉研究中的组间结果。 **定位：**Results 的 cooking yield **不可外推：**这是特定商业设备、等级、修脂和烟熏程序的组结果，不是家庭唯一最优终点。 [来源](../references.md#brisket-endpoint-hold-2025) |
| [商业烟熏牛胸 90°C 后保温组产率](../cuts/brisket.md) | 牛 / `whole-brisket-research-sample` | 56 %；保温 3 小时 | 中心终点 90 °C | 与 85°C 保温组同一研究矩阵，用于显示终点与保温共同改变产率。 **定位：**Results 的 cooking yield **不可外推：**59.3% 与 56.0% 是两个组结果，不能仅凭差值归因于温度而忽略样品变异与整个程序。 [来源](../references.md#brisket-endpoint-hold-2025) |
| [牛胸 flat 75°C 无保温组胶原溶解度](../science/connective-tissue.md) | 牛 / `brisket-flat-research-sample` | 12.88 % | 中心终点 75 °C；保温时间 0 小时 | 同一商业烟熏研究中，75°C 无保温组报告最低的 flat 胶原溶解度。 **定位：**Results 的 collagen solubility **不可外推：**胶原溶解度不是整块嫩度百分比；flat 与 point 也不能合并解释。 [来源](../references.md#brisket-endpoint-hold-2025) |
| [牛胸 point 75°C 无保温组胶原溶解度](../science/connective-tissue.md) | 牛 / `brisket-point-research-sample` | 9.81 % | 中心终点 75 °C；保温时间 0 小时 | 同一商业烟熏研究中，75°C 无保温组报告最低的 point 胶原溶解度。 **定位：**Results 的 collagen solubility **不可外推：**point 的脂肪和结构不同于 flat，不能用单一胶原数字预测整副牛胸口感。 [来源](../references.md#brisket-endpoint-hold-2025) |
| [羊腿 knuckle 规定烧烤条件总体喜好](../cuts/lamb-leg.md) | 羊 / `leg-muscle-research-sample` | 66.6 score | 离火中心温度约 65 °C；样片厚度 15 mm | 65 只羔羊研究中 knuckle 在规定接触烤盘条件下的消费者总体喜好均值。 **定位：**Table 3 knuckle overall liking grill **不可外推：**分数属于规定样片、设备、时间、静置和评审流程，不能当作家庭配方评分保证。 [来源](../references.md#lamb-leg-cooking-2023) |
| [羊腿 knuckle 规定烤制条件总体喜好](../cuts/lamb-leg.md) | 羊 / `leg-muscle-research-sample` | 56 score | 离火中心温度约 65 °C；静置至少 10 分钟 | 同一研究中 knuckle 在 160°C 烤制条件下的消费者总体喜好均值。 **定位：**Table 3 knuckle overall liking roast **不可外推：**与烧烤组的差异同时包含样品几何和热流方式，不能归结为烤箱本身。 [来源](../references.md#lamb-leg-cooking-2023) |
| [羊腿 outside 规定烧烤条件总体喜好](../cuts/lamb-leg.md) | 羊 / `leg-muscle-research-sample` | 61.7 score | 离火中心温度约 65 °C | 同一研究中 outside flat 在规定接触烤盘条件下的消费者总体喜好均值。 **定位：**Table 3 outside overall liking grill **不可外推：**不能跨羊龄、肌群、切片厚度和消费者群体外推。 [来源](../references.md#lamb-leg-cooking-2023) |
| [羊腿 outside 规定烤制条件总体喜好](../cuts/lamb-leg.md) | 羊 / `leg-muscle-research-sample` | 52.9 score | 离火中心温度约 65 °C | 同一研究中 outside 在规定 160°C 烤制条件下的消费者总体喜好均值。 **定位：**Table 3 outside overall liking roast **不可外推：**不能把单一分数解释成所有整羊腿烤制都会低于烧烤。 [来源](../references.md#lamb-leg-cooking-2023) |
| [羊腿 topside 规定烧烤条件总体喜好](../cuts/lamb-leg.md) | 羊 / `leg-muscle-research-sample` | 53.3 score | 离火中心温度约 65 °C | 同一研究中 topside 在规定接触烤盘条件下的消费者总体喜好均值。 **定位：**Table 3 topside overall liking grill **不可外推：**分数是特定实验均值，不是羊腿肌群的固定品质常数。 [来源](../references.md#lamb-leg-cooking-2023) |
| [羊腿 topside 规定烤制条件总体喜好](../cuts/lamb-leg.md) | 羊 / `leg-muscle-research-sample` | 49.8 score | 离火中心温度约 65 °C | 同一研究中 topside 在规定 160°C 烤制条件下的消费者总体喜好均值。 **定位：**Table 3 topside overall liking roast **不可外推：**实验比较是方法与几何的组合，不能单凭此值选择所有羊腿的做法。 [来源](../references.md#lamb-leg-cooking-2023) |

## 实践测量

| 事实 | 物种 / 形态 | 规范数值 | 对应条件 | 条件与边界 |
| --- | --- | --- | --- | --- |
| [食品温度计冰水校验点](../protocols/measurement.md) | 全部 / `thermometer-check` | 0 °C；等待 30 秒 | 浸入深度约 50 mm | 探针浸入冰水约 50 mm，不接触容器壁或底，并等待读数稳定。 **定位：**Ice Water Method 段 **不可外推：**单点校验不能证明整个量程准确；应保留原始读数并结合具体型号说明书。 [来源](../references.md#fsis-food-thermometers) |
| [USDA 所述食品温度计典型准确度量级](../protocols/measurement.md) | 全部 / `thermometer-specification` | 约 1.1–2.2 °C | — | USDA Food Thermometers 页面所述典型准确度绝对误差量级。 **定位：**Types of Food Thermometers 段 **不可外推：**这是典型范围而非每支探针的保证值；分辨率也不等于准确度。 [来源](../references.md#fsis-food-thermometers) |

## 使用规则

- `safety` 是明确来源下的安全底线，不与口感终点混写。
- `study` 只描述给定样品、设备和实验设计，不自动生成家庭配方。
- `practice` 是测量或实验起点，必须保留仪器、原始读数和偏差。
- 注册表只保存规范公制值；换算显示不改变原始数据。
