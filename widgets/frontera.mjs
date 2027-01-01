// frontera.mjs · Buscar por mitades sin lista: el primer número que cumple algo, preguntando lo menos posible (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","grupos":[32,27,18,25],"dias":10}
import { md, lee, marco, tira, PROY } from "./base.mjs";
const CSS = `
.fr-g{ display:grid; grid-template-columns:repeat(16,minmax(0,1fr)); gap:4px; } @container (max-width:560px){ .fr-g{ grid-template-columns:repeat(8,minmax(0,1fr)); } } .fr-g button{ height:38px; padding:0; border:1.5px solid var(--tinta); border-radius:0; background:#fff; color:var(--tinta); font:600 14px/1 var(--mono); cursor:pointer; } .fr-g .no{ background:var(--rosa); border-color:var(--acento); } .fr-g .si{ background:var(--verdef); border-color:var(--verde); } .fr-g .no.yo{ background:var(--acento); color:#fff; } .fr-g .si.yo{ background:var(--verde); color:#fff; } .fr-g button:disabled{ cursor:default; opacity:1; } .fr-g .es{ outline:3px solid var(--tinta); outline-offset:1px; }
.fr-t{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px 18px; min-height:130px; align-content:start; } .fr-t .mv-tira{ height:28px; } .fr-t .mv-tira span{ font-size:13px; } @container (max-width:560px){ .fr-t{ grid-template-columns:minmax(0,1fr); min-height:226px; } } .fr-l{ display:flex; gap:6px 18px; flex-wrap:wrap; font-size:14px; color:var(--sub); } .fr-l i{ display:inline-block; width:14px; height:14px; margin-right:6px; vertical-align:-2px; background:var(--rosa); border:1.5px solid var(--acento); } .fr-l i.b{ background:var(--verdef); border-color:var(--verde); }
`;
function monta(C, el) {
  const G = C.grupos, M = Math.max(...G), dias = k => G.reduce((s, g) => s + Math.ceil(g / k), 0), trozos = (g, k) => Array.from({ length: Math.ceil(g / k) }, (_, i) => Math.min(k, g - i * k));
  const q = marco(el, C, CSS, '<div class="fr-g" role="group" aria-label="Exámenes al día"></div><div class="fr-l"><span><i></i>No llega</span><span><i class="b"></i>Llega</span></div><p class="mv-narr" aria-live="polite"></p><div class="fr-t"></div><div class="mv-fila"><button type="button" class="mv-b fr-z">Empezar otra vez</button>' + PROY + '<span class="mv-cuenta"></span></div>');
  let no = 0, si = M, H = [], k = null;                 // no: el mayor que se sabe que no llega. si: el menor que se sabe que sí
  function pinta() {
    const fin = si === no + 1;
    q(".fr-g").innerHTML = Array.from({ length: M }, (_, i) => i + 1).map(x => { const c = x <= no ? "no" : x >= si ? "si" : ""; return '<button type="button" data-k="' + x + '" class="' + c + (H.includes(x) ? " yo" : "") + (fin && x === si ? " es" : "") + '"' + (c && !H.includes(x) && x !== M ? " disabled" : "") + ' aria-label="' + x + " al día" + (c ? c === "si" ? ": llega" : ": no llega" : "") + '">' + x + "</button>"; }).join("");
    const d = k && dias(k), libres = si - no - 1;
    q(".mv-narr").innerHTML = md(!k ? "Con " + M + " al día llega de sobra: un día por grupo. ¿Y con menos? Toca un número para probarlo." : "Con " + k + " al día hacen falta " + d + " días, y hay " + C.dias + ". " + (d <= C.dias ? "**Llega**, y con más también." : "**No llega**, y con menos tampoco.") + (fin ? " La frontera está entre el " + no + " y el " + si + ": **la respuesta es " + si + "**." : " " + (libres === 1 ? "Queda 1" : "Quedan " + libres) + " por saber."));
    const u = k || M; q(".fr-t").innerHTML = G.map((g, i) => tira("Grupo " + "ABCDEFG"[i] + ", " + g + " exámenes: " + Math.ceil(g / u) + (g <= u ? " día" : " días"), trozos(g, u), g, dias(u) <= C.dias ? "bien" : "")).join("");
    q(".mv-cuenta").textContent = H.length ? H.length + (H.length === 1 ? " pregunta" : " preguntas") + (fin ? H.length <= 5 ? ". Con menos de 5 no se puede asegurar." : ". Se puede con 5." : "") : ""; q(".fr-z").disabled = !H.length;
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.classList.contains("fr-z")) { no = 0; si = M; H = []; k = null; } else if (b.dataset.k) { k = +b.dataset.k; if (!H.includes(k) && k > no && k < si) H.push(k); if (dias(k) <= C.dias) si = Math.min(si, k); else no = Math.max(no, k); } else return; pinta(); if (b.dataset.k) q('[data-k="' + b.dataset.k + '"]').focus({ preventScroll: true }); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, ["grupos", "dias"]), el); } };
