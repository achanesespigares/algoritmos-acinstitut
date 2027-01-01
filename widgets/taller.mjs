// taller.mjs · Escribe Python y ejecútalo aquí mismo, contando los pasos (libro de Algoritmos · AC Institut · anywidget para MyST / Jupyter Book 2)
// Un paso es una línea que se ejecuta: no depende del ordenador, y por eso sirve para comparar dos ideas.
// Python corre en el navegador (Pyodide, en un Web Worker para que un bucle sin fin no congele la página). Se sirve junto al libro
// (herramientas/motor.py lo copia en <web>/pyodide/); si no está, se pide a la CDN de Pyodide.
// Directiva: {"titulo","etiqueta","idea","archivo":"datos/14/taller.json","ejemplos":["cambio","mejor"]}. Lo que se ve antes de pulsar lo grabó herramientas/datos.py.
import { esc, md, lee, trae, carga, marco, miles } from "./base.mjs";
const VERSION = "314.0.7", CDN = "https://cdn.jsdelivr.net/pyodide/v" + VERSION + "/full/";
// El mismo Python sirve para el navegador y para herramientas/datos.py, que lo lee de aquí.
const MIRA = String.raw`# <mira>
import contextlib, io, json, sys

class Basta(BaseException):
    pass

def ejecuta(codigo, tope=2000000):
    """Ejecuta el código y devuelve lo que escribe, cuántas líneas se han ejecutado y el error, si lo hay."""
    r, dicho, pasos = {}, io.StringIO(), 0
    def cuenta(marco, que, _):
        nonlocal pasos
        if marco.f_code.co_filename != '<taller>':
            return None
        if que == 'line':
            pasos += 1
            if pasos > tope:
                raise Basta()
        return cuenta
    with contextlib.redirect_stdout(dicho):
        try:
            programa = compile(codigo, '<taller>', 'exec')
            sys.settrace(cuenta)
            try:
                exec(programa, {'__name__': '__main__'})
            finally:
                sys.settrace(None)
        except Basta:
            r['basta'] = tope
        except BaseException as e:
            n, t = (e.lineno if isinstance(e, SyntaxError) else None), e.__traceback__
            while t is not None:
                if t.tb_frame.f_code.co_filename == '<taller>':
                    n = t.tb_lineno
                t = t.tb_next
            r['error'] = {'tipo': type(e).__name__, 'texto': (str(e.msg if isinstance(e, SyntaxError) else e).strip().split('\n') or [''])[0][:300], 'linea': n}
    r['dicho'] = dicho.getvalue()[:6000]
    r['pasos'] = min(pasos, tope)
    return r
# </mira>`;
const PISTAS = {
  NameError: "Ese nombre no existe. ¿Está escrito igual que cuando lo creaste?",
  TypeError: "Le pides a un dato algo que no sabe hacer, como sumar un número y un texto.",
  ValueError: "El dato es del tipo correcto, pero no sirve para eso. `min([])`, por ejemplo: una lista vacía no tiene mínimo.",
  IndexError: "Esa posición no está en la lista. Recuerda que se cuenta desde el 0.",
  RecursionError: "La función se llama a sí misma sin parar. ¿Le falta el caso en que ya no hay nada que hacer?",
  SyntaxError: "Python no entiende esa línea. Suele faltar un paréntesis, una comilla o dos puntos.",
  AssertionError: "El programa tenía escrita una promesa, y en esa línea no se cumple.",
  ZeroDivisionError: "Se ha dividido entre 0. ¿Qué tendría que pasar en ese caso?",
  KeyError: "Ese nombre no está en el diccionario.",
  IndentationError: "Los espacios del principio de la línea no cuadran con los de al lado.",
};
const CSS = `
.ta-c{ display:block; width:100%; border:2px solid var(--tinta); border-radius:0; background:var(--fondo); color:var(--tinta); font:400 16px/1.6 var(--mono); padding:12px 14px; resize:vertical; white-space:pre; overflow-x:auto; tab-size:4; color-scheme:light; }
.ta-est{ font-size:14px; color:var(--banda); flex:1 1 180px; } .ta-res{ display:grid; gap:10px; border-top:1px solid var(--fila); padding-top:14px; min-height:170px; align-content:start; } .ta-de{ font:600 13px var(--titulo); color:var(--banda); }
.ta-res pre{ margin:0; font:500 15px/1.6 var(--mono); background:var(--fondo); color:var(--tinta); padding:12px 14px; border:0; border-radius:0; overflow-x:auto; }
.ta-pa{ font:700 17px/1.3 var(--titulo); } .ta-pa span{ font:400 14.5px/1.4 var(--texto); color:var(--sub); } .ta-err{ background:var(--suave); padding:12px 14px; display:grid; gap:6px; } .ta-err b{ color:var(--acento); }
`;
function dibuja(r) {
  let h = r.dicho ? "<pre>" + esc(r.dicho.replace(/\n$/, "")) + "</pre>" : r.error || r.basta ? "" : "<p>No ha escrito nada. Para ver un resultado, usa <code>print</code>.</p>";
  if (r.error) h += '<div class="ta-err"><p><b>' + esc(r.error.tipo) + "</b>" + (r.error.linea ? ", en la línea " + r.error.linea : "") + "</p><p><code>" + esc(r.error.texto) + "</code></p>" + (PISTAS[r.error.tipo] ? "<p>" + md(PISTAS[r.error.tipo]) + "</p>" : "") + "</div>";
  if (r.basta) h += '<div class="ta-err"><p><b>Lo he parado</b> en ' + miles(r.basta) + " pasos. O hay un bucle que no termina, o lo que pides es demasiado largo.</p></div>";
  else h += '<p class="ta-pa">' + miles(r.pasos) + (r.pasos === 1 ? " paso" : " pasos") + " <span>· líneas de tu programa que se han ejecutado</span></p>";
  return h;
}
// Un solo Python por página, que se carga la primera vez que alguien pulsa Ejecutar.
let PY = null;
function python() {
  if (PY) return PY.listo;
  const yo = PY = { w: null }, local = new URL("../pyodide/", import.meta.url).href;
  yo.listo = fetch(local + "pyodide.mjs", { method: "HEAD" }).then(r => r.ok ? local : CDN).catch(() => CDN).then(base => new Promise((si, no) => {
    const w = yo.w = new Worker(URL.createObjectURL(new Blob([`import { loadPyodide } from "${base}pyodide.mjs";
let py;
self.onmessage = async ({ data: m }) => { try {
  if (m.mira) { py = await loadPyodide({ indexURL: "${base}" }); py.runPython(m.mira); self.postMessage({ listo: py.runPython("sys.version.split()[0]") }); }
  else { py.globals.set("_c", m.codigo); self.postMessage({ hecho: py.runPython("json.dumps(ejecuta(_c))") }); }
} catch (e) { self.postMessage({ fallo: String(e) }); } };`], { type: "text/javascript" })), { type: "module" });
    w.onmessage = ({ data: m }) => { if (m.listo) { yo.version = m.listo; si(); } else no(new Error(m.fallo)); };
    w.onerror = e => no(new Error(e.message || "carga")); w.postMessage({ mira: MIRA });
  }));
  yo.listo.catch(() => { if (yo.w) yo.w.terminate(); if (PY === yo) PY = null; });
  return yo.listo;
}
const corre = codigo => new Promise((si, no) => {
  const w = PY.w, r = setTimeout(() => { w.terminate(); PY = null; no(new Error("tiempo")); }, 20000);
  w.onmessage = ({ data: m }) => { clearTimeout(r); m.hecho ? si(JSON.parse(m.hecho)) : no(new Error(m.fallo)); };
  w.postMessage({ codigo });
});
let NUM = 0;
function monta(C, D, el) {
  const E = C.ejemplos.map(k => D[k]), id = "ta" + (++NUM); let i = 0;
  const q = marco(el, C, CSS, (E.length > 1 ? '<div class="mv-tabs mv-fila" role="group" aria-label="Con qué programa">' + E.map((x, k) => '<button type="button" class="mv-b" data-e="' + k + '">' + esc(x.nombre) + "</button>").join("") + "</div>" : "") +
    '<textarea class="ta-c" id="' + id + '" aria-label="Tu código" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off"></textarea><div class="mv-fila"><button type="button" class="mv-b prim ta-e">Ejecutar ▶</button><button type="button" class="mv-b ta-d">Como estaba</button><span class="ta-est" role="status"></span></div><div class="ta-res" aria-live="polite"></div>');
  const c = q(".ta-c"), b = q(".ta-e"), est = q(".ta-est"), res = q(".ta-res");
  const alto = () => { c.rows = Math.min(26, Math.max(6, c.value.split("\n").length + 1)); };
  const pon = () => { c.value = E[i].codigo; alto(); est.textContent = ""; res.innerHTML = '<p class="ta-de">Lo que sale, grabado</p>' + dibuja(E[i].visto); el.querySelectorAll("[data-e]").forEach(x => x.setAttribute("aria-pressed", String(+x.dataset.e === i))); };
  el.querySelectorAll("[data-e]").forEach(x => x.addEventListener("click", () => { i = +x.dataset.e; pon(); }));
  q(".ta-d").addEventListener("click", pon); c.addEventListener("input", alto);
  c.addEventListener("keydown", e => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); b.click(); } });
  b.addEventListener("click", async () => {
    b.disabled = true; est.textContent = PY && PY.version ? "Ejecutando…" : "Descargando Python. La primera vez tarda un poco…";
    try { await python(); est.textContent = "Ejecutando…"; const r = await corre(c.value); est.textContent = "Hecho."; res.innerHTML = '<p class="ta-de">Ejecutado ahora en tu navegador, con Python ' + esc(PY.version) + "</p>" + dibuja(r); }
    catch (e) { est.textContent = ""; res.innerHTML = '<div class="ta-err"><p>' + (e.message === "tiempo" ? "<b>Lo he parado.</b> Llevaba 20 segundos. ¿Hay un bucle que no termina?" : "<b>Aquí no se ha podido cargar Python.</b> Hace falta conexión la primera vez, y algunas páginas no dejan descargarlo. Puedes copiar el código y probarlo en tu ordenador.") + "</p></div>" + (c.value === E[i].codigo ? '<p class="ta-de">Lo que sale, grabado</p>' + dibuja(E[i].visto) : ""); }
    b.disabled = false;
  });
  pon();
}
export default { render({ model, el }) { const C = lee(model, ["archivo", "ejemplos"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
