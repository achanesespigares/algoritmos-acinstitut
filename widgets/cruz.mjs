// cruz.mjs · Multiplicar dos números de dos cifras con tres productos en vez de cuatro (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","parejas":[[47,86],[23,41],[98,76]]}
import { lee, avanza, miles } from "./base.mjs";
const CSS = `
.kz{ display:grid; grid-template-columns:44px minmax(0,1.35fr) minmax(0,1fr); gap:4px; max-width:460px; } .kz b{ display:grid; place-items:center; font:600 16px/1 var(--mono); color:var(--sub); min-height:30px; } .kz div{ display:grid; place-items:center; align-content:center; gap:6px; min-height:76px; border:2px solid var(--fila); background:#fff; font:600 17px/1.2 var(--mono); text-align:center; } .kz .b{ min-height:58px; } .kz small{ font:500 13px/1.3 var(--texto); color:var(--sub); } .kz .ya{ border-color:var(--verde); background:var(--verdef); } .kz .va{ border-color:var(--acento); background:var(--rosa); } .kz-p{ font:600 15px/1.5 var(--titulo); min-height:1.5em; }
`;
function monta(C, el, i = 0) {
  const [x, y] = C.parejas[i], a = Math.floor(x / 10), b = x % 10, c = Math.floor(y / 10), d = y % 10, T = [a * c, a * d, b * c, b * d], S = (a + b) * (c + d), X = T[1] + T[2];
  const N = ["Parte cada número en decenas y unidades: " + x + " es " + a * 10 + " + " + b + ", y " + y + " es " + c * 10 + " + " + d + ". Salen **cuatro casillas**, y cada una es un producto de una cifra por otra.",
    "Uno: " + a + "·" + c + " = " + T[0] + ". Son decenas por decenas, así que vale " + T[0] + " cientos.", "Dos: " + b + "·" + d + " = " + T[3] + ". Son unidades por unidades.",
    "Tres, y aquí está el truco: suma las cifras de cada número y multiplica. (" + a + " + " + b + ")·(" + c + " + " + d + ") = " + (a + b) + "·" + (c + d) + " = " + S + ". **Son las cuatro casillas a la vez.**",
    "Quita las dos que ya sabías: " + S + " − " + T[0] + " − " + T[3] + " = " + X + ". Es lo que suman las otras dos, **y no las has multiplicado**.", "Junta: " + T[0] + "·100 + " + X + "·10 + " + T[3] + " = **" + miles(x * y) + "**. Tres productos, y no cuatro."];
  const E = [["", "", "", ""], ["va", "", "", ""], ["ya", "", "", "va"], ["va", "va", "va", "va"], ["ya", "va", "va", "ya"], ["ya", "ya", "ya", "ya"]];
  avanza(el, C, "cruz" + i, { n: 6, css: CSS, antes: '<div class="mv-tabs mv-fila" role="group" aria-label="Qué se multiplica">' + C.parejas.map((p, k) => '<button type="button" class="mv-b" data-c="' + k + '" aria-pressed="' + (k === i) + '">' + p[0] + " × " + p[1] + "</button>").join("") + "</div>", dentro: '<div class="kz"></div><p class="kz-p"></p>', nota: k => N[k],
    pinta(q, k) { const v = [k >= 1, k >= 5, k >= 5, k >= 2], t = [a + "·" + c, a + "·" + d, b + "·" + c, b + "·" + d], en = ["cientos", "decenas", "decenas", "unidades"]; const caja = j => '<div class="' + E[k][j] + (j > 1 ? " b" : "") + '">' + t[j] + (v[j] && j !== 1 && j !== 2 ? " = " + T[j] : "") + "<small>" + en[j] + "</small></div>"; q(".kz").innerHTML = "<b></b><b>" + c * 10 + "</b><b>" + d + "</b><b>" + a * 10 + "</b>" + caja(0) + caja(1) + "<b>" + b + "</b>" + caja(2) + caja(3); q(".kz-p").textContent = "Productos hechos: " + [0, 1, 2, 3, 3, 3][k] + (k >= 4 ? ". Las dos de la diagonal suman " + X : ""); } });
  el.querySelectorAll("[data-c]").forEach(z => z.addEventListener("click", () => monta(C, el, +z.dataset.c)));
}
export default { render({ model, el }) { monta(lee(model, ["parejas"]), el); } };
