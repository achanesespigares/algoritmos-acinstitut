// colorea.mjs · Repartir en turnos: dos puntos unidos no pueden llevar el mismo (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","casos":[{"nombre":"…","turnos":3,"puntos":{"A":[12,16]},"lineas":[["A","B"]],"fijos":{"A":1}}]}
// Una línea puede llevar un tercer dato, cuánto se dobla. Con «fijos», esos puntos no se pueden cambiar.
import { esc, md, lee, marco, plano, miles, PROY } from "./base.mjs";
const CSS = `
.co-d{ height:340px; max-width:520px; } .co-d .mv-pls .mal{ stroke:var(--acento); stroke-width:6; } .co-d button{ position:relative; width:44px; height:44px; padding:0; border:2px solid var(--tinta); border-radius:50%; background:#fff; color:var(--tinta); font:700 17px/1 var(--mono); cursor:pointer; } .co-d button i{ position:absolute; top:calc(100% + 1px); left:50%; transform:translateX(-50%); font:600 12px/1 var(--titulo); font-style:normal; background:#ffffffd9; padding:0 3px; } .co-d .fijo{ border-width:4px; cursor:default; }
.co-d .t1{ background:#F0C4CD; } .co-d .t2{ background:#BFE0D3; } .co-d .t3{ background:#F6DE9E; } .co-d .t4{ background:#C5DCE8; } .co-n{ font:600 15px/1.4 var(--titulo); }
`;
export function vecinos(K) { const M = Object.fromEntries(Object.keys(K.puntos).map(p => [p, []])); for (const [a, b] of K.lineas) { M[a].push(b); M[b].push(a); } return M; }
// Como programas/25/turnos.py: el primero sin turno, y volviendo atrás. Cuenta cuántas veces pone uno
export function reparte(K) { const M = vecinos(K), N = Object.keys(M); let k = 0; const sigue = P => { const x = N.find(y => !(y in P)); if (x === undefined) return P; const o = M[x].filter(y => y in P).map(y => P[y]); for (let t = 1; t <= K.turnos; t++) if (!o.includes(t)) { k++; const s = sigue({ ...P, [x]: t }); if (s) return s; } return null; }; return { sale: sigue({ ...(K.fijos || {}) }), veces: k }; }
export const choques = (K, P) => K.lineas.filter(([a, b]) => P[a] && P[a] === P[b]);
function monta(C, el) {
  const q = marco(el, C, CSS, (C.casos.length < 2 ? "" : '<div class="mv-tabs mv-fila" role="group" aria-label="Qué caso">' + C.casos.map((f, i) => '<button type="button" class="mv-b" data-f="' + i + '">' + esc(f.nombre) + "</button>").join("") + "</div>") + '<p class="mv-narr" aria-live="polite"></p><div class="mv-pl co-d"></div><p class="co-n"></p><div class="mv-fila"><button type="button" class="mv-b" data-h="nuevo">Borrar todo</button><button type="button" class="mv-b" data-h="busca">Que lo haga el programa</button>' + PROY + "</div>");
  let f = 0, t = ""; const P = C.casos.map(k => ({ ...(k.fijos || {}) })), K = () => C.casos[f], ini = () => { t = K().texto || "Toca un punto para cambiarle el turno: del 1 al " + K().turnos + "."; };
  function pinta() { const k = K(), p = P[f], mal = choques(k, p), N = Object.keys(k.puntos), faltan = N.filter(x => !p[x]).length;
    q(".co-d").innerHTML = plano(k.puntos, k.lineas.map(([a, b, curva]) => ({ a, b, curva, clase: p[a] && p[a] === p[b] ? "mal" : "" })), x => '<button type="button" data-p="' + esc(x) + '" class="t' + (p[x] || 0) + ((k.fijos || {})[x] ? " fijo" : "") + '" aria-label="' + esc(x) + (p[x] ? ", turno " + p[x] : ", sin turno") + '">' + (p[x] || "") + (x.length === 1 ? "<i>" + x + "</i>" : "") + "</button>");
    q(".co-n").textContent = (mal.length === 1 ? "1 choque" : mal.length + " choques") + " · " + (faltan ? faltan === 1 ? "Falta 1" : "Faltan " + faltan : "No falta ninguno"); el.querySelectorAll("[data-f]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.f === f))); q(".mv-narr").innerHTML = md(t); }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; const d = b.dataset, k = K();
    if (d.f) { f = +d.f; ini(); } else if (d.h === "nuevo") { P[f] = { ...(k.fijos || {}) }; ini(); }
    else if (d.h === "busca") { const r = reparte(k); if (r.sale) P[f] = r.sale; t = r.sale ? "Hecho. Para conseguirlo ha puesto un número **" + miles(r.veces) + "** veces, y hacían falta " + (Object.keys(k.puntos).length - Object.keys(k.fijos || {}).length) + "." : "**No se puede** con " + k.turnos + "."; }
    else if (d.p) { const x = d.p; if ((k.fijos || {})[x]) t = "Ese ya venía puesto, y no se toca."; else { const s = ((P[f][x] || 0) + 1) % (k.turnos + 1); if (s) P[f][x] = s; else delete P[f][x]; const c = choques(k, P[f]), todo = Object.keys(k.puntos).every(y => P[f][y]); t = c.length ? "Hay una línea con el mismo número en las dos puntas." : todo ? "**¡Vale!** Comprobarlo ha sido mirar " + k.lineas.length + " líneas, una a una." : "De momento no choca nada."; } } else return; pinta(); });
  ini(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["casos"]), el); } };
