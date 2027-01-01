// cifras.mjs · Ordenar números grandes con solo diez cajones, cifra a cifra, empezando por la última (libro de Algoritmos · AC Institut)
// Las pasadas salen de ejecutar programas/09/cifras.py. Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/09/cifras.json"}
import { lee, trae, carga, avanza } from "./base.mjs";
const CSS = `
.cf-l{ display:flex; flex-wrap:wrap; gap:6px; } .cf-l span{ font:600 18px/1 var(--mono); padding:10px 8px; border:2px solid var(--tinta); background:#fff; } .cf-l.fin span{ border-color:var(--verde); background:var(--verdef); } .cf-l b,.cf-c b{ color:#fff; background:var(--acento); padding:1px 2px; } .cf-l s,.cf-c s{ text-decoration:none; color:var(--filete); }
.cf-c{ display:grid; grid-template-columns:repeat(10,minmax(0,1fr)); gap:4px; } .cf-c > div{ border:2px solid var(--fila); border-top:0; min-height:104px; display:flex; flex-direction:column-reverse; gap:4px; padding:4px 2px; align-items:center; font:600 14px/1.3 var(--mono); } .cf-c > div.hay{ border-color:var(--tinta); } .cf-c > i{ font:600 14px/1.5 var(--mono); text-align:center; } .cf-h{ margin:0; font:600 13px/1.3 var(--titulo); color:var(--banda); } @container (max-width:560px){ .cf-c{ grid-template-columns:repeat(5,minmax(0,1fr)); } .cf-c > *:nth-child(-n+5){ order:1; } .cf-c > *:nth-child(n+6):nth-child(-n+10){ order:3; } .cf-c > *:nth-child(n+11):nth-child(-n+15){ order:2; } .cf-c > *:nth-child(n+16){ order:4; } .cf-c > div{ min-height:88px; } }
`;
const NOM = ["las unidades", "las decenas", "las centenas"];
function monta(C, D, el) {
  const P = D.pasadas, n = P.length, tres = x => String(x).padStart(3, "0"), pon = (x, c) => { const t = tres(x), i = 2 - c, z = 3 - String(x).length; return [...t].map((d, k) => k === i ? "<b>" + d + "</b>" : k < z ? "<s>" + d + "</s>" : d).join(""); };
  const ord = JSON.stringify([...D.lista].sort((a, b) => a - b));
  avanza(el, C, "cifras", { n: n + 1, css: CSS, palabra: "Momento", dentro: '<p class="cf-h cf-1"></p><div class="cf-c" role="img"></div><p class="cf-h">Así queda la lista</p><div class="cf-l"></div>',
    opciones: k => Object.fromEntries(D.lista.map(x => [x, tres(x)])), acierto: k => k ? new Set([String(P[k - 1].queda[0])]) : null, pregunta: k => "Se reparten por " + NOM[k - 1] + " y se recogen del cajón 0 al 9. ¿Cuál queda el primero?",
    nota: k => !k ? "Siete números de tres cifras. Al 97 y al 95 se les pone un 0 delante." : "Por **" + NOM[k - 1] + "**. " + (k === 1 ? "Así parece que no se ha ordenado nada." : k === 2 ? "Ahora están ordenados por sus dos últimas cifras. Los que empatan siguen como iban." : "**Ordenados**, y ninguno se ha comparado con otro."),
    pinta(q, k, tapado) {
      const j = tapado ? k - 1 : k, v = j ? P[j - 1].queda : D.lista; q(".cf-l").innerHTML = v.map(x => "<span>" + (k < n || tapado ? pon(x, j < n ? j : n - 1) : tres(x)) + "</span>").join(""); q(".cf-l").classList.toggle("fin", !tapado && k === n && JSON.stringify(v) === ord);
      const K = k && !tapado ? P[k - 1].cajones : Array.from({ length: 10 }, () => []); q(".cf-1").textContent = k ? "Los cajones, por " + NOM[k - 1] : "Los cajones"; q(".cf-c").innerHTML = K.map(c => '<div class="' + (c.length ? "hay" : "") + '">' + c.map(x => "<span>" + pon(x, k - 1) + "</span>").join("") + "</div>").join("") + K.map((_, d) => "<i>" + d + "</i>").join(""); q(".cf-c").setAttribute("aria-label", K.map((c, d) => c.length ? d + ": " + c.join(" ") : "").filter(Boolean).join("; ") || "Los diez cajones, vacíos");
    } });
}
export default { render({ model, el }) { const C = lee(model, ["archivo"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
