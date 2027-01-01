// empates.mjs · Ordenar por nota una lista que ya iba por nombre: con «<=» los empates conservan el orden, con «<» no (libro de Algoritmos · AC Institut)
// Mezcla aquí, como programas/07/mezcla.py. Directiva: {"titulo":"…","etiqueta":"…","idea":"…","clase":[["Ana",7],["Biel",5]]}
import { esc, md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.em-g{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:14px; } .em-g ol{ list-style:none; margin:0; padding:0; } .em-g li{ display:flex; justify-content:space-between; gap:8px; margin:0; padding:7px 12px; border-top:1px solid var(--fila); font:500 15px/1.3 var(--texto); } .em-g li b{ font:600 15px/1.3 var(--mono); } .em-g li.corte{ border-top:2px solid var(--tinta); } .em-g li.mal{ background:var(--rosa); } .em-g li.bien{ background:var(--verdef); }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><div class="mv-tabs mv-fila" role="group" aria-label="Qué se compara"><button type="button" class="mv-b" data-s="1">a[i] &lt;= b[j]</button><button type="button" class="mv-b" data-s="0">a[i] &lt; b[j]</button></div>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="em-g"><div class="mv-caja"><div class="mv-barra"><span>La lista, por nombre</span></div><ol class="em-a"></ol></div><div class="mv-caja"><div class="mv-barra vino"><span>Ordenada por nota</span></div><ol class="em-b"></ol></div></div>');
  let igual = true; const va = (x, y) => igual ? x[1] <= y[1] : x[1] < y[1];
  const ord = l => { if (l.length < 2) return l; const m = l.length >> 1, a = ord(l.slice(0, m)), b = ord(l.slice(m)), s = []; let i = 0, j = 0; while (i < a.length && j < b.length) s.push(va(a[i], b[j]) ? a[i++] : b[j++]); return [...s, ...a.slice(i), ...b.slice(j)]; };
  const li = (x, c) => '<li class="' + c + '"><span>' + esc(x[0]) + "</span><b>" + x[1] + "</b></li>";
  function pinta() {
    const R = ord(C.clase); el.querySelectorAll("[data-s]").forEach(b => b.setAttribute("aria-pressed", String((b.dataset.s === "1") === igual)));
    q(".em-a").innerHTML = C.clase.map(x => li(x, "")).join(""); q(".em-b").innerHTML = R.map((x, i) => { const g = R.filter(y => y[1] === x[1]), ok = g.every((y, k) => !k || g[k - 1][0] < y[0]); return li(x, (g.length > 1 ? ok ? "bien" : "mal" : "") + (i && R[i - 1][1] !== x[1] ? " corte" : "")); }).join("");
    q(".mv-narr").innerHTML = md(igual ? "Si empatan, pasa primero el del montón de la izquierda. Dentro de cada nota, los nombres **siguen en orden**." : "Si empatan, pasa primero el de la derecha. Las notas están bien, pero dentro de cada una los nombres **se han dado la vuelta**.");
  }
  el.querySelectorAll("[data-s]").forEach(b => b.addEventListener("click", () => { igual = b.dataset.s === "1"; pinta(); })); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["clase"]), el); } };
