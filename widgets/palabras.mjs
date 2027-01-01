// palabras.mjs · Cuántos cambios hay de una palabra a otra: la tabla y el camino (libro de Algoritmos · AC Institut)
// Hace la misma cuenta que programas/16/palabras.py, para poder escribir las palabras que quieras.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","a":"vaca","b":"barca"}
import { esc, md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.pl-e{ display:flex; flex-wrap:wrap; gap:10px 18px; } .pl-e label{ display:grid; gap:4px; font:600 13.5px/1.3 var(--titulo); } .pl-e input{ width:170px; max-width:100%; height:42px; padding:0 10px; border:2px solid var(--tinta); border-radius:0; background:#fff; color:var(--tinta); font:600 17px/1 var(--mono); color-scheme:light; }
.pl-t{ display:grid; grid-template-columns:repeat(calc(var(--n) + 2),minmax(0,40px)); gap:3px; } .pl-t b{ display:grid; place-items:center; height:34px; font:700 16px/1 var(--mono); color:var(--acento); } .pl-t button{ height:34px; min-width:0; padding:0; border:1.5px solid var(--fila); border-radius:0; background:#fff; color:var(--tinta); font:600 14.5px/1 var(--mono); cursor:pointer; } .pl-t .cam{ background:var(--verdef); border-color:var(--verde); } .pl-t .cam.x{ background:var(--rosa); border-color:var(--acento); } .pl-t .va{ background:var(--acento); border-color:var(--acento); color:#fff; } .pl-c{ font-size:15px; min-height:1.55em; }
@container (max-width:560px){ .pl-t{ gap:2px; } .pl-t button,.pl-t b{ height:30px; font-size:13.5px; } .pl-e input{ width:140px; } }
`;
export const tabla = (a, b) => { const T = [Array.from({ length: b.length + 1 }, (_, j) => j)]; for (let i = 1; i <= a.length; i++) { T[i] = [i]; for (let j = 1; j <= b.length; j++) T[i][j] = a[i - 1] === b[j - 1] ? T[i - 1][j - 1] : 1 + Math.min(T[i - 1][j], T[i][j - 1], T[i - 1][j - 1]); } return T; };
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="pl-e"><label>De esta palabra<input data-w="a" maxlength="10" autocapitalize="off" autocomplete="off" autocorrect="off" spellcheck="false"></label><label>A esta otra<input data-w="b" maxlength="10" autocapitalize="off" autocomplete="off" autocorrect="off" spellcheck="false"></label></div><p class="mv-narr" aria-live="polite"></p><div class="pl-t"></div><p class="pl-c"></p><div class="mv-fila">' + PROY + "</div>");
  const W = { a: C.a, b: C.b }; let t = null; el.querySelectorAll("[data-w]").forEach(i => i.value = W[i.dataset.w]);
  function pinta() {
    const a = [...W.a.toLowerCase()], b = [...W.b.toLowerCase()], T = tabla(a, b), cam = new Map(), L = []; let i = a.length, j = b.length; cam.set(i + "," + j, 0);
    while (i || j) { if (i && j && a[i - 1] === b[j - 1]) { i--; j--; cam.set(i + "," + j, 0); } else { const v = T[i][j] - 1; cam.set(i + "," + j, 1); if (i && j && T[i - 1][j - 1] === v) { L.unshift("cambia " + a[i - 1] + " por " + b[j - 1]); i--; j--; } else if (j && T[i][j - 1] === v) { L.unshift("mete una " + b[j - 1]); j--; } else { L.unshift("quita la " + a[i - 1]); i--; } cam.set(i + "," + j, 0); } }
    const n = T[a.length][b.length], x = l => l.length ? "«" + esc(l.join("")) + "»" : "nada"; let s;
    if (t && t[0] <= a.length && t[1] <= b.length) { const [f, c] = t, v = T[f][c]; s = "De " + x(a.slice(0, f)) + " a " + x(b.slice(0, c)) + ": " + v + (v === 1 ? " cambio. " : " cambios. ") + (!f && !c ? "No hay nada que hacer." : !f ? "Hay que meter todas las letras." : !c ? "Hay que quitar todas las letras." : a[f - 1] === b[c - 1] ? "Las dos acaban en " + esc(a[f - 1]) + ": esa letra sale gratis, y vale lo mismo que la casilla en diagonal." : "Acaban en letras distintas: **1 más la menor de las tres vecinas**, " + T[f - 1][c - 1] + ", " + T[f - 1][c] + " y " + T[f][c - 1] + "."); }
    else s = "Un cambio es meter una letra, quitarla o cambiarla por otra. Hacen falta **" + n + "**" + (n ? "." : ": son la misma palabra.") + " Toca una casilla para ver de dónde sale.";
    q(".mv-narr").innerHTML = md(s); q(".pl-c").textContent = L.length ? L.join(", ").replace(/^./, z => z.toUpperCase()) + "." : ""; const A = q(".pl-t"); A.style.setProperty("--n", b.length);
    A.innerHTML = "<b></b><b></b>" + b.map(z => "<b>" + esc(z) + "</b>").join("") + T.map((r, f) => "<b>" + (f ? esc(a[f - 1]) : "") + "</b>" + r.map((v, c) => { const k = f + "," + c; return '<button type="button" data-c="' + k + '" class="' + (t && t[0] === f && t[1] === c ? "va" : cam.has(k) ? "cam" + (cam.get(k) ? " x" : "") : "") + '">' + v + "</button>"; }).join("")).join("");
  }
  el.addEventListener("input", e => { const w = e.target.dataset.w; if (!w) return; W[w] = e.target.value.replace(/\s/g, ""); t = null; pinta(); });
  el.addEventListener("click", e => { const b = e.target.closest("[data-c]"); if (!b) return; const c = b.dataset.c.split(",").map(Number); t = t && t[0] === c[0] && t[1] === c[1] ? null : c; pinta(); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, ["a", "b"]), el); } };
