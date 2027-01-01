// ventana.mjs · Una ventana de siete días que se desliza: lo que entra y lo que sale (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","km":[5,2,0,…],"dias":7}
import { lee, avanza } from "./base.mjs";
const CSS = `
.vn-b{ display:grid; grid-template-columns:repeat(var(--n),minmax(0,1fr)); gap:2px; align-items:end; height:132px; border-bottom:2px solid var(--tinta); } .vn-b span{ display:flex; flex-direction:column; justify-content:flex-end; align-items:center; gap:2px; height:100%; font:600 12.5px/1 var(--mono); color:var(--banda); } .vn-b i{ display:block; width:100%; height:calc(var(--h)*1%); min-height:2px; background:var(--fila); } .vn-b .en i{ background:var(--acento); } .vn-b .en{ color:var(--tinta); } .vn-b .entra i{ background:var(--verde); } .vn-b .sale i{ background:repeating-linear-gradient(135deg,var(--acento) 0 3px,#fff 3px 6px); }
.vn-d{ display:flex; flex-wrap:wrap; gap:6px 18px; font-size:14px; color:var(--sub); } .vn-d i{ display:inline-block; width:14px; height:14px; margin-right:6px; vertical-align:-2px; background:var(--acento); } .vn-d .b{ background:var(--verde); } .vn-d .c{ background:repeating-linear-gradient(135deg,var(--acento) 0 3px,#fff 3px 6px); }
.vn-t{ display:grid; grid-template-columns:minmax(0,1fr) auto auto; gap:6px 18px; font-size:14.5px; } .vn-t b{ font:700 15px/1.4 var(--mono); text-align:right; } .vn-t h6{ margin:0; font:600 13px/1.4 var(--titulo); color:var(--banda); text-align:right; } .vn-t h6:first-child{ text-align:left; }
@container (max-width:560px){ .vn-b{ gap:1px; } .vn-b span{ font-size:10.5px; } }
`;
function monta(C, el) {
  const K = C.km, D = C.dias, N = K.length - D + 1, S = Array.from({ length: N }, (_, i) => K.slice(i, i + D).reduce((a, b) => a + b, 0)), M = Math.max(...K), mejor = k => Math.max(...S.slice(0, k + 1));
  avanza(el, C, "ventana", { n: N, css: CSS, palabra: "Semana", dentro: '<div class="vn-b" style="--n:' + K.length + '" role="img" aria-label="Kilómetros de cada día"></div><div class="vn-d"><span><i></i>En la ventana</span><span><i class="b"></i>Acaba de entrar</span><span><i class="c"></i>Acaba de salir</span></div><div class="vn-t"></div>',
    opciones: () => ({ sube: "Sube", baja: "Baja", igual: "Se queda igual" }), acierto: k => k ? new Set([S[k] > S[k - 1] ? "sube" : S[k] < S[k - 1] ? "baja" : "igual"]) : null, pregunta: k => "Entra un día de " + K[k + D - 1] + " km y sale uno de " + K[k - 1] + ". ¿Qué le pasa a la suma?",
    nota: k => !k ? "Los " + D + " primeros días suman " + S[0] + " km. Esta vez sí hay que sumarlos todos." : S[k - 1] + " + " + K[k + D - 1] + " − " + K[k - 1] + " = **" + S[k] + "**. " + (S[k] > mejor(k - 1) ? "Es la mejor hasta ahora." : "La mejor sigue siendo " + mejor(k) + ".") + (k === N - 1 ? " **Se acabó.**" : ""),
    pinta(q, k, tapado) { const v = tapado ? k - 1 : k; q(".vn-b").innerHTML = K.map((x, i) => '<span class="' + (k && i === k + D - 1 ? "en entra" : k && i === k - 1 ? "sale" : i >= k && i < k + D ? "en" : "") + '">' + x + '<i style="--h:' + x / M * 84 + '"></i></span>').join("");
      q(".vn-t").innerHTML = "<h6>Sumas y restas hechas</h6><h6>Esta vez</h6><h6>En total</h6><span>Sumando la semana entera</span><b>" + (D - 1) + "</b><b>" + (D - 1) * (v + 1) + "</b><span>Con la ventana</span><b>" + (v ? 2 : D - 1) + "</b><b>" + (D - 1 + 2 * v) + "</b>"; } });
}
export default { render({ model, el }) { monta(lee(model, ["km", "dias"]), el); } };
