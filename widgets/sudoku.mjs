// sudoku.mjs · Un sudoku con lápiz y goma: cada número que escribe y cada uno que borra el programa (libro de Algoritmos · AC Institut)
// Los pasos se graban al ejecutar programas/12/sudoku.py.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/12/sudoku.json"}
import { md, lee, trae, carga, marco, PROY } from "./base.mjs";
const CSS = `
.su-t{ display:grid; grid-template-columns:repeat(9,minmax(0,1fr)); width:min(100%,396px); border:3px solid var(--tinta); } .su-t span{ aspect-ratio:1; min-width:0; display:grid; place-items:center; border-right:1px solid var(--fila); border-bottom:1px solid var(--fila); font:600 clamp(15px,4.6cqw,20px)/1 var(--mono); background:#fff; } .su-t span:nth-child(9n){ border-right:0; } .su-t span:nth-child(n+73){ border-bottom:0; } .su-t .d{ border-right:2px solid var(--tinta); } .su-t .b{ border-bottom:2px solid var(--tinta); } .su-t .fijo{ background:var(--fondo); } .su-t .lapiz{ color:var(--acento); } .su-t .va{ background:var(--acento); color:#fff; } .su-t .goma{ background:repeating-linear-gradient(135deg,#fff 0 5px,var(--rosa) 5px 10px); } .su-t.fin .lapiz{ color:var(--verde); }
`;
function monta(C, D, el) {
  const P = D.pasos, N = P.length, G = D.tablero.flat(), q = marco(el, C, CSS, '<p class="mv-narr" aria-live="polite"></p><div class="su-t" role="img" aria-label="El sudoku"></div><div class="mv-fila"><button type="button" class="mv-b prim" data-m="1">Paso ▶</button><button type="button" class="mv-b" data-m="10">10 pasos</button><button type="button" class="mv-b" data-m="g">Hasta borrar</button><button type="button" class="mv-b" data-m="999">Hasta el final</button><button type="button" class="mv-b" data-m="0">Empezar otra vez</button>' + PROY + '</div><p class="mv-cuenta"></p>');
  let k = 0;
  function pinta() {
    const T = [...G], antes = []; for (let i = 0; i < k; i++) { antes[P[i][0]] = T[P[i][0]]; T[P[i][0]] = P[i][1]; } const u = k ? P[k - 1] : null, e = P.slice(0, k).filter(p => p[1]).length, b = k - e, fin = k === N;
    q(".su-t").classList.toggle("fin", fin); q(".su-t").innerHTML = T.map((x, i) => '<span class="' + (G[i] ? "fijo" : "lapiz") + (i % 9 === 2 || i % 9 === 5 ? " d" : "") + (Math.floor(i / 9) === 2 || Math.floor(i / 9) === 5 ? " b" : "") + (u && !fin && i === u[0] ? u[1] ? " va" : " goma" : "") + '">' + (x || "") + "</span>").join("");
    const s = u && "fila " + (Math.floor(u[0] / 9) + 1) + ", columna " + (u[0] % 9 + 1);
    q(".mv-narr").innerHTML = md(!k ? "Hay " + G.filter(x => x).length + " números y " + G.filter(x => !x).length + " huecos. El programa va hueco a hueco y escribe **el primer número que cabe**." : fin ? "**Resuelto.** Ha escrito " + e + " números y ha borrado " + b + "." : u[1] ? "Escribe un **" + u[1] + "** (" + s + "). Es el primero que cabe." : "Más adelante hay un hueco en el que no cabe nada. **Borra** el " + antes[u[0]] + " (" + s + ") y prueba con el siguiente.");
    q(".mv-cuenta").textContent = e + (e === 1 ? " escrito · " : " escritos · ") + b + (b === 1 ? " borrado" : " borrados"); el.querySelectorAll("[data-m]").forEach(x => x.disabled = x.dataset.m === "0" ? !k : fin);
  }
  el.addEventListener("click", e => { const b = e.target.closest("[data-m]"); if (!b) return; const m = b.dataset.m; if (m === "0") k = 0; else if (m === "g") { do k++; while (k < N && P[k - 1][1]); } else k = Math.min(N, k + +m); pinta(); });
  pinta();
}
export default { render({ model, el }) { const C = lee(model, ["archivo"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
