[English](README.md) | 简体中文 | [日本語](README.ja.md)

# explanatory-diagrams

只需提供代码差异（diff）、设计笔记或界面截图，即可生成 draw.io 形式说明图的 skill。输出图片内嵌了完整的 draw.io 编辑数据，随时可以重新打开修改。

## 为什么选择 draw.io？

在表达自由度、文字与结构的准确性以及后续可编辑性之间取得平衡。

![Mermaid、AI 生成图与 draw.io 的对比](docs/why-drawio.zh-CN.drawio.svg)

Mermaid 等文本绘图工具固然轻便，但依赖固定图种的自动排版，构图自由度受限；AI 图像生成工具视觉精致，却常在细小文字与连线上偏离指示，且难以只修改局部。draw.io 允许自由摆放图形、图标和真实界面截图，事后也能精准微调局部元素。相应的代价是 diff 为 XML 而不易直接阅读，并且本地需要安装 draw.io 桌面版。

## 示例

仓库内置了 37 个精选样例，展示多种可组合的表达方式。它们并非死板的套用模板，而是供 agent 按需借鉴的视觉参考。

- **[样例列表（共 37 个）](docs/samples/zh-CN/README.md)**：架构图、时序图、状态机图、状态×事件表、边界值图、并发竞态轨迹、多层防线图、跨层 PR 范围图、UI 变更对比图等。

### 架构图

跨两个可用区（AZ）的订单 API 高可用架构：用编号箭头依次标明请求链路，并呈现 RDS 向备用实例的同步复制。

![跨两个 AZ 的 AWS 架构图：ALB 进行流量分发，RDS 向备用实例同步复制数据](docs/samples/zh-CN/aws-architecture.drawio.svg)

### UI 变更对比

主题色更新前后的界面对比。用带编号的高亮框标出变更组件，并与下方的数值对照表一一对应，颜色变更一目了然。

![对比日期范围填充、焦点框及链接按钮颜色的 UI 变更图](docs/samples/zh-CN/design-before-after.drawio.svg)

### 新增功能所需改动量的对比

通过左右并排的代码片段，直观对比重构前后新增同一功能需要编辑的文件和代码行。新增行以底色高亮并按编辑顺序编号，下方汇总改动文件数与新增行数，无需通读代码即可看出后续开发工作量的缩减。

![用代码片段左右并排去掉 ProductPage 前后、在商品列表中新增“复制”Server Action 时要写的行](docs/samples/zh-CN/before-after-edit-points.drawio.svg)

*注：本仓库中的全部 37 个示例图均由本 skill 搭配 Gemini 4 Neon（high）生成后作为参考范例进行精修，并译为英文和简体中文。如需对比 9 个前沿模型（Opus 5.5、GPT-6.2、Gemini 4 等）在同一题目下的原始输出，请参阅 [模型评测结果](tests/skill-evals/explanatory-diagrams/README.md)（各版本的指标变化见 [基准变更记录](tests/skill-evals/explanatory-diagrams/CHANGELOG.md)）。*

## 环境要求

本地需安装以下工具：

- **draw.io 桌面版**：用于导出图表（默认采用 macOS 标准应用路径）。
- **Python 3**：用于嵌入截图时的裁剪与编码预处理。

若在操作系统沙箱环境中运行，请参阅 [沙箱环境配置](docs/sandbox.zh-CN.md)。

## 安装方法

根据使用环境任选其一即可：

### 1. skills CLI（推荐）

```sh
npx skills@latest add nntto/explanatory-diagrams --skill explanatory-diagrams -g -a claude-code -a codex
```

省略 `-g` 则仅安装到当前项目。

### 2. Claude Code 插件

```sh
claude plugin marketplace add nntto/explanatory-diagrams
claude plugin install explanatory-diagrams@nntto
```

需要 Claude Code 2.1.142 或更高版本。

### 3. 手动配置

克隆仓库并在对应目录建立符号链接：

```sh
git clone https://github.com/nntto/explanatory-diagrams.git
mkdir -p ~/.claude/skills ~/.agents/skills
ln -s "$PWD/explanatory-diagrams/skills/explanatory-diagrams" ~/.claude/skills/explanatory-diagrams
ln -s "$PWD/explanatory-diagrams/skills/explanatory-diagrams" ~/.agents/skills/explanatory-diagrams
```

## 使用方法

提供素材（diff、设计笔记或截图），用自然语言下达作图需求即可：

- “根据与 main 分支的 diff，画一张说明这个 PR 改动的图。”
- “根据 infra.diff，画一张展示基础设施架构变更的图。”
- “根据修改前后的截图，做一张对比 UI 颜色变化的示意图。”

也可以显式调用该 skill：

- Claude Code：`/explanatory-diagrams`（以插件方式安装时为 `/explanatory-diagrams:explanatory-diagrams`）
- Codex：`$explanatory-diagrams`

图表中的文字语言会自动跟随图表所在文档的语言。

## 模型评测结果

多个模型在相同提示词与输入素材下的实际生成效果汇总于 [评测目录](tests/skill-evals/explanatory-diagrams/README.md)。

## 许可证

本项目采用 [MIT 许可证](LICENSE) 开源。样例与评测结果中包含的 AWS 图标不适用本许可证，须遵循 [AWS 架构图标使用条款](https://aws.amazon.com/architecture/icons/)。
