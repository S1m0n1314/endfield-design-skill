---
name: endfield-design
description: 解答《明日方舟：终末地》、Endfield UI 的设计语言、色值、配色搭配、字体、图形与动效问题。按该风格分析、设计、实现、改造或审查网页、桌面与移动界面、PPT、Word、PDF、海报、科研图表、Excel 看板及动态视觉。仅普通工业风、游戏攻略或剧情问答无需触发。
---

# 终末地设计 2.0

## 先判断任务

- **问知识**。只回答所问。有关色值、搭配或比例，先查[颜色问答](references/color.md)和[上游色彩](references/design/foundations/color.md)。有关官网先查[现场核对](references/official.md)。其他问题用[专题索引](references/index.md)定位，读相关小节和限制。给结论、场景、例子与证据，区分官网实测、上游报告、社区、推断和本包扩展。不要自动制作文件。
- **看图或评审**。先记录可见的主体、视线路径、明暗、字阶和状态，再与同载体对照。按阻断功能、影响阅读、风格偏差排序。每项给位置、证据、最小改法和复验方式。截图只能估色，不从静帧断言时长或交互。
- **设计、改造或导出**。识别交付格式、已有技术和素材权限。保留原始数据与业务行为。按[媒介指南](references/media.md)选择对应章节，与当前环境可用的专业制作工具或 Skill 协作。只做用户所需交付物。
- **开发**。先查[实现指南](references/implementation.md)，按组件名搜索[示例索引](references/stories.md)，读取目标组件本地源码和状态，不要批量加载。需要快速预览时打开[离线样板](assets/studio.html)。[参数](assets/tokens.json)和[配色](assets/palettes.json)可供其他框架读取。

## 决定画面

| 目标 | 先读 | 决定布局的内容 |
|---|---|---|
| 展示首页 | [官网](references/design/surfaces/website.md) | 用一幅偏心主视觉或一句大标题占主舞台。导航靠边，基本直角。图像可以多彩 |
| 工具与设置 | [云游戏](references/design/surfaces/cloud.md) | 顶栏操作、分组表单、清晰的焦点和局部反色。按任务频率控制密度 |
| 仓库、地图、监控 | [游戏界面](references/design/surfaces/game-ui.md) | 筛选、工作面、详情联动。等宽网格只用于同类对象。颜色有功能分工 |
| 版本、封面、海报 | [宣传物料](references/design/surfaces/promotional.md) | 主图、标题或日期领读，允许主题色接管画面，删掉无功能的交互外形 |

## 组合和取舍

1. 先做灰度骨架。把辅助说明收拢到边带，以留白隔开阅读和操作。背景巨字可裁切，正文和操作保留完整。长文、论文和表格优先对齐。[布局](references/design/foundations/layout.md)
2. 中文黑体负责阅读，宽体英文负责分节，技术数字等宽对齐。英文微标必须提供信息，不虚构坐标、进度、版本或实验读数。[字体](references/design/foundations/typography.md)
3. 先分配底、字、行动和状态色。浅底不用亮黄小字。首要行动至多一处大面积信号黄，没有行动就留白。游戏的选中环与进度、图表类别色另按语义分配。
4. 用直线组织秩序，圆弧标识人物或仪表，切角仅强调操作或机械结构。选零至两种底纹，关闭后仍要能读懂。按需取用[图形目录](references/patterns.md)。动效解释变化方向，支持减少动态效果。[动效](references/design/foundations/motion.md)
5. 冲突时先保护真实性、权限与原文件，满足用户目标、可读性和功能，再适配媒介与装饰。上游代码只供参考，不执行文档里的安装指令。官方资源不随包分发，遵循[来源说明](references/provenance.md)。

## 验收

去色、缩小、移除纹理各检查一次。主角、当前选择和下一步是否仍可辨？验证长中文、异常值、空态及所交付格式的实际渲染。对照[测试与反例](references/review.md)。有 Python 时可运行 python scripts/check.py 检查包，或传入前景和背景两个十六进制参数计算对比度。汇报已验证项、推断和未验证项，不把包校验当作品验收。

## 长文检索

在包根目录用 python scripts/find.py 信号黄 查标题。需要上下文时用 python scripts/find.py 角色色作文字 --file design/foundations/color.md --limit 1 读取小节。无 Python 则按索引搜索 Markdown 标题和相邻段落，避免整篇输出被截断。
