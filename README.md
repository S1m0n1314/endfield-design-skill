# Endfield Design Skill

面向 Codex 的非官方《明日方舟：终末地》设计 Skill，版本 **2.0.0**。可用于查询配色、设计界面、审查现有作品，以及将设计语言应用到演示文稿、技术文档和科研图表。

[Skill 入口](endfield-design/SKILL.md) · [配色问答](endfield-design/references/color.md) · [官网观察](endfield-design/references/official.md) · [跨媒介指南](endfield-design/references/media.md) · [专题索引](endfield-design/references/index.md)

## 来源与致谢

本项目主要基于 **[球球（icaruszezen）](https://github.com/icaruszezen)** 制作的非官方开源项目 **[endfield-ui](https://github.com/icaruszezen/endfield-ui)**。以下区分直接收录的内容、设计参考和本项目的扩展。

| 网站与项目 | 使用范围 |
| --- | --- |
| [《明日方舟：终末地》国服官网](https://endfield.hypergryph.com/) | 观察首页、导航与干员情报区的构图、文字和色彩，核对部分公开样式。详见[现场记录及测量限制](endfield-design/references/official.md) |
| [endfield-ui 设计规范](https://icaruszezen.github.io/endfield-ui/design/) | 按上游 MIT 许可收录 39 篇设计文档和 35 张原创 SVG 图解，调整部分链接。原文中的实测与第一人称说明归上游作者 |
| [endfield-ui Storybook](https://icaruszezen.github.io/endfield-ui/) | 整理 [587 个在线示例的索引](endfield-design/references/stories.md)。随包收录 109 份 TSX 源码供阅读，交互演示仍需联网 |
| [endfield-ui 1.3.0 固定源码](https://github.com/icaruszezen/endfield-ui/tree/68c81171caa644ed73e98cb1d13c78439930c1f6) | 设计文档、图解、示例源码及基础设计参数的直接来源，局部 CSS 在此基础上改编 |
| [云游戏官网](https://endfield.hypergryph.com/cloud) | 云游戏色值与组件差异引用[上游测量记录](endfield-design/references/design/references/measurements-cloud.md) |
| [W3C 文字对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) 与 [非文本对比度](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) | 可读性检查参考。脚本通过不代表完整的无障碍合规认证 |

上游还参考了 EndfieldMap、EndfieldWiki 等社区项目。详见[上游版权与来源说明](endfield-design/NOTICE.md)和[开源项目调研](endfield-design/references/design/references/open-source-projects.md)。

本项目新增了 Skill 调用流程、配色问答、衍生色板、跨媒介建议、图形素材、离线工作台及校验工具。衍生设计和建议比例均不代表官方规范。

## 使用方法

下载本仓库后，将其中的 **endfield-design** 文件夹放入个人 Codex 技能目录（通常为 `~/.codex/skills/`），确认路径为 `~/.codex/skills/endfield-design/SKILL.md`。请先备份同名旧版本。在新会话中可以这样调用。

```text
$endfield-design 解释官网和云游戏使用的黄色有什么区别，给出白底和暗底的搭配建议。
$endfield-design 审查这个网页的视觉层级、按钮状态和可读性。
$endfield-design 为科研组会 PPT 设计不使用黄色的版式，保持图谱、单位和原始数据不变。
```

也可以直接下载并在浏览器中打开 [assets/studio.html](endfield-design/assets/studio.html)，请保留同目录的 CSS。工作台可离线切换八组色板。跨媒介模块提供设计指南，制作原生文件仍需相应工具。

## 本地验证

在仓库根目录用 Python 3.10 或更高版本运行，无需安装第三方包。

```sh
python endfield-design/scripts/check.py
python endfield-design/scripts/check.py "#191919" "#FFFA00"
python endfield-design/scripts/find.py 信号黄
```

[测试清单](endfield-design/references/review.md)列出了还需在实际应用中检查的项目。[版本与维护](endfield-design/references/provenance.md)记录了资料范围和更新方式。

## 许可与权利归属

保留上游 **Copyright (c) 2026 球球** 及 [MIT 许可证](LICENSE)。使用和再分发上游原创资料及其派生内容时请保留相应声明。

本项目由爱好者整理，与鹰角网络、GRYPHLINE 及其关联公司无隶属或授权关系。《明日方舟：终末地》名称、商标、角色和官方美术等权利归各自权利人。仓库未打包官方图片、游戏音视频或字体文件，开源许可不授予这些素材的使用权。
