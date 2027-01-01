// excava.mjs · Fabricar un laberinto yendo hasta el fondo, al azar (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","filas":7,"columnas":10}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.ex-d{ display:grid; grid-template-columns:repeat(var(--n),1fr); max-width:calc(var(--n)*44px); border:3px solid var(--tinta); background:var(--tinta); } .ex-d i{ aspect-ratio:1; background:#fff; border-right:3px solid var(--tinta); border-bottom:3px solid var(--tinta); } .ex-d .sin{ background:var(--fila); } .ex-d .hilo{ background:var(--rosa); } .ex-d .aqui{ background:var(--acento); } .ex-d .d{ border-right-color:transparent; } .ex-d .u{ border-right-color:var(--rosa); } .ex-d .b{ border-bottom-color:transparent; } .ex-d .uc{ border-right:0; } .ex-d .uf{ border-bottom:0; }
.ex-d .d{ border-right-width:0; } .ex-d .b{ border-bottom-width:0; } .ex-n{ font:600 15px/1.4 var(--titulo); }
`;
// Todos los movimientos: entrar en una sala nueva tirando un tabique, o volver atrás
export function excava(F, C, s) { let x = s % 2147483646 + 1; const az = n => (x = x * 48271 % 2147483647) % n, P = [0], V = new Set([0]), R = [{ va: 0 }]; while (P.length) { const i = P[P.length - 1], f = Math.floor(i / C), c = i % C, O = [[f, c + 1], [f + 1, c], [f, c - 1], [f - 1, c]].filter(([a, b]) => a >= 0 && b >= 0 && a < F && b < C && !V.has(a * C + b)).map(([a, b]) => a * C + b); if (O.length) { const j = O[az(O.length)]; V.add(j); P.push(j); R.push({ va: j, de: i }); } else { P.pop(); if (P.length) R.push({ va: P[P.length - 1], atras: true }); } } return R; }
function monta(C, el) {
  const F = C.filas, N = C.columnas, T = F * N, q = marco(el, C, CSS, '<div class="mv-fila"><button type="button" class="mv-b prim" data-h="paso">Paso ▶</button><button type="button" class="mv-b" data-h="diez">Diez pasos</button><button type="button" class="mv-b" data-h="fin">Hasta el final</button><button type="button" class="mv-b" data-h="otro">Otro laberinto</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="ex-d" role="img" aria-label="Un laberinto que se va excavando" style="--n:' + N + '"></div><p class="ex-n"></p>');
  let s = 20, R, k; const nuevo = () => { R = excava(F, N, s); k = 0; };
  function pinta() {
    const A = new Set(), V = new Set(), P = []; let p; for (let j = 0; j <= k; j++) { p = R[j]; if (p.atras) P.pop(); else { P.push(p.va); V.add(p.va); if (p.de !== undefined) A.add(Math.min(p.de, p.va) + "-" + Math.max(p.de, p.va)); } } const fin = k === R.length - 1, H = new Set(fin ? [] : P);
    ["paso", "diez", "fin"].forEach(h => { q('[data-h="' + h + '"]').disabled = fin; });
    q(".mv-narr").innerHTML = md(fin ? "**Terminado.** Se puede ir de cualquier sala a cualquier otra, y siempre por **un solo camino**." : !k ? T + " salas cerradas. Empieza en la de arriba a la izquierda." : p.atras ? "Alrededor ya está todo excavado. **Un paso atrás.**" : "Tira un tabique al azar y entra en una sala nueva.");
    q(".ex-d").innerHTML = Array.from({ length: T }, (_, i) => '<i class="' + [i === p.va && !fin ? "aqui" : H.has(i) ? "hilo" : V.has(i) ? "" : "sin", A.has(i + "-" + (i + 1)) ? "d" : "", A.has(i + "-" + (i + N)) ? "b" : "", i % N === N - 1 ? "uc" : "", i >= T - N ? "uf" : ""].join(" ") + '"></i>').join(""); q(".ex-n").textContent = "Salas: " + V.size + " de " + T + " · Tabiques tirados: " + A.size;
  }
  el.addEventListener("click", e => { const b = e.target.closest("[data-h]"); if (!b || b.disabled) return; const h = b.dataset.h; if (h === "otro") { s += 7; nuevo(); } else k = Math.min(R.length - 1, k + { paso: 1, diez: 10, fin: 1e9 }[h]); pinta(); });
  nuevo(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["filas", "columnas"]), el); } };
