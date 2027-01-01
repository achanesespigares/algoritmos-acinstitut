// metro.mjs · Un plano de metro: el mejor camino, según qué se cuente, y qué pasa si cierra una estación (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","sitios":{"Faro":[7,72,"b"]},"lineas":{"1":["Playa",1,"Mercado"]},"cambio":4,"de":"Faro","a":"Feria"}
// Cada sitio lleva dónde va su nombre: a, arriba; b, abajo; i, izquierda; d, derecha; c, arriba a la derecha; e, arriba a la izquierda; f, abajo a la derecha. Con «obras», al tocar una estación se cierra.
import { esc, md, lee, marco, plano, PROY } from "./base.mjs";
const CSS = `
.me-d{ height:390px; max-width:620px; margin:6px 10px 14px; } .me-d .mv-pls path{ stroke-width:6; stroke:var(--k); opacity:1; } .me-d .l1{ --k:#7A1F36; } .me-d .l2{ --k:#1E6B52; } .me-d .l3{ --k:#C99A1E; } .me-d .l4{ --k:#3D6C8C; } .me-d .mv-pls .pal{ opacity:.25; } .me-d .mv-pls .ruta{ stroke-width:10; } .me-d .mv-pls .rota{ stroke:var(--filete); stroke-dasharray:2 6; stroke-width:3; }
.me-d .n{ position:relative; display:block; width:24px; height:24px; padding:0; border:3px solid var(--tinta); border-radius:50%; background:#fff; cursor:pointer; } .me-d .n::after{ content:""; position:absolute; inset:-11px; } .me-d .n.en{ background:var(--tinta); } .me-d .n.pun{ background:var(--acento); border-color:var(--acento); box-shadow:0 0 0 3px #fff, 0 0 0 5px var(--acento); } .me-d .n.cer{ border-color:var(--filete); background:repeating-linear-gradient(45deg,#fff 0 3px,var(--filete) 3px 5px); } .me-d .n.sue{ background:#F6DE9E; }
.me-d .n i{ position:absolute; font:600 12.5px/1.1 var(--titulo); font-style:normal; color:var(--tinta); background:#ffffffe0; padding:1px 2px; white-space:nowrap; } .me-d .pb{ top:calc(100% + 5px); left:50%; transform:translateX(-50%); } .me-d .pa{ bottom:calc(100% + 3px); left:50%; transform:translateX(-50%); } .me-d .pun .pb{ top:calc(100% + 9px); } .me-d .pc{ left:100%; bottom:100%; } .me-d .pe{ right:calc(100% - 8px); bottom:calc(100% + 5px); } .me-d .pf{ left:100%; top:100%; } .me-d .pi{ right:calc(100% + 4px); top:1px; } .me-d .pd{ left:calc(100% + 4px); top:1px; }
.me-d .km{ padding:1px 4px; border-radius:4px; background:#fff; font:600 12px/1.1 var(--mono); color:var(--sub); } .me-k{ display:flex; flex-wrap:wrap; gap:6px 14px; font-size:14px; } .me-k span::before{ content:""; display:inline-block; width:22px; height:6px; margin-right:6px; vertical-align:3px; background:var(--k); } .me-k .l1{ --k:#7A1F36; } .me-k .l2{ --k:#1E6B52; } .me-k .l3{ --k:#C99A1E; } .me-k .l4{ --k:#3D6C8C; }
.me-c{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:6px; } .me-c button{ display:grid; gap:4px; align-content:start; padding:9px 6px; border:2px solid var(--tinta); border-radius:8px; background:#fff; color:var(--tinta); font:600 13px/1.25 var(--titulo); cursor:pointer; text-align:center; } .me-c small{ font:500 13px/1.4 var(--texto); } .me-c b{ font-weight:700; } .me-c [aria-pressed=true]{ background:var(--tinta); color:#fff; }
`;
export const tramos = C => Object.entries(C.lineas).flatMap(([l, L]) => L.filter((_, i) => i % 2).map((m, i) => ({ linea: l, a: L[2 * i], b: L[2 * i + 2], minutos: m })));
const de = (C, e) => Object.keys(C.lineas).filter(l => C.lineas[l].includes(e));
// La mejor ruta. Cada punto es una estación y una línea: el andén. «que»: paradas, minutos o cambios
export function ruta(C, sale, llega, que, sin = null) {
  const T = tramos(C).filter(t => t.a !== sin && t.b !== sin), coste = r => que === "paradas" ? r.paradas * 1000 + r.minutos : que === "minutos" ? r.minutos * 1000 + r.cambios : r.cambios * 1000 + r.minutos;
  let P = de(C, sale).map(l => ({ paradas: 0, cambios: 0, minutos: 0, pasos: [[sale, l]] })); const V = new Set(), clave = ([e, l]) => e + "|" + l;
  while (P.length) { P.sort((x, y) => coste(x) - coste(y)); const r = P.shift(), [e, l] = r.pasos[r.pasos.length - 1]; if (V.has(clave([e, l]))) continue; V.add(clave([e, l])); if (e === llega) return r;
    for (const t of T) if (t.linea === l && (t.a === e || t.b === e)) { const o = t.a === e ? t.b : t.a; if (!V.has(clave([o, l]))) P.push({ paradas: r.paradas + 1, cambios: r.cambios, minutos: r.minutos + t.minutos, pasos: [...r.pasos, [o, l]] }); }
    for (const k of de(C, e)) if (k !== l && !V.has(clave([e, k]))) P.push({ paradas: r.paradas, cambios: r.cambios + 1, minutos: r.minutos + C.cambio, pasos: [...r.pasos, [e, k]] }); }
  return null;
}
// En cuántos trozos queda el plano si se cierra una estación
export function trozos(C, sin) { const F = new Set(Object.keys(C.sitios).filter(e => e !== sin)), T = tramos(C).filter(t => t.a !== sin && t.b !== sin), R = []; while (F.size) { const q = [[...F][0]], t = []; F.delete(q[0]); while (q.length) { const e = q.pop(); t.push(e); for (const x of T) { const o = x.a === e ? x.b : x.b === e ? x.a : null; if (o && F.has(o)) { F.delete(o); q.push(o); } } } R.push(t); } return R.sort((a, b) => a.length - b.length); }
// Lo que se tarda de media, entre todas las parejas que siguen unidas y no pasan por la cerrada
export function media(C, sin, quita) { const E = Object.keys(C.sitios).filter(e => e !== sin); let s = 0, n = 0; E.forEach((a, i) => E.slice(i + 1).forEach(b => { const r = ruta(C, a, b, "minutos", quita ? sin : null); if (r) { s += r.minutos; n++; } })); return s / n; }
const QUE = { paradas: "Menos paradas", minutos: "Menos minutos", cambios: "Menos transbordos" }, junta = l => l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " y " + l[l.length - 1];
function dibuja(q, C, ve) { q(".me-d").innerHTML = plano(C.sitios, tramos(C).map(t => ({ a: t.a, b: t.b, km: t.minutos, clase: "l" + t.linea + " " + ve.linea(t) })), e => { const [c, n] = ve.sitio(e); return '<button type="button" class="n ' + c + '" data-e="' + esc(e) + '" aria-label="' + esc(e + (n ? ", " + n : "")) + '"><i class="p' + C.sitios[e][2] + '">' + esc(e) + "</i></button>"; }, l => '<span class="km">' + l.km + "</span>"); }
const LEYENDA = C => '<p class="me-k">' + Object.keys(C.lineas).map(l => '<span class="l' + l + '">Línea ' + l + "</span>").join("") + "</p>";
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="me-c" role="group" aria-label="Qué se cuenta"></div><p class="mv-narr" aria-live="polite"></p><div class="mv-pl me-d"></div>' + LEYENDA(C) + '<div class="mv-fila"><button type="button" class="mv-b" data-h="vuelta">Al revés</button>' + PROY + "</div>");
  let A = C.de, B = C.a, que = "paradas", media = null;
  function pinta() {
    const R = media ? null : Object.fromEntries(Object.keys(QUE).map(k => [k, ruta(C, A, B, k)])), r = R && R[que], usa = new Set(), pisa = new Set();
    if (r) r.pasos.forEach(([e, l], i) => { pisa.add(e); if (i && r.pasos[i - 1][1] === l) usa.add(l + [e, r.pasos[i - 1][0]].sort().join()); });
    q(".me-c").innerHTML = Object.entries(QUE).map(([k, n]) => '<button type="button" data-q="' + k + '" aria-pressed="' + (k === que) + '">' + n + "<small>" + (R ? R[k].paradas + " paradas<br>" + R[k].cambios + (R[k].cambios === 1 ? " transbordo" : " transbordos") + "<br><b>" + R[k].minutos + " minutos</b>" : "—") + "</small></button>").join("");
    if (media) q(".mv-narr").innerHTML = md("Sales de **" + A + "**. Ahora toca adónde vas.");
    else { const T = []; for (const [e, l] of r.pasos) { const u = T[T.length - 1]; if (u && u.l === l) u.E.push(e); else T.push({ l, E: [e] }); } q(".mv-narr").innerHTML = md(T.map((t, i) => (i ? "Cambias a la **línea " + t.l + "** en " + t.E[0] : "En **" + A + "**, coge la **línea " + t.l + "**") + " hasta " + t.E[t.E.length - 1] + ".").join(" ")); }
    dibuja(q, C, { linea: t => r ? usa.has(t.linea + [t.a, t.b].sort().join()) ? "ruta" : "pal" : "", sitio: e => [e === A || (!media && e === B) ? "pun" : pisa.has(e) ? "en" : "", e === A ? "salida" : !media && e === B ? "llegada" : ""] });
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; const d = b.dataset; if (d.q) que = d.q; else if (d.h === "vuelta") { if (!media) [A, B] = [B, A]; } else if (d.e) { if (media) { if (d.e !== A) { B = d.e; media = null; } } else { A = d.e; media = true; } } else return; pinta(); if (d.e) { const m = [...el.querySelectorAll("[data-e]")].find(x => x.dataset.e === d.e); if (m) m.focus({ preventScroll: true }); } });
  pinta();
}
function montaObras(C, el) {
  const q = marco(el, C, CSS, '<p class="mv-narr" aria-live="polite"></p><div class="mv-pl me-d"></div>' + LEYENDA(C) + '<div class="mv-fila"><button type="button" class="mv-b" data-h="abre">Abrirlas todas</button>' + PROY + "</div>"); let x = null; const un = n => String(Math.round(n * 10) / 10).replace(".", ",");
  function pinta() { const T = x ? trozos(C, x) : [], S = T.slice(0, -1).flat();
    q(".mv-narr").innerHTML = md(!x ? "Entre dos cualesquiera se tarda, de media, " + un(media(C, null, false)) + " minutos." : "Cierra **" + x + "**. " + (S.length ? (S.length === 1 ? "**" + S[0] + "** se queda sola" : "**" + junta(S) + "** se quedan sueltas") + ": ya no se puede llegar." : de(C, x).length > 1 ? "**Nadie se queda sin metro**, pero se da más vuelta. Entre las demás se tardaba " + un(media(C, x, false)) + " minutos de media, y ahora, **" + un(media(C, x, true)) + "**." : "Era un final de línea o una parada de paso. Las demás siguen unidas."));
    dibuja(q, C, { linea: t => t.a === x || t.b === x ? "rota" : "", sitio: e => [e === x ? "cer" : S.includes(e) ? "sue" : "", e === x ? "cerrada" : S.includes(e) ? "sin conexión" : ""] }); }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; const d = b.dataset; if (d.h === "abre") x = null; else if (d.e) x = x === d.e ? null : d.e; else return; pinta(); if (d.e) { const m = [...el.querySelectorAll("[data-e]")].find(y => y.dataset.e === d.e); if (m) m.focus({ preventScroll: true }); } });
  pinta();
}
export default { render({ model, el }) { const C = lee(model, ["sitios", "lineas", "cambio", "de", "a", "obras"]); (C.obras ? montaObras : monta)(C, el); } };
