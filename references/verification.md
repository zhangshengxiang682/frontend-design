# 在真实界面验收

先找项目已有的启动、测试和预览方式。组件较复杂时，可用已有的 [Storybook 交互测试](https://storybook.js.org/docs/writing-stories/play-function/)或本地临时用例，并排看同一组件的默认、极端和过渡状态，再放回页面复查。只审查时不改产品，局部修改测相关状态，全新页面按实际用途读完、看完或走完主任务与关键分支。用安全样本和本地环境验证。真实发送、支付、删除等按授权范围处理。

**看到问题时先决定退回哪一步。** 切换后找不到原对象，回查分组、作用范围和返回路径。每个控件都整齐却难判断，回到[整屏空间](direction.md#按内容分配整屏)，先挪内容再修组件。只有个别字或边线失衡，原大修同类项。静态正常、连用出错，分开查输入、状态和动画。修完沿同一条路再走一次。

## 选合适的证据

| 需要判断 | 最有用的证据 |
| --- | --- |
| 画面、还原度、气质 | 同尺寸的首屏和滚动后截图，明确看图。还原任务与参考并排，先看轮廓再看字形与细节 |
| 交互、状态和动效 | 在运行界面执行操作，观察前、中、后及返回。核对数据与焦点变化。静图无法证明能操作 |
| 布局与可靠性 | 在断点两侧拖动，检查实际盒尺寸、计算样式、加载的字体与图片、控制台、失败请求 |
| 可访问性 | 语义树、纯键盘和放大验证。结合项目已有扫描工具。读屏或真机行为只报告实际测过的内容 |
| 工程质量 | 运行项目已有的相关测试、类型检查和构建。小改按风险取舍。核对最终改动与需求一致 |

## 局部小改读哪些内容

完整读完 `SKILL.md` 并确认影响范围后，先读两节核心，再读适用主题。每节读到下个同级标题前，包含下级内容。点击配图查看，标为「看现场」的用实际界面或用户提供的材料核对。

| 适用范围 | 参数 | 必读小节 | 配图 |
| --- | --- | --- | --- |
| 局部必读核心 | 自动包含 | [在最普通的位置建立品质](product.md#在最普通的位置建立品质)、[选合适的证据](verification.md#选合适的证据) | 看现场 |
| 按钮与图标 | `button` | [原大看字面和空隙](finish.md#原大看字面和空隙)、[查按钮为什么跳动](verification.md#查按钮为什么跳动) | 看现场 |
| 表格列与对齐 | `table` | [工作台、后台、仪表盘](flows.md#工作台、后台、仪表盘)、[裁短以后还认得出来吗](typography.md#裁短以后还认得出来吗)、[三处容易漏看的细节](typography.md#三处容易漏看的细节) | [字距与断行](../assets/optics.jpg) |
| 字体与排印 | `type` | [三处容易漏看的细节](typography.md#三处容易漏看的细节)、[加载与回退](typography.md#加载与回退) | [字距与断行](../assets/optics.jpg) |
| 文案与提示 | `copy` | [选语气、删套话](content.md#选语气、删套话)、[为同一件事写一整条流程](content.md#为同一件事写一整条流程) | 看现场 |
| 间距与边界 | `spacing` | [原大看字面和空隙](finish.md#原大看字面和空隙)、[找到必须一直看见的部分](finish.md#找到必须一直看见的部分) | 看现场 |
| 菜单与选择器 | `menu` | [把控件打开再定稿](finish.md#把控件打开再定稿)、[走到二级和三级](finish.md#走到二级和三级)、[从键盘和触屏走完](product.md#从键盘和触屏走完) | [四种选择](../assets/choices.jpg) |
| 表单与字段反馈 | `form` | [把控件打开再定稿](finish.md#把控件打开再定稿)、[注册、表单、预约、设置](flows.md#注册、表单、预约、设置)、[用情境决定状态](flows.md#用情境决定状态) | 看现场 |
| 局部动效 | `motion` | [同一个动作试两次](motion.md#同一个动作试两次)、[看滑块经过的那个字](motion.md#看滑块经过的那个字)、[让中途改变主意也顺手](motion.md#让中途改变主意也顺手)、[看中间，也看人手](motion.md#看中间，也看人手) | [切换中间帧](../manual/views/boundary.jpg) |

在技能目录运行 `python -B scripts/read_handbook.py --local button` 可以读到调整按钮内距需要的四节。改短按钮名并调整图文对齐，用 `--local copy button`。只改金额列的对齐，用 `--local table`。表单里调整一个选择器，用 `--local form menu`，即使外面看起来只是个按钮。把「全选」从当前页改成全部结果，即使入口只有一个复选框，也要通读全册并核实选择范围。局部阅读只证明输出了这些小节。核对每节末行，实际看图，再用原场景和相邻状态检查修改。

## 一次有效的复查

1. **看整体**。常用起点为 1440×900 与 390×844 CSS px，按用户设备调整。先看首屏，缩小看重心与重复节奏，再看滚动后的完整内容。能否指出核心对象、最重要的信息与下一步？同一构图如果能套给任意产品，查[症状与改法](direction.md#卡住时按症状改)。
2. **看原大**。核对长文案、图像焦点、标题断行、字体回退、图标偏移、色彩层级、点击范围、边界和底部。把最长真实名称、空值、大数字、失效图片或变长翻译放进最脆弱的位置。验证最窄宽度、短屏和已有主题。在断点和两侧试。先加载再拖过断点，另在目标宽度直接打开一次。对照键盘停留处、实际选择与可见内容。宽窄两套样式可能在同一像素生效。量一下最小的图、最窄的列和最靠边的入口是否还够用。若长短标题、导航或操作区有两套布局，确认各宽度只显示预期的一套，键盘也只访问可见版本。修布局时先定位实际生效的 CSS、撑宽元素和父容器。
3. **尝试完成**。像初次访问者从头操作，像熟练用户连续操作。鼠标或触摸完成一次，键盘重走关键步骤。检查返回、取消、错误恢复与刷新。滑动或拖拽调整时，结果应留在视野里。慢加载、连点、没有结果、保存失败、弹层打开、列表末项、输入法组合和软键盘按风险挑。查看手机页时注意真实内容和操作是否被固定区域遮住。
4. **修完再验**。按阻断任务或误导、显著可用性问题、视觉打磨的顺序修复。位置相同的重复瑕疵先查组件和变量。复现原场景，再查宽窄屏和相邻状态。发现视觉方向本身错位时，回到信息结构和素材重做。
5. **按实际交付方式打开**。在构建产物、离线文件、子路径或嵌入容器中看最终截图并重走关键操作。特别检查字体和资源路径、站内跳转、存储权限、表单、下载和返回。按实际环境选测，记录内嵌、离线与在线能力的差别。

## 检查还有哪些界面没见过

先写出「入口 → 中途 → 结果 → 返回」里最容易漏的那一格。例如印刷设置里切换纸张，展开时看尺寸和名称怎样对齐，取消后原尺寸是否保留，确认后实际页数和预览是否一起更新。把这格加入已有测试用例或工作记录。遇到真实提交、扣款、删除或外发，用可撤销的本地数据、测试环境或模拟结果。

先沿组件、模板和操作入口列出会出现的界面，给每种不同实现留一行工作记录。用真实操作补上打开、选择或出错、退出再回来的证据。同一组件进入窄屏抽屉、深色背景或表格末行后若布局或行为会变，单独看一次。把每个弹层都当成一张小页面，检查第一眼、最挤的一行、最后一个动作。用户只需看到结果和重要边界。

| 来自哪里 | 到哪一步才看得出 | 还要核对什么 |
| --- | --- | --- |
| 筛选、分组、排序、输入建议 | 点开，移到另一项，再看当前值。选最长的一个，重开 | 字形与列边、原值与焦点、末项滚动、键盘取消。脚本直接赋值会跳过这个画面 |
| 抽屉、工具栏、右键或更多 | 从最底一行触发，进入子层，退回上一级 | 父项位置、碰边改向、阴影裁切、目标和焦点。触摸能否找到同一操作 |
| 数量、开关、媒体、编辑器 | 改值到边界，正在拖时松开或取消，换个对象 | 数值和单位、可用性、输入方式、预览与实际结果 |
| 处理记录、反馈、撤回 | 做完第一件，立刻做第二件，待提示消失 | 刚才哪一件变了，下一步是否被挡住，入口、音效和提示是否各出现一次 |

随附 [capture.py](../scripts/capture.py) 在 `surfaces` 按类型列出当前文档中宽高都超过 1 CSS 像素、样式为 `visibility: visible` 的控件线索，包括盖在按钮上的透明选择器。先查 `nativeSelect`、`nativeList`、`nativeSuggestions`、`nativePicker` 和 `nativeHint`，再查 `opener`、`panel` 和各类角色。它会提示 `aria-expanded` 为真时关联的面板。隐藏、禁用或零结果都不足以断定没有问题。特别留意滚动后生成的行、子文档、封装组件、画布与浏览器接管的界面。查看 `count` 与视口相交数 `inViewport`，每类保留至多八个位置示例。它只读当前状态，既不点击，也不读取字段值。对延迟挂载的界面，在实际操作后再次调用 `capture`。例如用已打开的本地测试页检查选择面板。

```python
from capture import capture
from playwright.sync_api import expect

trigger = page.get_by_role("button", name="选择纸张")
trigger.click()
panel = page.get_by_role("dialog", name="选择纸张")
expect(panel).to_be_visible()
opened = capture(page, folder, "paper-open")
page.keyboard.press("Escape")
expect(panel).to_be_hidden()
expect(trigger).to_be_focused()
```

按真实角色、可见名称和打开方式改写，指定临时证据目录 `folder`。看 `paper-open.png` 是否真的包含选项和焦点。只有打开前后的截图、`select_option()` 执行成功、角色正确或报告无警告，都无法证明中间画面。浏览器外的系统面板可能不进入页面截图，需在对应设备上直接观察。嵌入页、影子树、画布和未标注入口另查。报告中的原生元素也可能承担正确的底层语义，先看实物再判断。

## 这次操作到底作用于谁

容易漏掉的错误发生在第二次操作。完成 A，紧接着选择 B，让上一次操作的提示还留在屏幕上。对照四处证据，当前高亮、操作文案、结果里的对象和真正变化的数据。再从另一条入口直接选 B，重复一遍。选两件相似、又有一个可核对差异的材料，才能分清。

例如在文件管理器里刚导出甲，又选中乙。结果通知里的「查看导出文件」应打开甲，工具栏的「预览所选文件」应打开乙。再从最近记录进入乙，看两条路径是否一致。音乐播放器里正在播放的曲子也可以和列表里选中的不同。明确写出或画出两个对象的区别，给每个动作配上合适的目标。异步完成、通知消失和窗口变窄后再验一次。

## 比较到达同一状态的两条路

打开时尺寸正确，再实际改变一次条件。例如先放大文字再开弹层，然后以原字号打开，在弹层保留输入时放大到相同程度。也可试先收起侧栏再进入编辑，和编辑中途收起侧栏。比较最终宽度、换行、选中项、滚动位置与当前值。动态变化应保留用户刚做到的地方，首次进入可以从头开始。把对象和位置分开验证。打开一篇长文，读到中段，切去第二篇再切回来。回到了原文，还要能找到刚才那句话。

有一次，导出窗口在初始大字号下能排成两行，打开后才增大字号，数值却被切短。让各块按内容宽度换行后，按钮读全了，单位又独自掉到下一行。把数值与单位放在同一组，再同原稿比较默认状态和放大结果。检查标签和值、图标与文字、价格与周期等应该一起被读到的关系。只查页面总宽度会错过这些问题。让弹层在数据变化时保持打开，例如倒计时刚好归零，检查对应行与实际结果。

**先判断量到了什么**。自动检查报告文字溢出时，看它是行内字、整行容器还是可滚动区域。普通行内元素的 [clientWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientWidth) 为零，不宜直接同 `scrollWidth` 比。用 [getClientRects](https://developer.mozilla.org/en-US/docs/Web/API/Element/getClientRects) 查看分行后的边界，结合父容器可见范围、相邻对象与原尺寸截图判断。已知会出错的内容也要能被检查发现。

有嵌套预览、浮层、画布或其他输入区域时，先在里面点链接或拖动，随即操作外围控件，再反向走一次。遇到落点偏差，分开观察按下、松开、点击和激活后的真实结果。用同类设备与另一浏览器复测，保留原生控件、滚动和键盘行为。

## 检查标准

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) 的常用 AA 检查包括[普通文字对比至少 4.5∶1、大字至少 3∶1](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)。大字按约 24 CSS px 常规或 18.67 CSS px 粗体及对应语种等效字号理解。对适用的[必要控件边界、状态和图形](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)检查相邻色至少 3∶1。注意各条的适用范围与例外。状态另有文字、线型或形状提示。
- [目标尺寸](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)常规下至少 24×24 CSS px，另有间距、行内、等价操作等例外。频繁触摸优先争取约 44×44 或更舒适的命中区。复选框或单选框较小时，点一下关联标签的边缘，验证实际可点击区域。检查 [200% 文字放大](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)和 [320 CSS px 宽的重排](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)，保留地图、数据表等确需二维布局的功能。
- 核对[可见标签与可访问名称](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html)。在语义树里找出一个图文按钮和它最相近的另一项。比如两本同名书，用户靠书名和作者来区分，读出的名称也应含有这些可见标签。优先沿用原生文字，附加说明另行关联。若写了 `aria-label`，检查它是否盖掉了子元素里的文字。换到选中、完成、异常和窄屏中相关的状态后再读一次。特别留意「已收藏」变成了另一种读法、可见编号丢了前导零等问题。触屏上也要能看全[用来区分对象的文字](typography.md#裁短以后还认得出来吗)。
- 检查页面结构、替代文字、逻辑 Tab 顺序、可见且[不被遮挡的焦点](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)、正确的[弹层焦点管理](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)、[状态播报](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)、[拖动替代](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)和减少动态效果。行为细节还可查 [Vercel Web Interface Guidelines](https://vercel.com/design/guidelines)。
- [Core Web Vitals](https://web.dev/articles/vitals) 的良好目标按真实访问第 75 百分位分别看 LCP ≤ 2.5 s、INP ≤ 200 ms、CLS ≤ 0.1，区分移动与桌面。开发预览和单次实验用来定位问题。优先处理[首屏关键图过晚发现](https://web.dev/articles/optimize-lcp)、[媒体与字体导致跳动](https://web.dev/articles/optimize-cls)、[输入阻塞](https://web.dev/articles/optimize-inp)和无用的大依赖。

## 可选的本地取证

有项目浏览器工具时可直接用。如已具备 Python 3.9+、[Playwright Python](https://playwright.dev/python/docs/screenshots) 与配套 Chromium，可从项目目录调用随附脚本。以下 `SKILL_DIR` 代表本技能目录的实际路径。静态单文件可直接传路径，使用模块、路由或接口的项目传本地预览地址。输出放在项目外或临时目录，每次用新目录。

```sh
python "SKILL_DIR/scripts/capture.py" "http://127.0.0.1:5173/" --out work/review-a --full --ready "main" --font "h1" --font "main p"
python "SKILL_DIR/scripts/capture.py" "./index.html" --sizes 320x740 768x1024 1280x800 --out work/review-b --reduce
```

- 默认 1440×900 和 390×844，宽度 ≤600 采用移动视口和触摸模拟。`--desktop` 可强制桌面窄窗，`--scheme dark` 和 `--locale en-US` 可覆盖默认的浅色与 zh-CN，`--wait-ms` 调整就绪后的短暂停留。优先用 `--ready` 等待具体内容。完整截图对内部滚动区和懒加载的覆盖有限，需要手动滚动。
- 只传可信本地预览，页面自身仍会照常发起请求。脚本每个尺寸用全新上下文打开指定页面，保留 PNG 与 `report.json`。要检查操作后状态，可在现有 Python 同步 Playwright 测试里将脚本目录加入导入路径，用 `from capture import capture`，在操作和断言后调用 `capture(page, folder, "after-save")`，自行保存返回的字典。
- 复查[实际用字](typography.md#核对实际用字)时，加 `--font "选择器"` 或传 `fonts=["h1", ".price"]`。在已有测试中检查本地 HTML 时，先从 `capture` 导入 `open_font_probe`，在 `page.goto` 之前创建 `probe = open_font_probe(page)`。同一个页面反复调用 `capture` 时传 `probe=probe`，可避免开发工具重新请求本地文件。结束后关闭该页面或调用 `probe.detach()`。
- 如项目已有可信 [axe-core](https://github.com/dequelabs/axe-core/blob/develop/doc/API.md)，可加 `--axe ./node_modules/axe-core/axe.min.js` 做补充扫描。切换状态后再查一遍。截图和选择器可能包含私有信息，按交付范围保管。脚本退出 0 代表采集完成。阅读报告、看每张关键图、确认可疑项，单独验证实际交互。
- `overflowX` 是文档相对布局视口的超宽值。移动布局宽度异常时查看 viewport 设置。`reviewEdge`、`reviewTextClip`、`reviewTarget` 分别提示越界、部分文字裁切和小命中区的候选项。刻意出血、截断、内联链接等需人工判断。`smallControlsWithLabel` 单列有关联大标签的小型单选和复选控件。`assetWaitTimedOut` 或 `pendingVisibleImage` 出现时核实资源，等稳定后再看图。检查图片、控制台错误、请求和可选的 axe 结果。
- `reviewRepeatedId` 提示文档中有重复的标识，包含内嵌 SVG。图标与按钮撞名时，事件可能绑在图形上。点一下图标旁边仍属按钮的区域，再用键盘激活它，核对结果和焦点。
- `reviewName` 提醒复看视口内控件的可见文字与显式 `aria-label`。它只做近似比较。复合标签、图标字、隐藏文字和读屏顺序仍需查看语义树。`reviewClippedPair` 在视口内抽取至多 120 处单行、从左到右的纯文本裁切，提示两行相同的开头可能遮住了差异。先看相邻字段是否已经能区分，再决定改法。换数据后重新截图。扫描有盲区，不能据此宣称全面合规。

## 查按钮为什么跳动

反复编辑、清空、选择和重试时，观察人正盯着的字、控件和下一步。可以在采集命令里加 `--watch "#save" --watch "#preview"` 记录位置。要比较同一页面交互前后的变化，直接把这段代码接到已打开页面的同步 Playwright 测试中。用项目自己的选择器和就绪条件，示例假设输入框和保存按钮都在视口内。

```python
from capture import positions
targets = ["#save", "#preview"]
before = positions(page, targets)
page.locator("#title").fill("")
page.locator("#title-error").wait_for(state="visible")
after = positions(page, targets)
print(before, after)
```

- 对照 `matches` 和 `index`，确认量到同一个元素。`x`、`y`、`w`、`h` 以当前视口的 CSS 像素记录。若变化，先看 `scrollY`、`scrollParents` 中各层容器的滚动量和焦点。固定、吸顶与变换元素结合截图单独判断。`center` 为 `review` 时检查中点是否被遮住、是否故意穿透，`offscreen` 表示中点在视口外。亲自点中间和边缘验证。脚本不会替你点击。
- 例子多出一行提示，居中的弹层会向上挪半行。可以在按钮下留一行有用的说明，在同一处替换成短反馈。长错误必须能继续增高。刻意的展开和重新排序要让人跟得上，必要时保留当前项目的位置。

## 查操作有没有真正生效

按功能风险挑一项。先写出操作前的值、预期变化和可观察的结果，再到实际界面复现。

- **方式不同，结果相同**。例如从 96 点一次加号，鼠标点击、手指轻点、键盘激活都应得到 97。按住后松手，连加应当停止。测试里的 `click`、真实触摸和键盘按下可能产生不同事件序列。遇到差异，先记录组件收到的事件与值，验证是否遗漏或执行两次。
- **状态与输出相符**。导出打开文件看尺寸与内容，购物袋改数量后重算合计，播放器查实际输出和停止。运行条件允许时，在另一种目标浏览器或设备上复验最依赖平台的一步。如[节拍器](flows.md#连续操作和实时反馈)分别检验有音频和仅能显示亮拍的环境。浏览器引擎的本地测试不能代替具体品牌手机的实测。
- **隔离测试工具的影响**。页面自身失败、环境缺少能力、自动化步骤报错要分别定位。用最小操作重现，重新打开未修改的成品复测，保留实际生效的限制。避免为了让测试通过而放宽业务校验或安全配置。
- **换入口与状态**。[切换工作对象](product.md#让动作有来有回)后沿另一条路径重进。把自动扫描警告放回原来的窗口与状态。按钮中心落在固定工具条下方时，先看它是否已被滚动容器裁掉，再把它滚入视野，用手指或键盘实际触发。区分暂未滚到、被遮住且够不着、能点击但反馈不在眼前。

## 按界面上的承诺反查结果

从实际渲染出来的按钮、说明或预览里，挑一句用户会据此行动的话。指出它承诺改变哪个对象的哪些属性、用哪个时刻的值、哪些应当保留。用项目已有规则确定预期，缺少依据时缩小承诺，或说明原型假设。

让正确和错误的实现得出**不同结果**。例如排版工具承诺「恢复这个版本的内容和样式」。保存一版带独特标题的 18 磅正文，随后把当前正文调成 24 磅，另把新文件的默认字号改成 16 磅。再恢复那一版。

| 去哪里核对 | 应该看见什么 | 错误容易藏在哪里 |
| --- | --- | --- |
| 恢复前的预览 | 旧标题与 18 磅同属那一版 | 用最新样式绘制旧标题 |
| 关闭重开或实际生成的文件 | 正文仍是 18 磅，标题也对应 | 只有历史列表的标签变了 |
| 新建的另一份文件 | 仍从 16 磅开始 | 恢复一个对象时改写了全局偏好 |

如果产品只承诺恢复文字，当前的 24 磅应保留，确认文案需说清范围。另有新工作时，检查覆盖前的保护和退出路径。相似问题也出现在已锁定的报价、选好规格的购物袋、重新预约和跨版本分享中。

至少从与提示不同的地方读回关键结果，例如从另一入口重新打开、检查已生成的文件或下一次消费这个数据的动作。断言应来自先前记下的值或独立计算。若预期值和页面共用同一段取值逻辑，错误可能一起通过。对模拟数据也要核对一致性，只报告实际验证过的部分。

## 下一次输入发生在什么时候

在受控的本地预览里，可从已有的 Python Playwright 同步测试导入 [observe.py](../scripts/observe.py)。将 `SKILL_DIR/scripts` 加入测试的模块路径。它只观察当前页面。选择器用顶层文档中的原生 CSS。按需要选用其中一个函数。

```python
from observe import frame, during
from playwright.sync_api import expect

# 例一：读者能一起比较哪几张照片？先等布局和字体就绪。
view = frame(page, ".contact-sheet figure")
print(view["full"], view["partial"], view["reviewCenter"])

# 例二：书目同步时能切到收藏页。使用同文档的路由和固定样本。
page.locator("#sync").click()
busy = '#sync[aria-busy="true"]'
expect(page.locator(busy)).to_have_count(1)
with during(page, pending=busy, target="#favorites") as timing:
    page.locator("#favorites").click()
assert timing["observed"], timing
expect(page.locator("#favorites")).to_have_attribute("aria-current", "page")
expect(page.locator("#sync-result")).to_have_text("新增 2 本")
expect(page.locator("#favorites")).to_have_attribute("aria-current", "page")
```

- `frame` 返回这一帧中当前 DOM 的匹配数、完全入框与部分入框的序号、焦点所在项。序号从 0 开始。中点命中别处的完整项另列 `reviewCenter`。只量矩形范围，遮盖、裁切、字号和内容可辨度回到原图核对。图像、长文与操作列表各有不同的合理尺度。
- `during` 在下一次输入到达捕获阶段时再查一次前一件事。让 `pending` 只匹配那件事的进行态，`target` 只匹配这次要操作的控件。一次只试一个动作，可指定 `event="keydown"` 或 `"pointerdown"`。`observed` 只说明浏览器输入到达时符合条件。点击太晚、点错、脚本派发、跨文档失去观察结果都不能证明覆盖了这段时间。即使观察到，也要像例子里一样分别核对即时与最终结果。若同一选择器能指向不同任务，先用稳定标识限定，或改在项目测试里追踪任务版本。

## 看起点和终点之间发生了什么

静止时都对，中途却闪一下，可以从 [observe.py](../scripts/observe.py) 导入 `track`。先在实际界面按正常速度看，再在本地测试里选一个对象。使用稳定的选择器，让它在开合前后都能指向同一件东西。下面以已经打开、支持 Esc 关闭的抽屉为例。

```python
from observe import track
from playwright.sync_api import expect

with track(page, "#inspector") as trace:
    page.keyboard.press("Escape")
    expect(page.locator("#inspector")).to_be_hidden()
    expect(page.locator("#edit")).to_be_focused()

assert not trace["cutShort"], trace["reason"]
for row in trace["samples"]:
    if row.get("layout"):
        print(row["ms"], row.get("boxH"), row["h"], row["opacity"], row["focus"])
```

- **看哪一刻变了**。`start` 和 `end` 是操作前后的读数，`tick` 是中途的动画帧回调。等待真正的结束条件。只测到首尾，或没有采到想看的中间状态，就保留疑问，放慢复查。减少动态效果可能直接切换。
- **看什么在变**。只有 `count` 为 1 时才跟踪节点，`node` 改变说明对象被替换。普通 HTML 的 `boxW`、`boxH` 是布局尺寸的整数近似，`w`、`h` 是变换后的外接矩形。缩放时后者会变。若其中一帧的布局高度也突变，检查开合两端的排列规则、行数、滚动条或字体。位置用视口坐标。对非矩形和裁切内容要结合画面。
- **看交接是否顺畅**。`focus` 表示焦点在对象内，`center` 表示中点命中本身或后代。透明度只读元素自身，父级遮挡、命中与实际可见需要分别复核。用真实输入检查关闭后谁接手下一步。
- **知道证据范围**。默认最多采 2.5 秒，也可指定 `limit_ms`，最长 10 秒，约 600 条上限。达到限制或跨文档后检查 `cutShort`。读取布局会影响时序。采样帮助定位变化，无法证明每帧实际显示效果或流畅度。最后关掉采样，以原速再做一遍。

## 把一次过渡停在交接处

在可重置的本地测试页里，用浏览器动画面板或项目的动画测试接口，停在几个元素**相遇**的时刻。先用较慢速度找到交接点，再前后微调。比如[滑块与文字](motion.md#看滑块经过的那个字)，单看位置和透明度查不出黑字被黑底盖住。保留这一帧和前后两帧，换一种实现停在同一位置比较。

下面的片段只用于自己控制的临时样例。假设页面有一个只改变本地样式的按钮，点击会同步开始一组同文档的 CSS 过渡。把选择器换成实际元素。在同一次脚本执行中触发并暂停，以免短动画已经结束。

```js
const panel = document.querySelector('.preview')
const before = new Set(panel.getAnimations({ subtree: true }))
panel.querySelector('button').click()
const group = panel.getAnimations({ subtree: true }).filter(a =>
  !before.has(a) && a.timeline === document.timeline &&
  a.playbackRate === 1 && Number.isFinite(a.effect?.getComputedTiming().endTime)
)
for (const a of group) a.pause()
function inspectAt(ms) {
  for (const a of group) a.currentTime = ms
}
inspectAt(80)
```

等下一次渲染后看图。再试 `inspectAt(120)`，按实物调整。用同一时刻给整组取样，保留各自的延迟和先后。测试后重新载入样例。这里主动改了播放进度，程序触发也省略了真实指针路径。结果只用于画面诊断。异步挂载、脚本逐帧绘制、滚动驱动和进入另一文档需用对应的调试工具。最后恢复原速，用真实输入验证响应、取消和终态。

## 同尺寸看稿

可用 [compare.py](../scripts/compare.py) 把两组本地截图做成离线 HTML，只依赖 Python 标准库。先用同一组尺寸采集，例如保留第一稿后再改代码，或分别打开两处本地预览。

```sh
python "SKILL_DIR/scripts/capture.py" "./a.html" --out work/a --sizes 1440x900 390x844 --reduce
python "SKILL_DIR/scripts/capture.py" "./b.html" --out work/b --sizes 1440x900 390x844 --reduce
python "SKILL_DIR/scripts/compare.py" work/a work/b --labels "目录优先" "先看作品" --out work/review.html
python "SKILL_DIR/scripts/compare.py" work/before.png work/after.png --out work/detail.html
```

传入目录时按同名的 `宽x高.png` 配对，使用两侧都有的视口。传两张单图时图片像素尺寸必须一致。输出指定新文件。页面包含截图本身，按原始数据的隐私要求保管。看稿工具不收集页面数据，也不给审美打分。

1. **并排**看主角、构图与留白。**灰阶**看亮度关系。**看大形**只保留模糊轮廓，检查第一眼是不是被低价值的色块抢走。细节和对比度判断要回原图。
2. **叠看**时在图面上拖动，或用滑杆与方向键逐步对比。注意标题换行、主体比例、照片焦点和底边。切到 **A** 或 **B** 看单张。勾选**原尺寸**后，一个截图像素对应一个 CSS 像素，宽图可横向滚动。高像素密度设备的截图还要回到原设备核对实际大小。
3. 有多组图片时，点选画幅或用方向键切换。单组直接看图。两版各有胜负时，按目标设备和最常发生的任务取舍。再进入可交互页面走主路径，尤其检查窄屏重排后是否仍然易用。判断方法见[实图与选稿](studio.md)。

## 怎么交付

仅审查时按影响排序，每条给位置（可定位源码时用 `文件:行号`，否则用路由和控件）、触发条件、观察与影响、建议和验收动作。把风格偏好和可复现缺陷区分开。没有发现时也说明检查范围。完成实现时用简短的话说清用户能做什么、关键假设、实际测到的结果、仍需真实数据或环境验证的部分。
