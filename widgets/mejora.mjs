// mejora.mjs · La misma frase, entendida de cuatro maneras, y quién gana con cada una (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/01/mejora.json"}
import { esc, md, lee, trae, carga, marco, PROY } from "./base.mjs";
const CSS = `
.me-g{ display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:10px; } @container (max-width:640px){ .me-g{ grid-template-columns:repeat(2,minmax(0,1fr)); } }
.me-a{ border:2px solid var(--fila); padding:10px; } .me-a.si{ border-color:var(--acento); background:var(--suave); } .me-a h6{ margin:0; font:700 15px/1.3 var(--titulo); color:var(--tinta); display:flex; justify-content:space-between; gap:6px; } .me-a h6 span{ color:var(--acento); font-size:12.5px; } .me-a svg{ display:block; width:100%; height:auto; margin:6px 0 2px; } .me-a p{ font:500 13px/1.5 var(--mono); } .me-a b{ font:700 15px/1.4 var(--mono); }
.me-r{ display:grid; gap:8px; } .me-r .mv-b{ text-align:left; line-height:1.35; border-radius:6px; }
`;
const c = x => String(x).replace(".", ",");
function dibuja(n, r) {
  const X = i => 10 + i * 30, Y = v => 62 - v * 5.4, usa = r === "final" || r === "veces" ? [0, 3] : r === "salto" ? (i => [i, i + 1])([0, 1, 2].reduce((m, i) => n[i + 1] - n[i] > n[m + 1] - n[m] ? i : m, 0)) : r ? [0, 1, 2, 3] : [];
  return '<svg viewBox="0 0 110 70" role="img" aria-label="Notas: ' + n.map(c).join(", ") + '"><line x1="4" x2="106" y1="62" y2="62" stroke="#D4D4D4"/><line x1="4" x2="106" y1="35" y2="35" stroke="#D4D4D4" stroke-dasharray="3 3"/><polyline points="' + n.map((v, i) => X(i) + "," + Y(v)).join(" ") + '" fill="none" stroke="#9A9A9A" stroke-width="1.5"/>' + (r === "salto" ? '<line x1="' + X(usa[0]) + '" y1="' + Y(n[usa[0]]) + '" x2="' + X(usa[1]) + '" y2="' + Y(n[usa[1]]) + '" stroke="#7A1F36" stroke-width="3"/>' : "") + n.map((v, i) => '<circle cx="' + X(i) + '" cy="' + Y(v) + '" r="' + (usa.includes(i) ? 4.5 : 3) + '" fill="' + (usa.includes(i) ? "#7A1F36" : "#111") + '"/>').join("") + "</svg>";
}
function monta(C, D, el) {
  const q = marco(el, C, CSS, '<div class="me-r" role="group" aria-label="Qué significa mejorar">' + D.reglas.map((r, i) => '<button type="button" class="mv-b" data-r="' + i + '">' + esc(r.frase) + "</button>").join("") + '</div><div class="mv-fila">' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="me-g"></div>');
  let k = null;
  function pinta() {
    const r = k === null ? null : D.reglas[k]; el.querySelectorAll("[data-r]").forEach((b, i) => b.setAttribute("aria-pressed", String(i === k)));
    q(".mv-narr").innerHTML = md(r ? "Gana **" + D.alumnos[r.gana].nombre + "**: " + r.cuentas[r.gana] + " = " + c(r.valores[r.gana]) + "." : "El punto del 5 va con una raya. Mira las cuatro y di quién ha mejorado más.");
    q(".me-g").innerHTML = D.alumnos.map((a, i) => '<div class="me-a' + (r && r.gana === i ? " si" : "") + '"><h6>' + esc(a.nombre) + (r && r.gana === i ? "<span>Gana</span>" : "") + "</h6>" + dibuja(a.notas, r && r.id) + "<p>" + a.notas.map(c).join(" · ") + "</p>" + (r ? "<b>" + c(r.valores[i]) + "</b>" : "") + "</div>").join("");
  }
  el.querySelectorAll("[data-r]").forEach((b, i) => b.addEventListener("click", () => { k = i; pinta(); })); pinta();
}
export default { render({ model, el }) { const C = lee(model, ["archivo"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
