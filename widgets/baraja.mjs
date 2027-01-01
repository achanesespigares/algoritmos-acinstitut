// baraja.mjs · Dos maneras de barajar tres cartas. Una parece buena, y no lo es (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…"}
import { md, lee, marco, miles, PROY } from "./base.mjs";
const CSS = `
.bj-c{ display:flex; gap:8px; } .bj-c span{ display:grid; place-items:center; width:46px; height:62px; border:2px solid var(--tinta); border-radius:6px; background:#fff; font:700 20px/1 var(--mono); } .bj-g{ display:grid; gap:5px; } .bj-g p{ display:grid; grid-template-columns:44px 1fr 58px; gap:8px; align-items:center; font:600 14px/1 var(--mono); } .bj-g p > span{ position:relative; height:20px; background:var(--fondo); } .bj-g i{ position:absolute; inset:0 auto 0 0; background:var(--verde); } .bj-g .mas i{ background:var(--acento); } .bj-g .menos i{ background:#D9A93A; } .bj-g u{ position:absolute; top:-3px; bottom:-3px; left:50%; width:2px; background:var(--tinta); } .bj-g b{ text-align:right; }
`;
export const ORDENES = ["ABC", "ACB", "BAC", "BCA", "CAB", "CBA"];
// La mala: cada hueco se cambia con uno cualquiera. La buena: solo con los que aún no tienen sitio
export function baraja(buena, az) { const M = ["A", "B", "C"]; for (let i = 0; i < 3; i++) { const j = buena ? i + Math.floor(az() * (3 - i)) : Math.floor(az() * 3); [M[i], M[j]] = [M[j], M[i]]; } return M.join(""); }
// Todos los sorteos posibles, uno a uno
export function todos(buena) { const R = Object.fromEntries(ORDENES.map(o => [o, 0])), va = (M, i) => { if (i === 3) { R[M.join("")]++; return; } for (let j = buena ? i : 0; j < 3; j++) { const N = M.slice(); [N[i], N[j]] = [N[j], N[i]]; va(N, i + 1); } }; va(["A", "B", "C"], 0); return R; }
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-tabs mv-fila" role="group" aria-label="Cómo se baraja"><button type="button" class="mv-b" data-m="0">Con cualquiera</button><button type="button" class="mv-b" data-m="1">Con las que quedan</button></div><div class="mv-fila"><button type="button" class="mv-b prim" data-v="1">Barajar</button><button type="button" class="mv-b" data-v="10000">Diez mil veces</button><button type="button" class="mv-b" data-h="nuevo">Empezar otra vez</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="bj-c" aria-hidden="true"></div><div class="bj-g"></div>');
  let m = 0, R, M, t; const ini = () => { R = Object.fromEntries(ORDENES.map(o => [o, 0])); M = "ABC"; t = m ? "La A se cambia con una cualquiera. La siguiente, solo con las que quedan." : "Cada hueco se cambia con uno cualquiera de los tres. Parece justo."; };
  function pinta() { const s = Object.values(R).reduce((a, b) => a + b, 0), E = todos(!!m), T = Object.values(E).reduce((a, b) => a + b, 0); q(".bj-c").innerHTML = [...M].map(x => "<span>" + x + "</span>").join("");
    q(".bj-g").innerHTML = ORDENES.map(o => { const p = s ? R[o] / s : 0, c = s < 5000 || m ? "" : E[o] / T > 1 / 6 ? "mas" : "menos"; return '<p class="' + c + '"><span style="background:none;height:auto">' + o + '</span><span><i style="width:' + Math.min(100, 300 * p) + '%"></i><u></u></span><b>' + miles(R[o]) + "</b></p>"; }).join(""); el.querySelectorAll("[data-m]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.m === m))); q(".mv-narr").innerHTML = md(t); }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; const d = b.dataset;
    if (d.m) { m = +d.m; ini(); } else if (d.h === "nuevo") ini(); else if (d.v) { for (let k = 0; k < +d.v; k++) { M = baraja(!!m, Math.random); R[M]++; } const s = Object.values(R).reduce((a, x) => a + x, 0); t = s < 5000 ? "Ha salido " + M + ". La raya es lo que tocaría si los seis órdenes salieran igual." : m ? "**Iguales**, quitando el azar. Las seis barras llegan a la raya." : "**Tres salen de más, y tres de menos.** Y por mucho que sigas, no se arregla."; } else return; pinta(); });
  ini(); pinta();
}
export default { render({ model, el }) { monta(lee(model, []), el); } };
