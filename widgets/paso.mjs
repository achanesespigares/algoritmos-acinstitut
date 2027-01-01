// paso.mjs · Un programa, línea a línea: qué línea se ejecuta y qué hay guardado después (libro de Algoritmos · AC Institut)
// Los pasos salen de ejecutar el programa de verdad (herramientas/datos.py). Con «Predicción», en cada while se pregunta antes si la moneda cabe.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/14/pasos.json","cual":"8"}
import { esc, lee, trae, carga, avanza, tira } from "./base.mjs";
const CSS = `
.pa-g{ display:grid; grid-template-columns:minmax(0,1.25fr) minmax(0,1fr); gap:14px; align-items:start; } @container (max-width:640px){ .pa-g{ grid-template-columns:minmax(0,1fr); } }
.pa-c{ margin:0; padding:8px 0; font:400 14px/1.8 var(--mono); background:var(--fondo); overflow-x:auto; border:0; border-radius:0; } .pa-c span{ display:block; white-space:pre; padding:0 12px; min-width:max-content; } .pa-c span::before{ content:attr(data-n); display:inline-block; width:1.9em; color:var(--banda); } .pa-c .va{ background:color-mix(in srgb,var(--acento) 20%,#fff); box-shadow:inset 4px 0 0 var(--acento); }
.pa-v{ display:grid; grid-template-columns:auto minmax(0,1fr); gap:4px 14px; padding:10px 12px; margin:0; } .pa-v dt{ font:500 14px/1.6 var(--mono); color:var(--banda); } .pa-v dd{ margin:0; font:600 15px/1.5 var(--mono); overflow-wrap:anywhere; } .pa-v dd.cambia{ color:var(--acento); } .pa-t{ padding:0 12px 12px; }
@container (max-width:640px){ .pa-c{ font-size:12.5px; } }
`;
function monta(C, D, el) {
  const T = D[C.cual], P = T.pasos, lista = l => "[" + l.join(", ") + "]";
  avanza(el, C, "paso" + C.archivo + C.cual, { n: P.length, css: CSS,
    dentro: '<div class="pa-g"><div class="mv-caja"><div class="mv-barra"><span>El programa</span></div><pre class="pa-c">' + T.codigo.map((l, i) => '<span data-n="' + (i + 1) + '">' + esc(l) + "</span>").join("") + '</pre></div><div class="mv-caja"><div class="mv-barra vino"><span>Lo que hay guardado</span></div><dl class="pa-v"></dl><div class="pa-t"></div></div></div>',
    opciones: () => ({ si: "Sí, cabe", no: "No cabe" }), acierto: k => "cabe" in P[k] ? new Set([P[k].cabe ? "si" : "no"]) : null, pregunta: k => (P[k].falta === 1 ? "Falta 1" : "Faltan " + P[k].falta) + " y toca la moneda de " + P[k].moneda + ". ¿Cabe?", nota: k => P[k].nota,
    pinta(q, k) {
      const p = P[k], a = P[k - 1] || {}; el.querySelectorAll(".pa-c span").forEach((s, i) => s.classList.toggle("va", i + 1 === p.linea));
      q(".pa-v").innerHTML = [["falta", p.falta, a.falta], ["moneda", p.moneda ?? "–", a.moneda ?? "–"], ["dado", lista(p.dado), lista(a.dado || [])]].map(([n, v, w]) => "<dt>" + n + '</dt><dd class="' + (k && v !== w ? "cambia" : "") + '">' + esc(v) + "</dd>").join("");
      q(".pa-t").innerHTML = tira("", p.dado, T.total);
    } });
}
export default { render({ model, el }) { const C = lee(model, ["archivo", "cual"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
