// candado.mjs · Las mil claves de un candado, y las que quedan con cada pista (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","pistas":["suma20","doble","distintas"]}
import { esc, md, lee, marco, PROY } from "./base.mjs";
const PISTAS = { suma20: ["Suman 20", (a, b, c) => a + b + c === 20], doble: ["La del medio es el doble de la primera", (a, b) => b === 2 * a], distintas: ["Las tres son distintas", (a, b, c) => a !== b && b !== c && a !== c] };
const CSS = `.cn-g{ display:grid; grid-template-columns:repeat(40,minmax(0,1fr)); gap:2px; } .cn-g i{ display:block; aspect-ratio:1; background:var(--acento); } .cn-g .no{ background:var(--fila); opacity:.55; } @container (max-width:560px){ .cn-g{ grid-template-columns:repeat(25,minmax(0,1fr)); } } .cn-s{ display:flex; flex-wrap:wrap; gap:6px 8px; min-height:30px; } .cn-s span{ font:600 15px/1 var(--mono); padding:6px 9px; border:1.5px solid var(--acento); background:var(--rosa); }`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-opc" role="group" aria-label="Pistas">' + C.pistas.map(k => '<button type="button" class="mv-b" data-k="' + k + '" aria-pressed="false">' + esc(PISTAS[k][0]) + "</button>").join("") + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="cn-s"></div><div class="cn-g" role="img" aria-label="Mil casillas, una por clave">' + "<i></i>".repeat(1000) + "</div>"), S = new Set(), I = el.querySelectorAll(".cn-g i");
  function pinta() {
    const V = []; I.forEach((x, n) => { const a = Math.floor(n / 100), b = Math.floor(n / 10) % 10, c = n % 10, ok = [...S].every(k => PISTAS[k][1](a, b, c)); x.classList.toggle("no", !ok); if (ok) V.push("" + a + b + c); });
    el.querySelectorAll("[data-k]").forEach(b => b.setAttribute("aria-pressed", String(S.has(b.dataset.k))));
    q(".mv-narr").innerHTML = md(!S.size ? "Mil claves, de la 000 a la 999. Sin pistas, valen todas." : V.length === 1 ? "De mil, **queda una**: la " + V[0] + "." : "De mil, quedan **" + V.length + "**."); q(".cn-s").innerHTML = V.length <= 40 ? V.map(x => "<span>" + x + "</span>").join("") : "";
  }
  el.querySelectorAll("[data-k]").forEach(b => b.addEventListener("click", () => { const k = b.dataset.k; S.has(k) ? S.delete(k) : S.add(k); pinta(); })); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["pistas"]), el); } };
