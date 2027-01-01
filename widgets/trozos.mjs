// trozos.mjs · En cuántos trozos se parte, y de qué tamaño: cuántos hay en cada fila (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","tallas":[4,8,16],"formas":[{"trozos":1,"nombre":"1 de la mitad","quien":"…"},{"trozos":2,"menos":true,"nombre":"…","quien":"…"}]}
import { esc, md, lee, marco, miles, PROY } from "./base.mjs";
const CSS = `
.tz-f{ display:grid; gap:5px; align-content:start; } .tz-f > div{ display:grid; grid-template-columns:150px minmax(0,1fr); gap:12px; align-items:center; font-size:14px; line-height:1.25; } .tz-f span{ font-variant-numeric:tabular-nums; } .tz-f i{ display:block; height:18px; width:max(3px,var(--w)); background:var(--acento); } .tz-c{ font:600 14.5px/1.4 var(--titulo); }
@container (max-width:560px){ .tz-f > div{ grid-template-columns:118px minmax(0,1fr); gap:8px; font-size:13.5px; } }
`;
export const filas = (n, k, menos) => { const f = [[1, n]]; while (n > 1) { n = menos ? n - 1 : n / 2; f.push([f[f.length - 1][0] * k, n]); } return f; };
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-opc" role="group" aria-label="Cómo se parte">' + C.formas.map((f, i) => '<button type="button" class="mv-b" data-f="' + i + '">' + esc(f.nombre) + "</button>").join("") + '</div><div class="mv-fila mv-tabs" role="group" aria-label="Cuántos datos"><span class="mv-cuenta">Datos</span>' + C.tallas.map(n => '<button type="button" class="mv-b" data-n="' + n + '">' + n + "</button>").join("") + PROY + '</div><p class="mv-narr" aria-live="polite"></p><p class="tz-c"></p><div class="tz-f"></div>');
  let i = 0, n = C.tallas[1];
  function pinta() {
    const f = C.formas[i], F = filas(n, f.trozos, f.menos), t = F.reduce((s, x) => s + x[0], 0), m = F[F.length - 1][0], otro = filas(f.menos ? n + 1 : 2 * n, f.trozos, f.menos).reduce((s, x) => s + x[0], 0);
    el.querySelectorAll("[data-f]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.f === i))); el.querySelectorAll("[data-n]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.n === n)));
    q(".mv-narr").innerHTML = md("**" + f.quien + ".** Con " + n + " datos son " + miles(t) + " trozos. " + (f.menos ? "Con **uno más**, " + miles(otro) + ": el doble." : "Con el **doble** de datos, " + miles(otro) + ": " + (f.trozos === 1 ? "solo uno más." : "casi " + { 2: "el doble", 3: "el triple", 4: "el cuádruple" }[f.trozos] + ".")));
    q(".tz-c").textContent = F.length + " filas: cuántos trozos hay, y de qué tamaño"; q(".tz-f").style.minHeight = 23 * Math.max(...C.tallas) * (f.menos ? 1 : 0) + "px";
    q(".tz-f").innerHTML = F.map(([c, s]) => "<div><span>" + miles(c) + " de " + s + '</span><i style="--w:' + c / m * 100 + '%"></i></div>').join("");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.f) i = +b.dataset.f; else if (b.dataset.n) n = +b.dataset.n; else return; pinta(); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, ["tallas", "formas"]), el); } };
