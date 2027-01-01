// cable.mjs · Unir todos los pueblos con el mínimo cable: a mano, o siempre el tramo más corto (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","pueblos":{"Alba":[10,30]},"tramos":[["Alba","Brisa",7]]}
import { md, lee, marco, plano, PROY } from "./base.mjs";
const CSS = `
.cb-d{ height:330px; } .cb-d .p{ position:relative; display:grid; font:600 12.5px/1.1 var(--titulo); } .cb-d .p i{ width:20px; height:20px; border:3px solid var(--tinta); border-radius:50%; background:#fff; } .cb-d .p.luz i{ border-color:var(--verde); background:var(--verde); } .cb-d .p em{ position:absolute; top:calc(100% + 2px); left:50%; transform:translateX(-50%); font-style:normal; background:#ffffffd9; padding:0 2px; }
.cb-d button{ border:1.5px solid var(--filete); border-radius:999px; background:#fff; color:var(--tinta); font:600 13px/1 var(--mono); min-width:38px; min-height:34px; padding:0 7px; cursor:pointer; } .cb-d button:hover{ background:var(--suave); } .cb-d button[aria-pressed=true]{ border-color:var(--verde); background:var(--verde); color:#fff; } .cb-d .mira{ border-color:var(--acento); background:var(--acento); color:#fff; } .cb-d .fuera{ border-style:dashed; color:var(--banda); text-decoration:line-through; }
.cb-n{ font:600 15px/1.4 var(--titulo); }
`;
// En qué grupo está cada pueblo, con unos tramos puestos
export function grupos(pueblos, T, puestos) { const J = Object.fromEntries(pueblos.map(p => [p, p])), g = p => { while (J[p] !== p) p = J[p]; return p; }; for (const i of puestos) J[g(T[i][0])] = g(T[i][1]); return Object.fromEntries(pueblos.map(p => [p, g(p)])); }
// Siempre el más corto: se pone si une dos grupos, y si no, se salta
export function goloso(pueblos, T) { const O = T.map((t, i) => i).sort((a, b) => T[a][2] - T[b][2]), P = []; return O.map(i => { const G = grupos(pueblos, T, P), pone = G[T[i][0]] !== G[T[i][1]]; if (pone) P.push(i); return { i, pone, puestos: P.slice() }; }); }
function monta(C, el) {
  const N = Object.keys(C.pueblos), T = C.tramos, G = goloso(N, T), km = l => l.reduce((s, i) => s + T[i][2], 0), mejor = km(G[G.length - 1].puestos), q = marco(el, C, CSS, '<div class="mv-opc" role="group" aria-label="Quién decide"><button type="button" class="mv-b" data-m="yo">Lo pongo yo</button><button type="button" class="mv-b" data-m="goloso">Siempre el más corto</button></div><div class="mv-fila"><button type="button" class="mv-b prim" data-h="paso">Paso ▶</button><button type="button" class="mv-b" data-h="nuevo">Empezar otra vez</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="mv-pl cb-d"></div><p class="cb-n"></p>');
  let m = "yo", P = [], k = 0, t; const inicio = () => { P = []; k = 0; t = m === "yo" ? "Toca los kilómetros de un tramo para poner el cable. Otra vez, y lo quitas." : "Los tramos, del más corto al más largo. Cada uno se pone o se salta."; };
  function pinta() {
    const g = grupos(N, T, P), n = new Set(Object.values(g)).size, va = m === "goloso" && k ? G[k - 1].i : -1, sal = new Set(m === "goloso" ? G.slice(0, k).filter(x => !x.pone).map(x => x.i) : []), luz = x => N.some(y => y !== x && g[y] === g[x]);
    el.querySelectorAll("[data-m]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.m === m))); q('[data-h="paso"]').hidden = m === "yo"; q('[data-h="paso"]').disabled = k >= G.length || n === 1; q(".mv-narr").innerHTML = md(t);
    q(".cb-d").innerHTML = plano(C.pueblos, T.map(([a, b, d], i) => ({ a, b, d, clase: P.includes(i) ? i === va ? "va" : "ya" : sal.has(i) ? "no" : "" })), x => '<span class="p ' + (luz(x) ? "luz" : "") + '"><i></i><em>' + x + "</em></span>", (l, i) => '<button type="button" data-t="' + i + '" aria-pressed="' + P.includes(i) + '" class="' + (i === va ? sal.has(i) ? "fuera" : "mira" : sal.has(i) ? "fuera" : "") + '" aria-label="De ' + l.a + " a " + l.b + ", " + l.d + ' km">' + l.d + "</button>"); q(".cb-n").textContent = "Cable: " + km(P) + " km · " + (n === 1 ? "Todos unidos" : n + " grupos sueltos");
  }
  const tramo = i => "el de " + T[i][0] + " a " + T[i][1];
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b || b.disabled) return; const d = b.dataset; if (d.m) { m = d.m; inicio(); } else if (d.h === "nuevo") inicio();
    else if (d.h === "paso") { const p = G[k++]; P = p.puestos.slice(); const n = new Set(Object.values(grupos(N, T, P))).size; t = (p.pone ? "**" + T[p.i][2] + " km**, " + tramo(p.i) + ". Une dos grupos: **se pone**." : "**" + T[p.i][2] + " km**, " + tramo(p.i) + ". Esos dos ya estaban unidos: **se salta**.") + (n === 1 ? " Ya están todos, con " + km(P) + " km." : ""); }
    else if (d.t && m === "yo") { const i = +d.t; if (P.includes(i)) { P = P.filter(x => x !== i); t = "Quitado " + tramo(i) + "."; } else { const g = grupos(N, T, P), sobra = g[T[i][0]] === g[T[i][1]]; P.push(i); const n = new Set(Object.values(grupos(N, T, P))).size, s = km(P); t = sobra ? "**Sobra.** " + T[i][0] + " y " + T[i][1] + " ya estaban unidos, dando un rodeo. Has hecho un círculo." : n === 1 ? s === mejor ? "**¡Todos unidos, y con lo mínimo!** " + s + " km." : "Todos unidos, con " + s + " km. **Se puede con menos.**" : "Bien: une dos grupos que estaban sueltos."; } } else return; pinta(); });
  inicio(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["pueblos", "tramos"]), el); } };
