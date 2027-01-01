// lapiz.mjs · Dibujar una figura sin levantar el lápiz ni repetir ninguna línea (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","figuras":[{"nombre":"La casa","puntos":{"A":[20,90]},"lineas":["AB"]}]}
import { esc, md, lee, marco, plano, PROY } from "./base.mjs";
const CSS = `
.lz-d{ height:270px; max-width:420px; } .lz-d button{ width:46px; height:46px; border:2px solid var(--tinta); border-radius:50%; background:#fff; color:var(--tinta); font:700 17px/1 var(--mono); cursor:pointer; } .lz-d button:not(.aqui):hover{ background:var(--suave); } .lz-d .aqui{ background:var(--acento); border-color:var(--acento); color:#fff; } .lz-d .impar{ border-color:var(--acento); background:var(--rosa); } .lz-d .par{ border-color:var(--verde); background:var(--verdef); }
`;
// Cuántas líneas salen de cada punto
export const cuenta = F => { const n = Object.fromEntries(Object.keys(F.puntos).map(k => [k, 0])); for (const l of F.lineas) for (const x of l) n[x]++; return n; };
// Las líneas que unen los mismos dos puntos se doblan, una a cada lado
export const curvas = L => L.map((l, i) => { const s = x => [...x].sort().join(""), M = L.map((x, j) => s(x) === s(l) ? j : -1).filter(j => j >= 0), k = M.indexOf(i); return M.length < 2 ? 0 : (k - (M.length - 1) / 2) * .44; });
function monta(C, el) {
  const q = marco(el, C, CSS, (C.figuras.length < 2 ? "" : '<div class="mv-tabs mv-fila" role="group" aria-label="Qué figura">' + C.figuras.map((f, i) => '<button type="button" class="mv-b" data-f="' + i + '">' + esc(f.nombre) + "</button>").join("") + "</div>") + '<p class="mv-narr" aria-live="polite"></p><div class="mv-pl lz-d"></div><div class="mv-fila"><button type="button" class="mv-b" data-h="borra">Borrar la última</button><button type="button" class="mv-b" data-h="nuevo">Empezar otra vez</button><button type="button" class="mv-b" data-h="cuenta" aria-pressed="false">Contar líneas</button>' + PROY + "</div>");
  let f = 0, v, ve = false, t; const F = () => C.figuras[f], nuevo = () => { v = []; t = "Toca un punto para empezar. Después, toca otro que esté unido a él."; };
  const usadas = () => new Set(v.slice(1).map(x => x.l)), aqui = () => v.length ? v[v.length - 1].p : null;
  function pinta() {
    const U = usadas(), K = curvas(F().lineas), N = cuenta(F()), ult = v.length > 1 ? v[v.length - 1].l : -1;
    el.querySelectorAll("[data-f]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.f === f))); q('[data-h="cuenta"]').setAttribute("aria-pressed", String(ve)); q('[data-h="borra"]').disabled = !v.length; q(".mv-narr").innerHTML = md(t);
    q(".lz-d").innerHTML = plano(F().puntos, F().lineas.map((l, i) => ({ a: l[0], b: l[1], curva: K[i], clase: i === ult ? "va" : U.has(i) ? "ya" : "" })), k => '<button type="button" data-p="' + k + '" class="' + (k === aqui() ? "aqui" : ve ? N[k] % 2 ? "impar" : "par" : "") + '" aria-label="Punto ' + k + (ve ? ", " + N[k] + " líneas" : "") + '">' + (ve ? N[k] : k) + "</button>");
  }
  const dice = () => { const U = usadas(), L = F().lineas, libres = L.filter((l, i) => !U.has(i)), sal = libres.filter(l => l.includes(aqui())), n = libres.length; return !n ? "**¡Hecho!** Todas las líneas, sin levantar el lápiz. Has acabado en " + aqui() + "." : !sal.length ? "**Sin salida.** En " + aqui() + " no quedan líneas, y " + (n === 1 ? "falta una" : "faltan " + n) + " por pintar. Borra, o empieza en otro punto." : n === L.length ? "Empiezas en " + aqui() + ". Toca un punto que esté unido." : n === 1 ? "Queda una." : "Quedan " + n + "."; };
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b || b.disabled) return; const d = b.dataset;
    if (d.f) { f = +d.f; nuevo(); } else if (d.h === "nuevo") nuevo(); else if (d.h === "borra") { v.pop(); t = v.length ? dice() : "Toca un punto para empezar."; } else if (d.h === "cuenta") { ve = !ve; const o = Object.values(cuenta(F())).filter(x => x % 2).length; t = ve ? "El número dice cuántas líneas salen de cada punto. " + (o ? "**Hay " + o + " impares.**" : "**No hay ninguno impar.**") : dice(); if (!ve && !v.length) nuevo(); }
    else if (d.p) { if (!v.length) { v = [{ p: d.p }]; t = dice(); } else { const U = usadas(), l = F().lineas.findIndex((x, i) => !U.has(i) && x.includes(d.p) && x.includes(aqui()) && d.p !== aqui()); if (l < 0) t = d.p === aqui() ? "Ya estás en " + d.p + "." : "Entre " + aqui() + " y " + d.p + " no queda ninguna línea sin pintar."; else { v.push({ p: d.p, l }); t = dice(); } } }
    else return; pinta(); });
  nuevo(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["figuras"]), el); } };
