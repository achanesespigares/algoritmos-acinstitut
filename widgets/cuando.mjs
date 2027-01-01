// cuando.mjs · Con pocos datos gana el lento: los pasos de las cartas y de mezclar, de media (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/07/cuando.json"}
import { md, lee, trae, carga, marco, miles, PROY } from "./base.mjs";
const CSS = `
.cd-g{ position:relative; } .cd-g svg{ display:block; width:100%; height:260px; } .cd-g path{ fill:none; stroke-width:2.5; vector-effect:non-scaling-stroke; stroke:var(--acento); } .cd-g .m{ stroke:var(--verde); } .cd-g line{ stroke:var(--tinta); stroke-width:1; stroke-dasharray:4 4; vector-effect:non-scaling-stroke; } .cd-g .eje{ stroke:var(--filete); stroke-dasharray:none; } .cd-g i{ position:absolute; width:12px; height:12px; margin:-6px 0 0 -6px; border-radius:50%; background:var(--acento); border:2px solid #fff; } .cd-g i.m{ background:var(--verde); }
.cd-r{ width:100%; min-height:40px; accent-color:var(--acento); margin:0; } .cd-l{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px; } .cd-l div{ border:2px solid var(--acento); padding:9px 12px; font:600 14px/1.35 var(--titulo); } .cd-l div.m{ border-color:var(--verde); } .cd-l b{ display:block; font:700 20px/1.3 var(--mono); } .cd-l .gana{ background:var(--rosa); } .cd-l .m.gana{ background:var(--verdef); } .cd-e{ display:flex; justify-content:space-between; font-size:13px; color:var(--sub); }
`;
let NUM = 0;
function monta(C, D, el) {
  const P = D.puntos, n0 = P[0].n, n1 = P[P.length - 1].n, M = Math.max(...P.map(p => Math.max(p.cartas, p.mezcla))), X = n => (n - n0) / (n1 - n0) * 100, Y = v => 100 - v / M * 96, id = "cd" + (++NUM), via = k => "M" + P.map(p => X(p.n).toFixed(2) + " " + Y(p[k]).toFixed(2)).join("L");
  const q = marco(el, C, CSS, '<label for="' + id + '" class="cd-e"><span>' + n0 + " números</span><span>" + n1 + ' números</span></label><input id="' + id + '" class="cd-r" type="range" min="' + n0 + '" max="' + n1 + '" value="10" aria-label="Cuántos números"><p class="mv-narr" aria-live="polite"></p><div class="cd-l"><div class="a">Como las cartas<b></b></div><div class="m">Mezclando<b></b></div></div><div class="cd-g"><svg viewBox="0 0 100 100" preserveAspectRatio="none" role="img" aria-label="Pasos de las dos maneras de ordenar, de ' + n0 + " a " + n1 + ' números. La curva de las cartas empieza por debajo y acaba muy por encima."><line class="eje" x1="0" y1="100" x2="100" y2="100"/><path d="' + via("cartas") + '"/><path class="m" d="' + via("mezcla") + '"/><line class="va" y1="0" y2="100"/></svg><i></i><i class="m"></i></div><div class="mv-fila">' + PROY + "</div>");
  const r = q(".cd-r");
  function pinta() {
    const p = P[+r.value - n0], x = X(p.n), g = p.cartas < p.mezcla; const l = q(".va"); l.setAttribute("x1", x); l.setAttribute("x2", x);
    [["i:not(.m)", "cartas"], ["i.m", "mezcla"]].forEach(([s, k]) => { const i = q(".cd-g " + s); i.style.left = x + "%"; i.style.top = Y(p[k]) + "%"; }); q(".cd-l .a b").textContent = miles(p.cartas) + " pasos"; q(".cd-l .m b").textContent = miles(p.mezcla) + " pasos"; q(".cd-l .a").classList.toggle("gana", g); q(".cd-l .m").classList.toggle("gana", !g); r.setAttribute("aria-valuetext", p.n + " números");
    q(".mv-narr").innerHTML = md("Con **" + p.n + " números**, " + (g ? "gana el método de las cartas." : "gana mezclar.") + (p.n < 8 ? " Partir y volver a juntar tan pocos es perder el tiempo." : p.n > 45 ? " Y a partir de aquí la distancia ya solo crece." : ""));
  }
  r.addEventListener("input", pinta); pinta();
}
export default { render({ model, el }) { const C = lee(model, ["archivo"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
