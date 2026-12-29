#!/usr/bin/env python3
"""Turn two local PNGs or two capture.py directories into a private comparison page.

Only the Python standard library is needed. No network or source modification.
"""
import argparse
import base64
import html
from pathlib import Path
import re
import struct


def photo(path):
    if path.suffix.lower() != ".png" or not path.is_file():
        raise ValueError(f"Expected a PNG file, got {path}")
    with path.open("rb") as handle:
        head = handle.read(24)
        if len(head) != 24 or not head.startswith(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR'):
            raise ValueError(f"Invalid PNG header in {path.name}")
        width, height = struct.unpack(">II", head[-8:])
        if not width or not height:
            raise ValueError(f"Invalid dimensions in {path.name}")
        body = head + handle.read()
    return (width, height), "data:image/png;base64," + base64.b64encode(body).decode("ascii")


def matching(left, right):
    if left.is_dir() and right.is_dir():
        def shots(folder):
            return {p.name for p in folder.iterdir() if p.is_file() and not p.is_symlink()
                    and re.fullmatch(r"[0-9]+x[0-9]+\.png", p.name)}
        a, b = shots(left), shots(right)
        if not a & b:
            raise ValueError("No matching viewport PNGs. Use the same --sizes, or pass two PNG files.")
        if a != b:
            print("Unpaired files skipped:", ", ".join(sorted(a ^ b)))
        for name in sorted(a & b, key=lambda x: tuple(map(int, x[:-4].split('x'))), reverse=True):
            yield left / name, right / name
    elif left.is_file() and right.is_file():
        yield left, right
    else:
        raise ValueError("Use two PNG files, or two capture.py output directories.")


PAGE = """<!doctype html>
<html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'">
<title>同尺寸看稿</title>
<style>
*{box-sizing:border-box}
:root{--line:#d8dadd;--ink:#1f2328;--gap:clamp(8px,1.3vw,22px);--pad:clamp(12px,2vw,40px)}
body{margin:0;color:var(--ink);background:#eeefef;font:15px/1.55 system-ui,"PingFang SC","Microsoft YaHei",sans-serif}
header{position:sticky;top:0;z-index:2;display:flex;align-items:center;flex-wrap:wrap;gap:8px 22px;background:white;border-bottom:1px solid var(--line);padding:12px var(--pad)}
h1{font-size:18px;line-height:1.4;margin:0 auto 0 0;letter-spacing:-.02em}
button,select{font:inherit;min-height:39px;background:#fff;border-radius:4px;cursor:pointer;color:inherit}
button{border:none;padding:7px 16px;background:none;font-weight:500}
button:hover{background:#fff}
button[aria-pressed=true]{background:var(--ink);color:white}
select{padding:5px 10px;border:1px solid #858b90;max-width:51vw}
label{display:flex;align-items:center;gap:6px;white-space:nowrap;cursor:pointer;min-height:36px;font-size:14px}
input{accent-color:#2452c1;cursor:pointer;margin:0;width:17px;height:17px}
:focus-visible{outline:3px solid #2666e4;outline-offset:2px}
#mode,.toggles{display:flex;align-items:center}
#mode{gap:2px;background:#ebedef;border-radius:6px;padding:3px}
.toggles{gap:15px}
[hidden]{display:none!important}
main{padding:18px var(--pad) 40px}
p{margin:0 0 20px;color:#525960;font-size:14px}
section{margin:0 auto 38px;min-width:0;max-width:calc(var(--w)*2 + var(--gap))}
.one section,.over section{max-width:var(--w)}
h2{font:600 15px/1.5 system-ui,sans-serif;font-variant-numeric:tabular-nums;margin:0 0 10px;display:flex;align-items:baseline;flex-wrap:wrap;gap:4px 22px}
.names{display:none;font-size:14px;font-weight:500;overflow-wrap:anywhere}
.over .names{display:inline}
.viewport{max-width:100%;overflow:auto;overscroll-behavior-inline:contain}
.board{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--gap);position:relative;overflow:hidden;align-items:end}
figure{margin:0;min-width:0}
img{width:100%;display:block;height:auto;filter:grayscale(var(--grey,0)) blur(var(--blur,0));-webkit-user-drag:none;user-select:none}
.grey{--grey:1}.blur{--blur:5px}
figcaption{font-size:14px;font-weight:500;padding-bottom:8px;overflow-wrap:anywhere}
.one .board,.over .board{grid-template-columns:1fr}
.one.a figure+figure,.one.b figure:first-child,.over figcaption{display:none}
.over figure+figure{position:absolute;inset:0;clip-path:inset(0 0 0 var(--split,50%))}
.over .board{cursor:ew-resize;touch-action:pan-y pinch-zoom}
.real.over .board{touch-action:auto}
.over .board:after{content:"";position:absolute;pointer-events:none;left:var(--split,50%);inset-block:0;width:1px;background:white;box-shadow:0 0 3px #141414}
.real .board{min-width:calc(var(--w)*2 + var(--gap))}
.one.real .board,.over.real .board{min-width:var(--w)}
#position{width:min(44vw,224px);min-height:36px}
#split{margin:0 0 2px}
@media(max-width:880px){
 header{gap:7px 15px}
 h1{font-size:16px}
 #mode button{padding:6px 13px}
}
@media(max-width:560px){
 header{padding-block:8px;gap:4px 14px}
 #mode{order:3}#split{order:4}.toggles{order:5}
 #mode button{min-height:35px;font-size:14px;padding:6px 15px}
 main{padding-top:14px}
 h2{font-size:14px;margin-bottom:7px}
 p{margin:0 0 14px}
}
@media(max-height:510px){header{position:static}}
</style>
<header>
<h1>同尺寸看稿</h1>
<label>画幅<select id="pick"><option value="">全部</option>%%PICK%%</select></label>
<div id="mode" aria-label="显示模式" role="group"><button data-mode="" aria-pressed="true">并排</button><button data-mode="over" aria-pressed="false">叠看</button><button data-mode="one a" aria-pressed="false">A</button><button data-mode="one b" aria-pressed="false">B</button></div>
<label id="split" hidden>A<input type="range" id="position" min="0" max="100" value="50" aria-label="左侧 A 的显示比例">B</label>
<div class="toggles"><label><input type="checkbox" id="grey">灰阶</label><label><input type="checkbox" id="blur">看大形</label><label><input type="checkbox" id="real">原尺寸</label></div>
</header>
<main>
<p id="tip">先看主角与留白。选 A 或 B 看单张，切换原尺寸检查细节。</p>
%%FRAMES%%
</main>
<script>
const q=s=>document.querySelector(s),all=s=>Array.from(document.querySelectorAll(s));
const setPosition=()=>q('main').style.setProperty('--split',q('#position').value+'%');
function paint(){
 const mode=q('[aria-pressed=true]').dataset.mode;
 q('main').className=mode+(q('#grey').checked?' grey':'')+(q('#blur').checked?' blur':'')+(q('#real').checked?' real':'');
 q('#split').hidden=mode!=='over';
 setPosition();
 const overlay=mode==='over';
 q('#tip').textContent=overlay?'拖动图面或调节滑杆看同一处的变化。滑杆支持方向键。':'先看主角与留白。选 A 或 B 看单张，切换原尺寸检查细节。';
 if(q('#real').checked)q('#tip').textContent+=' 图片按原始像素显示，画面较宽时可以左右滚动。';
 all('section').forEach(s=>s.hidden=q('#pick').value!==''&&s.id!==q('#pick').value);
 resize();
}
function resize(){
 all('.viewport').forEach(v=>{
  if(v.scrollWidth>v.clientWidth+1)v.tabIndex=0;
  else v.removeAttribute('tabindex');
 });
}
all('button').forEach(b=>b.onclick=()=>{
 all('button').forEach(x=>x.setAttribute('aria-pressed',String(b===x)));paint();
});
all('.board').forEach(el=>{
 const move=e=>{
  const b=el.getBoundingClientRect();
  q('#position').value=Math.round(Math.max(0,Math.min(1,(e.clientX-b.left)/b.width))*100);
  setPosition();
 };
 el.onpointerdown=e=>{
  if(q('#split').hidden||!e.isPrimary||e.button!==0)return;
  if(q('#real').checked&&e.pointerType==='touch'&&el.clientWidth>el.parentNode.clientWidth)return;
  el.setPointerCapture(e.pointerId);move(e);
 };
 el.onpointermove=e=>{if(el.hasPointerCapture(e.pointerId)&&!q('#split').hidden)move(e)};
});
all('input,select').forEach(el=>el.oninput=el.id==='position'?setPosition:paint);
addEventListener('resize',resize);paint();
</script></html>
"""


def build(pairs, labels):
    labels = [html.escape(title) for title in labels]
    options, frames = [], []
    for i, (a, b) in enumerate(pairs):
        (w, h), first = photo(a)
        dims, second = photo(b)
        if (w, h) != dims:
            raise ValueError(f"Different dimensions: {w}x{h} vs {dims[0]}x{dims[1]}. Recapture with identical viewports.")
        title = f"{w} × {h}"
        options.append(f'<option value="v{i}">{title}</option>')
        parts = []
        for key, label, src in zip("AB", labels, (first, second)):
            parts.append(f'<figure><figcaption>{key}　{label}</figcaption>'
                         f'<img alt="{key} · {label}" width="{w}" height="{h}" src="{src}"></figure>')
        frames.append(f'<section id="v{i}" style="--w:{w}px"><h2>{title}'
                      f'<span class="names">A · {labels[0]}　 B · {labels[1]}</span></h2>'
                      f'<div class="viewport" role="region" aria-label="{title} 对照">'
                      f'<div class="board">{"".join(parts)}</div></div></section>')
    return PAGE.replace("%%PICK%%", "".join(options)).replace("%%FRAMES%%", "\n".join(frames))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('a', type=Path)
    parser.add_argument('b', type=Path)
    parser.add_argument('--labels', nargs=2, default=['初稿', '改稿'])
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    if args.out.suffix.lower() != ".html" or args.out.exists():
        parser.error("Use a new .html path.")
    try:
        result = build(matching(args.a, args.b), args.labels)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("x", encoding="utf-8", newline="\n") as f:
            f.write(result)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Saved {args.out}. Contains screenshot data. Review locally.")


if __name__ == "__main__":
    main()
