// formas.mjs · Las tres formas de «todos»: claves, grupos y órdenes (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…"}
import { md, lee, marco, miles, tarda, PROY } from "./base.mjs";
const CSS = `.fo-n{ font:700 20px/1.25 var(--titulo); } .fo-g{ display:flex; flex-wrap:wrap; gap:5px; } .fo-g span{ font:500 13.5px/1 var(--mono); padding:5px 7px; border:1px solid var(--acento); background:var(--rosa); } .fo-g p{ color:var(--sub); } .fo-f .mv-b{ min-width:48px; }`;
const L = "ABCDEFGHIJKLMNOPQRSTUVWXYZ", ord = l => l.length < 2 ? [l] : l.flatMap((x, i) => ord([...l.slice(0, i), ...l.slice(i + 1)]).map(r => [x, ...r]));
const F = {
  claves: { nombre: "Claves", que: n => n + (n === 1 ? " cifra" : " cifras"), es: "claves", cuantas: n => 10n ** BigInt(n), lista: n => Array.from({ length: 10 ** n }, (_, i) => String(i).padStart(n, "0")), mas: () => "Una cifra más **multiplica por 10**." },
  grupos: { nombre: "Grupos", que: n => n + (n === 1 ? " cosa" : " cosas"), es: "grupos", cuantas: n => 2n ** BigInt(n), lista: n => Array.from({ length: 2 ** n }, (_, k) => [...L.slice(0, n)].filter((_, i) => k >> i & 1).join("") || "ninguna"), mas: () => "Una cosa más **multiplica por 2**: cada grupo, con ella o sin ella." },
  ordenes: { nombre: "Órdenes", que: n => n + (n === 1 ? " cosa" : " cosas"), es: "órdenes", cuantas: n => { let r = 1n; for (let i = 2n; i <= BigInt(n); i++) r *= i; return r; }, lista: n => ord([...L.slice(0, n)]).map(x => x.join("")), mas: n => "Una cosa más **multiplica por " + (n + 1) + "**: los sitios donde se puede poner." },
};
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><div class="mv-tabs mv-fila" role="group" aria-label="Qué se prueba">' + Object.entries(F).map(([k, f]) => '<button type="button" class="mv-b" data-f="' + k + '">' + f.nombre + "</button>").join("") + "</div>" + PROY + '</div><div class="mv-fila fo-f"><button type="button" class="mv-b" data-s="-1" aria-label="Una menos">−</button><button type="button" class="mv-b prim" data-s="1" aria-label="Una más">+</button><button type="button" class="mv-b" data-n="10">10</button><button type="button" class="mv-b" data-n="20">20</button></div><p class="fo-n" role="status"></p><p class="mv-narr" aria-live="polite"></p><div class="fo-g"></div>');
  let f = "grupos", n = 3;
  function pinta() {
    const X = F[f], t = X.cuantas(n); el.querySelectorAll("[data-f]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.f === f))); q('[data-s="-1"]').disabled = n < 2; q('[data-s="1"]').disabled = n > 24;
    q(".fo-n").textContent = X.que(n) + ": " + miles(t) + " " + X.es; q(".mv-narr").innerHTML = md(X.mas(n) + " A diez millones por segundo, estas se miran en " + tarda(Number(t)) + ".");
    q(".fo-g").innerHTML = t <= 128n ? X.lista(n).map(x => "<span>" + x + "</span>").join("") : "<p>Ya no caben aquí.</p>";
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.f) { f = b.dataset.f; if (n > 5) n = f === "claves" ? 2 : 3; } else if (b.dataset.s) n += +b.dataset.s; else if (b.dataset.n) n = +b.dataset.n; else return; pinta(); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, []), el); } };
