// cajon.mjs · De la palabra sale un número, y del número, el cajón (libro de Algoritmos · AC Institut)
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","palabras":["saco","caso","cosa","asco","ocas"]}
import { esc, md, lee, marco, miles, PROY } from "./base.mjs";
const CSS = `
.kj-e{ display:flex; flex-wrap:wrap; gap:10px; align-items:end; } .kj-e label{ display:grid; gap:4px; font:600 13.5px/1.3 var(--titulo); } .kj-e input{ width:180px; max-width:100%; height:42px; padding:0 10px; border:2px solid var(--tinta); border-radius:0; background:#fff; color:var(--tinta); font:600 17px/1 var(--mono); color-scheme:light; }
.kj-c{ display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); gap:6px; } .kj-c div{ min-height:112px; border:2px solid var(--fila); background:#fff; padding:5px; display:flex; flex-direction:column; gap:3px; } .kj-c .va{ border-color:var(--acento); background:var(--rosa); } .kj-c b{ font:600 13px/1 var(--titulo); color:var(--banda); } .kj-c span{ font:600 14px/1.25 var(--mono); overflow-wrap:anywhere; } .kj-c .si{ color:var(--verde); text-decoration:underline; text-underline-offset:3px; }
@container (max-width:560px){ .kj-c{ gap:4px; } .kj-c div{ padding:4px; min-height:104px; } .kj-c span{ font-size:12.5px; } }
`;
const V = c => c.charCodeAt(0) - 96;
export const limpia = t => t.toLowerCase().normalize("NFD").replace(/[^a-z]/g, "").slice(0, 10);
export const numero = (p, regla) => [...p].reduce((s, c) => (regla === "suma" ? s : s * 37) + V(c), 0);
function monta(C, el) {
  const q = marco(el, C, CSS, '<div class="mv-opc" role="group" aria-label="La regla"><button type="button" class="mv-b" data-r="suma">Sumar las letras</button><button type="button" class="mv-b" data-r="por">Multiplicar por 37 y sumar</button></div><div class="kj-e"><label>Una palabra<input maxlength="10" autocapitalize="off" autocomplete="off" autocorrect="off" spellcheck="false"></label><button type="button" class="mv-b prim kj-g">Guardarla</button><button type="button" class="mv-b kj-z">Como estaba</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="kj-c"></div>');
  let r = "suma", p, L; const nuevo = () => { L = C.palabras.slice(); p = L[0]; q("input").value = p; };
  function pinta() {
    const n = p ? numero(p, r) : 0, k = p ? n % 10 : -1, D = L.filter(x => numero(x, r) % 10 === k), esta = L.includes(p);
    el.querySelectorAll("[data-r]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.r === r))); q(".kj-g").disabled = !p || esta || D.length >= 6;
    let s = 0; const paso = [...p].map((c, i) => { const a = s; s = s * 37 + V(c); return i ? miles(a) + "·37 + " + V(c) : ""; }).filter(Boolean);
    q(".mv-narr").innerHTML = md(!p ? "Escribe una palabra." : (r === "suma" ? [...p].map(c => c + " " + V(c)).join(" + ") + " = **" + n + "**. " : "Empieza por " + V(p[0]) + (paso.length ? ". Después, " + paso.join("; ") : "") + ". Sale **" + miles(n) + "**. ") + "La última cifra es el cajón: **" + k + "**. " + (esta ? "Ahí está. Has abierto un cajón de diez" + (D.length > 1 ? ", y dentro había " + D.length + " palabras." : ", y no había nada más dentro.") : D.length ? "No está: en ese cajón hay " + (D.length === 1 ? "otra." : "otras " + D.length + ".") : "No está: el cajón está vacío, y no hace falta mirar en ningún otro."));
    q(".kj-c").innerHTML = [...Array(10).keys()].map(c => '<div class="' + (c === k ? "va" : "") + '"><b>' + c + "</b>" + L.filter(x => numero(x, r) % 10 === c).map(x => '<span class="' + (x === p ? "si" : "") + '">' + esc(x) + "</span>").join("") + "</div>").join("");
  }
  el.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.r) r = b.dataset.r; else if (b.classList.contains("kj-g")) L.push(p); else if (b.classList.contains("kj-z")) nuevo(); else return; pinta(); });
  el.addEventListener("input", e => { if (e.target.tagName !== "INPUT") return; p = limpia(e.target.value); pinta(); });
  el.addEventListener("keydown", e => { if (e.key === "Enter" && e.target.tagName === "INPUT" && !q(".kj-g").disabled) q(".kj-g").click(); });
  nuevo(); pinta();
}
export default { render({ model, el }) { monta(lee(model, ["palabras"]), el); } };
