// elige.mjs · Ordenar eligiendo uno y repartiendo los demás a sus lados (libro de Algoritmos · AC Institut)
// Una comparación por cada uno que se mide con el elegido, como en programas/08/reparte.py.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","alturas":[5,2,7,1,6,3,4]}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.eg{ display:flex; align-items:flex-end; height:230px; border-bottom:2px solid var(--tinta); } .eg button{ flex:1 1 0; min-width:0; max-width:74px; height:100%; margin:0 2px; padding:0; border:0; background:none; cursor:pointer; display:flex; flex-direction:column; justify-content:flex-end; align-items:stretch; color:var(--tinta); } .eg button > span{ display:grid; place-items:start center; padding-top:7px; height:var(--h); background:#fff; border:2px solid var(--tinta); border-bottom:0; font:700 17px/1 var(--mono); } .eg button:not(.fijo):hover > span{ background:var(--rosa); } .eg .fijo{ cursor:default; } .eg .fijo > span{ background:var(--verdef); border-color:var(--verde); } .eg .yo > span{ background:var(--acento); border-color:var(--acento); color:#fff; } .eg .sep{ margin-left:14px; }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<p class="mv-narr" aria-live="polite"></p><div class="eg" role="group" aria-label="Personas en fila"></div><div class="mv-fila"><button type="button" class="mv-b prim eg-a">Que elija el azar</button><button type="button" class="mv-b eg-z">Empezar otra vez</button><button type="button" class="mv-b eg-o">Otra fila</button>' + PROY + '<span class="mv-cuenta"></span></div>');
  const N = C.alturas.length, mejor = n => n < 2 ? 0 : n - 1 + mejor((n - 1) >> 1) + mejor(n - 1 - ((n - 1) >> 1)); let K = C.alturas, G, c, yo, dice;      // G: los grupos, de izquierda a derecha; los de uno ya están en su sitio
  const empieza = () => { G = [[...K]]; c = 0; yo = null; dice = "Toca a alguien. Los más bajos irán a su izquierda, y los más altos, a su derecha."; };
  function pinta() {
    const fin = G.every(g => g.length < 2);
    q(".eg").innerHTML = G.map((g, i) => g.map((x, j) => { const f = g.length < 2; return '<button type="button" data-x="' + x + '"' + (f ? " disabled" : "") + ' class="' + (f ? "fijo" : "") + (x === yo ? " yo" : "") + (i && !j && (g.length > 1 || G[i - 1].length > 1) ? " sep" : "") + '" style="--h:' + (18 + x / N * 82) + '%" aria-label="Altura ' + x + (f ? ", ya en su sitio" : "") + '"><span>' + x + "</span></button>"; }).join("")).join("");
    q(".mv-narr").innerHTML = md(dice + (fin ? " **Ordenados, con " + c + " comparaciones.** Eligiendo siempre al de en medio son " + mejor(N) + "; siempre a uno de los extremos, " + N * (N - 1) / 2 + "." : "")); q(".mv-cuenta").textContent = c + (c === 1 ? " comparación" : " comparaciones"); q(".eg-z").disabled = !c; q(".eg-a").disabled = fin;
  }
  function elige(x) {
    const i = G.findIndex(g => g.includes(x)), g = G[i]; if (g.length < 2) return; const a = g.filter(y => y < x), b = g.filter(y => y > x); G.splice(i, 1, ...[a, [x], b].filter(l => l.length)); c += g.length - 1; yo = x;
    dice = "El " + x + " se compara con " + (g.length === 2 ? "el otro" : "los otros " + (g.length - 1)) + ". A su izquierda, " + (a.length || "nadie") + ". A su derecha, " + (b.length || "nadie") + ". Y **él ya está en su sitio**.";
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.x) elige(+b.dataset.x); else if (b.classList.contains("eg-z")) empieza(); else if (b.classList.contains("eg-o")) { K = [...K]; for (let i = N - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [K[i], K[j]] = [K[j], K[i]]; } empieza(); }
    else if (b.classList.contains("eg-a")) { let g; while ((g = G.find(l => l.length > 1))) elige(g[Math.floor(Math.random() * g.length)]); yo = null; dice = "El azar ha elegido por ti."; } else return; pinta(); });
  empieza(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["alturas"]), el); } };
