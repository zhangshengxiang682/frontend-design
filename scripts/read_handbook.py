"""以 UTF-8 分页显示《前端设计手册》。默认只读，Python 3.8 以上即可。"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANUAL = ROOT / "manual"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def text_part(root, source):
    raw = (root / source["file"]).read_bytes()
    clean = raw.replace(b"\r\n", b"\n")
    if sha(clean) != source["sha256"]:
        raise ValueError("内容与本版目录有差异，请按 order.txt 直接读源文件并核对版本。文件 " + source["file"])
    return clean.decode("utf-8")


def content(root, manifest):
    return "".join("\n\n◆ " + item["title"] + "  /  " + item["file"] + "\n" + text_part(root, item)
                   for item in manifest["text"])


def paginate(full):
    # 中文段落与英文来源附录长度差异大。按字节控制每页上限，保留原文和换行。
    chunks, buf, size = [], [], 0
    for line in full.splitlines(keepends=True):
        while len(line.encode("utf-8")) > 6000:
            if buf:
                chunks.append("".join(buf))
                buf, size = [], 0
            chunks.append(line[:1800])
            line = line[1800:]
        n = len(line.encode("utf-8"))
        if size + n > 6000 and buf:
            chunks.append("".join(buf))
            buf, size = [], 0
        buf.append(line)
        size += n
    if buf:
        chunks.append("".join(buf))
    return chunks


def spans(nums):
    groups = []
    for n in sorted(set(nums)):
        if groups and n == groups[-1][1] + 1:
            groups[-1][1] = n
        else:
            groups.append([n, n])
    return "、".join(str(a) if a == b else f"{a}–{b}" for a, b in groups)


def log_parts(path, version, issued, total):
    # 仅在显式要求时记录版本和输出页码，拒绝改写无关文件。
    header = "frontend-design/handbook " + version
    if path.is_symlink():
        raise ValueError("请用本次任务专属的普通临时文件。")
    if path.exists():
        if not path.is_file() or path.stat().st_size > 1000000:
            raise ValueError("请指定新的临时文件。")
        lines = path.read_text(encoding="utf-8").splitlines()
        if not lines or lines[0] != header or not all(v.isdigit() for v in lines[1:]):
            raise ValueError("已有文件用途或版本不同。请指定本次任务的新临时文件。")
        seen = {int(x) for x in lines[1:]}
    else:
        seen = set()
    if issued:
        mode = "a" if path.exists() else "x"
        with path.open(mode, encoding="utf-8") as stream:
            if mode == "x":
                print(header, file=stream)
            for n in issued:
                print(n, file=stream)
        seen.update(issued)
    remain = set(range(1, total + 1)) - seen
    msg = "待输出页 " + spans(remain) if remain else "文字各页都已输出"
    print(f"{msg}。记录只核对页码。请自行确认正文完整可见，并逐张查看图版。")


def section(text, title):
    """取指定小节的原文，含下级标题。重复、改名或空节都需人工核对。"""
    heads = list(re.finditer(r"^(#{2,3}) +([^\n]+)$", text, re.M))
    matches = [h for h in heads if h[2].strip() == title]
    if len(matches) != 1:
        raise ValueError("请核对小节标题 " + title)
    mark = matches[0]
    end = next((h.start() for h in heads if h.start() > mark.start()
                and len(h[1]) <= len(mark[1])), len(text))
    if not text[mark.end():end].strip():
        raise ValueError("小节缺少正文 " + title)
    return text[mark.start():end].rstrip()


def local_read(root, manifest, requested, version):
    """按手册固定清单读取必读核心与指定小节，合并重复项。"""
    topics = manifest.get("local", {})
    choices = [k for k in topics if k != "core"]
    if "core" not in topics or not choices:
        raise ValueError("缺少局部阅读清单，请核对版本。")
    if not requested or any(k not in choices for k in requested):
        raise ValueError("局部主题可选 " + "、".join(choices) + "。可同时指定多项。")
    keys = list(dict.fromkeys(["core"] + requested))
    text = {r["file"]: r for r in manifest["text"]}
    media = {r["file"]: r for r in manifest["media"]}
    docs, sections, images = {}, {}, {}
    for key in keys:
        topic = topics[key]
        if not topic["sections"]:
            raise ValueError("缺少必读小节 " + key)
        for name, title in topic["sections"]:
            if name not in text or not re.fullmatch(r"references/[a-z0-9_-]+\.md", name):
                raise ValueError("局部阅读源文件有误 " + name)
            if name not in docs:
                docs[name] = text_part(root, text[name])
            if (name, title) not in sections:
                sections[name, title] = section(docs[name], title)
        for name in topic["images"]:
            if name not in media or not re.fullmatch(r"(?:assets|manual/views)/[a-z0-9_-]+\.jpg", name):
                raise ValueError("局部配图路径有误 " + name)
            if name not in images and sha((root / name).read_bytes()) != media[name]["sha256"]:
                raise ValueError("请核对局部配图 " + name)
            images[name] = None
    n = len(sections)
    print(f"《前端设计手册》 {version} · 局部小改 · " + "、".join(topics[k]["title"] for k in keys))
    for i, ((source, title), body) in enumerate(sections.items(), 1):
        print(f"\n◆ {i}/{n}　{source}\n{body}\n【小节 {i}/{n} 完】")
    if images:
        print("\n用看图工具查看以下配图，再核对实际界面。")
        for name in images:
            print(name)
    else:
        print("\n本组无指定图版，直接核对实际界面。")
    print(f"【局部阅读结束 · {n} 节 · {len(images)} 图】仅覆盖指定范围。发现影响扩大，转入完整流程。")


def run():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pages", metavar="N-M", help="从 1 开始，可读单页或一段连续页。")
    parser.add_argument("--record", type=Path, metavar="FILE", help="可选。在指定的任务临时文件中记录本版输出的页码。")
    parser.add_argument("--check", action="store_true", help="另核对图版、原图和离线手册文件。")
    parser.add_argument("--local", nargs="+", metavar="TOPIC",
                        help="局部小改可选 button、table、type、copy、spacing、menu、form、motion，可合并，如 --local button motion")
    args = parser.parse_args()
    if args.local and (args.pages is not None or args.record is not None):
        parser.error("--local 与全册的 --pages、--record 分开使用。")
    try:
        data = (MANUAL / "manifest.json").read_bytes().replace(b"\r\n", b"\n")
        manifest = json.loads(data.decode("utf-8"))
        version = sha(data)[:12]
        if args.local and not args.check:
            local_read(ROOT, manifest, args.local, version)
            return
        pages = paginate(content(ROOT, manifest))
        total = len(pages)
        if total == 0:
            raise ValueError("未找到正文。")
        if args.check:
            for item in manifest["media"]:
                if sha((ROOT / item["file"]).read_bytes()) != item["sha256"]:
                    raise ValueError("附件与目录不一致，请直接核对 " + item["file"])
            print("图版、原图与离线手册已核对。")
        issued = []
        if args.local:
            local_read(ROOT, manifest, args.local, version)
            return
        if args.pages is None:
            print(f"《前端设计手册》 版本 {version} · 文字 {total} 页")
            print("完整任务按顺序通读。每次读 1–3 页，核对每页末行。可用 --pages 1-3、--pages 4-6 依次继续。")
            print("尾页不足三页时自动结束。允许写临时文件时，每批加同一个 --record 路径，只记录本版输出页码。")
            print((MANUAL / "order.txt").read_text(encoding="utf-8").strip())
        else:
            m = re.fullmatch(r"([0-9]+)(?:-([0-9]+))?", args.pages)
            if not m:
                raise ValueError("示例  --pages 2  或  --pages 2-4")
            start = int(m.group(1))
            stop = min(int(m.group(2) or start), total)
            if not 1 <= start <= stop <= total or stop - start > 2:
                raise ValueError(f"页码范围 1–{total}。一次读 1–3 页，以便发现截断。")
            issued = list(range(start, stop + 1))
            for n in issued:
                print(f"\n【{version} · 第 {n}/{total} 页】")
                print(pages[n-1], end="")
                print(f"\n【第 {n}/{total} 页完】")
            if stop == total:
                print("文字到此结束。核对是否漏页，再逐张看图。")
                for item in manifest["views"]:
                    print(item["file"], " ", item["title"])
                print("看完图后回到本题。先走到结果，按范围比较架构。把必须同时看清的内容放在一起，按实际字形和素材分配空间。")
                print("用宽窄两种条件试主次和留白。沿同一稿走完初稿、整屏复审、细节、动效和交付复验。按 SKILL.md 执行。")
            else:
                print("下一批  --pages " + str(stop + 1) + "-" + str(min(total, stop + 3)))
            sys.stdout.flush()
        if args.record is not None:
            log_parts(args.record, version, issued, total)
    except (OSError, KeyError, ValueError, TypeError) as exc:
        parser.error(str(exc) + "  可直接按 manual/order.txt 阅读。")


if __name__ == "__main__":
    run()
