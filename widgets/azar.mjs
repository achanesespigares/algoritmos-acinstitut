// azar.mjs · Ordenar 100 números muchas veces eligiendo al azar: cuántas comparaciones salen (libro de Algoritmos · AC Institut)
// Las barras las grabó herramientas/datos2.py con 10 000 veces; «Otras mil» las hace aquí el navegador.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/08/azar.json"}
import { md, lee, trae, carga, marco, miles, PROY } from "./base.mjs";
const CSS = `
.az{ display:grid; gap:4px; } .az p{ font:600 13px/1.35 var(--titulo); color:var(--sub); } .az-h{ display:flex; align-items:flex-end; gap:2px; height:190px; border-bottom:2px solid var(--tinta); } .az-h i{ flex:1 1 0; height:var(--h); background:var(--acento); min-height:0; } .az-e{ display:flex; justify-content:space-between; font:500 13px/1.4 var(--mono); color:var(--sub); }
.az-t{ position:relative; height:30px; background:var(--fondo); border:1px solid var(--fila); } .az-t b{ position:absolute; top:-1px; bottom:-1px; left:var(--a); width:var(--w); background:var(--acento); } .az-t u{ position:absolute; top:-1px; bottom:-1px; right:0; width:4px; background:var(--tinta); }
`;
function monta(C, D, el) {
  const q = marco(el, C, CSS, '<div class="mv-fila"><button type="button" class="mv-b prim az-m">Otras mil, ahora</button><button type="button" class="mv-b az-z">Las ' + miles(D.veces) + " grabadas</button>" + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="az"><p>Cuántas veces ha salido cada cantidad</p><div class="az-h" role="img"></div><div class="az-e"><span class="az-1"></span><span class="az-2"></span></div></div><div class="az"><p>Lo mismo, en la escala entera</p><div class="az-t"><b></b><u></u></div><div class="az-e"><span>0</span><span>lo peor: ' + miles(D.peor) + "</span></div></div>");
  const n = D.n, suelta = () => { let c = 0; const f = [n]; while (f.length) { const k = f.pop(); if (k > 1) { const p = Math.floor(Math.random() * k); c += k - 1; f.push(p, k - 1 - p); } } return c; };
  let R = D, vivo = false;
  function otras() { const v = Array.from({ length: 1000 }, suelta), a = Math.floor(Math.min(...v) / D.ancho) * D.ancho, B = new Array(Math.floor((Math.max(...v) - a) / D.ancho) + 1).fill(0); v.forEach(x => B[Math.floor((x - a) / D.ancho)]++); R = { veces: 1000, desde: a, barras: B, menos: Math.min(...v), mas: Math.max(...v), media: Math.round(v.reduce((x, y) => x + y, 0) / 1000) }; vivo = true; }
  function pinta() {
    const a = Math.min(D.desde, R.desde), fin = Math.max(D.desde + D.barras.length * D.ancho, R.desde + R.barras.length * D.ancho), N = (fin - a) / D.ancho, M = Math.max(...R.barras), V = Array.from({ length: N }, (_, i) => R.barras[i - (R.desde - a) / D.ancho] || 0);
    q(".az-h").innerHTML = V.map(x => '<i style="--h:' + x / M * 100 + '%"></i>').join(""); q(".az-h").setAttribute("aria-label", "Entre " + R.menos + " y " + R.mas + " comparaciones, con media " + R.media); q(".az-1").textContent = miles(a); q(".az-2").textContent = miles(fin) + " comparaciones";
    q(".az-t b").style.cssText = "--a:" + R.menos / D.peor * 100 + "%;--w:" + (R.mas - R.menos) / D.peor * 100 + "%"; q(".az-z").disabled = !vivo;
    q(".mv-narr").innerHTML = md((vivo ? "Mil veces, hechas ahora mismo. " : miles(D.veces) + " veces. ") + "La que menos, **" + R.menos + "**. La que más, **" + R.mas + "**. De media, " + R.media + ". Lo peor posible son " + miles(D.peor) + ", y **ni se acerca**.");
  }
  q(".az-m").addEventListener("click", () => { otras(); pinta(); }); q(".az-z").addEventListener("click", () => { R = D; vivo = false; pinta(); }); pinta();
}
export default { render({ model, el }) { const C = lee(model, ["archivo"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
