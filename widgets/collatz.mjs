// collatz.mjs · Si es par, la mitad; si es impar, el triple más uno. ¿Acaba siempre? (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","ejemplos":[6,7,27,97]}
import { md, lee, marco, miles, PROY } from "./base.mjs";
const CSS = `.co-s{ display:inline-flex; align-items:center; } .co-g svg{ display:block; width:100%; height:auto; border:1px solid var(--fila); } .co-v{ font:500 14px/1.7 var(--mono); max-height:8.5em; overflow-y:auto; overflow-wrap:anywhere; background:var(--fondo); padding:8px 12px; } .co-n{ font:700 20px/1 var(--mono); min-width:3.2em; text-align:center; }`;
const va = n => { const v = [n]; while (n !== 1) { n = n % 2 ? 3 * n + 1 : n / 2; v.push(n); } return v; };
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><div class="mv-tabs mv-fila" role="group" aria-label="Por qué número empezar">' + C.ejemplos.map(n => '<button type="button" class="mv-b" data-n="' + n + '">' + n + "</button>").join("") + '</div><span class="co-s"><button type="button" class="mv-b" data-s="-1" aria-label="Uno menos">−</button><span class="co-n" role="status"></span><button type="button" class="mv-b" data-s="1" aria-label="Uno más">+</button></span>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="co-g"></div><div class="co-v" tabindex="0" aria-label="El recorrido"></div>');
  let n = C.ejemplos[0];
  function pinta() {
    const v = va(n), m = Math.max(...v), W = 640, H = 220, X = i => 8 + i / Math.max(1, v.length - 1) * (W - 16), Y = y => H - 10 - y / m * (H - 24);
    el.querySelectorAll("[data-n]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.n === n))); q('[data-s="-1"]').disabled = n < 2; q(".co-n").textContent = n;
    q(".mv-narr").innerHTML = md(n === 1 ? "El 1 ya está en el 1." : "Desde el " + n + " llega al 1 en **" + (v.length - 1) + " pasos**. " + (m > n ? "Por el camino sube hasta " + miles(m) + "." : "No sube nunca."));
    q(".co-g").innerHTML = '<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Altura en cada paso"><polyline points="' + v.map((y, i) => X(i).toFixed(1) + "," + Y(y).toFixed(1)).join(" ") + '" fill="none" stroke="#7A1F36" stroke-width="2"/><circle cx="' + X(v.length - 1) + '" cy="' + Y(1) + '" r="5" fill="#1E6B52"/></svg>'; q(".co-v").textContent = v.join(" → ");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.n) n = +b.dataset.n; else if (b.dataset.s) n += +b.dataset.s; else return; pinta(); }); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["ejemplos"]), el); } };
