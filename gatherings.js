// Upcoming gatherings: the one list every page shows.
//
// To add a gathering, copy a block and change it. A gathering disappears from
// the pages by itself the day after its "ends" date, so old dates never show.
//   place  what the list shows in capitals
//   dates  how the dates read, e.g. "May 10–16, 2027" or just "2027"
//   ends   the last day, as YYYY-MM-DD (for a year only, use its 31 December)
//   starts the first day, as YYYY-MM-DD, or only the year while the days are not set
//          (search engines and AI agents read it; without it they get no event)
//   name, venue, country   for search engines and AI agents: what it is called, where, and
//          the country's two letters
//   link   its page: "/czechia" on this site, or a full https:// address

window.GATHERINGS = [
  { place: "USA",      dates: "Oct 12–18, 2026", ends: "2026-10-18", link: "https://www.regenworld.net" },
  { place: "Mexico",   dates: "Oct 23–27, 2026", ends: "2026-10-27", link: "/mexico" },
  { place: "Portugal", dates: "May 10–16, 2027", ends: "2027-05-16", link: "https://gatheringoftribes.world/",
    starts: "2027-05-10", name: "Gathering of Tribes Portugal 2027", country: "PT" },
  { place: "Czechia",  dates: "2027",            ends: "2027-12-31", link: "/czechia",
    starts: "2027", name: "The Gathering Czechia 2027", venue: "Zámek Hostačov", country: "CZ" },
];

// Fills every <ul data-gatherings> on the page. Nothing to change below.
(function () {
  var today = new Date().toISOString().slice(0, 10);
  var upcoming = window.GATHERINGS.filter(function (g) { return g.ends >= today; })
    .sort(function (a, b) { return a.ends < b.ends ? -1 : 1; });
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var html = upcoming.length
    ? upcoming.map(function (g) {
        var ext = /^https?:/.test(g.link) ? ' target="_blank" rel="noopener"' : "";
        return '<li><a href="' + esc(g.link) + '"' + ext + '><b>' + esc(g.place) + '</b><span>' + esc(g.dates) + '</span></a></li>';
      }).join("")
    : "<li><b>New dates</b><span>Coming soon</span></li>";
  document.querySelectorAll("[data-gatherings]").forEach(function (ul) { ul.innerHTML = html; });
})();
