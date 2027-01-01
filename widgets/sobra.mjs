// sobra.mjs · Qué datos hacen falta para contestar, y cuáles sobran (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","datos":{"id":"texto"},"preguntas":[{"texto":"…","usa":["id"],"respuesta":"…"}]}
import { esc, md, lee, marco, PROY } from "./base.mjs";
const CSS = `.so-q{ font:700 17px/1.35 var(--titulo); } .so-t .mv-b{ border-radius:6px; }`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-tabs mv-fila" role="group" aria-label="Qué pregunta">' + C.preguntas.map((p, i) => '<button type="button" class="mv-b" data-p="' + i + '">Pregunta ' + (i + 1) + "</button>").join("") + PROY + '</div><p class="so-q"></p><div class="mv-opc so-t" role="group" aria-label="Datos">' + Object.entries(C.datos).map(([k, t]) => '<button type="button" class="mv-b" data-d="' + k + '">' + esc(t) + "</button>").join("") + '</div><div class="mv-fila"><button type="button" class="mv-b prim so-c">Comprobar</button></div><p class="mv-narr" aria-live="polite"></p>');
  let p = 0, S = new Set();
  function pinta(t) { el.querySelectorAll("[data-p]").forEach((b, i) => b.setAttribute("aria-pressed", String(i === p))); el.querySelectorAll("[data-d]").forEach(b => b.setAttribute("aria-pressed", String(S.has(b.dataset.d)))); q(".so-q").textContent = C.preguntas[p].texto; q(".so-c").disabled = !S.size; q(".mv-narr").innerHTML = md(t || "Toca los datos que usarías. Los demás, déjalos."); }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.p) { p = +b.dataset.p; S = new Set(); pinta(); } else if (b.dataset.d) { const k = b.dataset.d; S.has(k) ? S.delete(k) : S.add(k); pinta(); }
    else if (b.classList.contains("so-c")) { const u = C.preguntas[p].usa, falta = u.filter(k => !S.has(k)), sobra = [...S].filter(k => !u.includes(k)), f = l => l.map(k => "«" + C.datos[k] + "»").join(", "); pinta(falta.length + sobra.length ? "**Casi.** " + (falta.length ? "Te falta" + (falta.length > 1 ? "n " + falta.length + " datos" : " un dato") + ". " : "") + (sobra.length ? "Sobra" + (sobra.length > 1 ? "n " : " ") + f(sobra) + "." : "") : "**Justo.** " + C.preguntas[p].respuesta); } });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, ["datos", "preguntas"]), el); } };
