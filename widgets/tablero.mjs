// tablero.mjs · Cubre con fichas de dominó un tablero al que le faltan dos esquinas (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","lados":[4,6,8],"intentos":{"4":34}}
import { md, lee, marco, miles, PROY } from "./base.mjs";
const CSS = `
.tb-g{ display:grid; grid-template-columns:repeat(var(--n),minmax(0,1fr)); width:min(100%,440px); border:2px solid var(--tinta); } .tb-g button,.tb-g i{ aspect-ratio:1; padding:0; margin:0; border:1px solid var(--fila); border-radius:0; background:#fff; position:relative; cursor:pointer; min-width:0; } .tb-g i{ background:repeating-linear-gradient(135deg,#fff 0 5px,var(--filete) 5px 7px); cursor:default; } .tb-g .osc{ background:#B9ABA6; } .tb-g .elige{ outline:3px solid var(--acento); outline-offset:-3px; z-index:1; }
.tb-g .pz::after{ content:""; position:absolute; inset:14%; background:var(--acento); } .tb-g .der::after{ right:-2px; } .tb-g .izq::after{ left:-2px; } .tb-g .aba::after{ bottom:-2px; } .tb-g .arr::after{ top:-2px; }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><div class="mv-tabs mv-fila" role="group" aria-label="Tamaño">' + C.lados.map(n => '<button type="button" class="mv-b" data-l="' + n + '">' + n + " × " + n + "</button>").join("") + '</div><button type="button" class="mv-b tb-c" aria-pressed="false">Pintar</button><button type="button" class="mv-b tb-z">Vaciar</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="tb-g"></div>');
  let n = C.lados[0], P = {}, x = null, color = false; const falta = k => k === 0 || k === n * n - 1, junto = (a, b) => Math.abs(a - b) === n || (Math.abs(a - b) === 1 && Math.floor(a / n) === Math.floor(b / n)), osc = k => (Math.floor(k / n) + k % n) % 2 === 1;
  function pinta() {
    const libres = Array.from({ length: n * n }, (_, k) => k).filter(k => !falta(k) && !(k in P)), f = Object.keys(P).length / 2, o = libres.filter(osc).length, c = libres.length - o, traba = libres.length && !libres.some(a => libres.some(b => junto(a, b)));
    el.querySelectorAll("[data-l]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.l === n))); q(".tb-c").setAttribute("aria-pressed", String(color)); q(".tb-z").disabled = !f;
    q(".mv-narr").innerHTML = md((f ? "Llevas " + f + (f === 1 ? " ficha" : " fichas") + ". " : "Toca dos casillas vecinas para poner una ficha. ") + "Quedan " + libres.length + " casillas" + (color ? ": **" + c + " claras y " + o + " oscuras**." : ".") + (traba ? " Ya no cabe ninguna más. Toca una ficha para quitarla." : ""));
    const g = q(".tb-g"); g.style.setProperty("--n", n);
    g.innerHTML = Array.from({ length: n * n }, (_, k) => falta(k) ? "<i></i>" : '<button type="button" data-k="' + k + '" class="' + [color && osc(k) ? "osc" : "", k === x ? "elige" : "", k in P ? "pz " + (P[k] === k + 1 ? "der" : P[k] === k - 1 ? "izq" : P[k] === k + n ? "aba" : "arr") : ""].join(" ").trim() + '" aria-label="Fila ' + (Math.floor(k / n) + 1) + ", columna " + (k % n + 1) + (k in P ? ", con ficha" : "") + '"></button>').join("");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.l) { n = +b.dataset.l; P = {}; x = null; } else if (b.classList.contains("tb-c")) color = !color; else if (b.classList.contains("tb-z")) { P = {}; x = null; }
    else if (b.dataset.k) { const k = +b.dataset.k; if (k in P) { delete P[P[k]]; delete P[k]; x = null; } else if (x !== null && x !== k && junto(x, k)) { P[x] = k; P[k] = x; x = null; } else x = x === k ? null : k; } else return;
    pinta(); if (b.dataset.k) q('[data-k="' + b.dataset.k + '"]').focus({ preventScroll: true }); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, ["lados"]), el); } };
