// disfraz.mjs · Historias distintas que son el mismo problema (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","problemas":{"id":"Nombre corto"},"historias":[{"texto":"…","es":"id","clave":"qué es cada cosa"}]}
import { esc, md, lee, marco, PROY } from "./base.mjs";
const CSS = `.di-h{ display:grid; gap:10px; } .di-h > div{ border:1px solid var(--fila); padding:12px; display:grid; gap:9px; } .di-h > .si{ border:2px solid var(--verde); } .di-h p{ max-width:72ch; } .di-h .di-c{ color:var(--sub); font-size:14.5px; } .di-h .di-c b{ color:var(--verde); } .di-h .no b{ color:#A3141F; }`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila">' + PROY + '<span class="mv-cuenta" role="status"></span></div><div class="di-h">' + C.historias.map((h, i) => '<div data-i="' + i + '"><p>' + esc(h.texto) + '</p><div class="mv-opc" role="group" aria-label="Qué problema es">' + Object.entries(C.problemas).map(([k, t]) => '<button type="button" class="mv-b" data-k="' + k + '" aria-pressed="false">' + esc(t) + '</button>').join("") + '</div><p class="di-c" aria-live="polite"></p></div>').join("") + "</div>");
  const bien = new Set(), cuenta = () => { q(".mv-cuenta").textContent = bien.size + " de " + C.historias.length; };
  el.querySelectorAll("[data-i]").forEach(d => d.addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (!b) return; const h = C.historias[+d.dataset.i], ok = b.dataset.k === h.es; d.querySelectorAll("[data-k]").forEach(x => x.setAttribute("aria-pressed", String(x === b))); d.classList.toggle("si", ok); ok ? bien.add(d.dataset.i) : bien.delete(d.dataset.i); const t = d.querySelector(".di-c"); t.classList.toggle("no", !ok); t.innerHTML = md(ok ? "**Justo.** " + h.clave : "**No.** Quita los nombres: ¿qué se elige, y qué lo impide?"); cuenta(); })); cuenta();
}
export default { render({ model, el }) { monta(lee(model, ["problemas", "historias"]), el); } };
