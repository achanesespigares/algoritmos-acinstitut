// niveles.mjs · Partir hasta quedarse con grupos de uno, y volver mezclando (libro de Algoritmos · AC Institut)
// Los grupos y las comparaciones salen de ejecutar programas/07/mezcla.py.
// Directiva: {"titulo":"…","etiqueta":"…","idea":"…","archivo":"datos/07/niveles.json"}
import { lee, trae, carga, avanza } from "./base.mjs";
const CSS = `
.nv{ display:grid; gap:7px; } .nv > div{ display:grid; grid-template-columns:minmax(0,1fr) 118px; gap:12px; align-items:center; } .nv p{ font:500 13.5px/1.35 var(--texto); color:var(--sub); } .nv-f{ display:flex; gap:10px; } .nv-f span{ flex:var(--k) 1 0; display:flex; border:2px solid var(--tinta); min-width:0; } .nv-f b{ flex:1 1 0; display:grid; place-items:center; height:36px; min-width:0; font:600 16px/1 var(--mono); } .nv .sube .nv-f span{ border-color:var(--verde); background:var(--verdef); } .nv .aun b, .nv .aun p{ visibility:hidden; } .nv .aun .nv-f span{ border-color:var(--fila); background:#fff; }
@container (max-width:560px){ .nv{ gap:9px; } .nv > div{ grid-template-columns:minmax(0,1fr); gap:2px; } .nv-f{ gap:5px; } .nv-f b{ height:30px; font-size:14px; } .nv p{ min-height:1.35em; } }
`;
function monta(C, D, el) {
  const F = [...D.baja.map(g => ({ g })), ...D.sube.map(s => ({ g: s.grupos, c: s.comparaciones }))], B = D.baja.length, suma = l => l.reduce((a, b) => a + b, 0), total = suma(D.sube.map(s => suma(s.comparaciones)));
  avanza(el, C, "niveles", { n: F.length, css: CSS, palabra: "Fila", dentro: '<div class="nv">' + F.map((f, i) => '<div class="' + (f.c ? "sube" : "") + '"><div class="nv-f">' + f.g.map(g => '<span style="--k:' + g.length + '">' + g.map(x => "<b>" + x + "</b>").join("") + "</span>").join("") + "</div><p>" + (f.c ? suma(f.c) + " comparaciones" : i ? f.g.length + " grupos de " + f.g[0].length : "la lista") + "</p></div>").join("") + "</div>",
    nota: k => !k ? "Ocho números sin ordenar. Aquí no se ordena nada todavía: **solo se parte**." : k < B - 1 ? "Cada grupo, en dos. Sin mirar qué números hay." : k === B - 1 ? "**Grupos de uno.** Y un grupo de uno ya está ordenado. Ahora empieza la vuelta." : "Los grupos se juntan de dos en dos, mezclando: " + F[k].c.join(" + ").replace(/^(\d+)$/, "$1") + (F[k].c.length > 1 ? " = " + suma(F[k].c) : "") + " comparaciones." + (k === F.length - 1 ? " **Ordenada**, con " + total + " en total: cada fila ha costado menos de 8." : ""),
    pinta(q, k) { el.querySelectorAll(".nv > div").forEach((d, i) => d.classList.toggle("aun", i > k)); } });
}
export default { render({ model, el }) { const C = lee(model, ["archivo"]); carga(el, trae(C.archivo), D => monta(C, D, el)); } };
