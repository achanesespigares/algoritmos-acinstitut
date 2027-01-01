// mano.mjs · Ordenar cartas metiendo cada una en su sitio (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","cartas":[7,3,9,4,8,2]}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.mn-m{ display:flex; gap:6px; flex-wrap:wrap; align-items:center; min-height:66px; } .mn-c{ display:grid; place-items:center; width:42px; height:60px; border:2px solid var(--tinta); border-radius:6px; background:#fff; color:var(--tinta); font:700 20px/1 var(--mono); padding:0; } button.mn-c{ cursor:pointer; } button.mn-c:hover{ background:var(--suave); } .mn-c.corre{ border-color:var(--acento); background:var(--rosa); } .mn-c.nueva{ border-color:var(--verde); background:var(--verdef); } .mn-c.toca{ background:var(--acento); border-color:var(--acento); color:#fff; } .mn-c.espera{ border-style:dashed; border-color:var(--filete); color:var(--banda); } .mn-c.al{ width:auto; padding:0 12px; font:600 14px/1.2 var(--titulo); border-style:dashed; }
.mn-h{ margin:0; font:600 13px/1.3 var(--titulo); color:var(--banda); } .mn-d{ display:grid; gap:6px; }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mn-d"><p class="mn-h">En la mesa</p><div class="mn-m mn-b"></div></div><div class="mn-d"><p class="mn-h">En la mano, ordenadas</p><div class="mn-m mn-a" role="group" aria-label="Tu mano"></div></div><p class="mv-narr" aria-live="polite"></p><div class="mv-fila"><button type="button" class="mv-b mn-z">Empezar otra vez</button><button type="button" class="mv-b mn-o">Otras cartas</button>' + PROY + '<span class="mv-cuenta"></span></div>');
  let K = C.cartas, M, R, n, ult, dice;
  const empieza = () => { M = [K[0]]; R = K.slice(1); n = 0; ult = null; dice = "El " + K[0] + " ya está en la mano. ¿Delante de quién va el " + R[0] + "? Tócalo, o toca «Al final»."; };
  function pinta() {
    const fin = !R.length, c = R[0];
    q(".mn-b").innerHTML = R.map((x, i) => '<span class="mn-c ' + (i ? "espera" : "toca") + '">' + x + "</span>").join("");
    q(".mn-a").innerHTML = M.map((x, i) => { const k = ult && i === ult.i ? " nueva" : ult && i > ult.i ? " corre" : ""; return fin ? '<span class="mn-c' + k + '">' + x + "</span>" : '<button type="button" class="mn-c' + k + '" data-i="' + i + '" aria-label="Delante del ' + x + '">' + x + "</button>"; }).join("") + (fin ? "" : '<button type="button" class="mn-c al" data-i="' + M.length + '">Al final</button>');
    q(".mv-narr").innerHTML = md(dice); q(".mv-cuenta").textContent = n + (n === 1 ? " carta corrida" : " cartas corridas"); q(".mn-z").disabled = M.length === 1;
  }
  function mete(i) {
    const c = R[0], v = M[i], a = M[i - 1];
    if (a !== undefined && a > c) { dice = "**Ahí no.** El " + c + " quedaría detrás del " + a + ", que es mayor."; ult = null; return; }
    if (v !== undefined && v < c) { dice = "**Ahí no.** El " + c + " quedaría delante del " + v + ", que es menor."; ult = null; return; }
    const d = M.length - i; M.splice(i, 0, c); R.shift(); n += d; ult = { i }; dice = (d ? "El " + c + " entra, y " + (d === 1 ? "**se corre 1 carta**" : "**se corren " + d + " cartas**") + " para hacerle sitio." : "El " + c + " va al final: **no se corre ninguna**.") + (R.length ? " Ahora, el " + R[0] + "." : " **Ordenadas**, corriendo " + n + " cartas en total.");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.classList.contains("mn-z")) empieza(); else if (b.classList.contains("mn-o")) { const T = [1, 2, 3, 4, 5, 6, 7, 8, 9]; K = []; while (K.length < C.cartas.length) K.push(T.splice(Math.floor(Math.random() * T.length), 1)[0]); empieza(); } else if (b.dataset.i) mete(+b.dataset.i); else return; pinta(); });
  empieza(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["cartas"]), el); } };
