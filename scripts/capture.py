"""Capture local UI evidence with Playwright. Findings are leads for human review."""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit


def local_target(value):
    path = Path(value)
    if path.is_file() and path.suffix.lower() in {".html", ".htm"}:
        return path.resolve().as_uri()
    url = urlsplit(value)
    if (url.scheme in {"http", "https"} and url.hostname in {"localhost", "127.0.0.1", "::1"}
            and url.username is None and url.password is None):
        return value
    raise argparse.ArgumentTypeError("Use a local HTML path or a loopback HTTP(S) URL.")


def parse_size(value):
    if re.fullmatch(r"[0-9]{2,4}x[0-9]{2,4}", value):
        w, h = map(int, value.split("x"))
        if 96 <= w <= 5120 and 96 <= h <= 5120:
            return w, h
    raise argparse.ArgumentTypeError("Use WIDTHxHEIGHT in CSS pixels (96 to 5120).")


# Do not store page text, request URLs or console payloads in the report.
GEOMETRY = r"""
() => {
  const root = document.documentElement, width = root.clientWidth, height = innerHeight;
  const flags = {}, counts = {}, limit = 8;
  let smallControlsWithLabel = 0;
  function path(el) {
    const bits = [];
    for (; el && el !== root && bits.length < 6; el = el.parentElement) {
      let n = 1;
      for (let prev = el.previousElementSibling; prev; prev = prev.previousElementSibling) n++;
      bits.unshift(el.localName + ':nth-child(' + n + ')');
    }
    return bits.join(' > ');
  }
  function add(key, el, detail = {}) {
    counts[key] = (counts[key] || 0) + 1;
    if (!flags[key]) flags[key] = [];
    if (flags[key].length < limit) flags[key].push({element: path(el), ...detail});
  }
  const controls = 'button,a[href],input:not([type=hidden]),textarea,select,summary,' +
    '[role=button],[role=link],[role=tab],[role=checkbox],[role=switch]';
  // Candidate list for human review, including controls below the fold.
  // Never change focus, open a picker, dispatch events or read field values.
  const surfaces = {};
  const targets = new Set();
  for (const trigger of document.querySelectorAll('[aria-expanded="true"][aria-controls]')) {
    for (const id of trigger.getAttribute('aria-controls').trim().split(/\s+/)) {
      if (id) targets.add(document.getElementById(id));
    }
  }
  const popupTypes = new Set(['dialog','listbox','menu','tree','grid']);
  function inspectControl(el, css, onScreen) {
    if (!targets.has(el) && !el.matches('select,input,textarea,summary,dialog,[popover],[popovertarget],'+
      '[aria-haspopup],[aria-expanded],[role],[title]')) return;
    const type = el.localName, role = el.getAttribute('role');
    const popup = el.getAttribute('aria-haspopup');
    let group;
    if (type === 'select') group = el.multiple || el.size > 1 ? 'nativeList' : 'nativeSelect';
    else if (type === 'input' && el.list) group = 'nativeSuggestions';
    else if (type === 'input' && ['date','time','week','month','datetime-local','file','color'].includes(el.type))
      group = 'nativePicker';
    else if (['combobox','listbox','menu','dialog','alertdialog','tooltip','slider','switch'].includes(role)) group = role;
    else if (type === 'dialog' || el.hasAttribute('popover') || targets.has(el)) group = 'panel';
    else if (el.hasAttribute('popovertarget') || (popup && popup !== 'false') ||
        el.hasAttribute('aria-expanded') || type === 'summary') group = 'opener';
    else if (type === 'input' && ['checkbox','radio','range','number','search'].includes(el.type)) group = el.type;
    else if (el.hasAttribute('title') && el.matches(controls)) group = 'nativeHint';
    if (!group) return;
    const record = surfaces[group] ||= {count:0, inViewport:0, examples:[]};
    record.count++;
    if (onScreen) record.inViewport++;
    if (record.examples.length < limit) {
      const item = {element:path(el), inViewport:onScreen, appearance:css.appearance,
                    focusInside:el.contains(document.activeElement)};
      if (popupTypes.has(popup)) item.popup = popup;
      const open = el.getAttribute('aria-expanded');
      if (['true','false'].includes(open)) item.expanded = open === 'true';
      if (type === 'select') item.optionCount = el.options.length;
      if (Number(css.opacity) === 0) item.transparent = true;
      if (type === 'input' && group === 'nativePicker') item.type = el.type;
      record.examples.push(item);
    }
  }
  // Compare the text actually drawn inside a control with an explicit aria-label.
  // This small check is for triage only. Referenced or computed names need an AX tree.
  const normalized = s => s.normalize('NFKC').toLowerCase().replace(/[\s,，。、.·:：!?！？]/gu,'');
  function reviewName(el) {
    if (!el.hasAttribute('aria-label') || el.hasAttribute('aria-labelledby') ||
        !el.matches(controls + ',[role=menuitem],[role=option]') ||
        el.closest('[inert],[aria-hidden=true]') || /^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName)) return;
    const words = [];
    function read(e) {
      const css = getComputedStyle(e);
      if (css.display === 'none' || css.visibility !== 'visible' || +css.opacity === 0 ||
          css.clip !== 'auto' || (css.clipPath !== 'none' && e.offsetWidth <= 2)) return;
      for (const n of e.childNodes) {
        if (n.nodeType === 3) words.push(n.textContent);
        else if (n instanceof HTMLElement && !n.matches('style,script,noscript,template')) read(n);
      }
    }
    read(el);
    const label = normalized(words.join(''));
    if (/[\p{L}\p{N}]/u.test(label) && !normalized(el.getAttribute('aria-label')).includes(label))
      add('reviewName', el);
  }
  // Keep raw strings in memory only. Look for a differing suffix beyond BOTH boxes.
  const clippedRows = [];
  function clippedPairs() {
    const range = document.createRange();
    let probe;
    function beyond(row, n) {
      range.setStart(row.node, 0);
      range.setEnd(row.node, n);
      if (range.getBoundingClientRect().right > row.edge + 1) return true;
      // Some engines limit a DOM range to the visible portion of an ellipsized line.
      if (!probe) probe = document.createElement('canvas').getContext('2d');
      if (!probe) return false;
      const css = getComputedStyle(row.el);
      probe.font = css.font || (css.fontWeight+' '+css.fontSize+' '+css.fontFamily);
      if ('letterSpacing' in probe) probe.letterSpacing = css.letterSpacing === 'normal' ? '0px' : css.letterSpacing;
      return probe.measureText(row.text.slice(0,n).trim().replace(/\s+/g,' ')).width >
        row.el.clientWidth + 2;
    }
    clippedRows.sort((a,b) => a.text < b.text ? -1 : a.text > b.text ? 1 : 0);
    for (let i = 1; i < clippedRows.length; ++i) {
      const a = clippedRows[i-1], b = clippedRows[i];
      if (a.text === b.text) continue;
      let n = 0;
      while (n < a.text.length && a.text[n] === b.text[n]) ++n;
      if (n && beyond(a,n) && beyond(b,n)) add('reviewClippedPair', b.el, {other: path(a.el)});
    }
  }
  const clipped = value => value === 'hidden' || value === 'clip';
  // Include SVG definitions. A control and an icon can silently share an ID.
  const ids = new Set();
  for (const el of document.querySelectorAll('[id]')) {
    if (!el.id) continue;
    if (ids.has(el.id)) add('reviewRepeatedId', el);
    ids.add(el.id);
  }
  const all = document.querySelectorAll('body,body *');
  const inlineSize = Math.max(root.scrollWidth, document.body?.scrollWidth || 0);
  for (const el of all) {
    if (!(el instanceof HTMLElement)) continue;
    const box = el.getBoundingClientRect();
    if (box.width <= 1 || box.height <= 1) continue;
    const css = getComputedStyle(el);
    if (css.visibility !== 'visible' || css.display === 'none') continue;
    const onScreen = box.bottom > 0 && box.top < height && box.right > 0 && box.left < width;
    inspectControl(el, css, onScreen);
    if (onScreen) reviewName(el);
    if (el.localName === 'img') {
      if (!el.hasAttribute('alt')) add('imageMissingAlt', el);
      if (el.complete && el.naturalWidth === 0 && el.currentSrc) add('brokenImage', el);
      if (onScreen && !el.complete) add('pendingVisibleImage', el);
    }
    if (el.matches(controls) && !el.matches(':disabled') && (box.width < 24 || box.height < 24)) {
      const hasLabel = el.matches('input[type=checkbox],input[type=radio]') &&
        Array.from(el.labels || []).some(label => {
          const r = label.getBoundingClientRect(), s = getComputedStyle(label);
          return r.width >= 24 && r.height >= 24 && s.visibility === 'visible' &&
            s.pointerEvents !== 'none' && !label.closest('[inert]') && label.control === el;
        });
      if (hasLabel) smallControlsWithLabel++;
      else add('reviewTarget', el, {w: +box.width.toFixed(1), h: +box.height.toFixed(1)});
    }
    if (el.clientWidth && el.clientHeight && !el.matches('input,textarea,select') &&
        ((clipped(css.overflowX) && el.scrollWidth > el.clientWidth + 1) ||
         (clipped(css.overflowY) && el.scrollHeight > el.clientHeight + 1)) &&
        Array.from(el.childNodes).some(n => n.nodeType === 3 && n.textContent.trim())) {
      add('reviewTextClip', el, {ellipsis: css.textOverflow === 'ellipsis',
                                 clamp: css.webkitLineClamp || 'none'});
      const node = el.firstChild;
      if (onScreen && clippedRows.length < 120 && node && !node.nextSibling &&
          node.nodeType === 3 && css.whiteSpace === 'nowrap' && css.direction === 'ltr' &&
          clipped(css.overflowX) && el.scrollWidth > el.clientWidth + 1) {
        clippedRows.push({el, node, text: node.textContent, edge: box.right});
      }
    }
    if ((box.left < -1 || box.right > width + 1) && (onScreen || inlineSize > width + 1)) {
      let confined = false;
      for (let p = el.parentElement; p && p !== document.body && p !== root; p = p.parentElement) {
        if (getComputedStyle(p).overflowX !== 'visible') { confined = true; break; }
      }
      if (!confined) add('reviewEdge', el, {left: Math.round(box.left), right: Math.round(box.right)});
    }
  }
  clippedPairs();
  return {layoutWidth: width, documentWidth: inlineSize,
          overflowX: Math.max(0, inlineSize - width), hasTitle: !!document.title.trim(),
          hasLang: !!root.lang, viewportMeta: !!document.querySelector('meta[name=viewport]'),
          counts, samples: flags, smallControlsWithLabel, surfaces};
}
"""

