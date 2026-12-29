"""Optional geometry and timing helpers for Playwright Python sync tests.

Use in an authorized local preview. These helpers sample geometry and event
metadata in one document. They skip text, input values and screenshots.
"""
from contextlib import contextmanager


def frame(page, items):
    """Estimate how much of a repeated subject is in view after layout settles.

    Indexes follow querySelectorAll order, starting at zero. Intersection is
    rectangular. Center hit tests flag overlays and pointer-events separately.
    """
    return page.evaluate("""selector => new Promise((resolve, reject) => {
      const nodes = Array.from(document.querySelectorAll(selector));
      const result = {count: nodes.length, full: [], partial: [], reviewCenter: [],
                      focus: nodes.findIndex(n => n.contains(document.activeElement))};
      if (!nodes.length) return resolve(result);
      const index = new Map(nodes.map((n, i) => [n, i]));
      const pending = new Set(nodes);
      const observer = new IntersectionObserver(entries => {
        for (const e of entries) {
          if (!pending.delete(e.target)) continue;
          const n = e.target, i = index.get(n);
          const b = e.boundingClientRect, v = e.intersectionRect;
          if (!n.isConnected || v.width <= 0 || v.height <= 0 ||
              getComputedStyle(n).visibility !== 'visible') continue;
          let el = n;
          while (el && Number(getComputedStyle(el).opacity) > 0) el = el.parentElement;
          if (el) continue;
          if (v.width + 0.5 < b.width || v.height + 0.5 < b.height) {
            result.partial.push(i);
          } else {
            result.full.push(i);
            const center = document.elementFromPoint(b.left+b.width/2,b.top+b.height/2);
            if (!center || !n.contains(center)) result.reviewCenter.push(i);
          }
        }
        if (pending.size) return;
        observer.disconnect();
        clearTimeout(timer);
        for (const k of ['full','partial','reviewCenter']) result[k].sort((a,b) => a-b);
        resolve(result);
      }, {threshold: [0, 1]});
      const timer = setTimeout(() => {
        observer.disconnect();
        reject(new Error('No stable observation. Check the preview tab.'));
      }, 2500);
      nodes.forEach(n => observer.observe(n));
    })""", items)


@contextmanager
def track(page, target, *, limit_ms=2500):
    """Observe one element during an action in the same document.

    The caller waits for the actual end state within the block. Samples at
    animation callbacks are diagnostic, not FPS or painted-frame evidence.
    """
    from playwright.sync_api import Error
    if type(limit_ms) is not int or not 1 <= limit_ms <= 10000:
        raise ValueError('Choose an integer limit in milliseconds, from 1 to 10000')
    result = {'samples': [], 'cutShort': True, 'reason': 'not finished'}
    watcher = page.evaluate_handle("""({target, limit}) => {
      const samples = [], ids = new WeakMap(), start = performance.now();
      let counter = 0, raf = 0, reason = '';
      const round = v => Math.round(v * 100) / 100;
      function sample(phase) {
        const nodes = document.querySelectorAll(target);
        const row = {phase, ms:round(performance.now()-start), count:nodes.length};
        samples.push(row);
        if (nodes.length !== 1) return;
        const n = nodes[0];
        if (!ids.has(n)) ids.set(n, ++counter);
        row.node = ids.get(n);
        row.focus = n.contains(document.activeElement);
        row.layout = n.getClientRects().length > 0;
        if (!row.layout) return;
        const b = n.getBoundingClientRect(), style = getComputedStyle(n);
        const center = document.elementFromPoint(b.x+b.width/2,b.y+b.height/2);
        Object.assign(row, {x:round(b.x), y:round(b.y), w:round(b.width), h:round(b.height),
          boxW:n.offsetWidth, boxH:n.offsetHeight, visibility:style.visibility,
          opacity:round(Number(style.opacity)), center:center ? n.contains(center) : null});
      }
      function tick() {
        if (performance.now()-start>limit || samples.length>=600) {
          reason = 'sampling limit reached';
          return;
        }
        sample('tick');
        raf = requestAnimationFrame(tick);
      }
      sample('start');
      raf = requestAnimationFrame(tick);
      return () => {
        cancelAnimationFrame(raf);
        sample('end');
        if (performance.now()-start>limit) reason = 'sampling limit reached';
        return {samples, cutShort:!!reason, reason};
      };
    }""", dict(target=target, limit=limit_ms))
    try:
        yield result
    finally:
        try:
            result.update(watcher.evaluate('stop => stop()'))
        except Error:
            result['reason'] = 'could not read the original document'
        finally:
            try:
                watcher.dispose()
            except Error:
                pass


@contextmanager
def during(page, *, pending, target, event='click'):
    """Check if the first input landed on target while pending still matched.

    Use one input inside the context. pending must uniquely identify the
    in-flight state of the first job. This proves timing only. Verify the
    actual outcome of both actions separately. A replaced document is unproven.
    """
    from playwright.sync_api import Error
    if event not in ('click', 'pointerdown', 'pointerup', 'keydown', 'input', 'change'):
        raise ValueError('Choose one pointer, click, keydown, input or change event')
    result = {'observed': False, 'reason': 'no event'}
    watcher = page.evaluate_handle("""({pending, target, event}) => {
      const count = () => document.querySelectorAll(pending).length;
      const initial = count();
      document.querySelectorAll(target);
      let sample = null;
      function read(e) {
        const nodes = document.querySelectorAll(target);
        sample = {initial, atEvent: count(), matched: nodes.length,
          hit: nodes.length === 1 && e.composedPath().includes(nodes[0]),
          trusted: e.isTrusted};
      }
      window.addEventListener(event, read, {capture:true, once:true, passive:true});
      return () => {
        window.removeEventListener(event, read, true);
        return sample;
      };
    }""", dict(pending=pending, target=target, event=event))
    try:
        yield result
    finally:
        try:
            data = watcher.evaluate('stop => stop()')
            if data is not None:
                result.update(data)
                checks = [
                    (data['initial'] == 1, 'pending initially missing or ambiguous'),
                    (data['trusted'], 'synthetic input'),
                    (data['matched'] == 1, 'target missing or ambiguous'),
                    (data['hit'], 'different target'),
                    (data['atEvent'] == 1, 'pending missing or ambiguous at event')
                ]
                result['reason'] = next((why for ok, why in checks if not ok), '')
                result['observed'] = not result['reason']
        except Error:
            result['reason'] = 'could not read the original document'
        finally:
            try:
                watcher.dispose()
            except Error:
                pass

