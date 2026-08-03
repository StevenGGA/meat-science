---
schema_version: 1
id: smoking
title: 烟熏
type: method
status: published
summary: 烟熏同时管理低速加热、蒸发、烟沉积、表面形成与食品安全。
citation_ids: [fsis-smoking, fsis-safe-temperature]
heat_transfer: [convection, radiation]
surface_humidity: variable
browning_potential: moderate
moisture_loss_risk: high
collagen_conversion_potential: time-dependent
---

# 烟熏

## 传热

烟熏炉主要以热气对流和热源/炉壁辐射加热，炉篦接触处还有传导。天气、风、燃料和开盖都会改变实际环境。

## 表面环境

表面最初潮湿，容易接受烟中可溶和可凝结成分；随后蒸发形成干燥外层。包纸或包铝箔会降低蒸发并软化外壳。所谓“stall”可理解为蒸发冷却与进入热量竞争，不是肉停止吸热。

## 控制变量

- 炉腔温度与食物温度两支探针；
- 木材、燃烧状态和烟的持续时间；
- 表面盐、糖与湿度；
- 肉厚度、脂肪和放置方向；
- 包裹时间与材料；
- 最低安全温度和总时间。

## USDA 家庭烟熏安全数值

<div class="ms-evidence-key" aria-label="数值类型">
  <span class="ms-evidence-tag ms-evidence-tag--safety">安全底线</span>
</div>

<div class="ms-fact-strip">
  <div class="ms-fact">
    <span class="ms-fact__label">烟熏炉空气</span>
    <span class="ms-fact__value">107.2–148.9°C</span>
    <span class="ms-fact__context">USDA 家庭烟熏指南给出的运行范围；用炉温计独立测量，不等于肉中心温度。</span>
  </div>
  <div class="ms-fact">
    <span class="ms-fact__label">酱汁时机</span>
    <span class="ms-fact__value">最后 15–30 分钟</span>
    <span class="ms-fact__context">若要使用先前接触过生肉的腌料，必须先煮沸；更稳妥的是预留未接触生肉的一份。</span>
  </div>
  <div class="ms-fact">
    <span class="ms-fact__label">熟后冷藏</span>
    <span class="ms-fact__value">2 小时内</span>
    <span class="ms-fact__context">大块肉还需分切、浅容器和中心冷却曲线；详见冷却页。</span>
  </div>
</div>

这些是过程安全边界，不是烟味或树皮的最优参数。肉应先完全解冻，腌制过程保持冷藏，并同时使用炉温计和食品温度计。

## 适合切块

[牛胸](../cuts/brisket.md)、牛肋和[猪肩](../cuts/pork-shoulder-and-ribs.md)适合长时间烟熏。猪肋和鸡腿时间更短。[瘦鸡胸](../cuts/chicken-breast-and-thigh.md)需要更严格防止过度失水；[香肠](../science/sausage-science.md)还需要独立的绞肉、肠衣和安全模型。

烤炉不是烟盒，而是[火、氧气、燃料和气流](../science/fire-smoke-pit-control.md)组成的控制系统。表面先经历蒸发、烟气沉积，再可能进入[褐变](../science/browning-resting.md)。[腌制盐与烟](../ingredients/curing-salts-and-smoke.md)不能互相替代安全功能；[香辛料颗粒](../ingredients/spices-aromatics.md)和[糖](../ingredients/sugar-browning.md)又会改变树皮与焦化边界。包裹、拆包和转湿热应按[复合策略](compound-strategies.md)的状态信号执行。

## 失败模式

- 冷冻肉直接进入低温烟熏炉，在危险温区停留过久；
- 只看烟色，不测炉温和中心温度；
- 不充分燃烧产生刺激性沉积；
- 反复打开炉盖，温度曲线无法复现；
- 认为烟熏本身可替代足够热处理。

## 示例协议

同一猪肩分两次按相同盐量和炉温烟熏，一次在表面颜色达到目标后包裹，一次全程不包。比较总时间、静置后成品率、外壳硬度和烟味强度。

熟后处理见[保温、冷却、储存与再加热](../safety/cooling-holding-reheating.md)。安全数值来源见 [USDA FSIS Smoking Meat and Poultry](../references.md#fsis-smoking)。