AXE = """
async () => {
  const result = await window.axe.run(document, {runOnly: {type:'tag',
    values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});
  return {version: window.axe.version,
    violations: result.violations.map(v => ({rule:v.id, impact:v.impact, count:v.nodes.length,
      targets: v.nodes.slice(0,5).map(n=>n.target)})),
    manualReview: result.incomplete.map(v => v.id)};
}
"""


def open_font_probe(page):
    """Call before navigation to prevent DevTools from re-requesting a file: document."""
    session = page.context.new_cdp_session(page)
    try:
        session.send("DOM.enable")
        session.send("CSS.enable")
        return session
    except Exception:
        session.detach()
        raise


def font_usage(page, selectors, probe=None):
    """Compare declared CSS with fonts actually used for glyphs in Chromium."""
    report = []
    session = probe
    try:
        if session is None:
            session = open_font_probe(page)
        root = session.send("DOM.getDocument", {"depth": 0})["root"]["nodeId"]
        for selector in dict.fromkeys(selectors):
            item = {"selector": selector}
            report.append(item)
            try:
                css = page.evaluate("""sel => {
                  const nodes = Array.from(document.querySelectorAll(sel));
                  const index = nodes.findIndex(el => el.getClientRects().length &&
                    getComputedStyle(el).visibility === 'visible');
                  if (index < 0) return null;
                  const el = nodes[index], s = getComputedStyle(el), box = el.getBoundingClientRect();
                  const round=n=>Math.round(n*10)/10;
                  // Keep geometry, never the contents of labels or fields. Count visible text
                  // fragments, merging adjacent runs of different scripts on the same line.
                  const vertical = !s.writingMode.startsWith('horizontal');
                  const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
                  const range=document.createRange(), lines=[];
                  let fragments=0, clipped=false;
                  for(let t = walker.nextNode(); t; t=walker.nextNode()) {
                    if (!t.data.trim() || /^(SCRIPT|STYLE|TEMPLATE|NOSCRIPT)$/.test(t.parentElement?.tagName)) continue;
                    if (getComputedStyle(t.parentElement).visibility!=='visible') continue;
                    range.selectNodeContents(t);
                    for (const rect of range.getClientRects()) {
                      if (!rect.width || !rect.height) continue;
                      if (++fragments>160) {clipped=true;break}
                      const start=vertical?rect.top:rect.left, end=vertical?rect.bottom:rect.right;
                      const cross=vertical?rect.left:rect.top;
                      const breadth=vertical?rect.width:rect.height, mid=cross+breadth/2;
                      const current=lines.find(l=>Math.abs(l.mid-mid)<Math.min(l.breadth,breadth)*.42);
                      if(current){current.start=Math.min(start,current.start);current.end=Math.max(end,current.end)}
                      else lines.push({mid,breadth,start,end});
                    }
                    if (clipped) break;
                  }
                  const spans=lines.map(l=>round(l.end-l.start));
                  const measure=vertical?box.height:box.width;
                  const lineEvidence={
                    mode:s.writingMode, measure:round(measure), estimatedLines:lines.length,
                    spans:spans.slice(0,12), truncated:clipped||lines.length>12,
                    lastVsLongest:spans.length>1&&!clipped?round(100*spans.at(-1)/Math.max(.1,...spans)):null
                  };
                  return {index, matches: nodes.length, stack:s.fontFamily,
                    size:s.fontSize, weight:s.fontWeight, lineHeight:s.lineHeight,
                    letterSpacing:s.letterSpacing, numeric:s.fontVariantNumeric,
                    variations:s.fontVariationSettings, style:s.fontStyle, kerning:s.fontKerning,
                    opticalSizing:s.fontOpticalSizing, synthesis:s.fontSynthesis,
                    features:s.fontFeatureSettings, whiteSpace:s.whiteSpace,
                    textWrap:s.textWrap, lineEvidence};
                }""", selector)
                if not css:
                    item["note"] = "no_visible_match"
                    continue
                item["css"] = css
                ids = session.send("DOM.querySelectorAll", {
                    "nodeId": root, "selector": selector})["nodeIds"]
                fonts = session.send("CSS.getPlatformFontsForNode",
                                     {"nodeId": ids[css["index"]]})["fonts"]
                item["rendered"] = sorted(fonts, key=lambda f: -f["glyphCount"])
                if not fonts:
                    item["note"] = "no_glyph_data_try_leaf_text"
            except Exception as exc:
                item["note"] = "check_selector_or_browser:" + type(exc).__name__
    except Exception as exc:
        report.append({"note": "font_probe_unavailable:" + type(exc).__name__})
    finally:
        if session and probe is None:
            session.detach()
    return report


