// cambio.mjs · Da tú el cambio, moneda a moneda, y compáralo con coger siempre la más grande (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","monedas":[10,5,2,1],"cantidades":[8,18,26,39]}
import { esc, md, lee, marco, tira, goloso, mejores, PROY } from "./base.mjs";
const CSS = `.ca-q{ font:700 21px/1.2 var(--titulo); } .ca-m{ display:flex; gap:12px; flex-wrap:wrap; padding-bottom:3px; } .ca-f{ display:grid; gap:12px; } .ca-f:empty{ display:none; }`;
function monta(C, el) {
  const MS = [...C.monedas].sort((a, b) => b - a), q = marco(el, C, CSS, '<div class="mv-fila"><div class="mv-tabs mv-fila" role="group" aria-label="Qué cantidad">' + C.cantidades.map(n => '<button type="button" class="mv-b" data-n="' + n + '">' + n + "</button>").join("") + "</div>" + PROY + '</div><p class="ca-q"></p><div class="ca-m" role="group" aria-label="Monedas">' + MS.map(m => '<button type="button" class="mv-mon" data-m="' + m + '" aria-label="Poner una moneda de ' + m + '">' + m + '</button>').join("") + '</div><div class="ca-t"></div><div class="mv-fila"><button type="button" class="mv-b ca-u">Quitar la última</button><button type="button" class="mv-b ca-z">Empezar</button><button type="button" class="mv-b prim ca-v">Comparar</button></div><p class="mv-narr" aria-live="polite"></p><div class="ca-f"></div>');
  let n = C.cantidades[0], yo = [], visto = false; const son = k => k + (k === 1 ? " moneda" : " monedas");
  function pinta() {
    const s = yo.reduce((a, b) => a + b, 0), g = goloso(n, MS), b = mejores(n, MS)[n], ya = s === n, k = yo.length;
    el.querySelectorAll("[data-n]").forEach(x => x.setAttribute("aria-pressed", String(+x.dataset.n === n))); el.querySelectorAll("[data-m]").forEach(x => x.disabled = +x.dataset.m > n - s);
    q(".ca-q").textContent = "Da " + n + " con las menos monedas que puedas"; q(".ca-t").innerHTML = tira(yo.length ? "Llevas " + son(k) : "Toca una moneda", yo, n, "yo"); q(".ca-u").disabled = q(".ca-z").disabled = !k; q(".ca-v").disabled = !ya;
    q(".mv-narr").innerHTML = md(!ya ? (k ? "Te faltan " + (n - s) + "." : "Las que no caben se apagan solas.") : !visto ? "Has usado **" + son(k) + "**. " + (k === b.length ? "Con menos no se puede." : "Se puede con menos. ¿Lo ves?") :
      g.length === b.length ? (k === b.length ? "Lo tuyo, lo goloso y lo mejor dan lo mismo: " + son(k) + "." : "Coger siempre la más grande da " + son(g.length) + ", y no se puede hacer mejor.") : "Coger siempre la más grande da " + son(g.length) + ". Lo mejor son **" + b.length + "**. Aquí ser goloso **sale peor**.");
    q(".ca-f").innerHTML = ya && visto ? tira("Cogiendo siempre la más grande que cabe: " + g.length, g, n) + tira("Lo mejor que se puede: " + b.length, b, n, "bien") : "";
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.n) { n = +b.dataset.n; yo = []; visto = false; } else if (b.dataset.m) { yo.push(+b.dataset.m); visto = false; } else if (b.classList.contains("ca-u")) { yo.pop(); visto = false; } else if (b.classList.contains("ca-z")) { yo = []; visto = false; } else if (b.classList.contains("ca-v")) visto = true; else return; pinta(); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, ["monedas", "cantidades"]), el); } };
