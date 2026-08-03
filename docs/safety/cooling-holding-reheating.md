---
schema_version: 1
id: cooling-holding-reheating
title: 保温、冷却、储存与再加热
type: safety
status: published
summary: 分开说明家庭剩菜指南与零售食品规范，并用实际中心温度曲线管理大块 BBQ 的冷却和再加热。
citation_ids: [fsis-leftovers, fda-food-code-2022, fsis-safe-temperature]
---

# 保温、冷却、储存与再加热

熟肉离开炉子以后，安全管理并没有结束。牛胸、猪肩、整羊腿和成批香肠的体积大、中心降温慢，不能只记录“几点放进冰箱”；需要区分家庭指南、零售餐饮规范和产品专用验证流程。

<div class="ms-evidence-key" aria-label="数值类型">
  <span class="ms-evidence-tag ms-evidence-tag--safety">安全底线</span>
  <span class="ms-evidence-tag ms-evidence-tag--study">监管测量框架</span>
</div>

## 家庭 USDA 指南

<div class="ms-fact-strip">
  <div class="ms-fact">
    <span class="ms-fact__label">安全底线</span>
    <span class="ms-fact__value">2 小时内冷藏</span>
    <span class="ms-fact__context">熟食离开加热或保温设备后；不是“放两小时再开始降温”。</span>
  </div>
  <div class="ms-fact">
    <span class="ms-fact__label">高温环境</span>
    <span class="ms-fact__value">1 小时</span>
    <span class="ms-fact__context">环境温度高于约 32.2°C 时，室温暴露窗口缩短。</span>
  </div>
  <div class="ms-fact">
    <span class="ms-fact__label">冷藏剩菜</span>
    <span class="ms-fact__value">3–4 天</span>
    <span class="ms-fact__context">适用于已正确处理并及时冷藏的多数熟肉剩菜。</span>
  </div>
  <div class="ms-fact">
    <span class="ms-fact__label">再加热</span>
    <span class="ms-fact__value">73.9°C</span>
    <span class="ms-fact__context">在最冷可食位置测量；微波加热后也要检查多个位置。</span>
  </div>
</div>

大块熟肉应尽快分成小份或切成较小块，放入浅容器冷却。这个做法缩短中心到冷空气的传热距离；它不能被“冰箱很冷”替代。

## FDA Food Code：零售餐饮测量框架

下列数值来自美国 FDA Food Code 2022，是面向零售与餐饮监管的模型规范，不是自动适用于每个家庭的法规：

| 过程 | Food Code 条件 |
| --- | --- |
| 第一阶段冷却 | 57°C 降至 21°C，不超过 2 小时 |
| 完整冷却 | 57°C 降至 5°C，总计不超过 6 小时 |
| 热藏 | 57°C 或以上 |
| 冷藏 | 5°C 或以下 |
| 为热藏而再加热 | 所有部分达到 74°C、保持 15 秒；升温过程不超过 2 小时 |

<div class="ms-scope-note">
  <strong>边界：</strong>这些数值可以帮助高级家庭实验理解“实际中心冷却曲线”，但不能把零售设备、容器、卫生体系和监管条件省略后写成一句家庭口诀。
</div>

## 大块 BBQ 怎样测

1. 记录离开炉子、结束保温、分切和进入冷藏的时间。
2. 在最厚、预计最慢冷却的位置保留一支已校验探针；不要只测表面。
3. 同时记录冰箱空气温度和肉中心温度，两者不是同一个量。
4. 牛胸 flat、point 和交界处可分开测；猪肩应避开大骨和脂肪缝。
5. 不要为了“慢慢降温更入味”让大块肉在无控制环境中长时间停留。

探针位置和原始数据格式见[质量、尺寸与温度测量](../protocols/measurement.md)。切块、装盘与保温都是[复合烹饪状态机](../methods/compound-strategies.md)的一部分，而不是烹饪完成后的附注。

## 常见失败

- 只记录放入冰箱时间，没有记录中心温度；
- 整副牛胸或整锅肉直接装入深容器；
- 让保温箱从热藏逐渐变成无监控的缓慢冷却箱；
- 反复加热整批肉，再把剩余部分重新冷却；
- 把真空袋当成长期冷藏或常温保存许可；
- 把“闻起来正常”当成安全测量。

涉及[低温慢煮](../methods/sous-vide.md)、[烟熏](../methods/smoking.md)、真空包装、腌制盐或发酵时，还需阅读[高风险处理边界](high-risk-processes.md)。

## 建议记录，而不是危险实验

不要故意让食物违反安全边界来做对照。可以在正常安全流程中记录不同分装厚度和容器深度的中心冷却曲线，并比较达到同一温度所需时间；原始数据保留到[实验库](../experiments/index.md)。

## 参考

- [USDA FSIS：Leftovers and Food Safety](../references.md#fsis-leftovers)
- [FDA Food Code 2022](../references.md#fda-food-code-2022)
- [USDA FSIS：Safe Minimum Internal Temperature Chart](../references.md#fsis-safe-temperature)
