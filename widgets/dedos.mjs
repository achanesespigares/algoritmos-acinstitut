// dedos.mjs · Dos dedos en una lista ordenada, y el cuadro de parejas que se van tachando (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","precios":[3,5,8,…],"vales":[28,32]}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.dd-l,.dd-c{ display:grid; grid-template-columns:repeat(var(--n),minmax(0,1fr)); gap:4px; } .dd-l span{ display:grid; place-items:center; height:44px; border:2px solid var(--fila); background:#fff; font:600 16px/1 var(--mono); color:#8A8A8A; } .dd-l .vivo{ border-color:var(--tinta); color:var(--tinta); } .dd-l .va{ background:var(--acento); border-color:var(--acento); color:#fff; } .dd-l .ok{ background:var(--verde); border-color:var(--verde); color:#fff; } .dd-l b{ text-align:center; height:20px; font:700 14px/20px var(--mono); color:var(--acento); }
.dd-c{ grid-template-columns:30px repeat(calc(var(--n) - 1),minmax(0,1fr)); gap:3px; max-width:520px; } .dd-c span,.dd-c b{ display:grid; place-items:center; height:30px; font:500 13.5px/1 var(--mono); min-width:0; } .dd-c b{ font-weight:600; color:var(--banda); } .dd-c span{ border:1.5px solid var(--tinta); background:#fff; } .dd-c .no{ border-color:var(--fila); color:var(--banda); background:repeating-linear-gradient(135deg,#fff 0 5px,var(--fondo) 5px 10px); } .dd-c .va{ background:var(--acento); border-color:var(--acento); color:#fff; } .dd-c .ok{ background:var(--verde); border-color:var(--verde); color:#fff; } .dd-c .nada{ border:0; background:none; }
@container (max-width:560px){ .dd-l{ gap:3px; } .dd-l span{ font-size:14.5px; height:40px; } .dd-c{ gap:2px; grid-template-columns:24px repeat(calc(var(--n) - 1),minmax(0,1fr)); } .dd-c span,.dd-c b{ font-size:12.5px; height:28px; } }
`;
function monta(C, el) {
  const P = C.precios, N = P.length, q = marco(el, C, CSS, '<div class="mv-tabs mv-fila" role="group" aria-label="De cuánto es el vale">' + C.vales.map((v, k) => '<button type="button" class="mv-b" data-v="' + k + '">Vale de ' + v + " €</button>").join("") + '</div><p class="mv-narr" aria-live="polite"></p><div class="dd-l" style="--n:' + N + '"></div><div class="mv-fila"><button type="button" class="mv-b prim" data-m="i">Mover i ▶</button><button type="button" class="mv-b prim" data-m="j">◀ Mover j</button><button type="button" class="mv-b dd-z">Empezar otra vez</button>' + PROY + '</div><p class="mv-cuenta"></p><div class="dd-c" style="--n:' + N + '" role="img"></div>');
  let t = 0, i, j, H, aviso; const nuevo = () => { i = 0; j = N - 1; H = 1; aviso = ""; };
  function pinta() {
    const V = C.vales[t], s = P[i] + P[j], ok = i < j && s === V, fin = i >= j || ok, tach = N * (N - 1) / 2 - (j - i) * (j - i + 1) / 2;
    el.querySelectorAll("[data-v]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.v === t))); el.querySelectorAll("[data-m]").forEach(b => b.disabled = fin); q(".dd-z").disabled = H === 1 && !aviso;
    q(".dd-l").innerHTML = P.map((x, k) => '<span class="' + (fin && !ok ? "" : k === i || k === j ? ok ? "ok" : "va" : k > i && k < j ? "vivo" : "") + '">' + x + "</span>").join("") + P.map((_, k) => "<b>" + (fin && !ok ? "" : (k === i ? "i" : "") + (k === j ? "j" : "")) + "</b>").join("");
    q(".mv-narr").innerHTML = md(aviso || (i >= j ? "**Los dedos se han juntado.** No hay ninguna pareja que sume " + V + ", y lo sabes sin haber mirado las " + N * (N - 1) / 2 + "." : P[i] + " + " + P[j] + " = " + s + ". " + (ok ? "**Justo.** Con " + H + " sumas, de " + N * (N - 1) / 2 + " parejas que había." : s < V ? "Te quedas corto. ¿Qué dedo mueves?" : "Te pasas. ¿Qué dedo mueves?")));
    q(".mv-cuenta").textContent = H + (H === 1 ? " suma hecha" : " sumas hechas") + " · " + (ok ? "" : tach + (tach === 1 ? " pareja tachada" : " parejas tachadas")).trim();
    let h = "<b></b>" + P.slice(1).map(x => "<b>" + x + "</b>").join(""); for (let a = 0; a < N - 1; a++) { h += "<b>" + P[a] + "</b>"; for (let b = 1; b < N; b++) h += b <= a ? '<span class="nada"></span>' : '<span class="' + (a === i && b === j ? ok ? "ok" : "va" : a < i || b > j || i >= j ? "no" : "") + '">' + (P[a] + P[b]) + "</span>"; }
    q(".dd-c").innerHTML = h; q(".dd-c").setAttribute("aria-label", "Cuadro con las " + N * (N - 1) / 2 + " parejas. Quedan " + (i < j ? (j - i) * (j - i + 1) / 2 : 0) + " sin tachar.");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; aviso = "";
    if (b.dataset.v) { t = +b.dataset.v; nuevo(); } else if (b.classList.contains("dd-z")) nuevo();
    else if (b.dataset.m) { const s = P[i] + P[j], V = C.vales[t], m = b.dataset.m; if (m === "i" && s > V) aviso = P[i] + " + " + P[j] + " = " + s + ": ya te pasas. Si mueves `i`, el barato será más caro y te pasarás más."; else if (m === "j" && s < V) aviso = P[i] + " + " + P[j] + " = " + s + ": te quedas corto. Si mueves `j`, el caro será más barato y te quedarás más corto."; else { m === "i" ? i++ : j--; if (i < j) H++; } } else return; pinta(); });
  nuevo(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["precios", "vales"]), el); } };
