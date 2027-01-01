// llena.mjs · Cuántos nombres acaban en cada cajón, con ocho cajones siempre o doblándolos (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","tallas":[8,32,128,512]}
import { md, lee, marco, miles, PROY } from "./base.mjs";
const CSS = `
.ln-c{ display:flex; flex-wrap:wrap; gap:3px; align-content:flex-start; min-height:196px; } .ln-c i{ display:grid; place-items:center; width:var(--l); height:var(--l); border:1px solid var(--filete); background:#fff; color:var(--tinta); font:600 15px/1 var(--mono); font-style:normal; } .ln-c .u{ background:var(--verdef); border-color:var(--verde); } .ln-c .d{ background:var(--rosa); border-color:var(--acento); } .ln-c .t{ background:var(--acento); border-color:var(--acento); color:#fff; }
.ln-l{ display:flex; flex-wrap:wrap; gap:6px 16px; font-size:14px; } .ln-l span::before{ content:""; display:inline-block; width:14px; height:14px; margin-right:6px; vertical-align:-2px; border:1px solid var(--filete); background:#fff; } .ln-l .u::before{ background:var(--verdef); border-color:var(--verde); } .ln-l .d::before{ background:var(--rosa); border-color:var(--acento); } .ln-l .t::before{ background:var(--acento); border-color:var(--acento); }
`;
// Nombres inventados, al azar pero siempre los mismos: cuatro sílabas cada uno, y ninguno repetido.
export const nombres = n => { let x = 18; const S = new Set(), da = t => t[(x = x * 48271 % 2147483647) % t.length]; while (S.size < n) { let p = ""; for (let i = 0; i < 4; i++) p += da("bcdfglmnprstvz") + da("aeiou"); S.add(p); } return [...S]; };
export const reparte = (n, doblar) => { let k = 8; if (doblar) while (n > k) k *= 2; const R = Array(k).fill(0); for (const p of nombres(n)) { let s = 0; for (const c of p) s = (s * 37 + c.charCodeAt(0)) % k; R[s]++; } return { cajones: k, reparto: R, media: R.reduce((a, c) => a + c * (c + 1) / 2, 0) / n, peor: Math.max(...R) }; };
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-opc" role="group" aria-label="Cuántos cajones"><button type="button" class="mv-b" data-d="0">Ocho siempre</button><button type="button" class="mv-b" data-d="1">Doblar al llenarse</button></div><div class="mv-fila mv-tabs" role="group" aria-label="Cuántos nombres"><span class="mv-cuenta">Nombres</span>' + C.tallas.map(n => '<button type="button" class="mv-b" data-n="' + n + '">' + n + "</button>").join("") + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="ln-c" role="img" aria-label="Los cajones, con lo que hay en cada uno"></div><p class="ln-l"><span>Vacío</span><span class="u">Uno</span><span class="d">Dos</span><span class="t">Tres o más</span></p>');
  let d = 0, n = C.tallas[1]; const c1 = x => x.toFixed(1).replace(".", ",").replace(",0", "");
  function pinta() {
    const R = reparte(n, d); el.querySelectorAll("[data-d]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.d === d))); el.querySelectorAll("[data-n]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.n === n)));
    q(".mv-narr").innerHTML = md(n + " nombres en " + miles(R.cajones) + " cajones. En el más lleno hay **" + R.peor + "**. Para encontrar un nombre se " + (R.media === 1 ? "mira" : "miran") + " **" + c1(R.media) + "** de media.");
    const l = R.cajones <= 32 ? 44 : R.cajones <= 128 ? 24 : 12; q(".ln-c").style.setProperty("--l", l + "px"); q(".ln-c").innerHTML = R.reparto.map(x => '<i class="' + (x > 2 ? "t" : x === 2 ? "d" : x ? "u" : "") + '">' + (l > 20 && x ? x : "") + "</i>").join("");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.d) d = +b.dataset.d; else if (b.dataset.n) n = +b.dataset.n; else return; pinta(); }); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["tallas"]), el); } };
