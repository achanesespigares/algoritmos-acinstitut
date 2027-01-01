// llamas.mjs · Cada llamada a «ordena», dibujada con su tamaño: la superficie es el trabajo (libro de Algoritmos · AC Institut)
// Reparte aquí, como programas/08/reparte.py. Directiva: {"titulo":"…","etiqueta":"…","idea":"…","n":60}
import { md, lee, marco, miles, PROY } from "./base.mjs";
const CSS = `
.ll{ display:block; width:100%; height:auto; background:#fff; border:1px solid var(--fila); } .ll rect{ fill:var(--rosa); stroke:#fff; stroke-width:.12; } .ll .e{ fill:var(--acento); stroke:none; } .ll-o{ display:grid; gap:8px; } .ll-o > div{ display:grid; grid-template-columns:72px minmax(0,1fr); gap:8px; align-items:center; } .ll-o p{ font:600 13.5px/1.3 var(--titulo); }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="ll-o"><div><p>La lista</p><div class="mv-tabs mv-fila" role="group" aria-label="Cómo llega la lista"><button type="button" class="mv-b" data-l="azar">Revuelta</button><button type="button" class="mv-b" data-l="bien">Ya ordenada</button></div></div><div><p>Se elige</p><div class="mv-tabs mv-fila" role="group" aria-label="A quién se elige"><button type="button" class="mv-b" data-e="primero">El primero</button><button type="button" class="mv-b" data-e="azar">Uno al azar</button></div></div></div><p class="mv-narr" aria-live="polite"></p><svg class="ll" role="img"></svg><div class="mv-fila"><button type="button" class="mv-b prim ll-z">Otra vez</button>' + PROY + '<span class="mv-cuenta"></span></div>');
  const N = C.n, H = .5, peor = N * (N - 1) / 2, media = Math.round(2 * (N + 1) * Array.from({ length: N }, (_, i) => 1 / (i + 1)).reduce((a, b) => a + b, 0) - 4 * N); let L = "azar", E = "primero";
  function pinta() {
    const base = Array.from({ length: N }, (_, i) => i); if (L === "azar") for (let i = N - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [base[i], base[j]] = [base[j], base[i]]; }
    let c = 0, fondo = 0, h = ""; const va = (l, x, f) => { if (!l.length) return; fondo = Math.max(fondo, f + 1); const e = l[E === "primero" ? 0 : Math.floor(Math.random() * l.length)], a = l.filter(y => y < e), b = l.filter(y => y > e); h += '<rect x="' + x + '" y="' + f * H + '" width="' + l.length + '" height="' + H + '"/><rect class="e" x="' + (x + a.length) + '" y="' + f * H + '" width="1" height="' + H + '"/>'; if (l.length > 1) c += l.length - 1; va(a, x, f + 1); va(b, x + a.length + 1, f + 1); };
    va(base, 0, 0); const s = q(".ll"); s.setAttribute("viewBox", "0 0 " + N + " " + N * H); s.innerHTML = h; s.setAttribute("aria-label", fondo + " filas y " + c + " comparaciones");
    el.querySelectorAll("[data-l]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.l === L))); el.querySelectorAll("[data-e]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.e === E)));
    q(".mv-narr").innerHTML = md(c === peor ? "**El desastre.** El primero es siempre el más pequeño: a su izquierda no queda nadie, y a su derecha, todos. " + N + " filas." : "**" + fondo + " filas** en vez de " + N + ". " + (L === "bien" ? "La lista sigue ordenada, pero el azar no lo sabe." : E === "primero" ? "Con la lista revuelta, el primero es uno cualquiera." : "Pulsa «Otra vez»: cambia el dibujo, y casi nunca cambia el tamaño.") + " De media salen " + miles(media) + " comparaciones."); q(".mv-cuenta").textContent = miles(c) + " comparaciones";
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.l) L = b.dataset.l; else if (b.dataset.e) E = b.dataset.e; else if (!b.classList.contains("ll-z")) return; pinta(); }); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["n"]), el); } };
