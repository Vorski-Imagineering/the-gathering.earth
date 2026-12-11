/* The Gathering · hexagon check
   Paste into the browser console on any page that uses the hexagon kit
   (or load it with a <script> while working). It opens the page at eight
   widths and reports, for every honeycomb (.tg-comb):
     · the layout it chose (is-design, is-comb, is-ladder, is-column, is-stacked)
     · hexagons off the brand ratio (height = 1.1297 x width)  → should be 0
     · text or images sticking out of their hexagon               → should be 0
     · hexagons on top of each other                              → should be 0
   and whether the page scrolls sideways (should be 0). */
(async function () {
  var RATIO = 640.532 / 567.013, widths = [1440, 1280, 1100, 1000, 900, 800, 585, 375, 320], rows = [];
  for (var w of widths) {
    var f = document.createElement('iframe');
    f.style.cssText = 'position:fixed;left:0;top:0;width:' + w + 'px;height:900px;visibility:hidden';
    f.src = location.pathname + '?hexcheck=' + Math.random();
    document.body.appendChild(f);
    await new Promise(function (r) { f.onload = r; });
    await new Promise(function (r) { setTimeout(r, 800); });
    var d = f.contentDocument, row = { width: w, sideways: d.documentElement.scrollWidth - d.documentElement.clientWidth };
    d.querySelectorAll('.tg-comb').forEach(function (c, n) {
      var kids = [].filter.call(c.children, function (k) { return !k.hidden; });
      var stacked = c.classList.contains('is-stacked');
      var off = 0, spill = 0, overlap = 0;
      kids.forEach(function (k) {
        var b = k.getBoundingClientRect();
        if (!stacked && k.matches('.tg-hx, .tg-hex') && Math.abs(b.height / b.width - RATIO) > 0.01) off++;
        k.querySelectorAll('span,p,h2,h3,a,img').forEach(function (t) {
          var r = t.getBoundingClientRect();
          if (r.width && (r.left < b.left - 1 || r.right > b.right + 1 || (!stacked && (r.top < b.top - 1 || r.bottom > b.bottom + 1)))) spill++;
        });
      });
      if (!stacked) for (var i = 0; i < kids.length; i++) for (var j = i + 1; j < kids.length; j++) {
        var a = kids[i].getBoundingClientRect(), b2 = kids[j].getBoundingClientRect();
        if (Math.min(a.right, b2.right) - Math.max(a.left, b2.left) > a.width * 0.55 &&
            Math.min(a.bottom, b2.bottom) - Math.max(a.top, b2.top) > a.height * 0.3) overlap++;
      }
      var name = (c.className.replace(/tg-comb|is-\w+/g, '').trim() || 'comb ' + (n + 1));
      row[name] = (c.className.match(/is-\w+/) || ['?'])[0] + ' off:' + off + ' spill:' + spill + ' overlap:' + overlap;
    });
    rows.push(row); f.remove();
  }
  console.table(rows);
  return rows;
})();
