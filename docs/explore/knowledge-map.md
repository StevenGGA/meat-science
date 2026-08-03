---
schema_version: 1
id: interactive-knowledge-map
title: 3D 肉类科学知识图
type: index
status: published
summary: 在可旋转、缩放和拖拽的三维关系图中探索肉类科学百科，并保留完整的语义链接目录。
citation_ids: []
hide: [toc]
---

# 3D 肉类科学知识图

这不是装饰性的星空，而是当前百科的语义导航层。每个节点对应一个已发布条目；
每条关系都来自分类结构、正文机制、安全边界、实践建议或实验设计。空间距离和节点位置只服务于浏览，不表示科学强度。

<div id="bbq-atlas" class="bbq-atlas"
  data-graph-url="../../assets/data/knowledge-graph.json"
  data-library-url="../../assets/vendor/3d-force-graph/1.80.0/3d-force-graph.min.js">
  <div class="atlas-intro">
    <p>拖动空白区域旋转，滚轮或捏合缩放，拖动节点重新布置；选中节点后查看有类型、有来源的直接关系。</p>
    <span class="atlas-count" aria-live="polite">59 个节点 · 69 条关系</span>
  </div>

  <div class="atlas-controls atlas-js-only" aria-label="知识图筛选">
    <div class="atlas-search">
      <label for="atlas-search">搜索节点</label>
      <input id="atlas-search" type="search" placeholder="例如：胶原、牛胸、盐、安全" autocomplete="off">
    </div>
    <div class="atlas-filter-row" aria-label="按知识域筛选">
      <button class="atlas-filter" type="button" data-category="all" aria-pressed="true">全部</button>
      <button class="atlas-filter" type="button" data-category="root" aria-pressed="false">决策系统</button>
      <button class="atlas-filter" type="button" data-category="species" aria-pressed="false">核心物种</button>
      <button class="atlas-filter" type="button" data-category="cut" aria-pressed="false">部位与切块</button>
      <button class="atlas-filter" type="button" data-category="science" aria-pressed="false">肉类科学</button>
      <button class="atlas-filter" type="button" data-category="method" aria-pressed="false">烹饪方法</button>
      <button class="atlas-filter" type="button" data-category="ingredient" aria-pressed="false">调料与处理剂</button>
      <button class="atlas-filter" type="button" data-category="safety" aria-pressed="false">安全边界</button>
      <button class="atlas-filter" type="button" data-category="protocol" aria-pressed="false">测量与协议</button>
      <button class="atlas-filter" type="button" data-category="experiment" aria-pressed="false">实验与证据</button>
      <button class="atlas-filter" type="button" data-category="diagnosis" aria-pressed="false">失败诊断</button>
      <button class="atlas-filter" type="button" data-category="resource" aria-pressed="false">数据资源</button>
      <button class="atlas-reset" type="button">重置筛选</button>
    </div>
  </div>

  <div class="atlas-toolbar atlas-js-only">
    <div class="atlas-view-switch" aria-label="显示模式">
      <button class="atlas-view-button" type="button" data-view="3d" aria-pressed="false">3D 图</button>
      <button class="atlas-view-button" type="button" data-view="list" aria-pressed="true">节点目录</button>
    </div>
    <div class="atlas-toolbar-actions">
      <button class="atlas-move-toggle" type="button" aria-pressed="false" disabled>移动节点</button>
      <button class="atlas-touch-toggle" type="button" aria-pressed="false">触控 3D</button>
    </div>
  </div>

  <p id="atlas-status" class="atlas-visually-hidden" aria-live="polite">知识图正在加载。</p>

  <div class="atlas-workspace">
    <div class="atlas-visual atlas-js-only" hidden>
      <div class="atlas-3d-stage">
        <div class="atlas-3d-canvas" aria-hidden="true"></div>
        <p class="atlas-loading">正在装配 3D 知识图…</p>
        <div class="atlas-3d-labels" aria-hidden="true"></div>
        <div class="atlas-camera-controls" aria-label="3D 视角替代控制">
          <button class="atlas-camera-button" type="button" data-camera="left" aria-label="向左旋转" disabled>←</button>
          <button class="atlas-camera-button" type="button" data-camera="up" aria-label="向上旋转" disabled>↑</button>
          <button class="atlas-camera-button" type="button" data-camera="down" aria-label="向下旋转" disabled>↓</button>
          <button class="atlas-camera-button" type="button" data-camera="right" aria-label="向右旋转" disabled>→</button>
          <button class="atlas-camera-button" type="button" data-camera="in" aria-label="放大" disabled>＋</button>
          <button class="atlas-camera-button" type="button" data-camera="out" aria-label="缩小" disabled>−</button>
          <button class="atlas-camera-button" type="button" data-camera="reset" disabled>重置视角</button>
        </div>
        <p class="atlas-gesture-hint">空白处拖动：旋转 · 节点拖动：重排 · 滚轮/捏合：缩放</p>
      </div>
    </div>

  <div class="atlas-directory" aria-label="完整知识节点目录">
    <section class="atlas-directory-group" data-directory-category="root">
      <h3>决策系统</h3>
      <ul>
        <li><a class="atlas-directory-link" href="../../getting-started/bbq-mastery-path/" data-node="bbq-mastery-path">BBQ 理论大师学习路径</a></li>
        <li><a class="atlas-directory-link" href="../../getting-started/action-reasoning/" data-node="action-reasoning">从动作到理论：完整烹饪推理链</a></li>
      </ul>
    </section>
    <section class="atlas-directory-group" data-directory-category="species">
      <h3>核心物种</h3>
      <ul>
        <li><a class="atlas-directory-link" href="../../cuts/beef-map/" data-node="beef-map">牛肉完整部位地图</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/pork-map/" data-node="pork-map">猪肉完整部位地图</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/lamb-map/" data-node="lamb-map">羊肉完整部位地图</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/chicken-map/" data-node="chicken-map">鸡肉完整部位地图</a></li>
      </ul>
    </section>
    <section class="atlas-directory-group" data-directory-category="cut">
      <h3>部位与切块</h3>
      <ul>
        <li><a class="atlas-directory-link" href="../../cuts/chuck-and-ribs/" data-node="chuck-and-beef-ribs">牛肩、牛颊、plate ribs 与短肋</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/brisket/" data-node="brisket">牛胸：flat、point 与整副牛胸</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/beef-loin-sirloin-round/" data-node="beef-loin-sirloin-round">牛腰脊、里脊、西冷与后腿</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/beef-plate-flank-skirt-shank/" data-node="beef-plate-flank-skirt-shank">牛腹板、腹肉、裙边与牛腱</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/pork-head-jowl-feet/" data-node="pork-head-jowl-feet">猪头、颊、耳、尾与蹄</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/pork-shoulder-and-ribs/" data-node="pork-shoulder-and-ribs">猪肩与猪肋</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/pork-loin-tenderloin/" data-node="pork-loin-tenderloin">猪腰脊、猪排与里脊</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/pork-belly-ham-hock/" data-node="pork-belly-ham-hock">猪腹、鲜火腿与蹄膀</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/lamb-rack-loin-breast/" data-node="lamb-rack-loin-breast">羊架、羊腰与羊胸</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/lamb-shoulder-neck-shank/" data-node="lamb-shoulder-neck-shank">羊肩、羊颈与羊腱</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/lamb-leg/" data-node="lamb-leg">羊腿与内部肌群</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/chicken-breast-wing/" data-node="chicken-breast-wing">鸡胸、鸡里脊与鸡翅</a></li>
        <li><a class="atlas-directory-link" href="../../cuts/chicken-thigh-leg-whole/" data-node="chicken-thigh-leg-whole">鸡腿、腿排与整鸡</a></li>
      </ul>
    </section>
    <section class="atlas-directory-group" data-directory-category="science">
      <h3>肉类科学</h3>
      <ul>
        <li><a class="atlas-directory-link" href="../../science/freezing-thawing/" data-node="freezing-thawing">冷冻、解冻与滴水损失</a></li>
        <li><a class="atlas-directory-link" href="../../science/heat-and-proteins/" data-node="heat-and-proteins">加热与蛋白质</a></li>
        <li><a class="atlas-directory-link" href="../../science/postmortem-aging/" data-node="postmortem-aging">宰后僵直、冷缩与熟成</a></li>
        <li><a class="atlas-directory-link" href="../../science/water-salt-ph/" data-node="water-salt-ph">水、盐与 pH</a></li>
        <li><a class="atlas-directory-link" href="../../science/fire-smoke-pit-control/" data-node="fire-smoke-pit-control">火、燃料、烟与烤炉控制</a></li>
        <li><a class="atlas-directory-link" href="../../science/connective-tissue/" data-node="connective-tissue">结缔组织、胶原与明胶</a></li>
        <li><a class="atlas-directory-link" href="../../science/myoglobin-color-doneness/" data-node="myoglobin-color-doneness">肌红蛋白、肉色与熟度误判</a></li>
        <li><a class="atlas-directory-link" href="../../science/muscle-and-tenderness/" data-node="muscle-and-tenderness">肌肉结构与嫩度</a></li>
        <li><a class="atlas-directory-link" href="../../science/fat-flavor-juiciness/" data-node="fat-flavor-juiciness">脂肪、风味与多汁感</a></li>
        <li><a class="atlas-directory-link" href="../../science/browning-resting/" data-node="browning-and-resting">褐变与静置</a></li>
        <li><a class="atlas-directory-link" href="../../science/sausage-science/" data-node="sausage-science">香肠科学：颗粒、蛋白提取、脂肪、肠衣与安全</a></li>
      </ul>
    </section>
    <section class="atlas-directory-group" data-directory-category="method">
      <h3>烹饪方法</h3>
      <ul>
        <li><a class="atlas-directory-link" href="../../methods/sous-vide/" data-node="sous-vide">低温慢煮</a></li>
        <li><a class="atlas-directory-link" href="../../methods/compound-strategies/" data-node="compound-cooking-strategies">复合烹饪策略与阶段切换</a></li>
        <li><a class="atlas-directory-link" href="../../methods/moist-heat/" data-node="moist-heat-methods">带盖烤、炖、煮与压力锅</a></li>
        <li><a class="atlas-directory-link" href="../../methods/smoking/" data-node="smoking">烟熏</a></li>
        <li><a class="atlas-directory-link" href="../../methods/dry-heat/" data-node="dry-heat-methods">煎、烤、烧烤与空气炸</a></li>
      </ul>
    </section>
    <section class="atlas-directory-group" data-directory-category="ingredient">
      <h3>调料与处理剂</h3>
      <ul>
        <li><a class="atlas-directory-link" href="../../ingredients/umami-fermented-sauces/" data-node="umami-and-fermented-sauces">MSG、酱油、鱼露、蚝油与发酵酱料</a></li>
        <li><a class="atlas-directory-link" href="../../ingredients/curing-salts-and-smoke/" data-node="curing-salts-and-smoke">亚硝酸盐腌制盐、烟与液体烟</a></li>
        <li><a class="atlas-directory-link" href="../../ingredients/fats-starches-phosphates/" data-node="fats-starches-phosphates">油、黄油、淀粉、蛋清与磷酸盐</a></li>
        <li><a class="atlas-directory-link" href="../../ingredients/salt-brines-injection/" data-node="salt-brines-injection">盐、盐水、干腌与注射</a></li>
        <li><a class="atlas-directory-link" href="../../ingredients/alkaline-velveting/" data-node="alkaline-velveting">碱、小苏打与中式上浆</a></li>
        <li><a class="atlas-directory-link" href="../../ingredients/sugar-browning/" data-node="sugar-and-browning">糖、蜂蜜、糖蜜与褐变</a></li>
        <li><a class="atlas-directory-link" href="../../ingredients/enzymes/" data-node="plant-proteases">菠萝、木瓜、猕猴桃、无花果与姜的蛋白酶</a></li>
        <li><a class="atlas-directory-link" href="../../ingredients/acids-dairy-alcohol/" data-node="acids-dairy-alcohol">酸、乳制品与酒</a></li>
        <li><a class="atlas-directory-link" href="../../ingredients/spices-aromatics/" data-node="spices-and-aromatics">黑胡椒、辣椒、花椒、蒜、洋葱、姜与香草</a></li>
      </ul>
    </section>
    <section class="atlas-directory-group" data-directory-category="safety">
      <h3>安全边界</h3>
      <ul>
        <li><a class="atlas-directory-link" href="../../safety/cross-contamination-thermometer-hygiene/" data-node="cross-contamination-thermometer-hygiene">交叉污染与温度计卫生</a></li>
        <li><a class="atlas-directory-link" href="../../safety/cooling-holding-reheating/" data-node="cooling-holding-reheating">保温、冷却、储存与再加热</a></li>
        <li><a class="atlas-directory-link" href="../../safety/intact-ground-injected/" data-node="intact-ground-injected">完整整肌、绞肉、注射与机械嫩化</a></li>
        <li><a class="atlas-directory-link" href="../../safety/safe-temperatures/" data-node="safe-temperatures">家庭即食肉类的安全温度</a></li>
        <li><a class="atlas-directory-link" href="../../safety/high-risk-processes/" data-node="high-risk-processes">高风险处理边界</a></li>
      </ul>
    </section>
    <section class="atlas-directory-group" data-directory-category="protocol">
      <h3>测量与协议</h3>
      <ul>
        <li><a class="atlas-directory-link" href="../../getting-started/measurement-toolkit/" data-node="measurement-toolkit">家庭测量工具</a></li>
        <li><a class="atlas-directory-link" href="../../protocols/controlled-experiments/" data-node="controlled-experiment-protocol">对照实验设计</a></li>
        <li><a class="atlas-directory-link" href="../../protocols/sensory-scoring/" data-node="sensory-scoring">感官评分协议</a></li>
        <li><a class="atlas-directory-link" href="../../protocols/calibration-heat-map/" data-node="calibration-heat-map">温度计校准与烤炉热区图</a></li>
        <li><a class="atlas-directory-link" href="../../protocols/measurement/" data-node="measurement-protocol">质量、尺寸与温度测量</a></li>
      </ul>
    </section>
    <section class="atlas-directory-group" data-directory-category="experiment">
      <h3>实验与证据</h3>
      <ul>
        <li><a class="atlas-directory-link" href="../../experiments/EXP-001-covered-vs-uncovered-brisket/" data-node="exp-001-readme">EXP-001 带盖与不带盖牛胸</a></li>
        <li><a class="atlas-directory-link" href="../../examples/common-experiments/" data-node="common-experiments">十二个可复现实验</a></li>
      </ul>
    </section>
    <section class="atlas-directory-group" data-directory-category="diagnosis">
      <h3>失败诊断</h3>
      <ul>
        <li><a class="atlas-directory-link" href="../../examples/failure-diagnosis/" data-node="failure-diagnosis">六类常见失败的机制诊断</a></li>
        <li><a class="atlas-directory-link" href="../../examples/" data-node="example-index">常见问题与例子</a></li>
      </ul>
    </section>
    <section class="atlas-directory-group" data-directory-category="resource">
      <h3>数据资源</h3>
      <ul>
        <li><a class="atlas-directory-link" href="../../getting-started/numeric-facts/" data-node="numeric-facts">数值事实索引</a></li>
      </ul>
    </section>
  </div>

    <aside class="atlas-detail" aria-live="polite" aria-atomic="true">
      <p class="atlas-detail-kicker">总览</p>
      <h2 class="atlas-detail-title">BBQ 理论大师学习路径</h2>
      <p class="atlas-detail-summary">从肌肉材料、部位地图、火与烟、调料化学、复合工艺、安全和实验诊断逐级建立完整 BBQ 理论。</p>
      <h3 class="atlas-detail-relations-heading">直接关系</h3>
      <ul class="atlas-related-list">
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../getting-started/action-reasoning/"><span class="atlas-relation-label">指导实践</span><span class="atlas-claim-label">实践近似</span><strong>从动作到理论：完整烹饪推理链</strong><span class="atlas-relation-scope">七站学习路线以动作推理链作为贯穿主线。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../science/postmortem-aging/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>宰后僵直、冷缩与熟成</strong><span class="atlas-relation-scope">第一站中的宰后结构变化主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../science/myoglobin-color-doneness/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>肌红蛋白、肉色与熟度误判</strong><span class="atlas-relation-scope">第一站中的颜色与熟度误判主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../science/freezing-thawing/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>冷冻、解冻与滴水损失</strong><span class="atlas-relation-scope">第一站中的冷冻解冻主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../cuts/beef-map/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>牛肉完整部位地图</strong><span class="atlas-relation-scope">七站学习路线的物种入口。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../cuts/pork-map/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>猪肉完整部位地图</strong><span class="atlas-relation-scope">七站学习路线的物种入口。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../cuts/lamb-map/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>羊肉完整部位地图</strong><span class="atlas-relation-scope">七站学习路线的物种入口。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../cuts/chicken-map/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>鸡肉完整部位地图</strong><span class="atlas-relation-scope">七站学习路线的物种入口。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../science/muscle-and-tenderness/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>肌肉结构与嫩度</strong><span class="atlas-relation-scope">学习路线中的基础结构主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../science/connective-tissue/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>结缔组织、胶原与明胶</strong><span class="atlas-relation-scope">学习路线中的结缔组织主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../science/water-salt-ph/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>水、盐与 pH</strong><span class="atlas-relation-scope">学习路线中的保水与调味主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../science/heat-and-proteins/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>加热与蛋白质</strong><span class="atlas-relation-scope">学习路线中的温度历史主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../science/fat-flavor-juiciness/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>脂肪、风味与多汁感</strong><span class="atlas-relation-scope">学习路线中的脂肪与感官主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../science/browning-resting/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>褐变与静置</strong><span class="atlas-relation-scope">学习路线中的表面与静置主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../science/fire-smoke-pit-control/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>火、燃料、烟与烤炉控制</strong><span class="atlas-relation-scope">学习路线中的燃烧与气流主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../science/sausage-science/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>香肠科学：颗粒、蛋白提取、脂肪、肠衣与安全</strong><span class="atlas-relation-scope">学习路线中的肉制品结构主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../methods/dry-heat/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>煎、烤、烧烤与空气炸</strong><span class="atlas-relation-scope">学习路线中的干热方法主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../methods/moist-heat/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>带盖烤、炖、煮与压力锅</strong><span class="atlas-relation-scope">学习路线中的湿热方法主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../methods/smoking/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>烟熏</strong><span class="atlas-relation-scope">学习路线中的烟熏方法主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../methods/sous-vide/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>低温慢煮</strong><span class="atlas-relation-scope">学习路线中的低温慢煮主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../methods/compound-strategies/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>复合烹饪策略与阶段切换</strong><span class="atlas-relation-scope">学习路线中的阶段切换主题。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../safety/high-risk-processes/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">安全规则</span><strong>高风险处理边界</strong><span class="atlas-relation-scope">学习路线明确要求另查安全边界。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../protocols/measurement/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>质量、尺寸与温度测量</strong><span class="atlas-relation-scope">毕业项目所需的测量协议。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../protocols/sensory-scoring/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>感官评分协议</strong><span class="atlas-relation-scope">毕业项目所需的感官协议。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
        <li class="atlas-relation-card"><a class="atlas-relation-target" href="../../protocols/controlled-experiments/"><span class="atlas-relation-label">学习路线包含</span><span class="atlas-claim-label">实践近似</span><strong>对照实验设计</strong><span class="atlas-relation-scope">毕业项目所需的实验设计协议。</span></a><a class="atlas-relation-source" href="../../getting-started/bbq-mastery-path/">查看关系来源 →</a></li>
      </ul>
      <a class="atlas-detail-link" href="../../getting-started/bbq-mastery-path/">打开完整条目 <span aria-hidden="true">→</span></a>
      <p class="atlas-hint">Canvas 只负责视觉探索；节点目录和这里的链接始终是可访问的权威导航。</p>
    </aside>
  </div>

  <p class="atlas-fallback-note">如果 3D 初始化失败，完整节点目录仍可浏览和打开。</p>
  <noscript><p class="atlas-noscript">JavaScript 未启用：以下节点目录仍包含全部可用条目和普通链接。</p></noscript>
</div>

## 如何阅读这张图

- 节点越大表示全图中的直接关系越多；条目层级只作小幅修正，不表示证据强弱或推荐程度。
- 连线详情会标出关系类型；安全、研究、机制和实践不能互相替代。
- 火鸡和鸭仍是未来 BTW 补充；鱼和海鲜不属于当前图谱范围。
- 想按顺序学习而不是自由探索，请走[七站学习路线](../getting-started/bbq-mastery-path.md)。
- 想核对当前百科边界与缺口，请看[百科覆盖度](../getting-started/encyclopedia-coverage.md)。
