---
schema_version: 1
id: measurement-protocol
title: 质量、尺寸与温度测量
type: protocol
status: published
summary: 定义家庭实验中原始质量、尺寸、温度位置、烹饪损失和成品率的可复现记录方式。
citation_ids: [fsis-safe-temperature, fsis-food-thermometers]
---

# 质量、尺寸与温度测量

## 质量时间点

1. `raw_mass_g`：修整并吸去游离表面液体后。
2. `post_marination_mass_g`：腌制结束、按协议沥干后。
3. `post_cook_mass_g`：刚离开热源时，可选。
4. `post_rest_mass_g`：规定静置结束后，最终成品率基准。

必须说明骨头、绳子、包装和锅内液体是否包含。不同时间点称量容器需去皮。

## 尺寸

记录最大厚度、最小厚度和测量位置。厚度比总质量更能直接解释中心升温时间。形状不规则时拍照并放置直尺。

## 温度

探针尖端进入预计最冷的可食部分；薄肉可从侧面插入。避开骨头、锅面和巨大脂肪缝。大块肉记录环境探针和至少两个肉内位置。

[牛胸 flat 与 point](../cuts/brisket.md)需要分区，[整羊腿](../cuts/lamb-shoulder-leg-rack-shank.md)和大块猪腿需要多点，[鸡胸](../cuts/chicken-breast-and-thigh.md)则常要从侧面插入薄肉。安全终点应对照[即食安全温度](../safety/safe-temperatures.md)，而不是由本协议自行发明。

## 温度计校验与不确定度

<div class="ms-fact-strip">
  <div class="ms-fact">
    <span class="ms-fact__label">冰水校验点</span>
    <span class="ms-fact__value">0°C</span>
    <span class="ms-fact__context">探杆浸入约 50 mm，不接触杯壁或杯底，至少等待 30 秒。</span>
  </div>
  <div class="ms-fact">
    <span class="ms-fact__label">沸水校验点</span>
    <span class="ms-fact__value">海平面 100°C</span>
    <span class="ms-fact__context">沸点随海拔和气压变化，记录当地修正值。</span>
  </div>
  <div class="ms-fact">
    <span class="ms-fact__label">USDA 所述通常范围</span>
    <span class="ms-fact__value">约 ±1.1–2.2°C</span>
    <span class="ms-fact__context">实际以具体型号说明书和校验结果为准，分辨率不等于准确度。</span>
  </div>
</div>

每次校验记录探针型号、读数分辨率、厂家标称精度、校验日期、校验点、原始读数和偏差。不要悄悄“修正”原始数据；保留原值，再另列校正值。官方操作来源见 [USDA FSIS Food Thermometers](../references.md#fsis-food-thermometers)。

## 公式

```text
腌制增重率 = (腌后质量 - 原始质量) / 原始质量 × 100%
原始基准烹饪损失率 = (原始质量 - 静置后质量) / 原始质量 × 100%
腌后基准烹饪损失率 = (腌后质量 - 静置后质量) / 腌后质量 × 100%
成品率 = 静置后质量 / 原始质量 × 100%
厚度收缩率 = (初始厚度 - 最终厚度) / 初始厚度 × 100%
```

质量损失包含水、脂肪和溶出物，不能自动叫作“水分损失”。

将这些原始值写入实验前，先按[对照实验设计](controlled-experiments.md)固定主要结果；入口感受另用[感官评分](sensory-scoring.md)，不要拿成品率替代多汁感。
