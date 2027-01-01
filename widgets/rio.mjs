// rio.mjs · El lobo, la cabra y la col, con el mapa de las situaciones (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…"}
import { md, lee, marco, plano, PROY } from "./base.mjs";
const CSS = `
.io-o{ display:grid; grid-template-columns:1fr 34px 1fr; gap:0; min-height:150px; } .io-o > div{ border:2px solid var(--tinta); padding:10px; display:flex; flex-direction:column; gap:6px; } .io-o h6{ margin:0; font:600 13px/1.3 var(--titulo); color:var(--banda); } .io-o .agua{ border-left:0; border-right:0; padding:0; background:repeating-linear-gradient(0deg,#DCE8EE 0 7px,#C9DBE4 7px 14px); } .io-o span{ padding:5px 9px; border:1.5px solid var(--tinta); border-radius:6px; font:600 14px/1.2 var(--titulo); width:max-content; max-width:100%; } .io-o .yo{ background:var(--acento); border-color:var(--acento); color:#fff; }
.io-m{ height:150px; } .io-m i{ display:block; width:18px; height:18px; border:2px solid var(--tinta); border-radius:50%; background:#fff; } .io-m .pas{ background:var(--verdef); border-color:var(--verde); } .io-m .aqui{ width:26px; height:26px; background:var(--acento); border-color:var(--acento); } .io-m .meta{ border-width:5px; }
.io-p{ font:600 13.5px/1.4 var(--titulo); display:flex; justify-content:space-between; gap:10px; }
`;
// Una situación: en qué orilla están el barquero, el lobo, la cabra y la col (0, la de salida; 1, la otra)
export const vale = ([b, l, c, k]) => c === b || (c !== l && c !== k);
export const cruza = (s, q) => s[q] !== s[0] ? null : s.map((x, i) => i === 0 || i === q ? 1 - s[0] : x);
export const vecinas = s => [0, 1, 2, 3].map(q => cruza(s, q)).filter(x => x && vale(x));
// Todas las situaciones a las que se puede llegar, con los viajes que hacen falta, y las líneas que las unen
export function mapa() { const D = { "0000": 0 }, L = [], C = [[0, 0, 0, 0]]; while (C.length) { const s = C.shift(), k = s.join(""); for (const v of vecinas(s)) { const j = v.join(""); if (!(j in D)) { D[j] = D[k] + 1; C.push(v); } if (!L.some(([a, b]) => a === j && b === k)) L.push([k, j]); } } return { D, L }; }
const QUE = ["Barquero", "Lobo", "Cabra", "Col"], BOT = ["Cruzar solo", "Llevar al lobo", "Llevar a la cabra", "Llevar la col"];
function monta(C, el) {
  const { D, L } = mapa(), max = Math.max(...Object.values(D)), P = {}; for (let d = 0; d <= max; d++) { const de = k => (L.find(([, j]) => j === k) || [""])[0], K = Object.keys(D).filter(k => D[k] === d).sort((a, b) => (P[de(a)] || [0, 0])[1] - (P[de(b)] || [0, 0])[1]); K.forEach((k, i) => { P[k] = [5 + d * 90 / max, K.length < 2 ? 50 : i ? 82 : 18]; }); }
  const q = marco(el, C, CSS, '<div class="mv-fila">' + BOT.map((b, i) => '<button type="button" class="mv-b" data-q="' + i + '">' + b + "</button>").join("") + '<button type="button" class="mv-b" data-h="nuevo">Empezar otra vez</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="io-o"></div><p class="io-p"><span>El mapa de las situaciones</span><span class="io-n"></span></p><div class="mv-pl io-m" role="img" aria-label="Las diez situaciones permitidas, unidas por los viajes posibles"></div>');
  let v, t; const nuevo = () => { v = [[0, 0, 0, 0]]; t = "En la barca caben el barquero y uno más. El lobo no puede quedarse solo con la cabra, ni la cabra con la col."; };
  function pinta() {
    const s = v[v.length - 1], k = s.join(""), fin = k === "1111", pas = new Set(v.map(x => x.join(""))), L2 = new Set(v.slice(1).map((x, i) => [x.join(""), v[i].join("")].sort().join()));
    q(".mv-narr").innerHTML = md(t); el.querySelectorAll("[data-q]").forEach(b => { b.disabled = fin || s[+b.dataset.q] !== s[0]; }); const lado = o => QUE.map((n, i) => s[i] === o ? '<span class="' + (i ? "" : "yo") + '">' + n + "</span>" : "").join("");
    q(".io-o").innerHTML = "<div><h6>Esta orilla</h6>" + lado(0) + '</div><div class="agua"></div><div><h6>La otra</h6>' + lado(1) + "</div>"; q(".io-n").textContent = v.length - 1 + (v.length === 2 ? " viaje" : " viajes");
    q(".io-m").innerHTML = plano(P, L.map(([a, b]) => ({ a, b, clase: L2.has([a, b].sort().join()) ? "va" : "" })), x => '<i class="' + (x === k ? "aqui" : pas.has(x) ? "pas" : "") + (x === "1111" && x !== k ? " meta" : "") + '"></i>');
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b || b.disabled) return; if (b.dataset.h === "nuevo") nuevo(); else if (b.dataset.q) { const n = cruza(v[v.length - 1], +b.dataset.q); if (!vale(n)) t = "**Eso no.** " + (n[1] === n[2] ? "El lobo se quedaría solo con la cabra" + (n[3] === n[2] ? ", y la cabra con la col." : ".") : "La cabra se quedaría sola con la col."); else { const ya = v.some(x => x.join() === n.join()); v.push(n); t = n.join("") === "1111" ? "**¡Todos al otro lado!** En " + (v.length - 1) + " viajes." + (v.length - 1 > max ? " Se puede con " + max + "." : " Con menos no se puede.") : ya ? "Has vuelto a una situación en la que ya habías estado." : "Vale. En el mapa, te has movido a otro punto."; } } else return; pinta(); });
  nuevo(); pinta();
}
export default { render({ model, el }) { monta(lee(model, []), el); } };