def positions(page, selectors):
    """Measure chosen elements without scrolling, moving focus, or saving their text."""
    return page.evaluate("""selectors => selectors.map(selector => {
      let nodes;
      try {nodes = Array.from(document.querySelectorAll(selector))}
      catch {return {selector, note:'invalid_selector'}}
      const i=nodes.findIndex(el=>{
        const box=el.getBoundingClientRect(), css=getComputedStyle(el);
        return box.width>0 && box.height>0 && css.visibility==='visible' && css.opacity!=='0';
      });
      if (i<0) return {selector, matches:nodes.length, note:'no_visible_match'};
      const el=nodes[i], box=el.getBoundingClientRect(), round=n=>Math.round(n*10)/10;
      const x=box.x+box.width/2, y=box.y+box.height/2;
      const onScreen=x>=0&&x<document.documentElement.clientWidth&&y>=0&&y<innerHeight;
      const top=onScreen?document.elementFromPoint(x,y):null;
      const center=onScreen?(top&&(el.contains(top)||top.closest('label')?.control===el)
           ?'hit':'review'):'offscreen';
      const parents=[];
      for(let p=el.parentElement;p&&p!==document.scrollingElement;p=p.parentElement){
        const css=getComputedStyle(p);
        if ((p.scrollHeight>p.clientHeight+1&&css.overflowY!=='visible')||
            (p.scrollWidth>p.clientWidth+1&&css.overflowX!=='visible')){
          parents.push({tag:p.localName,x:round(p.scrollLeft),y:round(p.scrollTop)});
        }
      }
      return {selector, index:i, matches:nodes.length, center,
        x:round(box.x), y:round(box.y), w:round(box.width), h:round(box.height),
        scrollX:round(scrollX), scrollY:round(scrollY), scrollParents:parents,
        focused:el===document.activeElement||el.contains(document.activeElement)};
    })""", list(dict.fromkeys(selectors)))


