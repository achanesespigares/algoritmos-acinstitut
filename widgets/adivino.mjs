// adivino.mjs · Piensas un número y la página lo encuentra partiendo por la mitad lo que queda (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","hasta":[100,1000,1000000]}
import { md, lee, marco, miles, PROY } from "./base.mjs";
const CSS = `
.av-q{ font:700 24px/1.25 var(--titulo); min-height:30px; } .av-l{ display:grid; gap:5px; min-height:190px; align-content:start; } .av-l div{ display:grid; grid-template-columns:minmax(0,1fr) 92px; gap:10px; align-items:center; font:500 13.5px/1.2 var(--mono); text-align:right; } .av-l i{ display:block; position:relative; height:15px; background:var(--fondo); border:1px solid var(--fila); } .av-l i::before{ content:""; position:absolute; top:-1px; bottom:-1px; left:var(--a); width:max(3px,var(--w)); background:var(--acento); } .av-l .fin i::before{ background:var(--verde); }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-tabs mv-fila" role="group" aria-label="Hasta dónde">' + C.hasta.map(h => '<button type="button" class="mv-b" data-h="' + h + '">Hasta ' + miles(h) + "</button>").join("") + '</div><p class="av-q" role="status"></p><div class="mv-fila"><button type="button" class="mv-b" data-r="menor">Es menor</button><button type="button" class="mv-b prim" data-r="ese">Es ese</button><button type="button" class="mv-b" data-r="mayor">Es mayor</button><button type="button" class="mv-b av-z">Empezar otra vez</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="av-l" role="img"></div>');
  let H = C.hasta[0], T = [[1, H]], fin = false;
  const mitad = () => { const [a, b] = T[T.length - 1]; return Math.floor((a + b) / 2); };
  function pinta() {
    const [a, b] = T[T.length - 1], m = mitad(), n = b - a + 1, hechas = T.length - 1 + (fin ? 1 : 0), lio = n < 1, tope = Math.floor(Math.log2(H)) + 1;
    el.querySelectorAll("[data-h]").forEach(x => x.setAttribute("aria-pressed", String(+x.dataset.h === H))); el.querySelectorAll("[data-r]").forEach(x => x.disabled = fin || lio); q(".av-z").disabled = T.length === 1 && !fin;
    q(".av-q").textContent = lio ? "No queda ninguno" : fin ? "Es el " + miles(m) : "¿Es el " + miles(m) + "?";
    q(".mv-narr").innerHTML = md(lio ? "Entre tus respuestas hay una que no cuadra. Empieza otra vez." : fin ? "Encontrado, con **" + hechas + (hechas === 1 ? " pregunta**." : " preguntas**.") + " Entre " + miles(H) + ", nunca hacen falta más de " + tope + "." : T.length === 1 ? "Piensa un número del 1 al " + miles(H) + " y contesta la verdad. Cada barra es lo que queda." : n === 1 ? "Solo queda uno: **tiene que ser ese**." : "Quedan **" + miles(n) + "**. " + (hechas === 1 ? "Va 1 pregunta." : "Van " + hechas + " preguntas."));
    const L = q(".av-l"); L.setAttribute("aria-label", "Lo que queda tras cada pregunta: " + T.map(([x, y]) => Math.max(0, y - x + 1)).join(", ")); L.innerHTML = T.filter(([x, y]) => y >= x).map(([x, y], i, V) => '<div class="' + (fin && i === V.length - 1 ? "fin" : "") + '"><i style="--a:' + (x - 1) / H * 99 + "%;--w:" + (y - x + 1) / H * 100 + '%"></i>' + miles(y - x + 1) + "</div>").join("");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; const [x, y] = T[T.length - 1], m = mitad();
    if (b.dataset.h) { H = +b.dataset.h; T = [[1, H]]; fin = false; } else if (b.classList.contains("av-z")) { T = [[1, H]]; fin = false; } else if (b.dataset.r === "ese") fin = true; else if (b.dataset.r === "menor") T.push([x, m - 1]); else if (b.dataset.r === "mayor") T.push([m + 1, y]); else return; pinta(); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, ["hasta"]), el); } };
