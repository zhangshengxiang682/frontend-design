# frontend-design · 前端设计与体验

让 Codex 从真实的使用过程出发，**设计新界面、改进已有产品，或评审一份原型**。适用于网站、应用、工具、后台和组件。你只需说明谁在用、想做什么、有哪些限制。

[安装](#安装) · [怎么用](#怎么用) · [手册与工具](#手册与工具) · [技能入口](SKILL.md)

```text
$frontend-design
帮我改进订单查询页，保留现有接口。
很多来电的人只记得收件人和大概的下单日期。
客服要凭这两条线索找到订单，看过详情后继续核对下一单。
```

这段话会影响三个设计决定。收件人和日期要容易找到，相似订单要能当场分辨，退出详情要回到刚才的查询结果和位置。

## 它解决什么问题

| 容易遇到的问题 | Codex 用什么办法判断 |
| --- | --- |
| 各个页面都整齐，整体却难用 | 多个模块共用框架时，先[比较两种分组](references/product.md)。走一遍日常操作、跨模块返回、找冷门功能和增加新入口，再决定导航放哪。 |
| 页面很宽，读一个数字却要横跨整屏 | [重新分配空间](references/direction.md)。把要连读的名称和数值收拢。比较同一属性时，让短列保留空白，下一项继续对齐。 |
| 换成长标题和真实数据就显乱 | 在最终宽度[试排](references/typography.md)。核对实际字形、断行、单位和数字的跳动，再换一种内容复查。 |
| 入口精致，点开之后不好选 | [打开选项与下级菜单](references/finish.md)，试最长项、边缘遮挡、键盘改选和逐层取消，核对真正生效的值。 |
| 连续操作时总要等动画结束 | 对照即时切换，检查[中间帧和反向操作](references/motion.md)，让下一次输入及时接手。 |

## 怎么用

在项目里输入 `$frontend-design` 和你的需求。现有的设计规范、截图、样例数据和必须保留的行为可以一起提供。

**新设计或整体改版**

```text
$frontend-design 给剧场做一个手机选座页。两人想坐在一起。
换场次后，要看清原来的座位是否还空着，重新选座后总价差多少。
```

一次会话内分轮完成。先走通关键路径，用同一批内容比较整屏安排，再分别处理文字和控件、动效，最后换条件复验。你可以直接要成品。

**局部小改**

```text
$frontend-design 只调整对账表金额列。让负数、小数点和币种对齐，保持现有计算方式。
```

边界清楚的局部修改只读核心和相关小节，复查原处和相邻状态。改变「全选」覆盖哪些记录会影响操作范围，按完整任务处理。

**只做评审**

```text
$frontend-design 只评审这份原型，保留源码。
试着改签再撤销，告诉我哪里容易看错、怎么复现、建议怎么改。
```

如果只提供截图，评审会区分能直接看到的问题和仍需在产品里操作验证的判断。

## 安装

已经能选到 `$frontend-design` 可直接使用。更新时沿用现有目录，先保留个人修改，整包替换，避免同名安装两份。

1. 从 [GitHub 下载 ZIP](https://github.com/zhangshengxiang682/frontend-design/archive/refs/heads/main.zip)，解压后找到直接包含 `SKILL.md` 的文件夹。
2. 将文件夹改名为 `frontend-design`，连同子目录放入[个人技能目录](https://learn.chatgpt.com/docs/build-skills)。
3. 打开 Codex 新对话并输入 `$frontend-design`。列表还没更新时，重启 Codex。

| 系统 | 检查入口文件的位置 |
| --- | --- |
| Windows | `%USERPROFILE%\.agents\skills\frontend-design\SKILL.md` |
| macOS / Linux | `~/.agents/skills/frontend-design/SKILL.md` |

<details>
<summary>用 Git 安装或更新</summary>

首次安装到新目录

```sh
git clone --config core.autocrlf=false https://github.com/zhangshengxiang682/frontend-design.git "$HOME/.agents/skills/frontend-design"
```

更新这份 Git 副本

```sh
git -C "$HOME/.agents/skills/frontend-design" pull --ff-only
```

</details>

## 手册与工具

在本机用浏览器打开 [`manual/index.html`](manual/index.html)，可离线查找正文、调字号、比较四款字体、慢放和折返动效。输入的文字在本页处理。字体试排使用内嵌字库，正式项目还需核对字形、回退与授权。

Codex 直接读八章方法和两张原理图。手册网页供人阅读，日常调用使用 [`SKILL.md`](SKILL.md) 与 [阅读顺序](manual/order.txt)。

<details>
<summary>读取正文与验证界面</summary>

在技能目录运行，读取手册只需 Python 3.8 或更高版本。三条命令依次用于通读、读取表单选择器的小节、核对文件一致性。也可按阅读顺序直接打开原文。

```sh
python -B scripts/read_handbook.py --all
python -B scripts/read_handbook.py --local form menu
python -B scripts/read_handbook.py --check
```

- [capture.py](scripts/capture.py) 在已获准访问的本机页面上，用 Python Playwright 和 Chromium 查看宽窄视口、字体和指定元素的位置。
- [compare.py](scripts/compare.py) 将两份同尺寸 PNG 或截图目录生成本机对照页。只需 Python 标准库。
- [observe.py](scripts/observe.py) 在 Playwright 同步测试中检查可见范围、运动轨迹和事件目标。测量结果供定位问题，结合实际画面与操作判断。

将截图保存在项目的私有测试目录，留意其中的个人数据。

</details>
