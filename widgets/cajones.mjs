// cajones.mjs · Ordenar notas sin compararlas: cada una a su cajón (libro de Algoritmos · AC Institut)
// Los pasos son los de programas/09/cajones.py: 2n + 27. Directiva: {"titulo":"…","etiqueta":"…","idea":"…","cuantas":30}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.cj-m{ display:flex; flex-wrap:wrap; gap:4px; min-height:64px; align-content:start; } .cj-m span{ display:grid; place-items:center; width:28px; height:28px; border:1.5px solid var(--tinta); font:600 14px/1 var(--mono); background:#fff; } .cj-m .toca{ background:var(--acento); border-color:var(--acento); color:#fff; } .cj-m .ya{ background:var(--verdef); border-color:var(--verde); }
.cj-c{ display:grid; grid-template-columns:repeat(11,minmax(0,1fr)); gap:3px; } .cj-c > div{ display:flex; flex-direction:column; border:2px solid var(--tinta); border-top:0; height:170px; justify-content:flex-end; gap:2px; padding:2px; } .cj-c i{ height:15px; background:var(--acento); display:block; flex:0 1 15px; } .cj-c > b{ text-align:center; font:600 14px/1.6 var(--mono); } .cj-c > div.va{ border-color:var(--acento); background:var(--rosa); } .cj-h{ margin:0; font:600 13px/1.3 var(--titulo); color:var(--banda); }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><button type="button" class="mv-b prim cj-1">Echar una</button><button type="button" class="mv-b cj-t">Echarlas todas</button><button type="button" class="mv-b cj-v">Vaciar los cajones</button><button type="button" class="mv-b cj-o">Otras notas</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><p class="cj-h"></p><div class="cj-m"></div><div class="cj-c" role="img"></div>');
  const N = C.cuantas; let L, k, K, S, va;
  const empieza = () => { L = Array.from({ length: N }, () => Math.min(10, Math.max(0, Math.round(6 + (Math.random() + Math.random() + Math.random() - 1.5) * 4.6)))); k = 0; K = new Array(11).fill(0); S = null; va = null; };
  function pinta() {
    const fin = k === N; q(".cj-1").disabled = q(".cj-t").disabled = fin; q(".cj-v").disabled = !fin || !!S;
    q(".cj-h").textContent = S ? "Ordenadas" : "Por echar"; q(".cj-m").innerHTML = S ? S.map(x => '<span class="ya">' + x + "</span>").join("") : L.slice(k).map((x, i) => "<span" + (i ? "" : ' class="toca"') + ">" + x + "</span>").join("");
    const Q = S ? new Array(11).fill(0) : K; q(".cj-c").innerHTML = Q.map((n, i) => '<div class="' + (i === va ? "va" : "") + '">' + "<i></i>".repeat(n) + "</div>").join("") + Q.map((_, i) => "<b>" + i + "</b>").join(""); q(".cj-c").setAttribute("aria-label", "Cuántas notas hay en cada cajón, del 0 al 10: " + Q.join(", "));
    q(".mv-narr").innerHTML = md(S ? "**" + N + " notas ordenadas, y ninguna se ha comparado con otra.** Son " + (2 * N + 27) + " pasos." : fin ? "Ya están todas. Ahora se vacían los cajones, del 0 al 10." : !k ? N + " notas, del 0 al 10. La primera es un " + L[0] + ". ¿Con quién hay que compararla? **Con nadie**: va al cajón " + L[0] + "." : "El " + L[k - 1] + ", a su cajón. " + (N - k === 1 ? "Queda 1." : "Quedan " + (N - k) + "."));
  }
  const echa = () => { va = L[k]; K[va]++; k++; };
  q(".cj-1").addEventListener("click", () => { echa(); pinta(); }); q(".cj-t").addEventListener("click", () => { while (k < N) echa(); va = null; pinta(); }); q(".cj-v").addEventListener("click", () => { S = K.flatMap((n, i) => new Array(n).fill(i)); va = null; pinta(); }); q(".cj-o").addEventListener("click", () => { empieza(); pinta(); }); empieza(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["cuantas"]), el); } };
