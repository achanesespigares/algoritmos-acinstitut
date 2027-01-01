// reinas.mjs · Pon N reinas sin que se ataquen, fila a fila, y deshaz cuando no quede sitio (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","tallas":[4,5,6,8],"maneras":{"4":2,"5":10,"6":4,"8":92}}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.rn-t{ display:grid; grid-template-columns:repeat(var(--n),minmax(0,1fr)); width:min(100%,calc(var(--n)*58px)); border:2px solid var(--tinta); } .rn-t button{ aspect-ratio:1; min-width:0; padding:0; border:0; border-radius:0; background:#fff; color:var(--tinta); font:400 clamp(18px,7cqw,32px)/1 "Segoe UI Symbol","Apple Symbols","DejaVu Sans",sans-serif; display:grid; place-items:center; cursor:pointer; } .rn-t .o{ background:#EFE9E6; } .rn-t .r{ background:var(--acento); color:#fff; } .rn-t button:disabled{ cursor:default; } .rn-t .no{ color:#A3141F; font:600 clamp(18px,6cqw,26px)/1 var(--titulo); } .rn-t .si:hover{ background:var(--rosa); } .rn-t .fila{ box-shadow:inset 0 3px 0 var(--acento),inset 0 -3px 0 var(--acento); } .rn-t .mal{ outline:3px solid #A3141F; outline-offset:-3px; }
`;
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-tabs mv-fila" role="group" aria-label="Cuántas reinas">' + C.tallas.map(n => '<button type="button" class="mv-b" data-n="' + n + '">' + n + "</button>").join("") + '</div><p class="mv-narr" aria-live="polite"></p><div class="rn-t"></div><div class="mv-fila"><button type="button" class="mv-b prim rn-a">Volver atrás</button><button type="button" class="mv-b rn-z">Empezar otra vez</button>' + PROY + '<span class="mv-cuenta"></span></div>');
  let n = C.tallas[0], P, ya, H, B, quien; const nuevo = () => { P = []; ya = [new Set()]; H = B = 0; quien = null; };   // ya[f]: las columnas que en esa fila ya se han probado
  const ataca = (f, c) => P.findIndex((x, g) => x === c || Math.abs(x - c) === f - g);
  function pinta() {
    const f = P.length, fin = f === n, libres = fin ? [] : Array.from({ length: n }, (_, c) => c).filter(c => ataca(f, c) < 0), quedan = libres.filter(c => !ya[f].has(c));
    el.querySelectorAll("[data-n]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.n === n))); const T = q(".rn-t"); T.style.setProperty("--n", n);
    T.innerHTML = Array.from({ length: n * n }, (_, k) => { const g = Math.floor(k / n), c = k % n, r = P[g] === c, va = g === f, no = va && !libres.includes(c), vista = va && !no && ya[f].has(c); return '<button type="button" data-k="' + k + '"' + (va ? "" : " disabled") + ' class="' + ((g + c) % 2 ? "o" : "") + (r ? " r" : "") + (va ? " fila" : "") + (no || vista ? " no" : va ? " si" : "") + (quien === g && r ? " mal" : "") + '" aria-label="Fila ' + (g + 1) + ", columna " + (c + 1) + (r ? ": reina" : no ? ": atacada" : vista ? ": ya probada" : "") + '">' + (r ? "♛" : no ? "×" : vista ? "↺" : "") + "</button>"; }).join("");
    q(".mv-narr").innerHTML = md(fin ? "**Hecho.** Has puesto " + H + " reinas y has vuelto atrás " + B + (B === 1 ? " vez" : " veces") + ". Con " + n + " hay " + C.maneras[n] + " maneras." : quien !== null ? "Ahí no: la de la fila " + (quien + 1) + " la ataca." : !f ? "Una reina en cada fila. Ataca en su columna y en sus diagonales. Empieza por la primera fila." : quedan.length ? "Fila " + (f + 1) + ". " + (quedan.length === 1 ? "Queda **una** casilla." : "Quedan **" + quedan.length + "** casillas.") : "**Callejón.** En la fila " + (f + 1) + " no queda ninguna casilla. Vuelve atrás y cambia la anterior.");
    q(".rn-a").disabled = !f || fin; q(".rn-z").disabled = !H; q(".mv-cuenta").textContent = H + (H === 1 ? " puesta · " : " puestas · ") + B + (B === 1 ? " vuelta atrás" : " vueltas atrás");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; quien = null;
    if (b.dataset.n) { n = +b.dataset.n; nuevo(); } else if (b.classList.contains("rn-z")) nuevo();
    else if (b.classList.contains("rn-a")) { ya.length = P.length; ya[P.length - 1].add(P.pop()); B++; }
    else if (b.dataset.k) { const f = P.length, c = b.dataset.k % n, a = ataca(f, c); if (a >= 0) quien = a; else { P.push(c); ya[f + 1] = new Set(); H++; } } else return; pinta(); });
  nuevo(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["tallas", "maneras"]), el); } };
