// escalera.mjs · El árbol de preguntas de la escalera: cuántas veces se pregunta lo mismo, y qué pasa al apuntarlo (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","tallas":[4,5,6]}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.ec-a{ position:relative; height:calc(var(--f)*46px + 30px); } .ec-a svg{ position:absolute; inset:0; width:100%; height:100%; } .ec-a line{ stroke:var(--filete); stroke-width:1.5; vector-effect:non-scaling-stroke; } .ec-a button{ position:absolute; transform:translate(-50%,-50%); width:30px; height:30px; padding:0; border:2px solid var(--tinta); border-radius:50%; background:#fff; color:var(--tinta); font:700 14px/1 var(--mono); cursor:pointer; } .ec-a .igual{ background:var(--acento); border-color:var(--acento); color:#fff; } .ec-a .sabe{ border-color:var(--verde); background:var(--verdef); } .ec-a .sabe.igual{ background:var(--verde); border-color:var(--verde); color:#fff; }
@container (max-width:560px){ .ec-a button{ width:23px; height:23px; font-size:12.5px; border-width:1.5px; } }
`;
export const arbol = (n, s) => { const N = [], L = [], ya = new Set(); let h = 0, hondo = 0; (function r(k, f) { hondo = Math.max(hondo, f); const i = N.push({ k, f }) - 1, c = []; if (k > 1) { if (s && ya.has(k)) N[i].sabe = true; else { c.push(r(k - 1, f + 1), r(k - 2, f + 1)); ya.add(k); } } N[i].x = c.length ? (N[c[0]].x + N[c[1]].x) / 2 : h++; c.forEach(j => L.push([i, j])); return i; })(n, 0); return { N, L, h, hondo }; };
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila mv-tabs" role="group" aria-label="Cuántos peldaños">' + C.tallas.map(n => '<button type="button" class="mv-b" data-n="' + n + '">' + n + " peldaños</button>").join("") + '</div><div class="mv-opc" role="group" aria-label="Si se apunta lo ya contestado"><button type="button" class="mv-b" data-s="0">Sin apuntar</button><button type="button" class="mv-b" data-s="1">Apuntando</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="ec-a"></div>');
  let n = C.tallas[1], s = 0, t = null;
  function pinta() {
    const { N, L, h, hondo } = arbol(n, s), m = n;
    const x = o => (o.x + .5) / h * 100, y = o => (o.f * 46 + 24) / (m * 46 + 2) * 100, v = k => { let a = 1, b = 1; while (k--) [a, b] = [b, a + b]; return a; }, veces = k => N.filter(o => o.k === k).length;
    el.querySelectorAll("[data-n]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.n === n))); el.querySelectorAll("[data-s]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.s === s)));
    q(".mv-narr").innerHTML = md(t === null ? (s ? "**" + N.length + " preguntas.** Las verdes ya estaban contestadas: se miran en la libreta y no se abren." : "Para saber las maneras de subir " + n + ", hacen falta las de " + (n - 1) + " y las de " + (n - 2) + ". Salen **" + N.length + " preguntas**. Toca una para ver cuántas veces se repite.") : "¿De cuántas maneras se suben **" + t + "**? De " + v(t) + ". Se ha preguntado **" + veces(t) + (veces(t) === 1 ? " vez**." : " veces**" + (s && t > 1 ? ", y solo se ha calculado la primera." : ", y siempre sale lo mismo.")));
    const A = q(".ec-a"); A.style.setProperty("--f", m - 1); A.innerHTML = '<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">' + L.map(([a, b]) => '<line x1="' + x(N[a]) + '" y1="' + y(N[a]) + '" x2="' + x(N[b]) + '" y2="' + y(N[b]) + '"/>').join("") + "</svg>" + N.map(o => '<button type="button" data-k="' + o.k + '" class="' + (o.sabe ? "sabe" : "") + (o.k === t ? " igual" : "") + '" style="left:' + x(o) + "%;top:" + y(o) + '%" aria-label="Maneras de subir ' + o.k + (o.sabe ? ", ya apuntada" : "") + '">' + o.k + "</button>").join("");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.n) { n = +b.dataset.n; t = null; } else if (b.dataset.s) { s = +b.dataset.s; t = null; } else if (b.dataset.k) t = t === +b.dataset.k ? null : +b.dataset.k; else return; pinta(); });
  pinta();
}
export default { render({ model, el }) { monta(lee(model, ["tallas"]), el); } };
