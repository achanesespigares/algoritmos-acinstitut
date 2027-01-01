// torre.mjs · La torre de Hanói: muévela tú, o mira cómo la mueve el programa en tres partes (libro de Algoritmos · AC Institut)
// Los movimientos del programa salen de ejecutar programas/10/torre.py.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/10/torre.json"}
import { md, lee, trae, carga, marco, PROY } from "./base.mjs";
const CSS = `
.to-t{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:8px; } .to-t button{ position:relative; display:flex; flex-direction:column; justify-content:flex-end; align-items:center; gap:3px; height:calc(var(--n)*29px + 62px); padding:0 6px 30px; border:2px solid var(--fila); border-radius:0; background:#fff; color:var(--tinta); cursor:pointer; } .to-t button:hover{ background:var(--suave); } .to-t .va{ border-color:var(--tinta); }
.to-t button::before{ content:""; position:absolute; bottom:30px; top:14px; width:6px; background:var(--fila); } .to-t button::after{ content:attr(data-n); position:absolute; bottom:0; left:0; right:0; height:26px; border-top:4px solid var(--tinta); font:700 14px/24px var(--titulo); } .to-t i{ position:relative; display:grid; place-items:center; height:26px; width:var(--w); background:var(--rosa); border:2px solid var(--acento); font:600 14px/1 var(--mono); font-style:normal; } .to-t i.g{ background:var(--acento); color:#fff; } .to-t i.alto{ transform:translateY(-10px); }
`;
function monta(C, D, el) {
  const q = marco(el, C, CSS, '<div class="mv-tabs mv-fila" role="group" aria-label="Cuántos discos">' + Object.keys(D).map(n => '<button type="button" class="mv-b" data-d="' + n + '">' + n + " discos</button>").join("") + '</div><p class="mv-narr" aria-live="polite"></p><div class="to-t"></div><div class="mv-fila"><button type="button" class="mv-b prim to-p">Que lo haga el programa ▶</button><button type="button" class="mv-b to-z">Empezar otra vez</button>' + PROY + '<span class="mv-cuenta"></span></div>');
  let n = +Object.keys(D)[0], P, mano, H, auto, dice;
  const N = "ABC", nuevo = () => { P = [Array.from({ length: n }, (_, i) => n - i), [], []]; mano = null; H = 0; auto = 0; dice = ""; }, lleno = () => P[2].length === n;
  const pasa = (a, b) => { P[b].push(P[a].pop()); H++; };
  function pinta() {
    el.querySelectorAll("[data-d]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.d === n))); const T = q(".to-t"); T.style.setProperty("--n", n);
    T.innerHTML = P.map((p, i) => '<button type="button" data-p="' + i + '" data-n="' + N[i] + '" class="' + (mano === i ? "va" : "") + '" aria-label="Poste ' + N[i] + ": " + (p.length ? "discos " + p.join(", ") : "vacío") + '">' + [...p].reverse().map((d, k) => '<i class="' + (d === n ? "g" : "") + (mano === i && !k ? " alto" : "") + '" style="--w:' + (30 + 66 * d / n) + '%">' + d + "</i>").join("") + "</button>").join("");
    q(".mv-narr").innerHTML = md(dice || (lleno() ? "" : "Lleva la torre de A a C. Toca un poste para coger el disco de arriba, y otro para dejarlo. **Nunca uno grande encima de uno pequeño.**")); q(".mv-cuenta").textContent = H + (H === 1 ? " movimiento" : " movimientos"); q(".to-z").disabled = !H && mano === null; q(".to-p").disabled = lleno();
  }
  const gana = () => lleno() ? " **Hecho, con " + H + ".** " + (H === 2 ** n - 1 ? "Menos no se puede." : "Se puede con " + (2 ** n - 1) + ".") : "";
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.d) { n = +b.dataset.d; nuevo(); } else if (b.classList.contains("to-z")) nuevo();
    else if (b.classList.contains("to-p")) { if (auto !== H || !H) nuevo(); const [a, c] = D[n][auto], k = auto, m = 2 ** (n - 1) - 1, d = P[a][P[a].length - 1]; pasa(a, c); auto++; mano = null; dice = (k < m ? "**Primera parte:** los " + (n - 1) + " de arriba, de A a B. " : k === m ? "**El grande,** de A a C. Solo se mueve una vez. " : "**Última parte:** los " + (n - 1) + " de antes, de B a C. Es lo mismo que al principio, con otros postes. ") + "Disco " + d + ": " + N[a] + " → " + N[c] + "." + gana(); }
    else if (b.dataset.p) { const i = +b.dataset.p; auto = -1; if (lleno()) return; if (mano === null) { if (!P[i].length) dice = "En " + N[i] + " no hay ningún disco."; else { mano = i; dice = "Tienes el disco " + P[i][P[i].length - 1] + ". ¿Dónde lo dejas?"; } } else if (mano === i) { mano = null; dice = ""; } else { const d = P[mano][P[mano].length - 1], t = P[i][P[i].length - 1]; if (t && t < d) dice = "No: el " + d + " no puede ir encima del " + t + "."; else { pasa(mano, i); mano = null; dice = "Disco " + d + ", a " + N[i] + "." + gana(); } } }
    else return; pinta(); if (b.dataset.p) q('[data-p="' + b.dataset.p + '"]').focus({ preventScroll: true }); });
  nuevo(); pinta();
}
export default { render({ model, el }) { const C = lee(model, ["archivo"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
