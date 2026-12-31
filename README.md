# 前端设计与体验

用 `$frontend-design` 让 Codex 设计新页面、改进现有界面，或只做体验评审。先说清楚谁在用、想做什么。有品牌规范、参考图或必须保留的功能，直接附上就好。

```text
$frontend-design
给剧场做一个手机选座页。
两个人想坐在一起。切换场次后，
要能看清原来的座位是否还空着。
```

[安装](#安装) · [更多用法](#更多用法) · [离线手册](#离线手册) · [Skill 正文](SKILL.md)

![松汀旅舍的三种界面。首页用湖景和灯光吸引住客，比价页并排列出两晚房费，房务页突出下一间房与清扫期限。](assets/modes.jpg)

在这组[旅舍设计练习](references/product.md)里，首页把空间留给湖景。挑房时，住客要看清两晚差了 600 元。到了房务页，最醒目的是 15:00 前要备好的下一间房。

## 安装

如果 Codex 已列出 `$frontend-design`，可以直接使用。首次安装，请用有仓库访问权限的账号登录 GitHub。

1. 在仓库首页选 **Code → Download ZIP**，解压后找到直接包含 `SKILL.md` 的文件夹。[GitHub 下载图解](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives)
2. 将文件夹改名为 `frontend-design`，整体放入用户主目录下的 `.agents/skills/`。缺少的目录可以新建。在 Windows 资源管理器地址栏输入 `%USERPROFILE%` 即可打开主目录。
3. 确认文件位置为 `~/.agents/skills/frontend-design/SKILL.md`。打开 Codex 新对话，输入 `$frontend-design`。若列表没更新，重启 Codex。[Codex 技能目录说明](https://learn.chatgpt.com/docs/build-skills)

<details>
<summary>用 Git 安装和更新</summary>

如果习惯用 Git，可以直接克隆到技能目录。在 PowerShell 或 macOS、Linux 终端执行。首次克隆时请用有权限的账号登录，并使用新目录。

```sh
git clone --config core.autocrlf=false https://github.com/zhangshengxiang682/frontend-design.git "$HOME/.agents/skills/frontend-design"
```

以后用这条命令更新这份 Git 副本。

```sh
git -C "$HOME/.agents/skills/frontend-design" pull --ff-only
```

</details>

## 从初稿到收稿

打开一个筛选器，把光标移到另一项，先别确认。你能同时看出原来选了什么、当前指向什么、取消后回到哪里吗？Skill 要求逐类查看[容易漏掉的界面](references/verification.md#检查还有哪些界面没见过)，把[展开后的控件](references/finish.md#把控件打开再定稿)与主页面一起打磨。随附截图工具会列出当前页面的控件线索。

![四个选择现场，分别用勾号和焦点、团体名、重音和配色实样帮助判断](assets/choices.jpg)

**明确的局部小改**读完[必读核心与指定小节](references/verification.md#局部小改读哪些内容)并看对应配图，复现并修正后，复查原场景和相邻状态。在技能目录运行 `python -B scripts/read_handbook.py --local button` 或 `--local table` 可以查看对应内容。表单里的选项用 `--local form menu`，会读到候选面板、键盘操作和字段反馈。改变全选范围会影响操作对象，需要完整流程。

**完整任务**先通读《前端设计手册》、查看全部图版，再按委托范围分轮完成。新设计、整体改版、跨页交互、共享规则变更及影响范围不明的任务都走这条路径。

设计多模块产品时，先用同一批内容[比较两种信息架构](references/product.md)，分别走一遍高频操作、跨模块任务、低频功能查找和模拟扩展。再固定分组，比较导航布局。例如，先决定按项目还是按工作类型组织功能，再看顶栏或侧栏给主工作区留下多少空间。已有约束会保留。

完整设计的初稿能用后，Codex 会按同一份内容[重看构图、打磨字面和深层操作](references/finish.md)，再[单独调整动效](references/motion.md)，最后从头使用成品。比如选座页，先看余座与票价能不能一起判断，再查拥挤的排号、选中标记和换场菜单。切换场次时，试着让座位图留在原位，观察哪些变化值得强调。只评审时保留原作。

## 更多用法

**改进现有页面**

```text
$frontend-design
改进订单页，保留现有接口。
客户只记得收件人和大概下单日期。
让客服凭这两条线索找到订单。
```

**打磨字体**

```text
$frontend-design
用这份中英双语菜单试排。
手机上长菜名要读得顺，
每道菜的价格要能一眼对上。
```

**只做评审**

```text
$frontend-design
只评审这个原型，保留源码原样。
试着改签一张票，再撤销改签。
指出最容易看错的地方，
给出复现步骤和修改建议。
```

## 离线手册

下载后，用浏览器打开本机的 [`manual/index.html`](manual/index.html)。手册、字体试排和 13 项互动练习可以离线使用，外部资料需要联网。

- **看字体**　在「字体试排」输入自己的标题，比较四种字体的字面和换行。选中喜欢的一行，可以复制用字要求给 Codex。
- **试动效**　在「动效编排与手感」里打开「同程异速」。拖到四分之一，看看两艘船相隔多远。再慢放，途中折返。继续读「看滑块经过的那个字」，比较两条标签栏在半途的可读性。
- **试交互**　在「互动练习」里点「全部练习」，打开「渡口电台」。选《归巢以前》，点一次「−5s」。原曲仍在，旁边提示超时 2 秒。换成《解缆》，还余 6 秒。

每次都先完整阅读 [Skill 正文](SKILL.md)，由 Codex 根据影响范围确定读法。发现改动超出局部时，补齐全册和全部图版再继续。想看判断依据，可以问「你试过哪些做法？哪一处差别让你选了现在这一稿？」

<details>
<summary>检查本地手册是否完整</summary>

在仓库根目录用 Python 3.8 或更高版本运行。

```sh
python -B scripts/read_handbook.py --check
```

这条命令会核对正文、图版、原图和离线手册，并列出[阅读顺序](manual/order.txt)。也可以直接查看[字体与排印](references/typography.md)、[组件与动效](references/toolkit.md)和[界面验收](references/verification.md)。

</details>
