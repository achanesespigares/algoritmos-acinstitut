// turnos.mjs · Una ventanilla que atiende al primero que llegó, o al último: cuánto espera cada uno (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","nombres":["Ana","Luis","Marta","Pau","Zoe","Iker"],"llegan":[0,1,2,3,4,5],"dura":3}
import { esc, md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.tw-g{ display:grid; grid-template-columns:58px minmax(0,1fr) 62px; gap:7px 10px; align-items:center; } .tw-g b{ font:600 14px/1.2 var(--titulo); } .tw-g em{ font:600 13.5px/1.2 var(--mono); font-style:normal; text-align:right; white-space:nowrap; } .tw-g .peor{ color:var(--acento); } .tw-g h6{ margin:0; font:600 12.5px/1.3 var(--titulo); color:var(--banda); } .tw-g h6:last-of-type{ text-align:right; }
.tw-b{ position:relative; height:28px; background:var(--fondo); } .tw-b i{ position:absolute; top:0; bottom:0; left:calc(var(--a)*100%/var(--t)); width:calc(var(--b)*100%/var(--t)); } .tw-b .es{ background:repeating-linear-gradient(135deg,var(--rosa) 0 5px,#fff 5px 9px); border:1.5px solid var(--acento); } .tw-b .ac{ background:var(--verde); } .tw-l{ display:flex; flex-wrap:wrap; gap:6px 16px; font-size:14px; } .tw-l span::before{ content:""; display:inline-block; width:14px; height:14px; margin-right:6px; vertical-align:-2px; border:1.5px solid var(--acento); background:repeating-linear-gradient(135deg,var(--rosa) 0 4px,#fff 4px 7px); } .tw-l .ac::before{ background:var(--verde); border-color:var(--verde); }
`;
export const atiende = (llegan, dura, ultimo) => { const S = [], E = []; let t = 0, i = 0; while (S.length < llegan.length) { while (i < llegan.length && llegan[i] <= t) E.push(i++); if (!E.length) { t = llegan[i]; continue; } const k = ultimo ? E.pop() : E.shift(); S.push([k, t, t - llegan[k]]); t += dura; } return S; };
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-opc" role="group" aria-label="A quién se atiende"><button type="button" class="mv-b" data-u="0">Al primero que llegó</button><button type="button" class="mv-b" data-u="1">Al último que llegó</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="tw-g"></div><p class="tw-l"><span>Espera</span><span class="ac">Lo atienden</span></p>');
  let u = 0; const min = n => n + (n === 1 ? " minuto" : " minutos");
  function pinta() {
    const S = atiende(C.llegan, C.dura, u), T = Math.max(...S.map(s => s[1])) + C.dura, W = S.map(s => s[2]), M = Math.max(...W), media = W.reduce((a, b) => a + b, 0) / W.length, quien = S.find(s => s[2] === M)[0];
    el.querySelectorAll("[data-u]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.u === u)));
    q(".mv-narr").innerHTML = md("Pasan en este orden: " + S.map(s => C.nombres[s[0]]).join(", ") + ". De media esperan **" + min(media) + "**. Quien más espera es " + C.nombres[quien] + ": **" + min(M) + "**.");
    q(".tw-g").innerHTML = "<h6>Llegan</h6><h6>Cada uno llega un minuto después del anterior</h6><h6>Espera</h6>" + C.llegan.map((a, k) => { const s = S.find(x => x[0] === k); return "<b>" + esc(C.nombres[k]) + '</b><div class="tw-b" style="--t:' + T + '">' + (s[2] ? '<i class="es" style="--a:' + a + ";--b:" + s[2] + '"></i>' : "") + '<i class="ac" style="--a:' + s[1] + ";--b:" + C.dura + '"></i></div><em class="' + (s[2] === M ? "peor" : "") + '">' + s[2] + " min</em>"; }).join("");
  }
  el.addEventListener("click", e => { const b = e.target.closest("[data-u]"); if (b) { u = +b.dataset.u; pinta(); } }); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["nombres", "llegan", "dura"]), el); } };
