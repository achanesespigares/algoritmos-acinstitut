// calles.mjs · De casa al instituto por una cuadrícula con obras: cada esquina suma dos (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","filas":5,"columnas":6,"obras":[[1,2]]}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.ca-t{ display:grid; grid-template-columns:repeat(var(--n),minmax(0,1fr)); gap:6px; max-width:480px; } .ca-t button{ aspect-ratio:1.15; min-width:0; padding:0; border:2px solid var(--tinta); border-radius:6px; background:#fff; color:var(--tinta); font:600 17px/1 var(--mono); cursor:pointer; } .ca-t button:not(.va):not(.obra):hover{ background:var(--suave); } .ca-t .obra{ background:repeating-linear-gradient(135deg,var(--tinta) 0 5px,#fff 5px 10px); color:transparent; } .ca-t .va{ background:var(--acento); border-color:var(--acento); color:#fff; } .ca-t .de{ background:var(--rosa); border-color:var(--acento); } .ca-t .casa,.ca-t .meta{ border-width:3px; } .ca-t small{ display:block; font:600 11px/1.1 var(--titulo); }
@container (max-width:560px){ .ca-t{ gap:4px; } .ca-t button{ font-size:15px; } .ca-t small{ font-size:9.5px; } }
`;
export const cuenta = (F, K, O) => { const V = []; for (let i = 0; i < F * K; i++) { const f = Math.floor(i / K), c = i % K; V[i] = O.has(i) ? 0 : i ? (f ? V[i - K] : 0) + (c ? V[i - 1] : 0) : 1; } return V; };
function monta(C, el) {
  const F = C.filas, K = C.columnas, q = marco(el, C, CSS, '<div class="mv-opc" role="group" aria-label="Qué hace al tocar una esquina"><button type="button" class="mv-b" data-m="ver">¿De dónde sale?</button><button type="button" class="mv-b" data-m="obra">Poner y quitar obras</button></div><p class="mv-narr" aria-live="polite"></p><div class="ca-t" style="--n:' + K + '"></div><div class="mv-fila"><button type="button" class="mv-b ca-z">Como estaba</button>' + PROY + "</div>");
  let O, m = "ver", t = null; const nuevo = () => { O = new Set(C.obras.map(([f, c]) => f * K + c)); t = null; };
  function pinta() {
    const V = cuenta(F, K, O), u = F * K - 1, de = t === null ? [] : [t >= K ? t - K : -1, t % K ? t - 1 : -1].filter(x => x >= 0);
    el.querySelectorAll("[data-m]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.m === m)));
    q(".mv-narr").innerHTML = md(t === null ? "Solo se puede ir a la derecha o hacia abajo. Hay **" + V[u] + (V[u] === 1 ? " camino**" : " caminos**") + " de casa al instituto. " + (m === "ver" ? "Toca una esquina para ver de dónde sale su número." : "Toca una esquina para cortarla.") : O.has(t) ? "Está en obras: por aquí no pasa nadie." : !t ? "Es tu casa: se empieza aquí, de una sola manera." : de.length === 1 ? "A esta esquina solo se llega por un lado. Los mismos caminos que la de al lado: " + V[t] + "." : "Se llega desde arriba, de " + V[de[0]] + (V[de[0]] === 1 ? " manera" : " maneras") + ", o desde la izquierda, de " + V[de[1]] + ". " + V[de[0]] + " + " + V[de[1]] + " = **" + V[t] + "**.");
    q(".ca-t").innerHTML = V.map((v, i) => '<button type="button" data-i="' + i + '" class="' + (O.has(i) ? "obra" : "") + (i === t ? " va" : de.includes(i) && !O.has(i) ? " de" : "") + (i ? i === u ? " meta" : "" : " casa") + '" aria-label="' + (O.has(i) ? "En obras" : (i ? i === u ? "El instituto: " : "Esquina: " : "Casa: ") + v + (v === 1 ? " camino" : " caminos")) + '">' + (i === 0 ? "<small>casa</small>" : i === u ? "<small>instituto</small>" : "") + v + "</button>").join("");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.m) { m = b.dataset.m; t = null; } else if (b.classList.contains("ca-z")) nuevo(); else if (b.dataset.i) { const i = +b.dataset.i; if (m === "ver") t = t === i ? null : i; else if (i && i !== F * K - 1) O.has(i) ? O.delete(i) : O.add(i); } else return; pinta(); });
  nuevo(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["filas", "columnas", "obras"]), el); } };
