"""Keep the user's pan/zoom on the Observations map across Streamlit reruns.

Selecting a point makes Streamlit redraw the map with a new highlight ring. Because the figure changed,
Streamlit throws the old chart away and builds a new one, which starts at the whole-basin view -- so the
user's zoom is lost. Plotly's own ``uirevision`` cannot help, since the chart it would remember no longer exists.

This drops a tiny script into the page. It runs in an invisible iframe, but installs its watcher in the
*parent* page (the same-origin trick the kiosk's touch effect uses), because Streamlit also recreates the
iframe on a rerun and anything living inside it would stop.

How it tells the user from Plotly: when the user pans or zooms, Plotly records the new view in the chart's
layout (``_fullLayout.map.zoom / center``); when Plotly itself resets the view it does not. So a fresh map
is held at the remembered view until its layout shows the user has moved it, and from then on the user's
moves are the ones remembered.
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
    setInterval(function () {
      const plots = document.querySelectorAll('.js-plotly-plot');
      for (const gd of plots) {
        if (!gd._fullData || !gd._fullData.some(function (t) { return t.name === 'Streamflow stations'; })) continue;
        const sub = gd._fullLayout && gd._fullLayout.map && gd._fullLayout.map._subplot;
        const m = sub && sub.map;
        if (!m || gd.__txpwcViewKept) continue;
        gd.__txpwcViewKept = true;          // handle each new map only once
        const start = layoutView(gd);       // the view Streamlit built the chart with
        const saved = window.__txpwcObsView;
        const giveUpAt = Date.now() + 15000;
        let userMoved = false;
        function checkUser() {
          const now = layoutView(gd);
          if (!userMoved && now && start &&
              (Math.abs(now.zoom - start.zoom) > 1e-6 || Math.abs(now.lat - start.lat) > 1e-6 ||
               Math.abs(now.lon - start.lon) > 1e-6)) userMoved = true;
          return userMoved;
        }
        // Until the user moves the map, keep putting the remembered view back: Plotly re-applies
        // its starting view a few seconds after building the map.
        const hold = setInterval(function () {
          if (checkUser() || !saved || Date.now() > giveUpAt) { clearInterval(hold); return; }
          const c = m.getCenter();
          if (Math.abs(m.getZoom() - saved.zoom) > 0.01 || Math.abs(c.lng - saved.center[0]) > 1e-4 ||
              Math.abs(c.lat - saved.center[1]) > 1e-4) m.jumpTo(saved);
        }, 250);
        m.on('moveend', function () {
          if (!checkUser()) return;         // only the user's moves are remembered
          const c = m.getCenter();
          window.__txpwcObsView = { center: [c.lng, c.lat], zoom: m.getZoom() };
        });
      }
    }, 200);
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
