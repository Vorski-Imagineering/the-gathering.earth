/* The Gathering · honeycomb layout
   ------------------------------------------------------------------
   Lays out hexagons in a honeycomb that fits its container at any
   width. One script for every page; see style/README.md, "Hexagons".

   <div class="tg-comb" data-comb='{"w":483,"gap":33,"min":440}'>
     <article class="tg-hx" data-c="2" data-r="0">…</article>
     …
   </div>

   Options (data-comb, JSON; all lengths in px):
     w          widest hexagon wanted
     gap        space between neighbouring hexagons (scales with them)
     min        narrowest a hexagon may get before the comb stacks
                (for text hexagons: what the text needs)
     design     a fixed layout, as on the designer's page:
                {"from": 1200, "width": 1440, "left": 94}
                From `from` px of container width up, each item goes to
                its own place: column data-c (in half-hexagon steps) and
                row data-r, measured on a page `width` wide and starting
                `left` px in. Everything scales with the container, so
                it looks the same at every width.
     row        row pitch as a share of the column pitch (default 0.878,
                the DNA's; the programme's is 0.887)
   Below `min` the comb stacks: a hexagon with a body (.tg-hx-body) keeps
   its head and foot inside the shape and puts the body below (CSS does it).

   Below the design width, the comb picks as many hexagons per row as fit
   (rows alternate n and n-1, the shorter one set half a step in), then a
   ladder (one per row, swinging left and right), then a single column
   while a whole hexagon still fits (min), then a stack.
   Items with data-deco are decoration: placed only in the design layout.
   ------------------------------------------------------------------ */
(function () {
  var RATIO = 640.532 / 567.013;   // height / width of the brand hexagon
  var ROW = 0.878;                 // row pitch / column pitch, as on the live site

  function opts(el) {
    var o = {};
    try { o = JSON.parse(el.getAttribute('data-comb') || '{}'); } catch (e) {}
    o.w = o.w || 300; o.gap = o.gap == null ? 24 : o.gap; o.min = o.min || o.w * 0.6;
    o.row = o.row || ROW;
    return o;
  }

  function place(el, x, y, w) {
    el.style.left = x + 'px'; el.style.top = y + 'px';
    el.style.setProperty('--hx-w', w + 'px');
  }

  function layout(comb) {
    var o = opts(comb);
    var cw = comb.clientWidth;          // measured before any class changes, so the page's own
                                        // spacing for each mode can't make the layout flip-flop
    var items = [].slice.call(comb.children).filter(function (c) { return c.nodeType === 1; });
    var real = items.filter(function (c) { return !c.hasAttribute('data-deco'); });
    var mode, w, h, height = 0;

    comb.classList.remove('is-design', 'is-comb', 'is-ladder', 'is-column', 'is-stacked');
    items.forEach(function (c) { c.style.left = c.style.top = ''; c.style.removeProperty('--hx-w'); c.hidden = false; });

    if (o.design && cw >= o.design.from) {
      mode = 'is-design';
      var s = cw / o.design.width;
      w = o.w * s; h = w * RATIO;
      var px = (o.w + o.gap) * s, py = px * o.row, left = (o.design.left || 0) * s;
      items.forEach(function (c) {
        var col = +c.getAttribute('data-c') || 0, row = +c.getAttribute('data-r') || 0;
        place(c, left + col * px / 2, row * py, w);
        height = Math.max(height, row * py + h);
      });
    } else {
      items.forEach(function (c) { if (c.hasAttribute('data-deco')) c.hidden = true; });
      var g = o.gap;
      var n = Math.max(1, Math.floor((cw + g) / (o.min + g)));
      n = Math.min(n, real.length);
      if (n >= 2) {
        mode = 'is-comb';
        w = Math.min(o.w, (cw - (n - 1) * g) / n);
        var pitch = w + g, rowsY = pitch * o.row, i = 0, r = 0;
        var full = n * w + (n - 1) * g, x0 = (cw - full) / 2;
        while (i < real.length) {
          var inRow = r % 2 === 0 ? n : n - 1;
          var left2 = r % 2 === 0 ? x0 : x0 + pitch / 2;
          var count = Math.min(inRow, real.length - i);
          if (r % 2 === 0 && count < n) left2 = x0 + (n - count) * pitch / 2;
          for (var k = 0; k < count; k++, i++) place(real[i], left2 + k * pitch, r * rowsY, w);
          height = r * rowsY + w * RATIO; r++;
        }
      } else if (real.length > 1 && cw >= 1.5 * o.min + g / 2) {
        mode = 'is-ladder';
        w = Math.min(o.w, (cw - g / 2) / 1.5);
        var p2 = w + g, x1 = (cw - (1.5 * w + g / 2)) / 2;
        real.forEach(function (c, j) { place(c, x1 + (j % 2) * p2 / 2, j * p2 * o.row, w); });
        height = (real.length - 1) * p2 * o.row + w * RATIO;
      } else if (cw >= o.min) {
        mode = 'is-column';
        w = Math.min(o.w, cw);
        var hh = w * RATIO, x2 = (cw - w) / 2;
        real.forEach(function (c, j) { place(c, x2, j * (hh + g), w); });
        height = real.length * (hh + g) - g;
      } else {
        mode = 'is-stacked';
        height = 0;
      }
    }
    comb.classList.add(mode);
    comb.style.height = mode === 'is-stacked' ? '' : Math.ceil(height) + 'px';
  }

  function init() {
    var combs = document.querySelectorAll('.tg-comb');
    if (!combs.length) return;
    var ro = window.ResizeObserver ? new ResizeObserver(function (es) { es.forEach(function (e) { layout(e.target); }); }) : null;
    [].forEach.call(combs, function (c) { layout(c); if (ro) ro.observe(c); });
    if (!ro) window.addEventListener('resize', function () { [].forEach.call(combs, layout); });
  }
  window.TGComb = { layout: layout, init: init, RATIO: RATIO };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
