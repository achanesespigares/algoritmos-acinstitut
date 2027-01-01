// marcas.mjs · Buscar por mitades con dos marcas, mirada a mirada (libro de Algoritmos · AC Institut)
// Las miradas salen de ejecutar programas/05/busca.py. Con «Predicción» se pregunta qué mitad se tira.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/05/marcas.json"}
import { lee, trae, carga, avanza } from "./base.mjs";
const CSS = `
.mc-l{ display:grid; grid-template-columns:repeat(var(--n),minmax(0,1fr)); gap:3px; } .mc-l span{ display:grid; place-items:center; height:42px; border:2px solid var(--tinta); background:#fff; font:600 15px/1 var(--mono); min-width:0; } .mc-l .no{ border-color:var(--fila); color:#8A8A8A; background:var(--fondo); } .mc-l .va{ background:var(--acento); border-color:var(--acento); color:#fff; } .mc-l .ese{ background:var(--verde); border-color:var(--verde); color:#fff; }
.mc-l b{ height:22px; text-align:center; font:700 14px/22px var(--mono); color:var(--acento); } @container (max-width:560px){ .mc-l{ gap:2px; } .mc-l span{ font-size:12px; border-width:1.5px; height:38px; } .mc-l b{ font-size:12px; } }
`;
function monta(C, D, el, i = 0) {
  const T = D.casos[i], L = D.lista, P = T.pasos, N = L.length;
  avanza(el, C, "marcas" + i, { n: P.length + 1, css: CSS, palabra: "Momento",
    antes: '<div class="mv-tabs mv-fila" role="group" aria-label="Qué se busca">' + D.casos.map((c, k) => '<button type="button" class="mv-b" data-c="' + k + '" aria-pressed="' + (k === i) + '">Buscar el ' + c.x + "</button>").join("") + "</div>",
    dentro: '<div class="mc-l" style="--n:' + N + '"></div>',
    opciones: () => ({ izq: "La izquierda", der: "La derecha", ese: "Ninguna: es ese" }), acierto: k => k ? new Set([{ menor: "izq", mayor: "der", ese: "ese" }[P[k - 1].es]]) : null, pregunta: k => "En el medio está el " + L[P[k - 1].m] + ", y buscas el " + T.x + ". ¿Qué mitad se tira?",
    nota: k => { if (!k) return "**Promesa:** si el " + T.x + " está, está entre `a` y `b`. Al empezar son los dos extremos."; const p = P[k - 1], v = L[p.m], f = k === P.length, hay = p.es === "menor" ? p.b - p.m : p.m - p.a; return p.es === "ese" ? "Es el " + v + ". Está en el sitio " + p.m + ", contando desde el 0. Ha bastado con **" + k + (k === 1 ? " mirada**." : " miradas**.") : "El " + v + " es " + p.es + " que el " + T.x + ": fuera él y todos los de la " + (p.es === "menor" ? "izquierda" : "derecha") + ". " + (f ? "**No queda ninguno**, así que el " + T.x + " no está. " + k + " miradas." : hay === 1 ? "Queda 1." : "Quedan " + hay + "."); },
    pinta(q, k, tapado) {
      const p = k ? P[k - 1] : { a: 0, b: N - 1, m: null }, d = k && !tapado ? (p.es === "menor" ? [p.m + 1, p.b] : p.es === "mayor" ? [p.a, p.m - 1] : [p.m, p.m]) : [p.a, p.b], ma = tapado || !k ? p.a : p.es === "ese" ? p.a : d[0], mb = tapado || !k ? p.b : p.es === "ese" ? p.b : d[1];
      q(".mc-l").innerHTML = L.map((x, j) => '<span class="' + (k && j === p.m ? (p.es === "ese" && !tapado ? "ese" : "va") : j < d[0] || j > d[1] ? "no" : "") + '">' + x + "</span>").join("") + L.map((_, j) => "<b>" + (ma <= mb ? (j === ma ? "a" : "") + (j === mb ? "b" : "") : "") + "</b>").join("");
    } });
  el.querySelectorAll("[data-c]").forEach(b => b.addEventListener("click", () => monta(C, D, el, +b.dataset.c)));
}
export default { render({ model, el }) { const C = lee(model, ["archivo"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