def capture(page, folder, name, *, full=False, axe=None, fonts=(), probe=None, watch=()):
    """Save a live Playwright page in its current state, without navigating or clicking."""
    if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
        raise ValueError("Use a simple filename stem.")
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    ready = page.evaluate("""async () => {
      const images = Array.from(document.images).filter(img => {
        const r = img.getBoundingClientRect();
        return !img.complete && r.top < innerHeight && r.bottom > 0 &&
          r.left < innerWidth && r.right > 0;
      });
      return Promise.race([
        Promise.all([document.fonts.ready, ...images.map(i => i.decode().catch(()=>{}))])
               .then(()=>true),
        new Promise(resolve => setTimeout(()=>resolve(false), 3000))
      ]);
    }""")
    shot = folder / (name + ".png")
    page.screenshot(path=str(shot))
    data = page.evaluate(GEOMETRY)
    data["assetWaitTimedOut"] = not ready
    data["screenshot"] = shot.name
    if fonts:
        data["fontUsage"] = font_usage(page, fonts, probe)
    if watch:
        data["positions"] = positions(page, watch)
    if full:
        whole = folder / (name + "-full.png")
        page.screenshot(path=str(whole), full_page=True)
        data["full"] = whole.name
    if axe:
        page.add_script_tag(path=str(axe))
        data["axe"] = page.evaluate(AXE)
    return data


