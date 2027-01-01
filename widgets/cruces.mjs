// cruces.mjs · Una línea de cada carta a su sitio: los cruces son las cartas que hay que correr (libro de Algoritmos · AC Institut)
// Los pasos son los de programas/06/cartas.py: 5n − 4 + 3·cruces (herramientas/datos2.py lo compara con los contados).
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","cartas":[7,3,9,4,8,2]}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.cz{ max-width:620px; } .cz-f{ display:grid; grid-template-columns:repeat(var(--n),minmax(0,1fr)); } .cz-f > *{ justify-self:center; display:grid; place-items:center; width:min(40px,92%); height:42px; border:2px solid var(--tinta); border-radius:6px; background:#fff; color:var(--tinta); font:700 17px/1 var(--mono); padding:0; } .cz-f button{ cursor:pointer; } .cz-f button:hover{ background:var(--suave); } .cz-f button:last-child{ cursor:default; } .cz-f span{ background:var(--verdef); border-color:var(--verde); } .cz-f .va{ background:var(--rosa); border-color:var(--acento); }
.cz svg{ display:block; width:100%; height:190px; } .cz line{ stroke:var(--tinta); stroke-width:1.6; vector-effect:non-scaling-stroke; } .cz-p{ position:relative; } .cz-p i{ position:absolute; width:11px; height:11px; margin:-5.5px 0 0 -5.5px; border-radius:50%; background:var(--acento); border:1.5px solid #fff; }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-tabs mv-fila" role="group" aria-label="Cómo están las cartas"><button type="button" class="mv-b" data-t="suya">Como antes</button><button type="button" class="mv-b" data-t="bien">Ordenadas</button><button type="button" class="mv-b" data-t="casi">Casi</button><button type="button" class="mv-b" data-t="reves">Al revés</button><button type="button" class="mv-b" data-t="azar">Al azar</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="cz"><div class="cz-f cz-a" role="group" aria-label="Como te las dan"></div><div class="cz-p"><svg preserveAspectRatio="none" aria-hidden="true"></svg></div><div class="cz-f cz-b" role="img" aria-label="Ordenadas"></div></div>');
  const O = [...C.cartas].sort((a, b) => a - b), N = O.length; let L = [...C.cartas], t = "suya", va = [], antes = null;
  function pinta() {
    const P = L.map(x => O.indexOf(x)), X = []; for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) if (P[i] > P[j]) { const s = (j - i) / (j - i + P[i] - P[j]); X.push([(i + .5 + s * (P[i] - i)) / N * 100, s * 100]); }
    const c = X.length, max = N * (N - 1) / 2; el.style.setProperty("--n", N); q(".cz").style.setProperty("--n", N);
    el.querySelectorAll("[data-t]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.t === t)));
    q(".cz-a").innerHTML = L.map((x, i) => '<button type="button" data-i="' + i + '" class="' + (va.includes(i) ? "va" : "") + '" aria-label="' + x + (i < N - 1 ? ", cambiarla por la siguiente" : "") + '">' + x + "</button>").join(""); q(".cz-b").innerHTML = O.map(x => "<span>" + x + "</span>").join("");
    const g = q("svg"); g.setAttribute("viewBox", "0 0 " + N + " 1"); g.innerHTML = P.map((p, i) => '<line x1="' + (i + .5) + '" y1="0" x2="' + (p + .5) + '" y2="1"/>').join(""); q(".cz-p").querySelectorAll("i").forEach(x => x.remove()); q(".cz-p").insertAdjacentHTML("beforeend", X.map(([x, y]) => '<i style="left:' + x + "%;top:" + y + '%"></i>').join(""));
    const cola = (c === 1 ? "**1 cruce**" : "**" + c + " cruces**") + ": " + (c === 1 ? "1 carta corrida" : c + " cartas corridas") + " y " + (5 * N - 4 + 3 * c) + " pasos.";
    q(".mv-narr").innerHTML = md(antes !== null ? "Has cambiado dos vecinas, y los cruces pasan de " + antes + " a " + c + ": " + (c < antes ? "**uno menos**" : "**uno más**") + ". Siempre es uno. " + cola : cola + (c === 0 ? " Casi nada que hacer." : c === max ? " Más no puede haber: se cruzan todas con todas." : " Toca una carta para cambiarla por la de su derecha."));
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.t) { t = b.dataset.t; va = []; antes = null; L = t === "suya" ? [...C.cartas] : t === "reves" ? [...O].reverse() : [...O]; if (t === "casi") [L[1], L[2]] = [L[2], L[1]]; if (t === "azar") for (let i = N - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [L[i], L[j]] = [L[j], L[i]]; } }
    else if (b.dataset.i && +b.dataset.i < N - 1) { const i = +b.dataset.i; antes = 0; for (let a = 0; a < N; a++) for (let z = a + 1; z < N; z++) if (L[a] > L[z]) antes++; [L[i], L[i + 1]] = [L[i + 1], L[i]]; va = [i, i + 1]; t = ""; } else return; pinta(); if (b.dataset.i) q('[data-i="' + b.dataset.i + '"]').focus({ preventScroll: true }); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, ["cartas"]), el); } };
