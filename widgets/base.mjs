// base.mjs · Lo que comparten los visualizadores del libro de Algoritmos (AC Institut): el estilo, los textos y el avance paso a paso.
// MyST solo copia los visualizadores que se citan en los capítulos: este lo copia .github/workflows/publicar.yml.
export const ESTILOS = `
.mv{ --acento:#7A1F36; --suave:#F6F0EE; --oscuro:#5A1628; --banda:#666; --filete:#9A9A9A; --fila:#D4D4D4; --fondo:#F4F4F4; --sub:#333; --tinta:#111; --verde:#1E6B52; --verdef:#E3F1EB; --rosa:#F1DFE3;
  --titulo:"Montserrat","Helvetica Neue",Arial,sans-serif; --texto:"Arimo","Liberation Sans",Arial,sans-serif; --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
  font:400 15px/1.55 var(--texto); color:var(--tinta); background:#fff; display:flex; flex-direction:column; gap:14px; padding:16px; border:1px solid var(--fila); border-radius:10px; margin:1.25rem 0; container-type:inline-size; }
.mv *{ box-sizing:border-box; } .mv p{ margin:0; }
.mv-cab{ display:flex; justify-content:space-between; align-items:baseline; gap:10px; flex-wrap:wrap; } .mv-tit{ font:700 18px/1.2 var(--titulo); } .mv-etq{ font:600 12px/1 var(--titulo); color:var(--acento); border:1.5px solid var(--acento); border-radius:6px; padding:5px 8px; }
.mv-idea{ color:var(--sub); max-width:72ch; } .mv code{ font:500 13.5px var(--mono); background:#fff; padding:0 3px; border-radius:3px; }
.mv-fila{ display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
.mv-b{ font:600 14px/1 var(--titulo); color:var(--tinta); background:#fff; border:1px solid var(--tinta); border-radius:999px; padding:10px 15px; min-height:40px; cursor:pointer; } .mv-b:hover{ background:var(--suave); } .mv :focus-visible{ outline:3px solid var(--acento); outline-offset:2px; }
.mv-b.prim{ background:var(--acento); border-color:var(--acento); color:#fff; } .mv-b.prim:hover{ background:var(--oscuro); } .mv-b:disabled{ opacity:.35; cursor:default; } .mv-b[aria-pressed=true]{ background:var(--tinta); color:#fff; } .mv-opc .mv-b, .mv-tabs .mv-b{ border-radius:6px; font-size:13.5px; }
.mv-cuenta{ font:600 13px var(--titulo); color:var(--banda); }
.mv-narr{ padding:10px 12px; background:var(--suave); min-height:4.6em; } @container (max-width:560px){ .mv-narr{ min-height:7.6em; } }
.mv-opc{ display:flex; flex-wrap:wrap; gap:8px; } .mv-opc[hidden]{ display:none; }
.mv-caja{ border:2px solid var(--tinta); background:#fff; min-width:0; } .mv-barra{ background:var(--tinta); color:#fff; padding:7px 12px; font:600 13px/1.25 var(--titulo); display:flex; justify-content:space-between; gap:8px; } .mv-barra.vino{ background:var(--acento); } .mv-barra span:last-child:not(:first-child){ font-weight:500; text-align:right; }
.mv-ord{ margin:0; padding:6px 0; font:400 13.5px/1.75 var(--mono); background:var(--fondo); overflow-x:auto; border:0; border-radius:0; } .mv-ord > span{ display:block; white-space:pre; padding:0 12px; min-width:max-content; } .mv-ord .va{ background:color-mix(in srgb,var(--acento) 20%,#fff); box-shadow:inset 4px 0 0 var(--acento); } .mv-ord .luego{ color:var(--banda); } .mv-ord em{ font:italic 400 14px/1.5 var(--texto); }
.mv-sale{ border-top:2px solid var(--tinta); padding:8px 12px 10px; } .mv-sale h6{ margin:0 0 2px; font:600 12.5px/1.3 var(--titulo); color:var(--banda); } .mv-sale pre{ margin:0; padding:0; background:none; border:0; font:500 13px/1.55 var(--mono); color:var(--tinta); white-space:pre-wrap; overflow-wrap:anywhere; min-height:4.7em; } .mv-sale pre.mal{ color:#A3141F; } .mv-sale pre.nada{ font:400 14px/1.5 var(--texto); color:var(--banda); }
.mv-sello{ font-size:13.5px; color:var(--sub); } .mv-sello b{ color:var(--acento); } .mv a{ color:var(--acento); text-underline-offset:2px; }
.mv:fullscreen{ overflow:auto; margin:0; border-radius:0; font-size:20px; padding:24px 32px; } .mv:fullscreen .mv-tit{ font-size:26px; } .mv:fullscreen .mv-ord, .mv:fullscreen .mv-sale pre{ font-size:19px; }
@media (prefers-reduced-motion:reduce){ .mv *{ transition:none !important; animation:none !important; } }
.mv-mon{ display:inline-grid; place-items:center; width:46px; height:46px; border:2px solid var(--tinta); border-radius:50%; background:#fff; color:var(--tinta); font:600 15px/1 var(--mono); flex:none; } button.mv-mon{ cursor:pointer; box-shadow:0 2px 0 var(--tinta); } button.mv-mon:hover{ background:var(--rosa); } button.mv-mon:active{ transform:translateY(2px); box-shadow:none; } button.mv-mon:disabled{ opacity:.3; cursor:default; box-shadow:none; background:#fff; }
.mv-ti{ display:grid; gap:4px; } .mv-ti h6{ margin:0; font:600 14px/1.35 var(--titulo); color:var(--tinta); } .mv-tira{ display:flex; gap:2px; height:38px; } .mv-tira span{ display:grid; place-items:center; min-width:0; overflow:hidden; flex:var(--v) 1 0; background:var(--rosa); border:1.5px solid var(--acento); color:var(--tinta); font:600 14px/1 var(--mono); } .mv-tira.bien span{ background:var(--verdef); border-color:var(--verde); } .mv-tira.yo span{ background:#fff; border-color:var(--tinta); } .mv-tira .falta{ background:repeating-linear-gradient(135deg,#fff 0 6px,var(--fondo) 6px 12px); border:1.5px dashed var(--filete); color:var(--banda); font:500 13px/1 var(--texto); }
.mv-pl{ position:relative; } .mv-pls{ position:absolute; inset:0; width:100%; height:100%; } .mv-pls path{ fill:none; stroke:var(--filete); stroke-width:2.5; vector-effect:non-scaling-stroke; } .mv-pls .va{ stroke:var(--acento); stroke-width:5; } .mv-pls .ya{ stroke:var(--verde); stroke-width:5; } .mv-pls .no{ stroke:var(--fila); stroke-dasharray:4 5; } .mv-plr, .mv-pln{ position:absolute; transform:translate(-50%,-50%); } .mv-pln{ z-index:1; }
`;
export const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
export const md = t => String(t).split("`").map((s, i) => i % 2 ? "<code>" + esc(s).replace(/\*/g, "&#42;") + "</code>" : esc(s)).join("").replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/\*([^*\s][^*]*)\*/g, "<em>$1</em>");
const MEMO = new Map(), DATOS = new Map();
export async function trae(f) { if (!DATOS.has(f)) DATOS.set(f, fetch(new URL("../" + f, import.meta.url)).then(r => { if (!r.ok) throw new Error(f + ": " + r.status); return r.json(); })); try { return await DATOS.get(f); } catch (e) { DATOS.delete(f); throw e; } }
export function lee(model, nombres) { return Object.fromEntries([...nombres, "titulo", "etiqueta", "idea", "notas"].map(n => [n, model.get(n)])); }
export function marco(el, C, css, dentro, botones = "") {
  el.innerHTML = "<style>" + ESTILOS + css + '</style><div class="mv" tabindex="-1"><div class="mv-cab"><span class="mv-tit">' + esc(C.titulo || "") + '</span><span class="mv-etq">' + esc(C.etiqueta || "") + '</span></div><p class="mv-idea">' + md(C.idea || "") + "</p>" + dentro + "</div>";
  const raiz = el.querySelector(".mv"), proy = el.querySelector(".mv-proy");
  if (proy) if (!document.fullscreenEnabled || !raiz.requestFullscreen) proy.remove();
  else proy.addEventListener("click", () => { document.fullscreenElement || (raiz.getRootNode() || {}).fullscreenElement ? document.exitFullscreen() : raiz.requestFullscreen().then(() => raiz.focus()).catch(() => {}); });
  return s => el.querySelector(s);
}
// Un visualizador que avanza: n pasos, pinta(q, k, tapado). Con «Predicción», opciones(k) → {id: texto} y acierto(k) → Set (o null si en ese paso no se pregunta)
export function avanza(el, C, clave, { n, css, antes = "", dentro, pinta, opciones, acierto, pregunta, nota, palabra = "Paso" }) {
  const q = marco(el, C, css, antes + '<div class="mv-fila"><button type="button" class="mv-b mv-atras" aria-label="Paso anterior">◀</button><button type="button" class="mv-b prim mv-sigue">Paso ▶</button>' + (opciones ? '<button type="button" class="mv-b mv-pred" aria-pressed="false" title="Di tú qué va a pasar antes de verlo">Predicción</button>' : "") + '<button type="button" class="mv-b mv-proy" title="Pantalla completa, para clase">Proyectar</button><span class="mv-cuenta"></span></div><p class="mv-narr" aria-live="polite"></p><div class="mv-opc" role="group" aria-label="Qué va a pasar" hidden></div>' + dentro);
  let { k, pred } = MEMO.get(clave) || { k: 0, pred: false }, tapado = false, intento = null; k = Math.min(k, n - 1);
  const todas = k => opciones(k);
  function ve() {
    let t = nota ? nota(k) : (C.notas || [])[k] || "";
    if (tapado) t = "**Dilo tú.** " + pregunta(k);
    else if (intento) { const c = acierto(k), O = todas(k), falta = [...c].filter(x => !intento.has(x)), sobra = [...intento].filter(x => !c.has(x)), f = l => l.map(x => "«" + O[x] + "»").join(", "); t = (falta.length + sobra.length ? "**Casi.** " + (falta.length ? "Faltaba " + f(falta) + ". " : "") + (sobra.length ? "Sobraba " + f(sobra) + ". " : "") : "**Justo.** ") + t; }
    q(".mv-narr").innerHTML = md(t); const o = q(".mv-opc"); o.hidden = !tapado;
    if (tapado) o.innerHTML = Object.entries(todas(k)).map(([x, y]) => '<button type="button" class="mv-b" data-o="' + esc(x) + '" aria-pressed="' + intento.has(x) + '">' + esc(y) + "</button>").join("");
    pinta(q, k, tapado); q(".mv-cuenta").textContent = palabra + " " + (k + 1) + " de " + n; q(".mv-atras").disabled = k === 0; q(".mv-sigue").textContent = tapado ? "Comprobar" : "Paso ▶"; q(".mv-sigue").disabled = !tapado && k === n - 1;
    if (q(".mv-pred")) q(".mv-pred").setAttribute("aria-pressed", String(pred)); MEMO.set(clave, { k, pred });
  }
  const tapa = () => { tapado = !!(pred && k > 0 && acierto(k)); intento = tapado ? new Set() : null; };
  q(".mv-sigue").addEventListener("click", () => { if (tapado) tapado = false; else if (k < n - 1) { k++; tapa(); } ve(); });
  q(".mv-atras").addEventListener("click", () => { if (k) k--; tapado = false; intento = null; ve(); });
  if (opciones) { q(".mv-pred").addEventListener("click", () => { pred = !pred; if (!pred) { if (tapado) k--; tapado = false; intento = null; } else if (k === n - 1) k = 0; ve(); });
    q(".mv-opc").addEventListener("click", e => { const b = e.target.closest("[data-o]"); if (!b) return; const x = b.dataset.o; if (intento.has(x)) intento.delete(x); else { if (x === "nada") intento.clear(); else intento.delete("nada"); intento.add(x); } el.querySelectorAll("[data-o]").forEach(m => m.setAttribute("aria-pressed", String(intento.has(m.dataset.o)))); }); }
  q(".mv").addEventListener("keydown", e => { if (e.ctrlKey || e.metaKey || e.altKey || /INPUT|TEXTAREA/.test(e.target.tagName)) return; if (e.key === "ArrowRight") { e.preventDefault(); q(".mv-sigue").click(); } if (e.key === "ArrowLeft") { e.preventDefault(); q(".mv-atras").click(); } });
  ve(); return { q, va: x => { k = x; tapado = false; intento = null; ve(); } };
}
// Si la explicación ha quedado fuera de la pantalla al contestar más abajo, la trae a la vista
export function asoma(n) { const r = n.getBoundingClientRect(); if (r.top < 70 || r.bottom > innerHeight) { n.style.scrollMarginTop = "84px"; n.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); } }
export function carga(el, promesa, monta) { el.textContent = "Cargando el visualizador…"; promesa.then(monta).catch(e => { el.textContent = "No se ha podido cargar el visualizador: " + e.message; }); }
export const PROY = '<button type="button" class="mv-b mv-proy" title="Pantalla completa, para clase">Proyectar</button>';
// Una cantidad hecha con monedas: una tira en la que cada moneda ocupa lo que vale
export const tira = (titulo, ms, total, clase = "") => { const s = ms.reduce((a, b) => a + b, 0); return '<div class="mv-ti">' + (titulo ? "<h6>" + md(titulo) + "</h6>" : "") + '<div class="mv-tira ' + clase + '" role="img" aria-label="' + esc((ms.join(" + ") || "ninguna moneda") + (s < total ? ", y faltan " + (total - s) : "")) + '">' + ms.map(m => '<span style="--v:' + m + '">' + (m / total < .035 ? "" : m) + "</span>").join("") + (s < total ? '<span class="falta" style="--v:' + (total - s) + '">' + ((total - s) / total < .2 ? total - s : "faltan " + (total - s)) + "</span>" : "") + "</div></div>"; };
// Un plano: los puntos en su sitio (en tantos por ciento) y las líneas que los unen. Con «curva», la línea se dobla: así se ven dos entre los mismos puntos
export const plano = (puntos, lineas, nodo, rotulo = () => "") => { const M = lineas.map(l => { const [x1, y1] = puntos[l.a], [x2, y2] = puntos[l.b], k = l.curva || 0; return { ...l, x1, y1, x2, y2, cx: (x1 + x2) / 2 - (y2 - y1) * k, cy: (y1 + y2) / 2 + (x2 - x1) * k }; }); return '<svg class="mv-pls" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">' + M.map(l => '<path class="' + (l.clase || "") + '" d="M' + l.x1 + " " + l.y1 + "Q" + l.cx + " " + l.cy + " " + l.x2 + " " + l.y2 + '"/>').join("") + "</svg>" + M.map((l, i) => { const r = rotulo(l, i); return r ? '<span class="mv-plr" style="left:' + ((l.x1 + l.x2) / 4 + l.cx / 2) + "%;top:" + ((l.y1 + l.y2) / 4 + l.cy / 2) + '%">' + r + "</span>" : ""; }).join("") + Object.entries(puntos).map(([k, [x, y]]) => '<span class="mv-pln" style="left:' + x + "%;top:" + y + '%">' + nodo(k) + "</span>").join(""); };
// El cambio goloso (o null si se queda atascado) y uno de los mejores, rellenando de menor a mayor
export function goloso(n, ms) { const c = []; for (const m of [...ms].sort((a, b) => b - a)) while (n >= m) { c.push(m); n -= m; } return n ? null : c; }
export function mejores(n, ms) { const T = [[]]; for (let x = 1; x <= n; x++) { T[x] = null; for (const m of [...ms].sort((a, b) => b - a)) if (m <= x && T[x - m] && (!T[x] || T[x - m].length + 1 < T[x].length)) T[x] = [m, ...T[x - m]].sort((a, b) => b - a); } return T; }
// Los números, con un espacio fino cada tres cifras. Y lo que tardaría un ordenador que diera diez millones de pasos por segundo
export const miles = n => String(n).length < 5 ? String(n) : String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "\u202f");
export function tarda(pasos) { const s = pasos / 1e7, uno = (x, a, b) => { const r = x < 10 ? Math.round(x * 10) / 10 : Math.round(x); return miles(r).replace(".", ",") + " " + (r === 1 ? a : b); }; return s < .001 ? "un instante" : s < 1 ? "menos de un segundo" : s < 60 ? uno(s, "segundo", "segundos") : s < 3600 ? uno(s / 60, "minuto", "minutos") : s < 86400 ? uno(s / 3600, "hora", "horas") : s < 31557600 ? uno(s / 86400, "día", "días") : s < 31557600e6 ? uno(s / 31557600, "año", "años") : "más de un millón de años"; }
