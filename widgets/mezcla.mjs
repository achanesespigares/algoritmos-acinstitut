// mezcla.mjs · Juntar dos montones ordenados mirando solo el primero de cada uno (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","a":[2,5,8,9],"b":[1,3,4,7]}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.mz-d{ display:grid; grid-template-columns:minmax(0,1fr); gap:5px; min-width:0; } .mz-d p{ font:600 13px/1.3 var(--titulo); color:var(--banda); } .mz-l{ display:flex; gap:5px; min-height:50px; } .mz-l > *{ display:grid; place-items:center; width:42px; height:48px; flex:0 1 42px; min-width:0; border:2px solid var(--tinta); border-radius:4px; background:#fff; color:var(--tinta); font:700 18px/1 var(--mono); padding:0; } .mz-l button{ cursor:pointer; background:var(--rosa); border-color:var(--acento); } .mz-l button:hover{ background:var(--acento); color:#fff; } .mz-l .espera{ border-color:var(--fila); color:var(--banda); } .mz-s > *{ background:var(--verdef); border-color:var(--verde); } .mz-s .hueco{ background:#fff; border:2px dashed var(--fila); } .mz-2{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:14px; } .mz-2 .mz-l > *{ flex-shrink:1; }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mz-2"><div class="mz-d"><p>Un montón</p><div class="mz-l mz-a"></div></div><div class="mz-d"><p>El otro</p><div class="mz-l mz-b"></div></div></div><p class="mv-narr" aria-live="polite"></p><div class="mz-d"><p>Juntos</p><div class="mz-l mz-s"></div></div><div class="mv-fila"><button type="button" class="mv-b mz-z">Empezar otra vez</button><button type="button" class="mv-b mz-o">Otros montones</button>' + PROY + '<span class="mv-cuenta"></span></div>');
  let K = [C.a, C.b], A, B, S, n, dice; const N = C.a.length + C.b.length;
  const empieza = () => { A = [...K[0]]; B = [...K[1]]; S = []; n = 0; dice = "Los dos están ordenados. ¿Quién va primero de todos? Solo puede ser **uno de los dos de delante**."; };
  function pinta() {
    const libre = A.length && B.length, fila = (L, m) => L.map((x, i) => !i && libre ? '<button type="button" data-m="' + m + '" aria-label="Coger el ' + x + '">' + x + "</button>" : '<span class="espera">' + x + "</span>").join("");
    q(".mz-a").innerHTML = fila(A, "a"); q(".mz-b").innerHTML = fila(B, "b"); q(".mz-s").innerHTML = S.map(x => "<span>" + x + "</span>").join("") + '<span class="hueco"></span>'.repeat(N - S.length);
    q(".mv-narr").innerHTML = md(dice); q(".mv-cuenta").textContent = n + (n === 1 ? " comparación" : " comparaciones"); q(".mz-z").disabled = !S.length;
  }
  function coge(m) {
    const [x, y] = m === "a" ? [A, B] : [B, A]; if (x[0] > y[0]) { dice = "**El " + x[0] + " todavía no**: el " + y[0] + " es más pequeño."; return; }
    const v = x.shift(); S.push(v); n++; dice = "El " + v + ". Con **una comparación**, uno colocado para siempre.";
    if (!x.length) { const r = y.splice(0); S.push(...r); dice = "El " + v + ", y se acaba un montón. " + (r.length === 1 ? "El que queda pasa" : "Los " + r.length + " que quedan pasan") + " tal cual, sin mirar. **" + N + " juntos con " + n + " comparaciones.**"; }
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.classList.contains("mz-z")) empieza(); else if (b.classList.contains("mz-o")) { const T = Array.from({ length: 9 }, (_, i) => i + 1), o = (x, y) => x - y; while (T.length > N) T.splice(Math.floor(Math.random() * T.length), 1); const a = []; while (a.length < C.a.length) a.push(T.splice(Math.floor(Math.random() * T.length), 1)[0]); K = [a.sort(o), T.sort(o)]; empieza(); } else if (b.dataset.m) coge(b.dataset.m); else return; pinta(); });
  empieza(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["a", "b"]), el); } };
