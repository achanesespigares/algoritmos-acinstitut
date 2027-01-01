// cumple.mjs · Entra gente hasta que dos cumplen años el mismo día (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…"}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.cp-a{ display:grid; grid-template-columns:repeat(73,minmax(0,1fr)); gap:2px; } .cp-a i{ aspect-ratio:1; background:var(--fila); } .cp-a .uno{ background:var(--verde); } .cp-a .dos{ background:var(--acento); outline:2px solid var(--acento); } .cp-h{ font:600 15px/1.5 var(--titulo); min-height:3em; }
@container (max-width:560px){ .cp-a{ grid-template-columns:repeat(31,minmax(0,1fr)); } }
`;
export const choque = n => { let p = 1; for (let i = 0; i < n; i++) p *= (365 - i) / 365; return 1 - p; };
const MES = [["enero", 31], ["febrero", 28], ["marzo", 31], ["abril", 30], ["mayo", 31], ["junio", 30], ["julio", 31], ["agosto", 31], ["septiembre", 30], ["octubre", 31], ["noviembre", 30], ["diciembre", 31]];
export const fecha = d => { for (const [m, n] of MES) { if (d < n) return d + 1 + " de " + m; d -= n; } };
const pc = n => (100 * choque(n)).toFixed(1).replace(".", ",") + " %";
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><button type="button" class="mv-b" data-h="uno">Entra otro</button><button type="button" class="mv-b prim" data-h="todos">Hasta que dos coincidan</button><button type="button" class="mv-b" data-h="nuevo">Vaciar</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="cp-a" role="img" aria-label="Los 365 días del año"></div><p class="cp-h"></p>');
  let D = [], fin = false; const H = [], entra = () => { const d = Math.floor(Math.random() * 365); fin = D.includes(d); D.push(d); if (fin) H.push(D.length); };
  function pinta() {
    const n = D.length, u = D[n - 1]; q('[data-h="uno"]').disabled = fin;
    q(".mv-narr").innerHTML = md(!n ? "365 casillas, una por día. La sala está vacía." : fin ? "**Coinciden.** La persona " + n + " cumple el " + fecha(u) + ", y ya había otra. Con " + n + " personas pasa el " + pc(n) + " de las veces." : (n === 1 ? "Hay una persona. Cumple el " : "Van " + n + ", y nadie coincide. La última cumple el ") + fecha(u) + "." + (n > 1 ? " Con " + n + " ya habría coincidencia el " + pc(n) + " de las veces." : ""));
    q(".cp-a").innerHTML = Array.from({ length: 365 }, (_, d) => "<i" + (fin && d === u ? ' class="dos"' : D.includes(d) ? ' class="uno"' : "") + "></i>").join("");
    q(".cp-h").textContent = H.length ? "Tus pruebas: " + H.slice(-12).join(", ") + ". " + (H.length > 1 ? "Con 23 o menos, " + H.filter(x => x <= 23).length + " de " + H.length + "." : "") : "";
  }
  el.addEventListener("click", e => { const b = e.target.closest("[data-h]"); if (!b || b.disabled) return; if (fin || b.dataset.h === "nuevo") { D = []; fin = false; } if (b.dataset.h === "uno") entra(); else if (b.dataset.h === "todos") while (!fin) entra(); pinta(); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, []), el); } };
