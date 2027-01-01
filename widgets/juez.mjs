// juez.mjs · Un programa rápido contra otro que lo prueba todo, con listas inventadas al momento (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","desde":-9,"hasta":20,"cuantos":4}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `.ju-l{ font:600 19px/1.4 var(--mono); min-height:27px; } .ju-g{ display:flex; flex-wrap:wrap; gap:3px; min-height:18px; } .ju-g i{ width:15px; height:15px; background:var(--verdef); border:1.5px solid var(--verde); } .ju-g .mal{ background:var(--acento); border-color:var(--acento); } .ju-d{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px; } .ju-d div div:last-child{ padding:9px 12px; font:700 20px/1.3 var(--mono); min-height:45px; }`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><button type="button" class="mv-b prim ju-1">Una lista</button><button type="button" class="mv-b ju-x">Hasta que falle</button>' + PROY + '</div><p class="ju-l"></p><div class="ju-d"><div class="mv-caja"><div class="mv-barra vino"><span>El rápido</span></div><div class="ju-r"></div></div><div class="mv-caja"><div class="mv-barra"><span>El que lo prueba todo</span></div><div class="ju-s"></div></div></div><p class="mv-narr" aria-live="polite"></p><div class="ju-g" role="img" aria-label="Listas probadas"></div>');
  let H = [], u = null; const men = x => String(x).replace("-", "−");
  const rapido = l => { const o = [...l].sort((a, b) => a - b); return o[o.length - 1] * o[o.length - 2]; }, lento = l => { let m = -Infinity; l.forEach((x, i) => l.slice(0, i).forEach(y => { m = Math.max(m, x * y); })); return m; };
  const una = () => { const l = Array.from({ length: C.cuantos }, () => C.desde + Math.floor(Math.random() * (C.hasta - C.desde + 1))); u = { l, r: rapido(l), s: lento(l) }; H.push(u.r === u.s); };
  function pinta() {
    q(".ju-l").textContent = u ? "[" + u.l.map(men).join(", ") + "]" : ""; q(".ju-r").textContent = u ? men(u.r) : ""; q(".ju-s").textContent = u ? men(u.s) : "";
    const bien = H.filter(Boolean).length; q(".mv-narr").innerHTML = md(!u ? "Las listas se inventan ahora mismo. A ti te saldrán otras." : u.r === u.s ? "Dicen lo mismo. " + (bien === 1 ? "Va 1 acierto." : "Van " + bien + " aciertos.") : "**Ha fallado**, en el intento " + H.length + ". Multiplica tú los dos números que más te convengan.");
    q(".ju-g").innerHTML = H.slice(-120).map(x => "<i" + (x ? "" : ' class="mal"') + "></i>").join("");
  }
  q(".ju-1").addEventListener("click", () => { una(); pinta(); }); q(".ju-x").addEventListener("click", () => { H = []; do una(); while (H[H.length - 1] && H.length < 1000); pinta(); }); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["desde", "hasta", "cuantos"]), el); } };
