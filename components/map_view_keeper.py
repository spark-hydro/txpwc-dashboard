"""Keep the user's pan/zoom on the Observations map across Streamlit reruns.

Selecting a point makes Streamlit redraw the map with a new highlight ring. Because the figure changed,
Streamlit throws the old chart away and builds a new one, which starts at the whole-basin view -- so the
user's zoom is lost. Plotly's own ``uirevision`` cannot help, since the chart it would remember no longer exists.

This drops a tiny script into the page. It runs in an invisible iframe, but installs its watcher in the
*parent* page (the same-origin trick the kiosk's touch effect uses), because Streamlit also recreates the
iframe on a rerun and anything living inside it would stop.

The watcher remembers the map's view whenever the user stops moving it. When a fresh map appears it sets
that view through Plotly (``relayout``) the moment the map exists -- before the background tiles have drawn,
so there is no visible jump.

Plotly can put the starting view back a few seconds later (Streamlit re-sends the figure), so for a while the
watcher re-applies the remembered view whenever the chart's layout is back at exactly the starting view.
That is also how it tells Plotly from the user: a view that is neither the starting one nor the one it set
is a move by the user, and from then on the user's moves are the ones remembered.
"""

from __future__ import annotations

from core.utils.embed import show_html

_SCRIPT = """
<script>
(function () {
  const P = window.parent;
  if (P.__txpwcViewKeeper) return;          // one watcher per page load
  P.__txpwcViewKeeper = true;
  // The watcher is written into the parent document, so it belongs to the parent and
  // keeps running after this iframe is replaced.
  const code = '(' + function () {
    function layoutView(gd) {
      const L = gd._fullLayout && gd._fullLayout.map;
      return L ? { zoom: L.zoom, lat: L.center.lat, lon: L.center.lon } : null;
    }
    function same(a, b) {
      return !!a && !!b && Math.abs(a.zoom - b.zoom) < 1e-6 && Math.abs(a.lat - b.lat) < 1e-6 &&
             Math.abs(a.lon - b.lon) < 1e-6;
    }
    function apply(gd, m, saved) {
      const update = { 'map.center': { lat: saved.center[1], lon: saved.center[0] }, 'map.zoom': saved.zoom };
      return Promise.resolve(window.Plotly.relayout(gd, update)).catch(function () { m.jumpTo(saved); });
    }
    function watch(gd, m, saved, orig) {
      const applied = saved ? { zoom: saved.zoom, lat: saved.center[1], lon: saved.center[0] } : orig;
      const giveUpAt = Date.now() + 15000;
      // 'reset': Plotly put the starting view back; 'ours': the view we set; 'user': anything else
      function kind() {
        const now = layoutView(gd);
        if (same(now, orig)) return 'reset';
        if (same(now, applied)) return 'ours';
        return 'user';
      }
      const hold = setInterval(function () {
        if (kind() === 'user' || Date.now() > giveUpAt) { clearInterval(hold); return; }
        if (saved && kind() === 'reset') apply(gd, m, saved);
      }, 200);
      m.on('moveend', function () {
        if (kind() !== 'user') return;       // only the user's moves are remembered
        const c = m.getCenter();
        window.__txpwcObsView = { center: [c.lng, c.lat], zoom: m.getZoom() };
      });
    }
    setInterval(function () {
      const plots = document.querySelectorAll('.js-plotly-plot');
      for (const gd of plots) {
        if (!gd._fullData || !gd._fullData.some(function (t) { return t.name === 'Streamflow stations'; })) continue;
        const sub = gd._fullLayout && gd._fullLayout.map && gd._fullLayout.map._subplot;
        const m = sub && sub.map;
        if (!m || gd.__txpwcViewKept) continue;
        gd.__txpwcViewKept = true;           // handle each new map only once
        const orig = layoutView(gd);         // the starting view Streamlit built the chart with
        const saved = window.__txpwcObsView;
        if (saved && window.Plotly) {
          apply(gd, m, saved).then(function () { watch(gd, m, saved, orig); });
        } else {
          watch(gd, m, saved, orig);
        }
      }
    }, 40);
  } + ')();';
  const s = P.document.createElement('script');
  s.textContent = code;
  P.document.head.appendChild(s);
})();
</script>
"""


def keep_observation_map_view() -> None:
    """Call once, right after the Observations map is drawn."""
    show_html(_SCRIPT, height=1)
