// cubo.mjs · El cubo de pintura de un programa de dibujo (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","dibujo":["#..","###"],"agujero":[2,5]}. «#» es una línea del dibujo. El agujero es una casilla de línea que se puede abrir.
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.qb-d{ display:grid; grid-template-columns:repeat(var(--n),1fr); gap:1px; max-width:calc(var(--n)*32px); background:var(--fila); border:1px solid var(--fila); } .qb-d i{ aspect-ratio:1; background:#fff; cursor:pointer; } .qb-d .l{ background:var(--tinta); cursor:default; } .qb-d .a{ background:#B5485F; } .qb-d .b{ background:#3E8F73; } .qb-d .c{ background:#E3B64C; } .qb-d .d{ background:#8FB7CC; }
.qb-p{ display:flex; gap:8px; align-items:center; font:600 13px var(--titulo); color:var(--banda); } .qb-p button{ width:42px; height:42px; border:2px solid var(--fila); border-radius:50%; cursor:pointer; } .qb-p button[aria-pressed=true]{ border-color:var(--tinta); box-shadow:0 0 0 2px #fff inset; }
`;
const COL = { a: ["rojo", "#B5485F"], b: ["verde", "#3E8F73"], c: ["amarillo", "#E3B64C"], d: ["azul", "#8FB7CC"] };
// Pinta desde una casilla todas las que están unidas a ella y tienen su mismo color. Devuelve cuántas
export function pinta(M, f, c, x) { const de = M[f][c]; if (de === "#" || de === x) return 0; const P = [[f, c]]; let n = 0; while (P.length) { const [a, b] = P.pop(); if (!M[a] || M[a][b] !== de) continue; M[a][b] = x; n++; P.push([a, b + 1], [a + 1, b], [a, b - 1], [a - 1, b]); } return n; }
// Cuántas zonas hay separadas por las líneas
export function zonas(D) { const M = D.map(f => [...f]); let n = 0; M.forEach((F, f) => F.forEach((x, c) => { if (M[f][c] === ".") { pinta(M, f, c, "z"); n++; } })); return n; }
function monta(C, el) {
  const N = C.dibujo[0].length, q = marco(el, C, CSS, '<div class="qb-p" role="group" aria-label="Color">' + Object.entries(COL).map(([k, [n, h]]) => '<button type="button" data-k="' + k + '" aria-label="' + n + '" style="background:' + h + '"></button>').join("") + '</div><p class="mv-narr" aria-live="polite"></p><div class="qb-d" role="img" aria-label="Un dibujo con varias zonas cerradas. Al tocar una, se pinta" style="--n:' + N + '"></div><div class="mv-fila"><button type="button" class="mv-b" data-h="agujero" aria-pressed="false">Abrir un agujero</button><button type="button" class="mv-b" data-h="nuevo">Borrar los colores</button>' + PROY + "</div>");
  let M, k = "a", roto = false, t; const [hf, hc] = C.agujero, nuevo = () => { M = C.dibujo.map(f => [...f]); if (roto) M[hf][hc] = "."; t = roto ? "Hay una casilla sin línea. Toca dentro y mira por dónde se escapa." : "Elige un color y toca una zona."; };
  function ve() { q(".mv-narr").innerHTML = md(t); el.querySelectorAll("[data-k]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.k === k))); q('[data-h="agujero"]').setAttribute("aria-pressed", String(roto)); q(".qb-d").innerHTML = M.map((F, f) => F.map((x, c) => '<i data-c="' + f + "," + c + '" class="' + (x === "#" ? "l" : x === "." ? "" : x) + '"></i>').join("")).join(""); }
  el.addEventListener("click", e => { const c = e.target.closest("[data-c]"), b = e.target.closest("button"); if (c) { const [f, g] = c.dataset.c.split(",").map(Number); if (M[f][g] === "#") return; const n = pinta(M, f, g, k); t = n ? "Ha pintado **" + n + (n === 1 ? " casilla**" : " casillas**") + (roto && M[hf][hc] === k ? ". **Se ha escapado por el agujero.**" : ", y se ha parado en las líneas.") : "Esa zona ya es de ese color."; } else if (!b) return; else if (b.dataset.k) { k = b.dataset.k; t = "Ahora pintas de " + COL[k][0] + "."; } else if (b.dataset.h === "agujero") { roto = !roto; nuevo(); } else if (b.dataset.h === "nuevo") nuevo(); else return; ve(); });
  nuevo(); ve();
}
export default { render({ model, el }) { monta(lee(model, ["dibujo", "agujero"]), el); } };
