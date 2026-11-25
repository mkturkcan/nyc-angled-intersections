// Render NYC borough boundaries and point overlays from window.DATA into an <svg> (units: kilometers, y-axis downward).
function cityMap(svg, opts) {
  const NS = "http://www.w3.org/2000/svg", D = window.DATA;
  svg.setAttribute("viewBox", (opts.view || [-25, -25.5, 50, 50]).join(" "));
  const land = document.createElementNS(NS, "g");
  for (const k in D.outlines) {
    const p = document.createElementNS(NS, "path");
    p.setAttribute("d", D.outlines[k]); p.setAttribute("class", "boro");
    land.appendChild(p);
  }
  svg.appendChild(land);
  const g = document.createElementNS(NS, "g");
  for (const pt of opts.points) {
    const c = document.createElementNS(NS, "circle");
    c.setAttribute("cx", pt.x); c.setAttribute("cy", pt.y); c.setAttribute("r", pt.r);
    c.setAttribute("fill", pt.fill); if (pt.opacity) c.setAttribute("fill-opacity", pt.opacity);
    g.appendChild(c);
  }
  svg.appendChild(g);
}
function cssVar(name) { return getComputedStyle(document.documentElement).getPropertyValue(name).trim(); }
