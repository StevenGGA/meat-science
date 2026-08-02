---
schema_version: 1
id: interactive-knowledge-map
title: 互动 BBQ 知识导图
type: index
status: published
summary: 用可搜索、可筛选的关系图探索肉的部位、科学机制、烹饪方法与调料之间的联系。
citation_ids: []
hide: [toc]
---

# 互动 BBQ 知识导图

BBQ 不是一张“温度—时间”表，而是一组互相牵制的选择。点一个节点，看它怎样连接到肉的结构、热与烟、调味机制和下一步工艺。

<div id="bbq-atlas" class="bbq-atlas">
  <div class="atlas-intro">
    <p>从任意概念出发：发光连线表示直接关系，右侧会解释这个节点在整套 BBQ 决策里的位置。</p>
    <span class="atlas-count" aria-live="polite">29 个节点</span>
  </div>

  <div class="atlas-controls" aria-label="知识导图控制">
    <div class="atlas-search">
      <label for="atlas-search">搜索节点</label>
      <input id="atlas-search" type="search" placeholder="例如：胶原、牛胸、盐、烟熏" autocomplete="off">
    </div>
    <div class="atlas-filters" aria-label="按知识域筛选">
      <button class="atlas-filter" type="button" data-category="all" aria-pressed="true">全部</button>
      <button class="atlas-filter" type="button" data-category="cuts" aria-pressed="false">肉与部位</button>
      <button class="atlas-filter" type="button" data-category="science" aria-pressed="false">肉类科学</button>
      <button class="atlas-filter" type="button" data-category="methods" aria-pressed="false">烹饪方法</button>
      <button class="atlas-filter" type="button" data-category="ingredients" aria-pressed="false">调料与处理剂</button>
      <button class="atlas-reset" type="button">重置</button>
    </div>
  </div>

  <p id="atlas-status" class="atlas-visually-hidden" aria-live="polite">互动导图已就绪。</p>

  <div class="atlas-workspace">
    <div class="atlas-canvas" role="region" aria-label="BBQ 知识关系图；可用 Tab 或方向键在节点之间移动">
      <svg class="atlas-lines" aria-hidden="true"></svg>

      <span class="atlas-domain-label" data-category="cuts">肉与部位</span>
      <span class="atlas-domain-label" data-category="science">肉类科学</span>
      <span class="atlas-domain-label" data-category="methods">烹饪方法</span>
      <span class="atlas-domain-label" data-category="ingredients">调料与处理剂</span>

      <a class="atlas-node atlas-core" style="--x: 50%; --y: 49%" href="../../getting-started/bbq-mastery-path/" data-node="bbq" data-category="core" data-title="BBQ 决策系统" data-keywords="学习路径 火候 风味 部位 调料" data-summary="先识别肉的结构，再选择热、烟、盐与表面策略；每个节点都只是这套决策系统的一部分。">BBQ 决策系统</a>

      <a class="atlas-node" style="--x: 8%; --y: 15%" href="../../cuts/beef-map/" data-node="beef-map" data-category="cuts" data-title="牛肉地图" data-keywords="牛 部位 原始分割" data-summary="牛的不同原始分割在做功程度、胶原、脂肪与纤维方向上差异巨大。">牛肉地图</a>
      <a class="atlas-node" style="--x: 26%; --y: 15%" href="../../cuts/pork-map/" data-node="pork-map" data-category="cuts" data-title="猪肉地图" data-keywords="猪 部位 原始分割" data-summary="从肩、腰脊到腹、腿和头蹄，猪肉同时覆盖快火嫩切与慢火胶原型切块。">猪肉地图</a>
      <a class="atlas-node" style="--x: 8%; --y: 27%" href="../../cuts/brisket/" data-node="brisket" data-category="cuts" data-title="牛胸" data-keywords="brisket flat point 胶原" data-summary="牛胸把胶原转化、蒸发冷却、烟熏、包裹与逆纹切片集中到同一个项目里。">牛胸 Brisket</a>
      <a class="atlas-node" style="--x: 27%; --y: 27%" href="../../cuts/chuck-and-ribs/" data-node="beef-ribs" data-category="cuts" data-title="牛肩与牛肋" data-keywords="chuck ribs 短肋 牛颊" data-summary="相邻部位也可能拥有不同厚度、脂肪层与胶原负荷，因此不能共用一张时间表。">牛肩与牛肋</a>
      <a class="atlas-node" style="--x: 8%; --y: 39%" href="../../cuts/pork-shoulder-and-ribs/" data-node="pork-shoulder" data-category="cuts" data-title="猪肩与猪肋" data-keywords="pulled pork 排骨 猪肩" data-summary="猪肩适合长时间软化与撕肉；猪肋更强调表层调味、咬感和不过火。">猪肩与猪肋</a>
      <a class="atlas-node" style="--x: 27%; --y: 39%" href="../../cuts/pork-belly-ham-hock/" data-node="pork-belly" data-category="cuts" data-title="猪腹与火腿" data-keywords="五花 bacon ham 蹄膀" data-summary="脂肪层、皮、胶原与腌制需求让猪腹和腿部成为复合工艺的典型对象。">猪腹与火腿</a>
      <a class="atlas-node" style="--x: 17%; --y: 47%" href="../../cuts/lamb-shoulder-leg-rack-shank/" data-node="lamb" data-category="cuts" data-title="羊肉部位" data-keywords="羊肩 羊腿 羊排 羊腱" data-summary="羊肩、羊腿、羊排与羊腱分别对应慢烤、切片、快火和湿热等不同路线。">羊肉部位</a>
      <a class="atlas-node" style="--x: 35%; --y: 34%" href="../../cuts/chicken-breast-and-thigh/" data-node="chicken" data-category="cuts" data-title="鸡胸与鸡腿" data-keywords="鸡 禽肉 白肉 深色肉" data-summary="鸡胸的窄熟度窗口与鸡腿更高的胶原、脂肪和肌红蛋白含量形成鲜明对照。">鸡胸与鸡腿</a>

      <a class="atlas-node" style="--x: 68%; --y: 12%" href="../../science/muscle-and-tenderness/" data-node="muscle" data-category="science" data-title="肌肉与嫩度" data-keywords="肌纤维 纹理 做功 嫩" data-summary="肌纤维方向、肌节状态和动物生前做功共同塑造基础嫩度。">肌肉与嫩度</a>
      <a class="atlas-node" style="--x: 87%; --y: 12%" href="../../science/connective-tissue/" data-node="collagen" data-category="science" data-title="胶原与明胶" data-keywords="结缔组织 collagen gelatin 软化" data-summary="富胶原切块需要时间与合适温度把结构性胶原转为明胶，同时避免肌纤维过度失水。">胶原与明胶</a>
      <a class="atlas-node" style="--x: 68%; --y: 23%" href="../../science/water-salt-ph/" data-node="water-salt" data-category="science" data-title="水、盐与 pH" data-keywords="保水 渗透 扩散 酸碱" data-summary="盐和 pH 会改变蛋白质电荷、溶解性与保水表现，但效果受浓度、时间和结构限制。">水、盐与 pH</a>
      <a class="atlas-node" style="--x: 87%; --y: 23%" href="../../science/heat-and-proteins/" data-node="heat" data-category="science" data-title="热与蛋白质" data-keywords="温度 时间 变性 收缩" data-summary="最终口感来自整段温度历史，而不只是离火时看到的一个中心温度。">热与蛋白质</a>
      <a class="atlas-node" style="--x: 68%; --y: 34%" href="../../science/fat-flavor-juiciness/" data-node="fat" data-category="science" data-title="脂肪与多汁感" data-keywords="脂肪 风味 润滑 大理石纹" data-summary="脂肪贡献香气载体与润滑感，却不能自动补回已经从肌纤维中流失的水。">脂肪与多汁感</a>
      <a class="atlas-node" style="--x: 87%; --y: 34%" href="../../science/browning-resting/" data-node="browning" data-category="science" data-title="褐变与静置" data-keywords="美拉德 焦化 bark 静置" data-summary="干燥、高表面温度与反应底物共同推动褐变；静置则改变热和汁液在切块中的分布。">褐变与静置</a>
      <a class="atlas-node" style="--x: 68%; --y: 45%" href="../../science/fire-smoke-pit-control/" data-node="fire-smoke" data-category="science" data-title="火与烟控制" data-keywords="燃料 氧气 炉温 气流 清洁烟" data-summary="稳定 BBQ 不只看温度：燃料、进排气、燃烧完整度和肉在炉内的位置同样关键。">火与烟控制</a>
      <a class="atlas-node" style="--x: 87%; --y: 45%" href="../../science/sausage-science/" data-node="sausage" data-category="science" data-title="香肠科学" data-keywords="乳化 蛋白提取 脂肪 肠衣" data-summary="香肠依靠盐溶性蛋白、低温加工和颗粒控制，把肉、水与脂肪组织成稳定结构。">香肠科学</a>

      <a class="atlas-node" style="--x: 8%; --y: 61%" href="../../methods/dry-heat/" data-node="dry-heat" data-category="methods" data-title="干热与直火" data-keywords="煎 烤 烧烤 空气炸" data-summary="高热通量与干燥表面擅长制造褐变，却给内部熟度留下更窄的控制窗口。">干热与直火</a>
      <a class="atlas-node" style="--x: 27%; --y: 61%" href="../../methods/moist-heat/" data-node="moist-heat" data-category="methods" data-title="湿热与带盖" data-keywords="炖 煮 压力锅 包裹" data-summary="湿热抑制表面蒸发并加速温度均匀化，适合胶原型切块，但不等于不会失水。">湿热与带盖</a>
      <a class="atlas-node" style="--x: 8%; --y: 73%" href="../../methods/smoking/" data-node="smoking" data-category="methods" data-title="烟熏" data-keywords="low and slow 木材 烟环 bark" data-summary="烟熏同时控制热、表面干燥、燃烧产物沉积和时间，是多变量耦合的方法。">烟熏</a>
      <a class="atlas-node" style="--x: 27%; --y: 73%" href="../../methods/sous-vide/" data-node="sous-vide" data-category="methods" data-title="低温慢煮" data-keywords="真空 水浴 精准温控" data-summary="水浴让温度边界更精确，时间则继续改变蛋白质与胶原；离袋后通常还需处理表面。">低温慢煮</a>
      <a class="atlas-node" style="--x: 17%; --y: 86%" href="../../methods/compound-strategies/" data-node="compound" data-category="methods" data-title="复合工艺" data-keywords="反向煎 包裹 烟熏后炖 分阶段" data-summary="把烟熏、包裹、湿热、静置与高温收尾按目标排序，而不是把所有步骤同时堆上去。">复合工艺</a>

      <a class="atlas-node" style="--x: 68%; --y: 59%" href="../../ingredients/salt-brines-injection/" data-node="salt" data-category="ingredients" data-title="盐、盐水与注射" data-keywords="干腌 brine injection 扩散 保水" data-summary="盐既调味也改变部分肌肉蛋白；进入深度主要取决于浓度梯度、时间与肉块尺寸。">盐与盐水</a>
      <a class="atlas-node" style="--x: 87%; --y: 59%" href="../../ingredients/acids-dairy-alcohol/" data-node="acid" data-category="ingredients" data-title="酸、乳与酒" data-keywords="醋 柠檬 酸奶 红酒 腌料" data-summary="酸主要改变表面蛋白与风味环境，长时间强酸处理可能让表层粉化而非均匀变嫩。">酸、乳与酒</a>
      <a class="atlas-node" style="--x: 68%; --y: 70%" href="../../ingredients/sugar-browning/" data-node="sugar" data-category="ingredients" data-title="糖与褐变" data-keywords="蜂蜜 糖蜜 焦糖 bark 烧焦" data-summary="糖帮助建立颜色与风味层次，也会提高高温阶段过度焦黑的风险。">糖与褐变</a>
      <a class="atlas-node" style="--x: 87%; --y: 70%" href="../../ingredients/umami-fermented-sauces/" data-node="umami" data-category="ingredients" data-title="鲜味与发酵酱" data-keywords="MSG 酱油 鱼露 蚝油 味噌" data-summary="鲜味配料常同时带入盐、糖、水和发酵香气，设计配方时需要拆开计算。">鲜味与发酵酱</a>
      <a class="atlas-node" style="--x: 68%; --y: 81%" href="../../ingredients/spices-aromatics/" data-node="spices" data-category="ingredients" data-title="香辛料与芳香物" data-keywords="胡椒 辣椒 花椒 蒜 姜 香草 rub" data-summary="香辛料贡献挥发物、刺激感与表面颗粒；研磨、加热和加入时机决定表达方式。">香辛料</a>
      <a class="atlas-node" style="--x: 87%; --y: 81%" href="../../ingredients/enzymes/" data-node="enzymes" data-category="ingredients" data-title="植物蛋白酶" data-keywords="菠萝 木瓜 猕猴桃 姜 嫩肉" data-summary="蛋白酶能切断蛋白结构，却可能在过量或过久时把表层变成糊状，是典型双刃剑。">植物蛋白酶</a>
      <a class="atlas-node" style="--x: 77%; --y: 92%" href="../../ingredients/curing-salts-and-smoke/" data-node="curing" data-category="ingredients" data-title="腌制盐与烟" data-keywords="亚硝酸盐 curing salt liquid smoke 安全" data-summary="腌制盐影响颜色、风味和微生物风险控制；必须按可靠配方精确称量，不能凭手感添加。">腌制盐与烟</a>
    </div>

    <aside class="atlas-detail" aria-live="polite" aria-atomic="true">
      <p class="atlas-detail-kicker">总览</p>
      <h2 class="atlas-detail-title">BBQ 决策系统</h2>
      <p class="atlas-detail-summary">先识别肉的结构，再选择热、烟、盐与表面策略；每个节点都只是这套决策系统的一部分。</p>
      <h3>直接关系</h3>
      <ul class="atlas-related-list"></ul>
      <a class="atlas-detail-link" href="../../getting-started/bbq-mastery-path/">打开完整条目 <span aria-hidden="true">→</span></a>
      <p class="atlas-hint">提示：Tab 键逐项移动，方向键切换节点，Esc 回到总览。点击“打开完整条目”才会离开导图。</p>
    </aside>
  </div>

  <noscript><p class="atlas-noscript">JavaScript 未启用也没关系：上面的每个节点仍然是可打开的百科链接。</p></noscript>
</div>

## 从四条主线继续

- 想建立底层心智模型，从[肉的科学总览](../science/index.md)开始。
- 想按原始分割选择工艺，打开[切块百科索引](../cuts/index.md)。
- 想比较传热与表面环境，查看[烹饪方法矩阵](../methods/index.md)。
- 想理解盐、酸、糖与香辛料，查看[调料作用矩阵](../ingredients/index.md)。
- 想把这些关系串成训练计划，沿着[BBQ 理论大师学习路径](../getting-started/bbq-mastery-path.md)前进。
