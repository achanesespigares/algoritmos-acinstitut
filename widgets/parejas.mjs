// parejas.mjs · El dibujo de los pasos: comparar todas las parejas es un triángulo; mirar una vez cada uno, una fila (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","cuantos":[5,10,20,40]}
import { lee, marco, miles, md, PROY } from "./base.mjs";
const CSS = `.pj-g{ display:grid; gap:14px; } .pj-g h6{ margin:0 0 6px; font:600 14.5px/1.35 var(--titulo); color:var(--tinta); } .pj-g svg{ display:block; width:100%; max-width:420px; height:auto; }`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><div class="mv-tabs mv-fila" role="group" aria-label="Cuántos números">' + C.cuantos.map(n => '<button type="button" class="mv-b" data-n="' + n + '">' + n + "</button>").join("") + "</div>" + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="pj-g"></div>');
  let n = C.cuantos[0], antes = null;
  function pinta() {
    const M = Math.max(...C.cuantos), u = 400 / M, h = u * .84, cel = (i, j) => "M" + (j * u).toFixed(2) + " " + (i * u).toFixed(2) + "h" + h.toFixed(2) + "v" + h.toFixed(2) + "h-" + h.toFixed(2) + "z", T = k => k * (k - 1) / 2; let d = "", f = ""; for (let i = 0; i < n; i++) { f += cel(0, i); for (let j = 0; j < i; j++) d += cel(i - 1, j); }
    el.querySelectorAll("[data-n]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.n === n)));
    q(".mv-narr").innerHTML = md("Con **" + n + "** números: " + n + " miradas, o " + miles(T(n)) + " comparaciones." + (antes && n === 2 * antes ? " Hay el doble de números. La fila se dobla. El triángulo **se multiplica por " + String(Math.round(T(n) / T(antes) * 10) / 10).replace(".", ",") + "**." : ""));
    q(".pj-g").innerHTML = '<div><h6>Mirar cada número una vez: ' + n + '</h6><svg viewBox="0 0 400 ' + u + '" role="img" aria-label="Una fila de ' + n + ' casillas"><path d="' + f + '" fill="#1E6B52"/></svg></div><div><h6>Comparar cada uno con los anteriores: ' + miles(T(n)) + '</h6><svg viewBox="0 0 400 ' + ((n - 1) * u).toFixed(1) + '" role="img" aria-label="Un triángulo de ' + T(n) + ' casillas"><path d="' + d + '" fill="#7A1F36"/></svg></div>';
  }
  el.querySelectorAll("[data-n]").forEach(b => b.addEventListener("click", () => { antes = n; n = +b.dataset.n; pinta(); })); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["cuantos"]), el); } };
