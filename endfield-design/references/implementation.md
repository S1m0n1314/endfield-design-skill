# 实现与审查

## 选择实现方式

先看项目依赖及样式入口。已有组件能承担语义和交互时优先换肤，保留路由、表单绑定、快捷键、焦点管理与数据流。非 Web 平台只映射颜色、间距、层级、形状和时间。

- 轻量 Web 项目可取用 [endfield.css](../assets/endfield.css)。这是局部适配版，含亮暗语义变量、标题、数据行、点阵和按钮。给容器加 ef，暗色在同一节点加 data-theme="dark"。不要把这份样式与组件库的同名变量混用。
- 已使用 @endfield-ui/react 的项目按本地版本核对。上游 1.3.0 需要 React 19。Tailwind v4 用 @endfield-ui/react/tailwind.css，普通 CSS 用 @endfield-ui/react/styles.css，二者择一。主库用 data-theme="inverse" 做局部反色。弹层挂载到外层时核对主题继承。
- 实机控件走独立入口，配色固定。先读 [Game 范围](design/game/README.md)。默认用主库或自绘几何，避免引入附带未授权图片的 game 入口。仅关闭图片显示不能保证构建产物不含图片。
- 只需要设计稿时用对应参数和图解，避免引入运行依赖。网站的 rem 随宽度变化，上游以 1920px 宽稿换算为 12px，实机还受高度等影响，见 [官网核对](official.md)。工作型界面优先沿用项目字号，按 16px 基准、4px 步进换算，勿直接套入官网 rem。

## 从场景推到组件

| 场景 | 决策 | 查规格 |
|---|---|---|
| 主行动、返回、删除 | action 黄底墨字，control 日常操作，back 返回，danger 用于不可逆动作。尺寸 32/40/56px，微圆角 4px。提交中固定宽度并拦截重复请求 | [按钮](design/components/button.md) |
| 导航和筛选 | 页面切换用链接，局部内容切换用页签，独立条件用筛选片。当前页、选中、悬停与键盘焦点分开表现 | [导航](design/components/navigation.md) |
| 同类项目和详情 | 组内用线分隔。只有独立操作或图文单元才加卡片。悬浮预览提供点击或聚焦入口 | [卡片](design/components/card.md) |
| 设置与输入 | 保留可见标签、单位和错误原因。少数互斥选项用分段，长列表用可搜索选择。聚焦线从左擦入 | [表单](design/components/form.md) |
| 统计与观测 | 数值右对齐，单位低一级，时间序列优先共享坐标轴。异常同时用符号或文字说明 | [数据](design/components/data-display.md) |
| 异步与失败 | 进度已知才画百分比。无内容、条件无匹配、加载失败分别提供创建、清筛选、重试入口 | [反馈](design/components/feedback.md) |
| 需要确认或补充信息 | 阻断操作用模态框，保留上下文用抽屉，短解释用提示。模态框锁定焦点，关闭后回到触发点 | [浮层](design/components/overlay.md) |

## 应用示例

**实验仪器监控台**。优先展示真实趋势图。左侧选择设备，右侧显示所选设备的最新值、单位与采样时间。图中业务色保持原意，黄仅用于当前操作。窄屏将设备列表改为顶部选择器，详情移至图下。断流时保留最后时间和失效提示，切勿生成补点。

**活动海报**。将日期与活动标题沿同一基线组织，主图向另一侧出血。主题色来自授权主图，保留一处登记色条或一组章节标记。没有主图时用原创等距线稿或大字承担主视觉。移除导航、控件阴影和虚构的系统读数。

## 视觉和交互校准

- 起点用页面标题 52px、分节 32px、正文 16px。导航图标 24px，普通按钮图标 20px。默认无需下载字体。参考 [图标](design/foundations/iconography.md) 和 [图像](design/foundations/imagery.md)。
- 浅底斜纹可从黑色 5% 开始，点阵 8%，网格不高于 10%。背景不截获点击。需要切角时裁切伪元素，保留实际命中框和焦点环。
- 颜色 200ms，展开或位移 300ms，入场 ease-out，普通操作避免回弹。减少动态效果时直接呈现终态。主库按钮悬停换色，官网首页的竖条转箭头仅属于特定样式。见[动效](design/foundations/motion.md)。
- 组件库参考断点为 768px 双栏、1024px 侧轨、1280px 完整偏心布局。根据内容实际拥挤程度提前折叠。用 390px 和 1440px 作为首轮测试宽度，另测切换点两侧。表格过宽时局部滚动，整页避免横向溢出。

## 追溯

[设计站](https://icaruszezen.github.io/endfield-ui/design/) · [Storybook](https://icaruszezen.github.io/endfield-ui/) · [固定源码](https://github.com/icaruszezen/endfield-ui/tree/68c81171caa644ed73e98cb1d13c78439930c1f6) · [上游声明](https://github.com/icaruszezen/endfield-ui/blob/68c81171caa644ed73e98cb1d13c78439930c1f6/NOTICE.md)

本包的规范正文、原创 SVG 图解与基础色值来自 endfield-ui，© 2026 球球，按 [MIT](../LICENSE) 保留许可。复用这些资料或派生样式时随附许可。官方商标、字体、游戏图像等另属原权利人。示例索引指向动态站点，版本差异以项目本地依赖和固定源码为准。
