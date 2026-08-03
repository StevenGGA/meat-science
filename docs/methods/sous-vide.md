---
schema_version: 1
id: sous-vide
title: 低温慢煮
type: method
status: published
summary: 低温慢煮通过精确水浴和长时间把终温、时间与表面处理分开，但安全不能只看设定温度。
citation_ids: [sous-vide-beef-2018, chicken-sous-vide-2023, fsis-safe-temperature]
heat_transfer: [convection, conduction]
surface_humidity: high
browning_potential: low
moisture_loss_risk: variable
collagen_conversion_potential: time-dependent
---

# 低温慢煮

## 传热

水浴以对流保持袋外温度，热再穿过包装并在肉内传导。厚度决定中心接近水浴温度所需时间，质量不能替代厚度。

## 表面环境

袋内几乎没有蒸发，但肉仍可能因蛋白变化排出大量袋汁。低温慢煮本身不产生干燥褐变表面，通常需要取出、彻底擦干后短时高热处理。

## 控制变量

- 水浴实际温度和校准；
- 肉最大厚度、初始温度和装袋排列；
- 从中心升温到安全时间要求；
- 总持温时间；
- 包装完整性和冷却流程；
- 后煎时间及对中心的再加热。

## 适合切块

厚度均匀的[牛排与 round](../cuts/beef-loin-sirloin-round.md)、[鸡胸和鸡腿](../cuts/chicken-breast-and-thigh.md)、[猪里脊](../cuts/pork-loin-tenderloin.md)以及需要长时软化的牛肩类切块都可研究。不同切块不能套同一时间温度表。

低温慢煮把环境温度控制得更窄，却没有取消[蛋白质的时间—温度历史](../science/heat-and-proteins.md)或[胶原的时间依赖](../science/connective-tissue.md)。袋内高湿也不保证零失水，[盐处理](../ingredients/salt-brines-injection.md)和原料 pH 仍会改变结果。出袋后要擦干并快速建立表面，完整路线见[低温慢煮后煎封](compound-strategies.md)；安全判断还必须结合[即食温度与时间](../safety/safe-temperatures.md)。

## 研究矩阵怎样读，而不是怎样照抄

<div class="ms-evidence-key" aria-label="数值类型">
  <span class="ms-evidence-tag ms-evidence-tag--study">研究条件</span>
</div>

| 研究对象 | 处理矩阵 | 研究观察 | 不能外推的内容 |
| --- | --- | --- | --- |
| 牛半腱肌 | 45°C × 3 小时；65°C × 3 小时；45°C 后 65°C、总计 6 小时；75°C × 30 分钟对照 | 比较失水、剪切力、蛋白与胶原溶解 | 未给定厚度、初温与杀菌验证时，不能变成家庭安全表 |
| 鸡胸与鸡腿，45 只商品肉鸡 | 55°C 或 65°C，各 3/6 小时；75°C 水浴至中心 71°C 对照 | 55°C × 3 小时组烹调损失最低为 9.79%；65°C 组剪切力下降 | 这项品质研究不是 55°C 禽肉家庭即食许可，也不能忽略袋装、厚度和升温段 |

同一“温度 × 时间”在不同肌肉、厚度和初始菌量下不是同一安全过程。研究表用于建立变量和假设；真正的低温禽肉、真空冷藏或 cook-chill 流程需要经验证的杀菌与冷却方案。

## 失败模式

- 把水浴设定温度当成肉中心已经达到；
- 只依据“颜色好看”判断低温禽肉安全；
- 袋内汁多就误判肉一定更多汁；
- 后煎前未擦干，表面蒸而不焦；
- 慢速冷却后长期冷藏，忽略真空环境风险。

## 示例协议

将等厚鸡胸在相同水浴温度处理不同时间，记录袋汁、静置后肉重、剪切/感官嫩度和后煎颜色。食品安全方案必须先按厚度和时间验证，不能由实验结果倒推。

研究来源：[牛半腱肌低温长时加热](../references.md#sous-vide-beef-2018)、[鸡胸与鸡腿低温慢煮条件](../references.md#chicken-sous-vide-2023)。熟后不立即食用时，继续阅读[保温、冷却、储存与再加热](../safety/cooling-holding-reheating.md)。
