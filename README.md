# frontend-design · 前端设计与体验

`frontend-design` 是给 **Codex** 用的前端设计技能。你可以让它**设计并实现新界面、改进现有产品，或只做体验评审**。它让 Codex 从用户要完成的事出发，先安排信息和操作顺序，再打磨字体、文案和动效，最后在能运行的界面上实际操作一遍。

[安装](#安装) · [使用示例](#怎么用) · [离线手册](#离线手册与工具) · [Skill 正文](SKILL.md)

**快速上手**　在 Codex 里打开项目，输入 `$frontend-design`，接着用日常语言描述需求。比如，你想改进一个已有的订单页。

```text
$frontend-design
改进订单查询页，保留现有接口。
客户经常找不到订单号，只记得收件人和大概的下单日期。
让客服凭这两条线索找到订单，打开详情再返回时保留查询条件。
```

这样，Codex 既知道要把收件人和日期筛选放在容易找到的位置，也知道要试一次「查订单 → 看详情 → 返回列表」，检查客服能否接着核对下一单。

## 它解决什么问题

| 做前端时常遇到的情况 | Skill 会让 Codex 怎么做 |
| --- | --- |
| 做出来的官网、工具和后台看起来都像同一套模板 | 先看用户进来要做什么，再用实际内容比较布局，决定哪些地方该留白，哪些信息要放在一起。 |
| 功能越来越多，常用操作反而难找 | 框架可调整时，用同一批内容[比较至少两种分组](references/product.md#先比较产品架构再定导航)，看常用操作是否顺手、跨模块是否连贯、偶尔用的功能好不好找、以后能否扩展。 |
| 示例文字很整齐，换上真实数据就难读 | 用长标题、中英混排和相近的金额试排，检查字体、换行、对齐和单位。 |
| 首页很精致，点开下拉框、二级菜单就显得粗糙 | 检查展开后的选项、遮挡和焦点，试改选、取消、重新打开和键盘返回。 |
| 出错后只看到一句「操作失败」 | 写清哪一步出了问题、接下来能做什么，检查重试时能否保留已填内容。 |
| 动画单看很顺，连续操作时却要等 | 对照即时切换和正常播放，慢看中间帧，再试中途反向操作和系统的减弱动态设置。 |

![同一家旅舍的首页、客房比价页和房务工作台](assets/modes.jpg)

在这组[松汀旅舍设计练习](references/product.md)里，首页把空间留给湖景。选房时，住客一眼就能看出两种房型住两晚相差 600 元。房务人员打开工作台，最先看到的是哪间房要在 15:00 前备好。

## 怎么用

在 Codex 里选中 `$frontend-design`，说清**谁在用、想完成什么、有哪些限制**。有现成页面、参考图、品牌规范或真实数据样例，可以一起附上。

**做一个新页面**

```text
$frontend-design
给剧场做一个手机选座页。两个人想坐在一起。
切换场次后，让他们看清原来的座位是否还空着，
以及重新选座后总价差多少。
```

**只修一处排版**

```text
$frontend-design
手机上，双语菜单里有些菜名换行后，价格看起来像是下一道菜的。
只调整菜名和价格的排版，保留现有字体和点单方式。
用最长的几条菜名复查。
```

**只做体验评审**

```text
$frontend-design
只评审这个原型，保持源码原样。
试着改签一张票，再撤销改签。
指出最容易看错的地方，给出复现步骤、影响和修改建议。
```

### 它怎样决定页面该长什么样

同一份内容，读文章、比参数和连续处理记录，会得到不同的版面。Codex 先找出用户做判断时必须同时看到的内容，用实际文字和控件试排，再确定[整屏的主次与留白](references/direction.md#按内容分配整屏)。例如一行太长就收窄正文，旁边的对照表仍可独立伸展。两列说明长短不同，比较同一属性时会给短列留出空白，让下一项继续对齐。

日常设计直接用手册里的方法。一个 Codex 会话就能分轮推进，你可以只给需求。指定了参考图或现有规范时按给定基准核对。外部资料可用来追溯方法，涉及真实素材、业务事实或平台能力时仍需按实际环境确认。

这些方法参考了 [Linear 的侧栏改版](https://linear.app/now/behind-the-latest-design-refresh)、[Android 的自适应布局](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts)、[Apple 的产品比较](https://www.apple.com/airpods/compare/) 和 [GOV.UK 的核对流程](https://design-system.service.gov.uk/patterns/check-answers/)。手册会说明何时适用、怎样调，以及哪些现象意味着该换做法。

### 它会怎么检查成品

看下图左边的筛选菜单。已经勾选了「重量不符」，用方向键移到「地址待核实」，还没按回车。此时能分清哪个条件正在生效吗？按 `Esc` 退出后，焦点回到了哪里？这些都要[打开控件再检查](references/finish.md#把控件打开再定稿)。

![四种选择界面，分别用勾号和焦点、团体名、重音和配色实样帮助判断](assets/choices.jpg)

Codex 负责读手册，按改动范围安排工作。你可以直接说需求。

- **明确的局部小改**会读[必读核心和对应章节](references/verification.md#局部小改读哪些内容)，查看相关配图，复现问题并修正，再查原场景和相邻状态。调整金额列对齐属于这类任务，改变「全选」覆盖哪些订单则要走完整流程。
- **新设计、整体改版、跨页交互或影响范围不明确的任务**会通读手册并查看全部图版。完整实现分[五轮](references/critique.md)进行，先走通关键操作，再复审构图、精修文字和控件、单独打磨[动效](references/motion.md)，最后换一组内容或使用条件[复验成品](references/verification.md#检查还有哪些界面没见过)。
- **只做评审**时，Codex 会按约定范围给出问题位置、影响和改法。如果只有截图或项目暂时跑不起来，会说明哪些结论来自现有材料，哪些操作仍待实测。

## 安装

Codex 已经能选到 `$frontend-design` 时，直接[开始使用](#怎么用)。

1. 在仓库首页选择 **Code → Download ZIP**，解压后找到直接包含 `SKILL.md` 的文件夹。[GitHub 下载图解](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives)
2. 将这个文件夹改名为 `frontend-design`，**连同里面的手册、图片和脚本一起**放进用户主目录下的 `.agents/skills/`。缺少的目录可以新建。
3. 对照下表检查安装位置，然后打开 Codex 新对话，输入 `$frontend-design`。列表还没更新时，重启 Codex。[Codex 技能目录说明](https://learn.chatgpt.com/docs/build-skills)

| 系统 | 安装后应能找到的文件 |
| --- | --- |
| Windows | `%USERPROFILE%\.agents\skills\frontend-design\SKILL.md` |
| macOS / Linux | `~/.agents/skills/frontend-design/SKILL.md` |

<details>
<summary>用 Git 安装和更新</summary>

在 PowerShell 或 macOS、Linux 终端里运行。首次克隆时使用新目录，按提示登录有仓库访问权限的账号。

```sh
git clone --config core.autocrlf=false https://github.com/zhangshengxiang682/frontend-design.git "$HOME/.agents/skills/frontend-design"
```

以后用这条命令更新这份 Git 副本。

```sh
git -C "$HOME/.agents/skills/frontend-design" pull --ff-only
```

</details>

## 离线手册与工具

下载后，用浏览器打开本机的 [`manual/index.html`](manual/index.html)。手册、字体试排和 13 项互动练习都可以离线使用，站外资料需要联网。

- **选字体**　在「字体试排」输入自己的标题，比较四种字体的字形和换行。选中喜欢的一行，就能复制用字要求给 Codex。
- **试动效**　在「动效编排与手感」打开「同程异速」。把进度拖到四分之一，观察两艘船相隔多远，再慢放或中途折返。
- **试交互**　在「互动练习」里打开「渡口电台」。选《归巢以前》，点一次「−5s」。原曲仍在，旁边提示超时 2 秒。换成《解缆》，还余 6 秒。

也可以直接在 GitHub 上查阅[字体与排印](references/typography.md)、[组件与动效](references/toolkit.md)和[界面验收工具](references/verification.md)。

<details>
<summary>检查手册完整性或按主题阅读</summary>

在技能目录中用 Python 3.8 或更高版本运行，核对正文、图版、原图和离线手册，并查看[阅读顺序](manual/order.txt)。

```sh
python -B scripts/read_handbook.py --check
```

想看局部修正时会用到哪些内容，可以按主题读取。例如，表单里的选择器同时涉及字段反馈和菜单操作。

```sh
python -B scripts/read_handbook.py --local form menu
```

</details>
