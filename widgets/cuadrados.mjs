// cuadrados.mjs · 991·n·n + 1 no es nunca un cuadrado… ¿nunca? (libro de Algoritmos · AC Institut)
// Las pruebas las hace aquí el navegador. El primero que falla no se encuentra probando: lo calcula herramientas/datos1.py (pell).
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","falla":"12055735790331359447442538767"}
import { md, lee, marco, miles, PROY } from "./base.mjs";
const CSS = `.cu-v{ font:600 17px/1.55 var(--mono); overflow-wrap:anywhere; min-height:5.2em; } .cu-v small{ display:block; font:500 14px/1.45 var(--texto); color:var(--sub); } .cu-v b{ color:var(--acento); } .cu-c{ font:700 19px/1.25 var(--titulo); }`, TOPE = 3000000;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><button type="button" class="mv-b prim" data-m="1">Probar uno</button><button type="button" class="mv-b" data-m="1000">Probar mil</button><button type="button" class="mv-b" data-m="1000000">Probar un millón</button>' + PROY + '</div><p class="cu-c" role="status"></p><div class="cu-v"></div><p class="mv-narr" aria-live="polite"></p><div class="mv-fila"><button type="button" class="mv-b cu-f">Ir al primero que falla</button></div>');
  let n = 0, hallados = 0, fin = false;
  function pinta() {
    el.querySelectorAll("[data-m]").forEach(b => b.disabled = fin || n >= TOPE); q(".cu-f").disabled = fin;
    if (fin) { const N = BigInt(C.falla), v = 991n * N * N + 1n; let r = BigInt(Math.floor(Math.sqrt(Number(v)))); for (let i = 0; i < 200; i++) r = (r + v / r) / 2n; while (r * r > v) r--; while ((r + 1n) * (r + 1n) <= v) r++;
      q(".cu-c").textContent = "n tiene " + C.falla.length + " cifras"; q(".cu-v").innerHTML = "<small>n =</small>" + miles(C.falla) + "<small>991·n·n + 1 es el cuadrado de</small><b>" + miles(r) + "</b>"; q(".mv-narr").innerHTML = md(r * r === v ? "**Aquí falla**, y antes no falla nunca. A diez millones por segundo, ir probando hasta aquí llevaría **38 billones de años**." : "No sale."); return; }
    const v = 991 * n * n + 1; q(".cu-c").textContent = n ? "Van " + miles(n) + (n === 1 ? " probado, y " : " probados, y ") + (hallados ? hallados : "ningún") + " cuadrado" : "991·n·n + 1"; q(".cu-v").innerHTML = n ? "<small>El último, con n = " + miles(n) + ":</small>" + miles(v) + "<small>su raíz es " + String((Math.sqrt(v)).toFixed(4)).replace(".", ",") + "…, que no es un número entero</small>" : "";
    q(".mv-narr").innerHTML = md(!n ? "¿Da alguna vez un cuadrado, como 1, 4, 9, 16 o 25?" : n < 1000 ? "Ninguno, de momento. Prueba más." : n < TOPE ? "Ninguno. ¿Te convence ya?" : "Tres millones, y ninguno. ¿Apostarías?");
  }
  el.querySelectorAll("[data-m]").forEach(b => b.addEventListener("click", () => { const h = Math.min(TOPE, n + +b.dataset.m); while (n < h) { n++; const v = 991 * n * n + 1, r = Math.round(Math.sqrt(v)); if (r * r === v) hallados++; } pinta(); }));
  q(".cu-f").addEventListener("click", () => { fin = true; pinta(); }); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["falla"]), el); } };
