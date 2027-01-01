// cajas.mjs · Meter cosas que pesan en las menos cajas posibles (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","cosas":[6,3],"cabe":10}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.cs-s, .cs-c{ display:flex; flex-wrap:wrap; gap:6px; } .cs-s{ min-height:46px; } .cs-k{ min-width:44px; min-height:44px; padding:0 8px; border:2px solid var(--tinta); border-radius:6px; background:var(--rosa); font:700 16px/1 var(--mono); color:var(--tinta); cursor:pointer; } .cs-k[aria-pressed=true]{ background:var(--acento); border-color:var(--acento); color:#fff; }
.cs-c{ gap:10px; align-items:flex-end; } .cs-b{ width:62px; padding:0; border:0; background:none; font:600 12px/1.3 var(--titulo); color:var(--banda); cursor:pointer; text-align:center; } .cs-b:disabled{ cursor:default; } .cs-b > span{ display:flex; flex-direction:column-reverse; height:130px; border:2px solid var(--tinta); border-top-style:dashed; background:#fff; } .cs-b i{ flex:none; display:grid; place-items:center; height:calc(var(--v)*100%); border-top:1.5px solid var(--tinta); background:var(--rosa); color:var(--tinta); font:700 12px/1 var(--mono); font-style:normal; } .cs-b.nueva > span{ border-style:dashed; border-color:var(--filete); place-content:center; font:400 26px/1 var(--titulo); } .cs-n{ font:600 15px/1.4 var(--titulo); }
`;
// Cada cosa, en la primera caja en la que quepa. Si no cabe en ninguna, una caja nueva
export function primera(cosas, cabe) { const B = []; for (const x of cosas) { const b = B.find(c => c.reduce((a, y) => a + y, 0) + x <= cabe); if (b) b.push(x); else B.push([x]); } return B; }
export const grandes = (cosas, cabe) => primera([...cosas].sort((a, b) => b - a), cabe);
export const alMenos = (cosas, cabe) => Math.ceil(cosas.reduce((a, b) => a + b, 0) / cabe);
function monta(C, el) {
  const pesa = C.cosas.reduce((a, b) => a + b, 0), min = alMenos(C.cosas, C.cabe), q = marco(el, C, CSS, '<div class="cs-s" role="group" aria-label="Cosas sin meter"></div><p class="mv-narr" aria-live="polite"></p><div class="cs-c" role="group" aria-label="Cajas"></div><p class="cs-n"></p><div class="mv-fila"><button type="button" class="mv-b prim" data-h="orden">Por orden</button><button type="button" class="mv-b" data-h="grandes">Las grandes primero</button><button type="button" class="mv-b" data-h="nuevo">Empezar otra vez</button>' + PROY + "</div>");
  let F, B, s, t; const ini = () => { F = C.cosas.slice(); B = []; s = -1; t = "Toca una cosa, y después la caja. En cada una caben " + C.cabe + " kg."; }, suma = b => b.reduce((a, x) => a + x, 0), cajas = k => k + (k === 1 ? " caja" : " cajas");
  const fin = () => B.length === min ? "**" + cajas(B.length) + ". Con menos no se puede**: todo pesa " + pesa + " kg, y en " + (min - 1) + " caben " + (min - 1) * C.cabe + "." : "**" + cajas(B.length) + ".** ¿Se podrá con menos? Como poco hacen falta " + min + ".";
  function pinta() { q(".cs-s").innerHTML = F.map((x, i) => '<button type="button" class="cs-k" data-x="' + i + '" aria-pressed="' + (i === s) + '" aria-label="' + x + ' kilos">' + x + "</button>").join("") || "<span>Todo metido.</span>";
    q(".cs-c").innerHTML = B.map((b, j) => '<button type="button" class="cs-b" data-b="' + j + '" aria-label="Caja ' + (j + 1) + ", " + suma(b) + ' kilos"><span>' + b.map(x => '<i style="--v:' + x / C.cabe + '">' + x + "</i>").join("") + "</span>" + suma(b) + " kg</button>").join("") + (F.length ? '<button type="button" class="cs-b nueva" data-b="' + B.length + '" aria-label="Una caja nueva"><span>+</span>nueva</button>' : "");
    q(".cs-n").textContent = "Cajas: " + B.length + " · Como poco, " + min; q(".mv-narr").innerHTML = md(t); }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; const d = b.dataset;
    if (d.h === "nuevo") ini(); else if (d.h === "orden") { B = primera(C.cosas, C.cabe); F = []; t = "Por orden, cada una en la primera caja en la que cabe: " + fin(); } else if (d.h === "grandes") { B = grandes(C.cosas, C.cabe); F = []; t = "Empezando por las que más pesan: " + fin(); }
    else if (d.x !== undefined) { s = s === +d.x ? -1 : +d.x; t = s < 0 ? "Toca una cosa, y después la caja." : "Ahora toca una caja para los " + F[s] + " kg."; }
    else if (d.b !== undefined) { const j = +d.b; if (s < 0) { if (j < B.length) { F.push(B[j].pop()); if (!B[j].length) B.splice(j, 1); t = "Sacada la última de esa caja."; } else t = "Primero toca una cosa."; } else { const x = F[s], c = B[j] || []; if (suma(c) + x > C.cabe) t = "**No cabe.** En esa caja van " + suma(c) + " kg."; else { if (!B[j]) B.push(c); c.push(x); F.splice(s, 1); s = -1; t = F.length ? "Bien. " + (F.length === 1 ? "Queda 1." : "Quedan " + F.length + ".") : fin(); } } } else return; pinta(); });
  ini(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["cosas", "cabe"]), el); } };
