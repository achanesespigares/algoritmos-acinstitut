// reparto.mjs · Reparte unas cajas entre dos coches, y luego mira todos los repartos posibles (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","cajas":[8,7,6,5,4]}
import { md, lee, marco, tira, PROY } from "./base.mjs";
const CSS = `
.re-c{ display:flex; gap:8px; flex-wrap:wrap; } .re-c button{ font:600 15px/1.2 var(--mono); min-width:54px; min-height:50px; border:2px solid var(--tinta); background:#fff; color:var(--tinta); cursor:pointer; padding:4px 8px; border-radius:0; } .re-c [aria-pressed=true]{ background:var(--acento); border-color:var(--acento); color:#fff; } .re-c small{ display:block; font:500 12px/1.2 var(--texto); }
.re-v{ display:grid; gap:10px; } .re-g{ display:grid; grid-template-columns:repeat(8,minmax(0,1fr)); gap:4px; } .re-g[hidden]{ display:none; } .re-g button{ font:600 14px/1 var(--mono); height:38px; padding:0; border:1.5px solid var(--fila); background:#fff; color:var(--tinta); cursor:pointer; border-radius:0; } .re-g .mejor{ background:var(--verdef); border-color:var(--verde); } .re-g [aria-pressed=true]{ outline:3px solid var(--tinta); outline-offset:1px; }
`;
function monta(C, el) {
  const P = C.cajas, T = P.reduce((a, b) => a + b, 0), N = 2 ** P.length, va = (k, i) => k >> (P.length - 1 - i) & 1, dif = k => Math.abs(T - 2 * P.reduce((s, p, i) => s + p * va(k, i), 0)), D = Array.from({ length: N }, (_, k) => dif(k)), B = Math.min(...D);
  const q = marco(el, C, CSS, '<div class="re-c" role="group" aria-label="Cajas"></div><div class="re-v"></div><p class="mv-narr" aria-live="polite"></p><div class="mv-fila"><button type="button" class="mv-b prim re-t">Probar los ' + N + "</button>" + PROY + '</div><div class="re-g" role="group" aria-label="Todos los repartos, con su diferencia" hidden></div>');
  let k = 0, todos = false;
  function pinta() {
    q(".re-c").innerHTML = P.map((p, i) => '<button type="button" data-i="' + i + '" aria-pressed="' + !!va(k, i) + '">' + p + " kg<small>coche " + (va(k, i) ? "A" : "B") + "</small></button>").join("");
    const A = P.filter((_, i) => va(k, i)), R = P.filter((_, i) => !va(k, i)), s = l => l.reduce((a, b) => a + b, 0), M = Math.max(s(A), s(R), T / 2); q(".re-v").innerHTML = tira("Coche A: " + s(A) + " kg", A, M) + tira("Coche B: " + s(R) + " kg", R, M, "yo");
    q(".mv-narr").innerHTML = md("Se llevan **" + D[k] + " kg**. " + (D[k] === B ? "Más igualado no se puede." : todos ? "Las mejores son " + D.filter(d => d === B).length + ": las verdes." : "¿Se puede mejor? Toca las cajas."));
    q(".re-t").disabled = todos; const g = q(".re-g"); g.hidden = !todos; if (todos) g.innerHTML = D.map((d, j) => '<button type="button" data-j="' + j + '" class="' + (d === B ? "mejor" : "") + '" aria-pressed="' + (j === k) + '" aria-label="Reparto ' + (j + 1) + ": se llevan " + d + ' kilos">' + d + "</button>").join("");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.i) k ^= 1 << (P.length - 1 - b.dataset.i); else if (b.dataset.j) k = +b.dataset.j; else if (b.classList.contains("re-t")) todos = true; else return; const f = b.dataset.i ? '[data-i="' + b.dataset.i + '"]' : b.dataset.j ? '[data-j="' + b.dataset.j + '"]' : null; pinta(); if (f) q(f).focus({ preventScroll: true }); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, ["cajas"]), el); } };
