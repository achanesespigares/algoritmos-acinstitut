// adivina.mjs · Una pregunta que se contesta antes de ver el resultado, y el resultado en barras (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","pregunta":"…","opciones":["…"],"acierto":2,"barras":[{"nombre":"…","n":6803,"texto":"6803"}],"maximo":10000,"nota":"…"}
import { esc, md, lee, marco } from "./base.mjs";
const CSS = `.ad-q{ font:700 17px/1.35 var(--titulo); } .ad-b{ display:grid; gap:12px; } .ad-b[hidden]{ display:none; } .ad-b h6{ margin:0 0 4px; display:flex; justify-content:space-between; gap:12px; font:600 14.5px/1.35 var(--titulo); color:var(--tinta); } .ad-b h6 span:last-child{ font-variant-numeric:tabular-nums; text-align:right; } .ad-b i{ display:block; height:18px; background:var(--fondo); border:1px solid var(--fila); } .ad-b i::before{ content:""; display:block; height:100%; width:var(--w); background:var(--acento); }`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<p class="ad-q"></p><div class="mv-opc" role="group" aria-label="Tu respuesta">' + C.opciones.map((o, i) => '<button type="button" class="mv-b" data-o="' + i + '">' + esc(o) + '</button>').join("") + '</div><p class="mv-narr" aria-live="polite">Elige antes de mirar.</p><div class="ad-b" hidden>' + C.barras.map(b => "<div><h6><span>" + esc(b.nombre) + "</span><span>" + esc(b.texto) + '</span></h6><i style="--w:' + (b.n / C.maximo * 100) + '%"></i></div>').join("") + "</div>");
  q(".ad-q").textContent = C.pregunta;
  el.querySelectorAll("[data-o]").forEach(b => b.addEventListener("click", () => { const i = +b.dataset.o; el.querySelectorAll("[data-o]").forEach(x => x.setAttribute("aria-pressed", String(x === b))); q(".ad-b").hidden = false; q(".mv-narr").innerHTML = md((i === C.acierto ? "**Justo.** " : "**No: " + C.opciones[C.acierto].replace(/^./, c => c.toLowerCase()) + ".** ") + C.nota); }));
}
export default { render({ model, el }) { monta(lee(model, ["pregunta", "opciones", "acierto", "barras", "maximo", "nota"]), el); } };
