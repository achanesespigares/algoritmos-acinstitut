// mochila.mjs · La tabla de la mochila, casilla a casilla, y el camino de vuelta para saber qué se lleva (libro de Algoritmos · AC Institut)
// La tabla sale de ejecutar programas/16/mochila.py.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/16/mochila.json"}
import { esc, md, lee, trae, carga, marco, PROY } from "./base.mjs";
const CSS = `
.mo-t{ display:grid; grid-template-columns:128px repeat(var(--n),minmax(0,1fr)); gap:3px; align-items:center; } .mo-t > b{ font:600 13.5px/1.2 var(--titulo); } .mo-t > b.k{ text-align:center; font:600 13px/1.6 var(--mono); color:var(--banda); } .mo-t b small{ display:block; font:500 12.5px/1.25 var(--texto); color:var(--sub); } .mo-t button{ height:38px; min-width:0; padding:0; border:1.5px solid var(--tinta); border-radius:0; background:#fff; color:var(--tinta); font:600 14px/1 var(--mono); cursor:pointer; } .mo-t button:disabled{ border-color:var(--fila); background:var(--fondo); cursor:default; } .mo-t .va{ background:var(--acento); border-color:var(--acento); color:#fff; } .mo-t .de{ background:var(--rosa); border-color:var(--acento); } .mo-t .ok{ background:var(--verde); border-color:var(--verde); color:#fff; }
@container (max-width:600px){ .mo-t{ grid-template-columns:repeat(var(--n),minmax(0,1fr)); gap:2px; } .mo-t > b.h{ grid-column:1/-1; margin-top:6px; } .mo-t > b.h small{ display:inline; } .mo-t > b.e{ display:none; } .mo-t button{ height:34px; font-size:12.5px; border-width:1px; } .mo-t > b.k{ font-size:12px; } }
`;
function monta(C, D, el) {
  const T = D.tabla, K = D.cabe + 1, X = D.cosas, N = X.length * K, q = marco(el, C, CSS, '<p class="mv-narr" aria-live="polite"></p><div class="mo-t" style="--n:' + K + '"></div><div class="mv-fila"><button type="button" class="mv-b prim" data-m="1">Casilla ▶</button><button type="button" class="mv-b" data-m="f">Fila entera ▶</button><button type="button" class="mv-b prim" data-m="v">¿Qué me llevo?</button><button type="button" class="mv-b" data-m="0">Vaciar</button>' + PROY + "</div>");
  let h = 0, t = null, v = false;                       // h: casillas rellenas. t: la que se explica [fila, kilos]
  const camino = () => { const L = []; let k = K - 1; for (let f = X.length; f >= 1; f--) { const si = T[f][k] !== T[f - 1][k]; L.push([f, k, si]); if (si) k -= X[f - 1][1]; } return L; };
  function nota() {
    if (v) { const L = camino().filter(x => x[2]).map(x => X[x[0] - 1]); return "Desde la última casilla hacia arriba. Si el número **cambia** de una fila a la de encima, esa cosa va dentro. Te llevas " + L.map(x => x[0]).reverse().join(" y ") + ": " + L.reduce((s, x) => s + x[1], 0) + " kg y **" + T[X.length][K - 1] + " €**."; }
    if (!t) return "Cada casilla contesta a una pregunta: **lo más que puedo llevar, usando solo las cosas de esta fila y las de arriba, si caben estos kilos.** Sin ninguna cosa, 0 €.";
    const [f, k] = t, [n, p, e] = X[f - 1], a = T[f - 1][k]; return (k === 1 ? "Cabe 1 kg. " : "Caben " + k + " kg. ") + (p > k ? "«" + n + "» pesa " + p + ": no cabe. Se queda el **" + a + "** de arriba." : "Sin «" + n + "», " + a + ". Si entra, quedan " + (k - p) + " kg, que daban " + T[f - 1][k - p] + ": " + T[f - 1][k - p] + " + " + e + " = " + (T[f - 1][k - p] + e) + ". **Gana " + T[f][k] + ".**");
  }
  function pinta() {
    const de = new Set(), ok = new Set(); if (t && !v) { const [f, k] = t, p = X[f - 1][1]; de.add((f - 1) + "," + k); if (p <= k) de.add((f - 1) + "," + (k - p)); } if (v) camino().forEach(([f, k, si]) => { if (si) ok.add(f + "," + k); else de.add(f + "," + k); });
    q(".mv-narr").innerHTML = md(nota());
    q(".mo-t").innerHTML = '<b class="e">Kilos que caben</b>' + Array.from({ length: K }, (_, k) => '<b class="k">' + k + "</b>").join("") + T.map((r, f) => '<b class="h">' + (f ? esc(X[f - 1][0]) + " <small>" + X[f - 1][1] + " kg, " + X[f - 1][2] + " €</small>" : "nada") + "</b>" + r.map((x, k) => { const hay = !f || (f - 1) * K + k < h, c = f + "," + k; return '<button type="button" data-c="' + c + '"' + (hay && f ? "" : " disabled") + ' class="' + (ok.has(c) ? "ok" : t && !v && t[0] === f && t[1] === k ? "va" : de.has(c) ? "de" : "") + '" aria-label="' + (f ? esc(X[f - 1][0]) : "nada") + ", " + k + " kilos: " + (hay ? x + " euros" : "vacía") + '">' + (hay ? x : "") + "</button>"; }).join("")).join("");
    el.querySelectorAll("[data-m]").forEach(b => { const m = b.dataset.m; b.disabled = m === "v" ? h < N : m === "0" ? !h : h >= N; });
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; const m = b.dataset.m; if (b.dataset.c) { t = b.dataset.c.split(",").map(Number); v = false; } else if (m === "1") { t = [Math.floor(h / K) + 1, h % K]; h++; v = false; } else if (m === "f") { h = Math.min(N, (Math.floor(h / K) + 1) * K); t = [h / K, K - 1]; v = false; } else if (m === "v") { v = true; } else if (m === "0") { h = 0; t = null; v = false; } else return; pinta(); });
  pinta();
}
export default { render({ model, el }) { const C = lee(model, ["archivo"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
