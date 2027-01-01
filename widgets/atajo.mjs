// atajo.mjs · Una calle nueva que empeora el viaje de todos (libro de Algoritmos · AC Institut)
// Dos calles se atascan (1 minuto por cada 100 coches), y dos son anchas (45 minutos siempre). El atajo une las dos mitades rápidas.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","coches":4000,"ancha":45}
import { md, lee, marco, plano, miles, PROY } from "./base.mjs";
const CSS = `
.at-d{ height:250px; max-width:560px; margin:4px 6px; } .at-d .mv-pls path{ stroke-width:var(--g,6); } .at-d .n{ display:block; padding:5px 9px; border:2px solid var(--tinta); border-radius:999px; background:#fff; font:600 13px/1 var(--titulo); } .at-d .km{ display:block; padding:3px 6px; border-radius:5px; background:#fff; border:1px solid var(--fila); font:600 12.5px/1.25 var(--mono); text-align:center; white-space:nowrap; } .at-d .mv-pls .ata{ stroke:var(--acento); stroke-width:7; }
.at-l{ display:grid; grid-template-columns:auto 1fr auto; gap:6px 10px; align-items:center; margin:0; padding:0; list-style:none; font-size:14.5px; } .at-l li{ display:contents; } .at-l span{ height:16px; min-width:1px; width:calc(var(--v)*100%); background:var(--tinta); } .at-l .ata span{ background:var(--acento); } .at-l em{ font:600 14px/1.2 var(--mono); text-align:right; } .at-l .no{ color:var(--banda); }
.at-c{ display:grid; gap:4px; font:600 14px/1.3 var(--titulo); max-width:440px; } .at-c input{ width:100%; accent-color:var(--acento); min-height:32px; } .at-t{ font:600 17px/1.4 var(--titulo); } .at-t b{ color:var(--acento); }
`;
// n = coches por arriba, por abajo y por el atajo. Lo que tarda cada uno de los tres caminos
export const tarda = (n, ancha) => { const a = (n[0] + n[2]) / 100, b = (n[1] + n[2]) / 100; return [a + ancha, ancha + b, a + b]; };
// Un grupo de diez coches mira los demás caminos y se cambia si gana. Devuelve null cuando nadie quiere cambiarse
export function cambia(n, hay, ancha) { const t = tarda(n, ancha); let i = -1; for (let k = 0; k < 3; k++) if (n[k] && (i < 0 || t[k] > t[i])) i = k; let m = null, x = t[i] - 1e-9; for (let j = 0; j < (hay ? 3 : 2); j++) if (j !== i) { const p = n.slice(); p[i] -= 10; p[j] += 10; const y = tarda(p, ancha)[j]; if (y < x) { x = y; m = p; } } return m; }
export function asienta(n, hay, ancha) { let m = hay ? n : [n[0] + n[2] / 2, n[1] + n[2] / 2, 0].map(x => Math.round(x / 10) * 10), k = 0, p; while ((p = cambia(m, hay, ancha)) && k < 1e5) { m = p; k++; } return m; }
const dos = x => String(Math.round(x * 10) / 10).replace(".", ",");
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><button type="button" class="mv-b prim" data-h="ata" aria-pressed="false">Abrir el atajo</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="mv-pl at-d"></div><ul class="at-l"></ul><p class="at-t"></p><label class="at-c"><span class="at-x"></span><input type="range" min="1000" max="8000" step="500"></label>');
  let N = C.coches, hay = false, n = [N / 2, N / 2, 0], reloj = null, t = ""; const A = C.ancha, quieto = matchMedia("(prefers-reduced-motion:reduce)").matches;
  const viaje = (m, h) => { const T = tarda(m, A), u = [0, 1, 2].filter(i => m[i] && (h || i < 2)); return Math.max(...u.map(i => T[i])); }, sin = () => viaje(asienta([N / 2, N / 2, 0], false, A), false);
  function texto() { const v = Math.round(viaje(n, hay)), s = Math.round(sin()), T = tarda(n, A); return !hay ? "Mitad por arriba, mitad por abajo. Todos tardan **" + v + " minutos**, y a nadie le sale a cuenta cambiar." : v > s ? "Con el atajo, todos tardan **" + v + " minutos**. Antes eran " + s + ". Y a nadie le sale a cuenta dejarlo" + (n[0] + n[1] ? "." : ": por fuera tardaría " + Math.round(T[0]) + ".") : v < s ? "Con " + miles(N) + " coches, el atajo **ayuda**: de " + s + " a **" + v + " minutos**." : "Con " + miles(N) + " coches, el atajo no cambia nada: " + v + " minutos, con él y sin él."; }
  function pinta() {
    const T = tarda(n, A), a = (n[0] + n[2]) / 100, b = (n[1] + n[2]) / 100; q(".mv-narr").innerHTML = md(reloj ? "Cada uno mira qué camino es más rápido, y se cambia…" : t); const g = q('[data-h="ata"]'); g.textContent = hay ? "Cerrar el atajo" : "Abrir el atajo"; g.setAttribute("aria-pressed", String(hay));
    q(".at-d").innerHTML = plano({ Salida: [11, 50], Arriba: [50, 9], Abajo: [50, 91], Llegada: [88, 50] }, [{ a: "Salida", b: "Arriba", k: dos(a) }, { a: "Arriba", b: "Llegada", k: A }, { a: "Salida", b: "Abajo", k: A }, { a: "Abajo", b: "Llegada", k: dos(b) }, ...(hay ? [{ a: "Arriba", b: "Abajo", k: 0, clase: "ata" }] : [])], x => '<span class="n">' + x + "</span>", l => '<span class="km">' + l.k + " min</span>");
    q(".at-l").innerHTML = ["Por arriba", "Por abajo", "Por el atajo"].map((x, i) => i === 2 && !hay ? "" : '<li class="' + (i === 2 ? "ata" : "") + '"><b>' + x + '</b><span style="--v:' + n[i] / N + '"></span><em>' + miles(n[i]) + " · " + dos(T[i]) + " min</em></li>").join("");
    q(".at-t").innerHTML = "Cada coche tarda <b>" + Math.round(viaje(n, hay)) + " minutos</b>"; q(".at-x").textContent = "Coches: " + miles(N);
  }
  const para = () => { if (reloj) clearInterval(reloj); reloj = null; };
  function corre() { para(); const fin = asienta(n, hay, A); if (quieto) { n = fin; t = texto(); return pinta(); } if (!hay) n = asienta(n, false, A); let k = 0; reloj = setInterval(() => { if (!el.isConnected) return para(); let p = null; for (let i = 0; i < Math.ceil(N / 300); i++) { p = cambia(n, hay, A); if (!p) break; n = p; } if (!p || ++k > 200) { n = fin; para(); t = texto(); } pinta(); }, 60); pinta(); }
  q("input").value = N; el.addEventListener("click", e => { if (e.target.closest('[data-h="ata"]')) { hay = !hay; corre(); } });
  el.addEventListener("input", e => { para(); N = +e.target.value; n = asienta([N / 2, N / 2, 0], false, A); if (hay) n = asienta(n, true, A); t = texto(); pinta(); });
  t = texto(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["coches", "ancha"]), el); } };
