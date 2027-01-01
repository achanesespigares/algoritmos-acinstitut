// promesa.mjs · Lo que promete un bucle, mirado en cada vuelta (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/04/promesa.json","cual":"buena"}
import { md, lee, trae, carga, avanza, esc } from "./base.mjs";
const CSS = `
.pm-l{ display:flex; gap:5px; flex-wrap:wrap; } .pm-l span{ display:grid; place-items:center; min-width:50px; height:50px; border:2px solid var(--fila); font:600 17px/1 var(--mono); color:var(--banda); } .pm-l .ya{ border-color:var(--tinta); color:var(--tinta); background:var(--suave); } .pm-l .va{ border-color:var(--acento); background:var(--rosa); color:var(--tinta); }
.pm-d{ display:grid; grid-template-columns:auto minmax(0,1fr); border:2px solid var(--tinta); } .pm-d > div{ padding:10px 14px; font:600 16px/1.4 var(--mono); } .pm-d .pm-p{ font:400 15px/1.5 var(--texto); border-left:2px solid var(--tinta); } .pm-p b{ color:var(--verde); } .pm-p .mal{ color:#A3141F; }
.pm-c{ margin:0; padding:8px 12px; font:400 14px/1.75 var(--mono); background:var(--fondo); overflow-x:auto; border:0; border-radius:0; } @container (max-width:560px){ .pm-d{ grid-template-columns:minmax(0,1fr); } .pm-d .pm-p{ border-left:0; border-top:2px solid var(--tinta); } }
`;
function monta(C, D, el) {
  const T = D[C.cual], P = T.pasos, L = T.lista, men = x => String(x).replace("-", "−"), fin = P.length - 1;
  avanza(el, C, "promesa" + C.cual, { n: P.length, css: CSS, palabra: "Momento",
    dentro: '<pre class="pm-c">' + esc("mayor = " + T.inicio + "\nfor x in lista:\n    if x > mayor:\n        mayor = x") + '</pre><div class="pm-l"></div><div class="pm-d"><div class="pm-m"></div><div class="pm-p" role="status"></div></div>',
    opciones: () => ({ si: "Sí, cambia", no: "No cambia" }), acierto: k => k ? new Set([P[k].cambia ? "si" : "no"]) : null, pregunta: k => "Toca el " + men(L[k - 1]) + ", y `mayor` vale " + men(P[k - 1].mayor) + ". ¿Cambia?",
    nota: k => !k ? "**Antes de empezar.** `mayor` vale " + men(P[0].mayor) + ", y aún no se ha mirado ninguno." : "**Vuelta " + k + ".** Mira el " + men(L[k - 1]) + ". " + (P[k].cambia ? "Es más grande: `mayor` pasa a valer " + men(P[k].mayor) + "." : "No es más grande: `mayor` se queda en " + men(P[k].mayor) + ".") + (k === fin ? " **Ya no quedan.** Devuelve " + men(P[k].mayor) + (P[k].mayor === T.es ? ", el más grande de la lista." : ", y el más grande es " + men(T.es) + ".") : ""),
    pinta(q, k, tapado) {
      q(".pm-l").innerHTML = L.map((x, i) => '<span class="' + (i === k - 1 ? "va" : i < k ? "ya" : "") + '">' + men(x) + "</span>").join(""); const p = P[tapado ? k - 1 : k];
      q(".pm-m").textContent = "mayor = " + men(p.mayor); q(".pm-p").innerHTML = "Promesa: <code>mayor</code> es el más grande de los que ya se han mirado. " + (p.cumple === null ? "Aún no hay nada que mirar." : p.cumple ? "<b>Se cumple ✓</b>" : '<b class="mal">No se cumple ✗</b>');
    } });
}
export default { render({ model, el }) { const C = lee(model, ["archivo", "cual"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
