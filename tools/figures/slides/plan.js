// Draws one to-scale plan of window.PLANS into an <svg class="plan">. Frame: metres, mirrored so the turn is a left turn.
function drawPlan(svg, key, opts) {
  const NS = "http://www.w3.org/2000/svg", P = window.PLANS[key], o = opts || {};
  const v = o.view || P.view;
  svg.setAttribute("viewBox", v.join(" "));
  const add = (cls, d) => { if (!d) return; const p = document.createElementNS(NS, "path"); p.setAttribute("class", cls); p.setAttribute("d", d); svg.appendChild(p); };
  add("land", P.land);
  if (o.built) { add("cross", o.crossBuilt); add("asbuilt", P.asbuilt); return; }
  add("isl", P.blunt); add("isl", P.sharp);
  add("cl", P.center); add("hard", P.hard);
  add("cross", P.crosswalk);
  add("design", P.design); add("fastest", P.fastest);
}
