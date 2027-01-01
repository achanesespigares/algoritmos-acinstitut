// testigos.mjs · ¿Es primo? Cada número más pequeño es un testigo, y puede delatarlo (libro de Algoritmos · AC Institut)
// La cuenta es la de programas/27/primo.py.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","numeros":[91,97,561]}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.tg-g{ display:grid; grid-template-columns:repeat(auto-fill,minmax(var(--w),1fr)); gap:2px; } .tg-g button{ aspect-ratio:1; min-width:0; padding:0; border:1px solid var(--fila); background:#fff; font:500 11px/1 var(--mono); color:var(--banda); cursor:pointer; overflow:hidden; } .tg-g .si{ background:var(--acento); border-color:var(--acento); color:#fff; } .tg-g .no{ background:var(--verdef); border-color:var(--verde); color:var(--verde); } .tg-n{ font:600 15px/1.4 var(--titulo); }
`;
export const potencia = (a, e, n) => { let r = 1n, b = BigInt(a) % BigInt(n), k = BigInt(e); const m = BigInt(n); while (k) { if (k & 1n) r = r * b % m; b = b * b % m; k >>= 1n; } return Number(r); };
// ¿El testigo delata que n no es primo?
export function delata(a, n) { let r = n - 1, v = 0; while (r % 2 === 0) { r /= 2; v++; } let x = potencia(a, r, n); if (x === 1 || x === n - 1) return false; for (let k = 1; k < v; k++) { x = x * x % n; if (x === n - 1) return false; } return true; }
export const cuantos = n => { let k = 0; for (let a = 2; a <= n - 2; a++) if (delata(a, n)) k++; return k; };
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-tabs mv-fila" role="group" aria-label="Qué número">' + C.numeros.map((x, i) => '<button type="button" class="mv-b" data-f="' + i + '">¿' + x + "?</button>").join("") + '</div><div class="mv-fila"><button type="button" class="mv-b prim" data-h="uno">Un testigo al azar</button><button type="button" class="mv-b" data-h="todos">Todos</button><button type="button" class="mv-b" data-h="nuevo">Empezar otra vez</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><p class="tg-n"></p><div class="tg-g" role="group" aria-label="Los testigos"></div>');
  let f = 0, V, t; const ini = () => { V = {}; t = "¿Es primo el **" + C.numeros[f] + "**? Pregunta a un testigo."; }, ve = a => { V[a] = delata(a, C.numeros[f]); return V[a]; };
  function pinta() { const n = C.numeros[f], S = Object.values(V), m = S.filter(Boolean).length, c = S.length - m; q(".tg-g").style.setProperty("--w", n > 200 ? "11px" : "30px"); q(".tg-g").innerHTML = Array.from({ length: n - 3 }, (_, i) => i + 2).map(a => '<button type="button" data-a="' + a + '" class="' + (a in V ? V[a] ? "si" : "no" : "") + '" aria-label="Testigo ' + a + (a in V ? V[a] ? ", lo delata" : ", calla" : "") + '">' + (n > 200 ? "" : a) + "</button>").join("");
    q(".tg-n").textContent = "Lo delatan: " + m + " · Callan: " + c; el.querySelectorAll("[data-f]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.f === f))); q(".mv-narr").innerHTML = md(t); }
  const pregunta = a => { const n = C.numeros[f]; t = ve(a) ? "El " + a + " **lo delata**. El " + n + " no es primo, y no hay ninguna duda." : Object.values(V).some(Boolean) ? "El " + a + " calla, pero otro ya lo ha delatado: no es primo." : "El " + a + " calla. Puede que " + n + " sea primo, o puede que este no se haya dado cuenta."; };
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; const d = b.dataset, n = C.numeros[f];
    if (d.f) { f = +d.f; ini(); } else if (d.h === "nuevo") ini(); else if (d.h === "uno") pregunta(2 + Math.floor(Math.random() * (n - 3))); else if (d.a) pregunta(+d.a);
    else if (d.h === "todos") { for (let a = 2; a <= n - 2; a++) ve(a); const m = cuantos(n); t = m ? "De " + (n - 3) + " testigos, lo delatan **" + m + "**, y callan " + (n - 3 - m) + ". No es primo." : "Han hablado los " + (n - 3) + ", y **ninguno lo delata**. Es primo."; } else return; pinta(); });
  ini(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["numeros"]), el); } };
