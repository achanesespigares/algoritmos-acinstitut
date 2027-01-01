// fiar.mjs · Elige las monedas y se ve en qué cantidades falla coger siempre la más grande (libro de Algoritmos · AC Institut)
// Lo calcula aquí, probando cada cantidad hasta la suma de las dos monedas más grandes: si no ha fallado antes, no falla nunca (Kozen y Zaks, 1994).
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","sistemas":[{"nombre":"…","monedas":[1,2,5,10]}],"hasta":12}
import { esc, md, lee, marco, tira, goloso, mejores, asoma, PROY } from "./base.mjs";
const CSS = `
.fi-m{ display:flex; gap:9px; flex-wrap:wrap; } .fi-m .mv-mon{ width:42px; height:42px; box-shadow:none; border-color:var(--filete); color:var(--banda); } .fi-m .mv-mon[aria-pressed=true]{ background:var(--tinta); border-color:var(--tinta); color:#fff; } .fi-m .mv-mon:disabled{ opacity:1; background:var(--tinta); border-color:var(--tinta); color:#fff; } .fi-m .mv-mon:active{ transform:none; }
.fi-g{ display:grid; grid-template-columns:repeat(auto-fill,minmax(40px,1fr)); gap:4px; } .fi-g button{ font:600 14px/1 var(--mono); height:40px; padding:0; border:1.5px solid var(--verde); background:var(--verdef); color:var(--tinta); border-radius:0; cursor:pointer; } .fi-g .mal{ background:var(--acento); border-color:var(--acento); color:#fff; } .fi-g [aria-pressed=true]{ outline:3px solid var(--tinta); outline-offset:1px; }
.fi-g.mini{ grid-template-columns:repeat(auto-fill,minmax(13px,1fr)); gap:2px; } .fi-g.mini i{ display:block; height:13px; background:var(--verdef); border:1px solid var(--verde); } .fi-g.mini .mal{ background:var(--acento); }
.fi-l{ display:flex; gap:6px 18px; flex-wrap:wrap; font-size:14px; color:var(--sub); } .fi-l i{ display:inline-block; width:14px; height:14px; margin-right:6px; vertical-align:-2px; border:1.5px solid var(--verde); background:var(--verdef); } .fi-l .mal{ background:var(--acento); border-color:var(--acento); } .fi-d{ display:grid; gap:10px; } .fi-d:empty{ display:none; }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><div class="mv-tabs mv-fila" role="group" aria-label="Monedas de ejemplo">' + C.sistemas.map((s, i) => '<button type="button" class="mv-b" data-s="' + i + '">' + esc(s.nombre) + "</button>").join("") + "</div>" + PROY + '</div><div class="fi-m" role="group" aria-label="Pon y quita monedas"></div><p class="mv-narr" aria-live="polite"></p><div class="fi-l"><span><i></i>Ser goloso es lo mejor</span><span><i class="mal"></i>Ser goloso sale peor</span></div><div class="fi-g"></div><div class="fi-d"></div>');
  let S = [...C.sistemas[0].monedas], x = null;
  const lista = l => l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " y " + l[l.length - 1];
  function pinta() {
    S.sort((a, b) => a - b); const L = S.length > 1 ? S[S.length - 1] + S[S.length - 2] : 2, B = mejores(L, S), F = []; for (let n = 1; n < L; n++) if (goloso(n, S).length > B[n].length) F.push(n);
    const suyo = C.sistemas.findIndex(s => s.monedas.join() === S.join()), gr = S[S.length - 1] > C.hasta, mini = L > 90;
    el.querySelectorAll("[data-s]").forEach((b, i) => b.setAttribute("aria-pressed", String(i === suyo)));
    q(".fi-m").innerHTML = (gr ? S : Array.from({ length: C.hasta }, (_, i) => i + 1)).map(m => '<button type="button" class="mv-mon" data-m="' + m + '" aria-pressed="' + S.includes(m) + '"' + (m === 1 || gr ? " disabled" : "") + ' aria-label="Moneda de ' + m + '">' + m + "</button>").join("");
    q(".mv-narr").innerHTML = md(S.length === 1 ? "Con una sola moneda no hay nada que elegir." : F.length ? "**Falla.** La primera vez, con **" + F[0] + "**. Hasta " + (L - 1) + ", falla en " + F.length + (F.length === 1 ? " cantidad." : " cantidades.") + (mini ? "" : " Toca una.") : "**No falla.** Ni hasta " + (L - 1) + ", que es lo que se ve, ni más allá: las dos más grandes suman " + L + ".");
    const g = q(".fi-g"); g.classList.toggle("mini", mini); if (mini) { g.setAttribute("role", "img"); g.setAttribute("aria-label", "Cantidades de 1 a " + (L - 1) + ": falla en " + F.length); } else { g.removeAttribute("role"); g.removeAttribute("aria-label"); }
    g.innerHTML = Array.from({ length: L - 1 }, (_, i) => i + 1).map(n => mini ? "<i" + (F.includes(n) ? ' class="mal"' : "") + "></i>" : '<button type="button" data-n="' + n + '" class="' + (F.includes(n) ? "mal" : "") + '" aria-pressed="' + (n === x) + '" aria-label="' + n + (F.includes(n) ? ": sale peor" : ": sale bien") + '">' + n + "</button>").join("");
    if (x && x < L && !mini) { const a = goloso(x, S), b = B[x]; q(".fi-d").innerHTML = tira(x + ", cogiendo siempre la más grande: " + a.length, a, x) + tira(a.length > b.length ? x + ", lo mejor: " + b.length : "Con menos no se puede", a.length > b.length ? b : a, x, "bien"); } else q(".fi-d").innerHTML = "";
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.s) { S = [...C.sistemas[+b.dataset.s].monedas]; x = null; } else if (b.dataset.m) { const m = +b.dataset.m; S = S.includes(m) ? S.filter(y => y !== m) : [...S, m]; x = null; } else if (b.dataset.n) x = +b.dataset.n; else return;
    const foco = b.dataset.m ? '[data-m="' + b.dataset.m + '"]' : b.dataset.n ? '[data-n="' + b.dataset.n + '"]' : null; pinta(); if (foco) { const f = q(foco); if (f) f.focus({ preventScroll: true }); } if (b.dataset.n) asoma(q(".fi-d")); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, ["sistemas", "hasta"]), el); } };
