# 可复用图形（本包自绘）

32 单位画布，线宽 1。内联后可改 stroke 为 currentColor。纯装饰对读屏隐藏。暗底改浅色，纹理加在独立层，不能影响正文透明度。

- [定位十字](../assets/patterns/registration.svg) 仅用于定位示意
- [选中四角](../assets/patterns/corners.svg) 保留外层焦点
- [标尺](../assets/patterns/ruler.svg) 无真实单位时仅作装饰
- [斜纹](../assets/patterns/hatch.svg) 浅底从 5% 开始
- [网格](../assets/patterns/grid.svg) 不超过 10%，不要覆盖数据网格
- [等高线](../assets/patterns/contours.svg) 局部地形装饰，不能冒充测量
- [斜楔](../assets/patterns/wedge.svg) 保留矩形按钮命中框
- [刻度](../assets/patterns/ticks.svg) 仪表的辅助层，实际刻度根据数据重画
