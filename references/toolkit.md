# 组件、视觉资源与动效

按当前需要挑一行。先读仓库的依赖、锁文件、设计变量、组件示例和已有交互。能用项目组件或原生 HTML / CSS 完成就直接用。需要新能力时再查对应版本的官方文档。外部示例用于参考，先审代码、依赖、授权和数据去向再引入。

## 选组件靠能力

| 当前项目或难点 | 值得选用的入口 | 如何取舍 |
| --- | --- | --- |
| React，想保留品牌外观 | [Radix Primitives](https://www.radix-ui.com/primitives/docs/overview/introduction)、[Base UI](https://base-ui.com/react/overview/quick-start)、[React Aria](https://react-aria.adobe.com/) | 为弹层、组合框等选一个与现有生态合拍的行为基础。涉及多语言、日期和复杂选择优先评估 React Aria |
| React，想把控件源码纳入项目 | [shadcn/ui](https://ui.shadcn.com/docs) | 适合愿意维护本地源码的项目。先查现有底层组件与样式版本，只拿目标控件并改成项目语义变量 |
| React，完整业务系统 | [Ant Design](https://ant.design/components/overview-cn/)、[MUI](https://mui.com/material-ui/)、[Fluent UI](https://fluent2.microsoft.design/components/web/react/)、[Mantine](https://mantine.dev/) | 依据业务组件覆盖、已有平台语言、密度、主题与维护成本选一套。在主题层统一表单、表格和浮层 |
| Vue / Nuxt | [Reka UI](https://reka-ui.com/)、[shadcn-vue](https://www.shadcn-vue.com/)、[Nuxt UI](https://ui.nuxt.com/)、[Element Plus](https://element-plus.org/zh-CN/) | 自定义行为基础、可编辑源码、Nuxt 集成、后台完整控件各有所长。先确认项目里已有哪一种 |
| 中文移动端或跨框架业务 | [Vant](https://vant-ui.github.io/vant/)、[TDesign](https://tdesign.tencent.com/) | Vue 移动 Web 侧重 Vant。跨端团队查 TDesign 对应平台实现，逐端核实控件和事件 |
| Svelte / Angular / Web Components | [Bits UI](https://bits-ui.com/)、[shadcn-svelte](https://www.shadcn-svelte.com/)、[Angular Material](https://material.angular.dev/)、[Web Awesome](https://webawesome.com/docs/) | 匹配现有技术栈，验证表单提交、样式隔离、服务端渲染与键盘交互 |
| 数据密集、排序、长列表 | [TanStack Table](https://tanstack.com/table/latest)、[TanStack Virtual](https://tanstack.com/virtual/latest) | 简单对比优先原生 table。复杂列状态交给表格逻辑，实测滚动有瓶颈再虚拟化并验证焦点、查找和读屏 |
| 趋势、比较、专属可视化 | [Apache ECharts](https://echarts.apache.org/handbook/en/best-practices/aria/)、[Observable Plot](https://observablehq.github.io/plot/)、[D3](https://d3js.org/) | 业务图交互、快速统计表达、定制形态分别评估。做简明摘要和可取用的原始读数 |
| 浮层定位、素材轮播 | [Floating UI](https://floating-ui.com/docs/getting-started)、[Embla](https://www.embla-carousel.com/)、[WAI 轮播](https://www.w3.org/WAI/tutorials/carousels/) | 先评估原生弹层或滚动吸附。碰撞定位之外还要处理焦点和关闭。轮播有显式前后操作，能暂停自动播放 |
| 图标、字体、色阶 | [Lucide](https://lucide.dev/)、[Phosphor](https://phosphoricons.com/)、[Noto](https://fonts.google.com/noto)、[Radix Colors](https://www.radix-ui.com/colors/docs/overview/usage) | 同一产品尽量用一套图标语法，调光学大小和笔画。字体先查语言覆盖与加载成本，色阶按用途映射并实测对比 |

**落地时做四件事**。确认 API 与项目版本匹配。把表面、字色、强调、轮廓和焦点映射到本地主题。调整真实内容下的尺寸、间距、圆角、图标与状态字。对照实际接口检查开合、选中、错误和禁用等状态，以及目标环境的尺寸与输入方式。门户渲染的浮层也要继承主题，检查层叠、滚动和边缘碰撞。

例如商品筛选抽屉，先复用项目对话框对焦点和关闭的处理。已应用条件留在结果上，抽屉内部编辑草稿，按钮按真实计算显示「查看 18 件商品」。关闭丢弃未应用的变动，确认后刷新结果和 URL。这里的完成度来自这条路径和主题一致性。

## 动效先回答「用户如何看懂变化」

选一处人会丢失位置、关系或操作结果的地方。先把静止时的起点和终点设计清楚，再决定动什么。一次过渡只需要一条主要线索。若瞬间切换更好读，试过后保留直接切换。

### 按动作配对

- **输入与结果**。按下就有回应。连续换色、逐字输入、调滑杆和方向键移动时，把优先级给最新输入。网络未确认时显示正在发生的事。让能立即完成的动作直接完成，演示时的模拟延迟和真实实现分开。
- **进入与返回**。先确定空间关系。详情从缩略图展开，返回时能重新认出原对象。浮层的内容、背景、焦点、滚动锁与命中层同进同退。关闭可更短。退出途中动作恢复或转向时，从当前状态接上。旧动画的清理逻辑只能处理自己那一轮。
- **重排与延续**。列表里尽量保留稳定节点。能用局部换字、图形或颜色交代结果就少动全屏。位置变化影响辨认时，让留下的对象从原位到新位。减弱消失的一项，给接续的项目一个清楚的落点。快速连续过滤时试即时更新，避开逐条延迟入场。交互中途滚动、放大、变宽或换方向也要能结束。
- **强调与安静**。作品浏览可以用一次有意义的揭示。一天会出现几十次的控件立即可用。比较[Carbon 的两类动效](https://carbondesignsystem.com/elements/motion/overview/)与[Windows 的连续性原则](https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/motion)，检查整页最显眼的运动是否值得占用注意力。

### 用同一个动作试节奏

先做一次直接切换，再试一种能交代关系的过渡。两版用同一份内容、同一个起点和输入方法。按正常速度做一次，再照熟练用户的速度连做几次。

- **看谁先动**。在地图上选一个地点，先让标记立即响应。只有需要看清地点与周围的关系时才移动地图。若视线在标记、面板和地图间来回跳，让其中一项稳定。
- **看中途能否认出对象**。照片展开看细节，检查透明度变化中两张图是否错位、脸有没有被切掉、说明文字何时能读。相邻画面必须精确比较时，叠化会造出一个从未选过的颜色，可改为即时切换。
- **看下一次意图**。连点两项、途中返回或拖住再松开。移动中的对象应接住新的方向，已经完成的动作不应让人等装饰收尾。若每次都等同一段入场，保留第一次有用的提示，后续只动发生变化的地方。

在两版之间作决定。能更好地辨认对象、理解因果、跟上叙事或感受到应有的节奏，才保留这段运动。回到实际设备试速度。低动态版本也要让人看懂起点、选择和结果。

### 挑选实现

| 需要传达的变化 | 首选尝试 | 降级与检查 |
| --- | --- | --- |
| 按下、聚焦、切换、校验 | 原生状态加 CSS，明确列出过渡属性。高频输入和方向键移动立即反馈 | 保留轮廓、图标、文字或色彩终态。连按不会积压动画 |
| 菜单从按钮展开、侧栏进出 | 沿真实方向进出，变换原点随触发位置和实际翻转调整 | 退出后不挡点击，焦点归位。参考[动效原点](https://emilkowal.ski/ui/origin-aware-animations) |
| 卡片进入详情、视图切换 | 共享对象保持连续，试 [View Transitions](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API) | 功能检测，缺支持时照常导航。减少动态效果时直接切换 |
| 排序、手势、布局重排或弹性 | [Motion React](https://motion.dev/docs/react)、[Motion Vue](https://motion.dev/docs/vue)、[Motion JS](https://motion.dev/docs/quick-start) | 使用稳定键值，支持中断、短时间反向操作、按钮替代拖动。[减少动态效果](https://motion.dev/docs/react-accessibility) |
| 多段叙事、品牌演示、交互插画 | [GSAP](https://gsap.com/docs/v3/) 管时间线。已有交互动画素材时评估 [Rive](https://rive.app/docs/runtimes/web/web-js) | 保持原生滚动，给静态画面和跳过路径。离屏暂停，卸载释放监听器、定时器和渲染资源 |

轻反馈可从 100–160 ms、局部展开约 160–260 ms 试起。按距离、频率和设备调整。[快速重复的动作](https://emilkowal.ski/ui/you-dont-need-animations)适合零等待。移动用自然减速，离场简短，反向从当前进度接上。视觉位移优先试 `transform` 与 `opacity`，同时核对层叠、清晰度和命中区域。对确实需要改变布局的动画测实际开销。

寻找一个特定效果时，可在 [React Bits](https://reactbits.dev/)、[Magic UI](https://magicui.design/docs)、[Aceternity UI](https://ui.aceternity.com/components) 看实现。拆出与本产品相关的原理，例如鼠标经过纺织样本时局部放大纤维，触摸用点按放大。检查第三方素材、授权、动画循环、包体和首屏成本。整页的动效语言保持一致。

用 [Fluent 运动设计](https://fluent2.microsoft.design/motion)和 [Material 动效](https://m3.material.io/styles/motion/overview/how-it-works)挑选动效职责。用 [prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion) 覆盖 CSS 与脚本中的视差、缩放、大位移和自动播放。核心内容从初始状态就可读，业务逻辑可以独立于动画结束事件完成。

### 现场复验

先正常速度做一遍，在进入中途反向，再立即重开。检查跳帧、闪字、旧遮罩、按钮空点、焦点丢失和滚动条造成的横移。用浏览器动画面板放慢，或在可控原型用 [getAnimations()](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAnimations) 看当前进度，必要时用 [reverse()](https://developer.mozilla.org/en-US/docs/Web/API/Animation/reverse) 试反向。最后正常速度检查。若掉帧，分清输入迟滞、脚本长任务和重绘开销，可参考[交互响应排查](https://web.dev/articles/optimize-inp)。

**找消失前的最后一帧**。一处弹层静止时高 508 像素，关闭时的布局高度却跳到 662，随后淡出。退出时丢掉了列布局和随内容确定高度的规则。把决定尺寸、排列和裁切的样式保留到退出结束，复测时布局高度保持 508，画面只随预期的轻微缩放变化。抽屉、行内状态和切图也要注意这个交界。必要时[采样过渡中的位置和焦点](verification.md#看起点和终点之间发生了什么)，再看一次实图。退出时若仍保留可见内容，确认旧控件不会截获下一次输入。

结束、取消、快速连续切换和减少动态效果都应到达正确终态。减少动态时，文字、图标、焦点和布局本身就能讲清结果。没有动作的界面不必添加动效来满足检查。
