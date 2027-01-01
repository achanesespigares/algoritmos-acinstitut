// deshacer.mjs · Las dos pilas que hay detrás de «Deshacer» y «Rehacer» (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","palabras":["Hola","Ana,","nos","vemos","el","lunes"]}
import { esc, md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.dz-t{ min-height:52px; padding:12px; border:2px solid var(--tinta); font:500 17px/1.45 var(--texto); } .dz-t i{ display:inline-block; width:2px; height:1.1em; margin-left:3px; background:var(--acento); vertical-align:-.2em; }
.dz-p{ display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:14px; } .dz-p > div{ display:flex; flex-direction:column; justify-content:flex-end; gap:4px; min-height:calc(var(--n)*36px + 30px); } .dz-p span{ display:grid; place-items:center; height:32px; border:2px solid var(--fila); background:#fff; font:600 14.5px/1 var(--mono); } .dz-p .cima{ border-color:var(--acento); background:var(--rosa); } .dz-p h6{ margin:0; padding-top:5px; border-top:3px solid var(--tinta); text-align:center; font:600 13.5px/1.3 var(--titulo); }
`;
function monta(C, el) {
  const N = C.palabras.length, q = marco(el, C, CSS, '<div class="mv-opc" role="group" aria-label="Escribir una palabra">' + C.palabras.map((p, i) => '<button type="button" class="mv-b" data-p="' + i + '">' + esc(p) + "</button>").join("") + '</div><p class="dz-t"></p><div class="mv-fila"><button type="button" class="mv-b prim" data-h="des">Deshacer</button><button type="button" class="mv-b prim" data-h="re">Rehacer</button><button type="button" class="mv-b" data-h="nuevo">Empezar otra vez</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="dz-p" style="--n:' + N + '"></div>');
  let H, R, aviso; const nuevo = () => { H = []; R = []; aviso = "Escribe unas palabras, las que quieras, y después deshaz."; };
  const pila = (L, t) => "<div>" + L.slice().reverse().map((x, i) => '<span class="' + (i ? "" : "cima") + '">' + esc(x) + "</span>").join("") + "<h6>" + t + "</h6></div>";
  function pinta() {
    q(".dz-t").innerHTML = esc(H.join(" ")) + "<i></i>"; q(".mv-narr").innerHTML = md(aviso); q('[data-h="des"]').disabled = !H.length; q('[data-h="re"]').disabled = !R.length; el.querySelectorAll("[data-p]").forEach(b => { b.disabled = H.length >= N; });
    q(".dz-p").innerHTML = pila(H, "Lo que has hecho") + pila(R, "Lo que has deshecho");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b || b.disabled) return;
    if (b.dataset.p) { const x = C.palabras[+b.dataset.p], n = R.length; H.push(x); R = []; aviso = "«" + x + "» va **encima**." + (n ? " Y la otra pila se vacía: lo que habías deshecho ya no encaja después de esto." : ""); }
    else if (b.dataset.h === "des") { const x = H.pop(); R.push(x); aviso = "Sale la de encima, «" + x + "»: **la última que entró**. Pasa a la otra pila, por si te arrepientes."; }
    else if (b.dataset.h === "re") { const x = R.pop(); H.push(x); aviso = "Vuelve «" + x + "», la última que habías deshecho."; }
    else if (b.dataset.h === "nuevo") nuevo(); else return; pinta(); });
  nuevo(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["palabras"]), el); } };