def inspect(browser, args, width, height):
    mobile = width <= 600 and not args.desktop
    context = browser.new_context(
        viewport={"width": width, "height": height}, device_scale_factor=1,
        is_mobile=mobile, has_touch=mobile, locale=args.locale, color_scheme=args.scheme,
        reduced_motion="reduce" if args.reduce else "no-preference",
    )
    page = context.new_page()
    page.set_default_timeout(15000)
    events = {"pageErrors": 0, "consoleErrors": 0, "failedRequests": 0, "httpErrors": 0}

    def count(kind):
        events[kind] += 1

    page.on("pageerror", lambda _: count("pageErrors"))
    page.on("console", lambda message: count("consoleErrors") if message.type == "error" else None)
    page.on("requestfailed", lambda _: count("failedRequests"))
    page.on("response", lambda response: count("httpErrors") if response.status >= 400 else None)
    row = {"width": width, "height": height, "mobile": mobile, "events": events}
    stage = "font probe"
    try:
        probe = open_font_probe(page) if args.font else None
        stage = "navigation"
        response = page.goto(args.target, wait_until="domcontentloaded")
        if response and response.status >= 400:
            row["error"] = "HTTP " + str(response.status)
        stage = "ready"
        if args.ready:
            page.locator(args.ready).first.wait_for(state="visible")
        page.wait_for_timeout(args.wait_ms)
        stage = "capture or optional axe scan"
        row.update(capture(page, args.out, f"{width}x{height}", full=args.full,
                           axe=args.axe, fonts=args.font, probe=probe, watch=args.watch))
    except Exception as exc:
        row["error"] = f"{stage} ({type(exc).__name__})"
    finally:
        context.close()
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=local_target, help="local HTML file or loopback URL")
    parser.add_argument("--out", type=Path, required=True, help="new or empty evidence directory")
    parser.add_argument("--sizes", type=parse_size, nargs="+", default=[(1440, 900), (390, 844)])
    parser.add_argument("--ready", help="wait for a visible CSS selector")
    parser.add_argument("--wait-ms", type=int, default=300, help="extra settling time (0 to 30000)")
    parser.add_argument("--locale", default="zh-CN")
    parser.add_argument("--scheme", choices=("light", "dark"), default="light")
    parser.add_argument("--reduce", action="store_true", help="emulate reduced motion")
    parser.add_argument("--desktop", action="store_true", help="use desktop layout even at <=600px")
    parser.add_argument("--full", action="store_true", help="also save full document screenshots")
    parser.add_argument("--axe", type=Path, help="trusted local axe-core 4.x axe.min.js")
    parser.add_argument("--font", action="append", default=[], metavar="CSS",
                        help="report rendered fonts for first visible match (repeatable CSS selector)")
    parser.add_argument("--watch", action="append", default=[], metavar="CSS",
                        help="measure position and center hit of a control or text block (repeatable)")
    args = parser.parse_args()
    if not 0 <= args.wait_ms <= 30000:
        parser.error("--wait-ms must be between 0 and 30000")
    if args.axe and not args.axe.is_file():
        parser.error("Missing local axe-core script.")
    if args.out.exists() and (not args.out.is_dir() or any(args.out.iterdir())):
        parser.error("Choose a new or empty --out directory.")
    try:
        from playwright.sync_api import sync_playwright, Error
    except ImportError:
        parser.error("Python Playwright is unavailable. Use the project's browser tools instead.")
    args.out.mkdir(parents=True, exist_ok=True)
    report = {"scheme": args.scheme, "reducedMotion": args.reduce, "locale": args.locale, "pages": []}
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            report["chromium"] = browser.version
            for w, h in dict.fromkeys(args.sizes):
                row = inspect(browser, args, w, h)
                report["pages"].append(row)
                print(f"{w}x{h}", row.get("error") or row["screenshot"],
                      "overflowX", row.get("overflowX"), "signals", row.get("counts", {}),
                      "surfaces", {k:v["count"] for k,v in row.get("surfaces", {}).items()},
                      "axe", [v["rule"] for v in row.get("axe", {}).get("violations", [])])
            browser.close()
    except Error as exc:
        print(f"Chromium could not complete the run ({type(exc).__name__}). "
              "Check the local Playwright browser installation.", file=sys.stderr)
        return 1
    (args.out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2),
                                           encoding="utf-8")
    return int(any("error" in row for row in report["pages"]))


if __name__ == "__main__":
    raise SystemExit(main())
