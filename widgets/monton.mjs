// monton.mjs · Un montón: entra uno y sube, sale el primero y el último se hunde (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","monton":[1,4,3,9,8,7],"entran":[2,6,0,5]}
import { md, lee, marco, PROY } from "./base.mjs";
const CSS = `
.hm-a{ position:relative; height:232px; } .hm-a svg{ position:absolute; inset:0; width:100%; height:100%; } .hm-a line{ stroke:var(--filete); stroke-width:1.5; vector-effect:non-scaling-stroke; } .hm-a b{ position:absolute; transform:translate(-50%,-50%); display:grid; place-items:center; width:40px; height:40px; border:2px solid var(--tinta); border-radius:50%; background:#fff; font:700 16px/1 var(--mono); } .hm-a .va{ background:var(--acento); border-color:var(--acento); color:#fff; } .hm-a .mira{ border-color:var(--acento); background:var(--rosa); } .hm-a .alto{ border-color:var(--verde); background:var(--verdef); }
.hm-l{ display:flex; flex-wrap:wrap; gap:3px; } .hm-l span{ display:grid; justify-items:center; gap:3px; font:500 12px/1 var(--mono); color:var(--banda); } .hm-l i{ display:grid; place-items:center; width:34px; height:36px; border:2px solid var(--fila); background:#fff; color:var(--tinta); font:600 15px/1 var(--mono); font-style:normal; } .hm-l .va i{ border-color:var(--acento); background:var(--acento); color:#fff; } .hm-l .mira i{ border-color:var(--acento); background:var(--rosa); } .hm-l h6{ width:100%; margin:0 0 3px; font:600 13.5px/1.3 var(--titulo); }
@container (max-width:560px){ .hm-a b{ width:32px; height:32px; font-size:14px; } .hm-l i{ width:28px; height:32px; font-size:13.5px; } }
`;
export const hijo = (m, i) => { const h = 2 * i + 1; return h >= m.length ? -1 : h + 1 < m.length && m[h + 1] < m[h] ? h + 1 : h; };
// Un paso: s = {m, i, modo, c}. Compara, cambia si hace falta, y dice si ha terminado
export function paso(s) {
  const m = s.m.slice();
  if (s.modo === "sube") { const p = (s.i - 1) >> 1, v = m[s.i], a = m[p]; if (s.i === 0) return { ...s, modo: "", fin: "arriba" }; if (v < a) { m[s.i] = a; m[p] = v; return { m, i: p, modo: p ? "sube" : "", c: s.c + 1, v, a, cambia: true, fin: p ? "" : "arriba" }; } return { ...s, modo: "", c: s.c + 1, v, a, cambia: false, fin: "quieto" }; }
  const h = hijo(m, s.i); if (h < 0) return { ...s, modo: "", fin: "abajo" };
  const c = s.c + (2 * s.i + 2 < m.length ? 2 : 1), v = m[s.i], a = m[h]; if (v <= a) return { ...s, modo: "", c, v, a, cambia: false, fin: "quieto" };
  m[s.i] = a; m[h] = v; return { m, i: h, modo: hijo(m, h) < 0 ? "" : "baja", c, v, a, cambia: true, fin: hijo(m, h) < 0 ? "abajo" : "" };
}
export const entra = (m, x) => ({ m: [...m, x], i: m.length, modo: m.length ? "sube" : "", c: 0 });
export const sale = m => { const r = m.slice(1, -1); return m.length < 2 ? { m: [], i: -1, modo: "", c: 0 } : { m: [m[m.length - 1], ...r], i: 0, modo: m.length > 2 ? "baja" : "", c: 0 }; };
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><button type="button" class="mv-b" data-h="mete"></button><button type="button" class="mv-b" data-h="saca">Sacar el primero</button><button type="button" class="mv-b prim" data-h="paso">Paso ▶</button><button type="button" class="mv-b" data-h="nuevo">Empezar otra vez</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="hm-a" role="img" aria-label="El montón, en forma de árbol"></div><div class="hm-l"></div>');
  let s, j, t; const nuevo = () => { s = { m: C.monton.slice(), i: -1, modo: "", c: 0 }; j = 0; t = "Cada número es más pequeño que los dos que tiene debajo, o igual. Mete uno, o saca el primero."; };
  const cuenta = () => " " + s.c + (s.c === 1 ? " comparación" : " comparaciones") + ", con " + s.m.length + " en el montón.";
  function pinta() {
    const m = s.m, n = m.length, F = i => Math.floor(Math.log2(i + 1)), x = i => { const f = F(i), k = i + 1 - 2 ** f; return (k + .5) / 2 ** f * 100; }, y = i => 9 + F(i) * 27, p = s.modo === "sube" ? (s.i - 1) >> 1 : -1, h = s.modo === "baja" ? [2 * s.i + 1, 2 * s.i + 2].filter(k => k < n) : [], cl = i => i === s.i && s.modo ? "va" : i === p || h.includes(i) ? "mira" : "";
    q('[data-h="mete"]').textContent = j < C.entran.length ? "Meter un " + C.entran[j] : "No quedan"; q('[data-h="mete"]').disabled = !!s.modo || j >= C.entran.length || n >= 15; q('[data-h="saca"]').disabled = !!s.modo || !n; q('[data-h="paso"]').disabled = !s.modo; q(".mv-narr").innerHTML = md(t);
    q(".hm-a").innerHTML = '<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">' + m.map((_, i) => i ? '<line x1="' + x(i) + '" y1="' + y(i) + '" x2="' + x((i - 1) >> 1) + '" y2="' + y((i - 1) >> 1) + '"/>' : "").join("") + "</svg>" + m.map((v, i) => '<b class="' + (cl(i) || (i ? "" : "alto")) + '" style="left:' + x(i) + "%;top:" + y(i) + '%">' + v + "</b>").join("");
    q(".hm-l").innerHTML = "<h6>En el programa es una lista</h6>" + m.map((v, i) => '<span class="' + cl(i) + '"><i>' + v + "</i>" + i + "</span>").join("");
  }
  const cuento = (a, d) => !d.cambia ? (a.modo === "sube" ? "El " + d.v + " no es menor que el " + d.a + " de arriba. **Se queda.**" : "El " + d.v + " no es mayor que el " + d.a + ", el menor de los de debajo. **Se queda.**") + cuenta() : a.modo === "sube" ? "El " + d.v + " es menor que el " + d.a + ": **suben y bajan**." + (d.fin ? " Ha llegado arriba del todo." + cuenta() : " ¿Y con el siguiente?") : "El menor de los de debajo es el " + d.a + ", y el " + d.v + " es mayor: **se cambian**." + (d.fin ? " Ya no tiene a nadie debajo." + cuenta() : " ¿Y ahora?");
  el.addEventListener("click", e => { const b = e.target.closest("[data-h]"); if (!b || b.disabled) return; const k = b.dataset.h;
    if (k === "nuevo") nuevo();
    else if (k === "mete") { const v = C.entran[j++]; s = entra(s.m, v); t = s.modo ? "El " + v + " entra en el último hueco. Hay que compararlo **solo con el que tiene encima**." : "Entra el " + v + ". Está solo."; }
    else if (k === "saca") { const v = s.m[0], u = s.m[s.m.length - 1]; s = sale(s.m); t = "Sale el " + v + ", **el más pequeño**." + (!s.m.length ? " El montón está vacío." : s.modo ? " Para tapar el hueco, el último, el " + u + ", se pone arriba. Ahora hay que hundirlo." : " Queda uno."); }
    else { const a = s, d = paso(s); s = d; t = cuento(a, d); } pinta(); });
  nuevo(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["monton", "entran"]), el); } };
