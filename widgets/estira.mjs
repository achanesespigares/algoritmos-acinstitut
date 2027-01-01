// estira.mjs · Una ventana que se estira y se encoge: las canciones seguidas que caben en un viaje (libro de Algoritmos · AC Institut)
// Lo que entra y lo que sale se graba al ejecutar programas/11/racha.py.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/11/racha.json"}
import { lee, trae, carga, avanza, tira } from "./base.mjs";
const CSS = `
.et-l{ display:flex; gap:3px; } .et-l span{ flex:var(--v) 1 0; display:grid; place-items:center; height:44px; min-width:0; border:2px solid var(--fila); background:#fff; color:var(--banda); font:600 15px/1 var(--mono); } .et-l .en{ border-color:var(--acento); background:var(--rosa); color:var(--tinta); } .et-l .va{ background:var(--acento); color:#fff; } .et-l .fuera{ border-style:dashed; border-color:var(--acento); }
.et-t{ min-height:64px; } .et-m{ font:600 15px/1.4 var(--titulo); } .et-t .mv-tira span{ font-size:13px; }
`;
function monta(C, D, el) {
  const L = D.duran, P = D.pasos, sobra = k => P[k - 1].suma > D.cabe;
  avanza(el, C, "estira", { n: P.length + 1, css: CSS, dentro: '<div class="et-l" role="img" aria-label="Las canciones, en orden, con los minutos que dura cada una"></div><div class="et-t"></div><p class="et-m"></p>',
    opciones: () => ({ si: "Caben", no: "Hay que soltar una" }), acierto: k => k ? new Set([sobra(k) ? "no" : "si"]) : null, pregunta: k => (P[k - 1].que === "entra" ? "Entra una de " + L[P[k - 1].b] : "Sale la primera, de " + L[P[k - 1].a - 1]) + ". ¿Caben en " + D.cabe + " minutos?",
    nota: k => { if (!k) return "Diez canciones, en orden, y un viaje de " + D.cabe + " minutos. La ventana está vacía."; const p = P[k - 1], n = p.b - p.a + 1; return (p.que === "entra" ? "Entra la de " + L[p.b] + ": " : "Sale la primera, la de " + L[p.a - 1] + ": ") + "son " + p.suma + " minutos. " + (p.suma > D.cabe ? "**No caben.** Hay que soltar por delante." : "Caben: " + n + (n === 1 ? " canción" : " canciones") + ". " + (k > 1 && p.mejor > Math.max(0, ...P.slice(0, k - 1).map(x => x.mejor)) ? "La racha más larga hasta ahora." : "")) + (k === P.length ? " **Se acabó: " + D.sale + " seguidas, como mucho.**" : ""); },
    pinta(q, k, tapado) { const p = k ? P[k - 1] : { a: 0, b: -1, mejor: 0 }, v = L.slice(p.a, p.b + 1), s = v.reduce((x, y) => x + y, 0), m = tapado && k > 1 ? P[k - 2].mejor : p.mejor; q(".et-l").innerHTML = L.map((x, i) => '<span class="' + (i >= p.a && i <= p.b ? "en" + (k && p.que === "entra" && i === p.b ? " va" : "") : k && p.que === "sale" && i === p.a - 1 ? "fuera" : "") + '" style="--v:' + x + '">' + x + "</span>").join("");
      q(".et-t").innerHTML = tira(tapado ? "¿Caben?" : s > D.cabe ? "Sobran " + (s - D.cabe) + (s - D.cabe === 1 ? " minuto" : " minutos") : "El viaje, de " + D.cabe + " minutos", v, Math.max(D.cabe, s), tapado ? "yo" : s > D.cabe ? "" : "bien"); q(".et-m").textContent = "La racha más larga: " + m; } });
}
export default { render({ model, el }) { const C = lee(model, ["archivo"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
