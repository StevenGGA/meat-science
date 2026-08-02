# 贡献指南

欢迎修正事实、补充来源、增加切块档案和提交可复现实验。

## 提交内容前

1. 先搜索是否已有同一主题。
2. 科学结论优先引用论文、政府机构或标准组织资料。
3. 不得编造 DOI、作者、实验结果或参考文献。
4. 商品调味料必须说明配方随品牌和地区变化，应以标签为准。
5. 食品安全建议必须区分家庭即食烹饪与商业加工。

## 页面结构

复制同类页面的 YAML front matter，并保留规定章节。稳定 ID 与文件名使用小写英文和连字符；正文可以使用中文。

证据标签：

- `well-supported`：多个相符研究或权威机构明确支持；
- `context-dependent`：结果受肉种、部位、剂量、时间或方法显著影响；
- `practical-approximation`：方便家庭操作的近似，不是自然常数；
- `anecdotal`：传统经验或待检验观察。

## 内部链接规则

- 第一次在正文中实质提到已有概念时，把概念词本身链接到对应页面；不要只在页尾堆“相关链接”。
- 新增部位页时至少链接到原理、方法和调料三个知识域；方法、原理和调料页也要反向链接到具体部位。
- 同一短段不必把重复出现的同一术语全部加链接，优先保证阅读流畅和目标明确。
- 使用相对 Markdown 路径，链接到页面而不是构建后的 `index.html`。
- 核心页面至少包含 6 个不同内部目标；所有正式发布页面至少包含 2 个。严格验证会自动检查数量、跨域覆盖和失效路径。

## 检查

```powershell
python -m pip install -e ".[dev,docs]"
ruff check .
pytest
python scripts/validate_content.py --strict
python scripts/calculate_metrics.py docs/experiments/EXP-001-covered-vs-uncovered-brisket/results.csv --check
python scripts/build_experiment_index.py --check
mkdocs build --strict
```

Pull Request 应说明改变了什么、依据是什么、如何验证，以及仍存在哪些不确定性。
