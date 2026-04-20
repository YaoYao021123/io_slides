# html-slides-skill

一个面向 AI 助手的单文件 HTML 幻灯片工作流包，用来生成可直接在浏览器中播放的演示文稿。

它的核心思路不是“本地自动排版成品”，而是把流程拆成 4 个部分：

1. 用 `SKILL.md` 约束 AI 的生成流程。
2. 用 `references/` 提供骨架、组件和主题参考。
3. 用 `assets/slide-builder.html` 收集需求、组织结构、导出提示词/JSON。
4. 用 `assets/slide-debugger.html` 对生成后的 HTML 幻灯片做可视化微调。

v2 之后，这个 workflow 的默认顺序是：

`text draft + layout budget -> pattern fit check -> HTML generation -> clean debugger tweaks -> export`

## 这个 skill 能做什么

- 生成单文件 HTML slides，适合浏览器打开、全屏演示和分享
- 使用固定 1920x1080 画布 + 自动缩放，兼顾投影和笔记本显示
- 支持键盘翻页、指示器、双击全屏
- 支持 Chart.js 图表嵌入
- 支持 logo、图片以 base64 方式嵌入成品 HTML
- 提供 12 套预设配色方案
- 提供 18 种常用页面模式
- 在不改原 pattern 名称的前提下补充 academic 变体
- 提供“需求 -> 规划 JSON -> 幻灯片 HTML -> 视觉微调”的完整工作流

## 它不做什么

- 不直接导出 `.pptx`
- 不直接把 Builder 里的配置渲染成最终 slides.html
- 不替代设计工具；它更像是一个“AI 生成 + 人工校正”的工作流包
- 不包含本地打包/构建流程，主要依赖浏览器直接打开

## 仓库结构

```text
html-slides-skill/
├── SKILL.md
├── README.md
├── assets/
│   ├── slide-builder.html
│   └── slide-debugger.html
└── references/
    ├── skeleton.md
    ├── components.md
    ├── palettes.md
    └── theme-*.md
```

### `SKILL.md`

AI 使用说明。定义了推荐工作流、输出格式、页面模式、配色策略和调试方式。

### `assets/slide-builder.html`

交互式配置器，面向“先整理内容和结构，再让 AI 生成 HTML”的场景。

主要功能：

- 主题选择
- 中英文切换
- 标题/副标题/日期录入
- 团队成员管理
- logo 上传
- 全局图片上传
- 逐页添加/删除/复制/排序
- 每页编辑标题、内容、图表数据、指标、分节信息
- 每页可选 academic 变体、信息密度、结构方向和 trim 建议
- 根据需求生成“规划 JSON 提示词”
- 导入 AI 返回的 JSON 规划
- 导出完整配置 JSON
- 导出给 AI 的生成提示词
- 在导出 prompt 时加入 per-pattern 内容预算、pattern fit checklist、academic guidance、SVG 图表软引导

### `assets/slide-debugger.html`

面向生成后的 `slides.html` 的可视化调试器。

主要功能：

- 加载本地 HTML 幻灯片文件
- 检查模式，点击页面元素进行选中
- 默认进入 inspect，并支持查看当前节点的 constraint chain
- 调整字号、字重、行高、颜色、宽度、透明度
- 调整 padding / margin
- 直接修改文本内容
- 支持文字格式刷、同页同类组编辑、history 回退、局部几何调整
- 扫描溢出、裁切、小字号等问题
- 查看变更记录并逐项撤销
- 导出 `clean semantic` / `unsafe geometry` 两档 CSS / HTML / Changes
- 支持通过 `serve.py` 后端直接本地保存

### `references/skeleton.md`

完整可运行的 HTML 骨架，包含：

- 基础 CSS
- 缩放逻辑
- 翻页逻辑
- 指示器
- 一个基础 Chart.js 示例

### `references/components.md`

18 种页面模式的可复制片段，例如：

- Cover
- Divider
- Chart + Metrics
- Two-panel
- Timeline
- Quote
- Process
- Big Stat
- Image + Text
- Closing

### `references/palettes.md`

12 套颜色方案的 CSS 变量定义，包含深色和浅色主题。

### `references/theme-*.md`

补充型主题说明文件。当前仓库里这组文件与 `palettes.md` 属于两套命名体系，使用时建议优先以 `palettes.md` 为主。

## 推荐使用流程

### 方式一：AI 主导

适合已经在 Codex / Claude 中协作的场景。

1. 让 AI 阅读 `SKILL.md`
2. 基于你的内容先生成纯文本大纲，并为每页给出 layout budget
3. 做 pattern fit check，判断这页更适合 statement / analysis / comparison / recap 中哪一类
4. 让 AI 阅读 `references/skeleton.md`、`references/components.md`、`references/palettes.md`
5. 生成最终单文件 HTML
6. 用 `assets/slide-debugger.html` 做最后微调

### 方式二：Builder + AI

适合先用可视化方式组织结构，再交给 AI 生成的场景。

1. 打开 `assets/slide-builder.html`
2. 填写需求、选择主题、录入标题/成员/页面结构
3. 生成“规划 JSON 提示词”
4. 把 AI 返回的 JSON 导入 Builder
5. 确认 pattern fit、academic 变体和内容预算后，导出“生成提示词”或配置 JSON
6. 让 AI 根据 skill 和 references 生成最终 HTML
7. 用 Debugger 做视觉修正

## 最终产物特征

生成后的 HTML 演示通常具备以下特性：

- 单文件
- 可离线打开
- 适合浏览器全屏播放
- 固定设计尺寸，自动缩放适配屏幕
- 支持图表与图片
- 便于继续人工修改

## 适用场景

- 课程汇报
- 学术展示 / final project presentation
- 商业分析展示
- 数据驱动汇报
- Pitch deck
- 项目复盘
- 研究展示

## 当前已知边界

- Builder 更像“提示词和结构配置器”，不是最终 HTML 生成器
- 上传图片后，`Generate Prompt` 更适合同一轮 AI 协作；若要完整保留资产，优先导出 JSON
- 主题参考存在一定重复，维护时建议统一到一套命名和入口
- Debugger 仍然适合 minor / medium tweaks，不适合把错误 pattern 硬修成对的版式
- `clean` 导出会主动省略 geometry 和脆弱 selector；如果你需要这些运行态修补，请显式切到 `unsafe`

## 维护建议

- 以 `palettes.md + skeleton.md + components.md` 作为主参考源
- 把 `theme-*.md` 视为补充或待清理资料
- 保留现有 pattern 名称，新增场景差异时优先用 variant，而不是重命名主 pattern
- 如果同一页已经连续做了 3 次结构性修补，回到 Builder / pattern 选择阶段，不要继续堆 debugger patch
- 所有新增页面模式都应同时更新：
  - `SKILL.md`
  - `references/components.md`
  - Builder 的 pattern 列表
  - 如果涉及可视差异，再补充 palette/theme 文档

## 一句话总结

这是一个把“AI 生成幻灯片”做成可落地工作流的 skill：前端配置器负责整理需求，参考模板负责约束结构，AI 负责生成 HTML，调试器负责最后一公里修正。
