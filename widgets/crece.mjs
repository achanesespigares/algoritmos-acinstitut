// crece.mjs · Doblas los datos y se ve cuánto crecen los pasos de cada programa (libro de Algoritmos · AC Institut)
// Las fórmulas son las de herramientas/datos1.py, que las compara con los pasos contados de verdad.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","inicio":10,"programas":[{"cual":"mitades","nombre":"Buscar por mitades"}]}
import { esc, md, lee, marco, miles, tarda, PROY } from "./base.mjs";
const LOG2 = Math.log10(2), F = { mitades: n => 5 * (Math.floor(Math.log2(n)) + 1) + 4, apuntar: n => 3 * n + 3, parejas: n => n * n + n + 2, grupos: n => n < 45 ? 2 ** (n + 1) + 3 : Infinity };
const CSS = `
.cr-n{ font:700 21px/1.2 var(--titulo); } .cr-l{ display:grid; gap:0; } .cr-l > div{ display:grid; grid-template-columns:minmax(0,1.5fr) minmax(0,1.5fr) 92px minmax(0,1.2fr); gap:4px 14px; align-items:baseline; padding:11px 0; border-top:1px solid var(--fila); } .cr-l h6{ margin:0; font:600 15px/1.35 var(--titulo); color:var(--tinta); } .cr-l span{ font:500 14.5px/1.4 var(--mono); overflow-wrap:anywhere; } .cr-l b{ justify-self:start; font:700 14px/1 var(--titulo); padding:5px 8px; background:var(--verdef); color:var(--verde); border-radius:4px; white-space:nowrap; } .cr-l .mal{ background:var(--rosa); color:var(--acento); } .cr-l b:empty{ display:none; } .cr-l small{ font:400 14px/1.4 var(--texto); color:var(--sub); grid-column:4; }
@container (max-width:640px){ .cr-l > div{ grid-template-columns:minmax(0,1fr) auto; } .cr-l h6{ grid-column:1/-1; } .cr-l small{ grid-column:1/-1; } }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<p class="cr-n"></p><div class="mv-fila"><button type="button" class="mv-b prim cr-d">Doblar los datos</button><button type="button" class="mv-b cr-z">Empezar</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="cr-l"></div>');
  let n = C.inicio, v = 0;
  const pone = (k, n) => { const p = F[k](n); return p < 1e15 ? miles(p) + " pasos" : "un número de " + miles(Math.floor((n + 1) * LOG2) + 1) + " cifras"; };
  const por = (k, a, b) => { const x = F[k](a), y = F[k](b); if (k === "mitades") return "+" + (y - x); if (!isFinite(y)) return "fuera"; const r = y / x; return "×" + (r < 10 ? String(Math.round(r * 10) / 10).replace(".", ",") : miles(Math.round(r))); };
  function pinta() {
    q(".cr-n").textContent = "Con " + miles(n) + " datos"; q(".cr-d").disabled = v >= 17; q(".cr-z").disabled = !v;
    q(".mv-narr").innerHTML = md(!v ? "Dobla los datos varias veces. Mira la etiqueta de cada programa: dice **cuánto han crecido los pasos**." : v < 4 ? "El doble de datos. Cada programa crece **a su manera**, y siempre igual." : "Llevas " + v + " veces doblando. Las etiquetas casi no cambian: eso es lo que define a cada programa.");
    q(".cr-l").innerHTML = C.programas.map(({ cual: k, nombre }) => { const e = v ? por(k, n / 2, n) : ""; return "<div><h6>" + esc(nombre) + "</h6><span>" + pone(k, n) + '</span><b class="' + (k === "parejas" || k === "grupos" ? "mal" : "") + '">' + e + "</b><small>" + tarda(F[k](n)) + "</small></div>"; }).join("");
  }
  q(".cr-d").addEventListener("click", () => { n *= 2; v++; pinta(); }); q(".cr-z").addEventListener("click", () => { n = C.inicio; v = 0; pinta(); }); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["inicio", "programas"]), el); } };
