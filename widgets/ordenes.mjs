// ordenes.mjs · Cada comparación tacha órdenes posibles, y contesta quien más te fastidia (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","cartas":[3,4]}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.or-p{ display:flex; flex-wrap:wrap; gap:8px; } .or-p .mv-b{ font-family:var(--mono); border-radius:6px; } .or-o{ display:grid; grid-template-columns:repeat(auto-fill,minmax(64px,1fr)); gap:5px; } .or-o span{ font:600 15px/1 var(--mono); padding:9px 0; text-align:center; border:1.5px solid var(--acento); background:var(--rosa); } .or-o .no{ border-color:var(--fila); background:#fff; color:#8A8A8A; text-decoration:line-through; } .or-o .es{ background:var(--verde); border-color:var(--verde); color:#fff; } .or-h{ font:500 15px/1.5 var(--mono); min-height:3em; }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><div class="mv-tabs mv-fila" role="group" aria-label="Cuántas cartas">' + C.cartas.map(n => '<button type="button" class="mv-b" data-n="' + n + '">' + n + " cartas</button>").join("") + '</div><button type="button" class="mv-b or-z">Empezar otra vez</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="or-p" role="group" aria-label="Qué dos comparas"></div><p class="or-h"></p><div class="or-o" role="img"></div>');
  const perm = s => s.length < 2 ? [s] : [...s].flatMap((x, i) => perm(s.slice(0, i) + s.slice(i + 1)).map(r => x + r)); let n = C.cartas[C.cartas.length - 1], T, V, H;
  const empieza = () => { T = perm("ABCD".slice(0, n)).sort(); V = T; H = []; }, antes = (o, x, y) => o.indexOf(x) < o.indexOf(y);
  function pinta() {
    const L = "ABCD".slice(0, n), fin = V.length === 1, tope = Math.ceil(Math.log2(T.length)); el.querySelectorAll("[data-n]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.n === n))); q(".or-z").disabled = !H.length;
    q(".or-p").innerHTML = [...L].flatMap((x, i) => [...L].slice(i + 1).map(y => { const s = V.filter(o => antes(o, x, y)).length, ya = !s || s === V.length; return '<button type="button" class="mv-b" data-p="' + x + y + '"' + (ya ? " disabled" : "") + ">¿" + x + " o " + y + "?</button>"; })).join("");
    const u = H[H.length - 1]; q(".mv-narr").innerHTML = md(!u ? "Hay **" + T.length + " órdenes posibles**. Elige dos cartas para compararlas. Contesto lo que más te fastidie, sin mentir nunca." : u.s + " va antes que " + u.g + ". " + (fin ? "**Solo queda uno.** Has necesitado " + H.length + " comparaciones" + (H.length === tope ? ", y con menos no se puede." : ". Se puede con " + tope + ".") : "De " + u.de + " quedan **" + V.length + "**. " + (V.length * 2 === u.de ? "Justo la mitad: mejor no se puede." : V.length === Math.ceil(u.de / 2) ? "Es impar: mejor no se puede." : "Has tachado menos de la mitad.")));
    q(".or-h").textContent = H.map(x => x.s + "<" + x.g).join("  "); q(".or-o").innerHTML = T.map(o => '<span class="' + (V.includes(o) ? fin ? "es" : "" : "no") + '">' + o + "</span>").join(""); q(".or-o").setAttribute("aria-label", "Órdenes que quedan: " + V.join(", "));
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.n) { n = +b.dataset.n; empieza(); } else if (b.classList.contains("or-z")) empieza(); else if (b.dataset.p) { const [x, y] = b.dataset.p, a = V.filter(o => antes(o, x, y)), z = V.filter(o => !antes(o, x, y)), g = a.length >= z.length; H.push({ s: g ? x : y, g: g ? y : x, de: V.length }); V = g ? a : z; } else return; pinta(); });
  empieza(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["cartas"]), el); } };
