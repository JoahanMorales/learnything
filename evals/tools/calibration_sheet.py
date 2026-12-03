"""Build the human calibration sheet (RUBRIC.md §5) as one self-contained HTML page.

Usage: python -I -X utf8 evals/tools/calibration_sheet.py evals/calibration/codes.json evals/calibration/hoja.html
CODES.json maps a blind code ("H1") to "<round>/<tema>" ("r2/T11"). The page shows each route blind (no round, no
judge score, no generator notes or self-declared check fields), the topic's request row from evals/topics.md, its
fixed syllabus link from evals/syllabi.md, and a 0-4 form for D1-D7. Answers stay in the browser (localStorage) and
are exported as JSON for evals/calibration/humano.json.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIMS = [
    ("D1", "Cobertura", 20, "Cubre todo el temario (o lo esencial del tema); no falta nada importante.", "Faltan bloques enteros."),
    ("D2", "Secuencia", 15, "Cada concepto llega después de sus prerrequisitos, también en las prácticas.", "Pide cosas que todavía no se vieron."),
    ("D3", "No repetición", 20, "Ningún paso vuelve a explicar lo que ya se vio, aunque sea con otro recurso.", "Dos o más pasos repiten la misma explicación."),
    ("D4", "Calidad de recursos", 20, "Autores con autoridad, bien reseñados, vigentes, claros.", "Recursos flojos, viejos sin razón o de relleno."),
    ("D5", "Ajuste al usuario", 10, "Respeta nivel, ritmo (horas), mezcla de formatos e idioma pedidos.", "Ignora lo que se pidió."),
    ("D6", "Continuidad", 10, "Cada 'por qué' dice qué agrega sobre lo anterior; se siente un solo hilo.", "Lista de links sin hilo."),
    ("D7", "Práctica", 5, "Cada paso tiene algo que hacer y una forma de saber si salió bien.", "Solo consumir contenido."),
]
COLS = ["id", "tema", "entrada", "idiomas", "formatos", "presupuesto", "ritmo", "nivel"]


def e(x):
    return html.escape("" if x is None else str(x), quote=True)


def safe_url(u):
    return u if isinstance(u, str) and re.match(r"^https?://", u) else None


def topic_rows():
    rows = {}
    with open(os.path.join(ROOT, "topics.md"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^\|\s*(T\d\d)\s*\|", line)
            if m:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                rows[m.group(1)] = dict(zip(COLS, cells))
    return rows


def syllabi():
    out = {}
    with open(os.path.join(ROOT, "syllabi.md"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^\|\s*(T\d\d)\s*\|\s*(https?://\S+)\s*(.*?)\|\s*(.*?)\s*\|$", line.strip())
            if m:
                out[m.group(1)] = (m.group(2), m.group(3).strip(), m.group(4))
    return out


def fmt_min(m):
    if m is None:
        return "?"
    return f"{m:.0f} min" if m < 120 else f"{m / 60:.1f} h"


def render_route(code, route, row, syl):
    p = []
    p.append(f'<section class="route" id="{e(code)}"><h2><span class="code">{e(code)}</span> {e(row["tema"])}</h2>')
    p.append('<dl class="req">')
    for k, label in [("entrada", "Entrada"), ("idiomas", "Idiomas"), ("formatos", "Formatos"),
                     ("presupuesto", "Presupuesto (USD)"), ("ritmo", "Ritmo y duración"), ("nivel", "Nivel")]:
        p.append(f"<dt>{label}</dt><dd>{e(row[k])}</dd>")
    p.append("</dl>")
    if syl:
        url, doc, part = syl
        p.append(f'<p class="syl">Temario fijado: <a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(doc or url)}</a>'
                 f" · aplica: {e(part)}</p>")
    else:
        p.append('<p class="syl">Sin temario: para D1, piensa tú qué bloques esenciales debería cubrir.</p>')
    n_res = sum(len(s.get("recursos", [])) for s in route["pasos"])
    p.append(f'<p class="tot">{len(route["pasos"])} pasos · {n_res} recursos · {e(route.get("horas_totales"))} h en total'
             f' · costo {e(route.get("costo_total_usd"))} USD</p>')
    p.append('<details><summary>Conceptos y prerrequisitos</summary><ol class="concepts">')
    for c in route.get("conceptos", []):
        pre = ", ".join(c.get("prerrequisitos") or []) or "ninguno"
        p.append(f'<li><b>{e(c.get("id"))}</b> {e(c.get("titulo"))} <span class="muted">(requiere: {e(pre)})</span></li>')
    p.append("</ol></details>")
    for s in route["pasos"]:
        p.append(f'<article class="step"><h3>Paso {e(s.get("n"))} <span class="muted">{e(", ".join(s.get("conceptos") or []))}</span></h3>')
        p.append(f'<p class="obj">{e(s.get("objetivo"))}</p><ul class="res">')
        for r in s.get("recursos", []):
            url = safe_url(r.get("url"))
            title = f'<a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(r.get("titulo"))}</a>' if url else e(r.get("titulo"))
            sig = r.get("senales") or {}
            bits = [e(r.get("tipo")), e(r.get("idioma")), fmt_min(r.get("minutos")),
                    "gratis" if not r.get("costo_usd") else f'{e(r.get("costo_usd"))} USD']
            if sig.get("vistas"):
                bits.append(f'{sig["vistas"]:,} vistas')
            if sig.get("rating"):
                bits.append(f'rating {e(sig["rating"])} ({e(sig.get("resenas"))} reseñas)')
            if sig.get("publicado"):
                bits.append(f'publicado {e(sig["publicado"])}')
            p.append(f'<li><div class="rt">{title}</div><div class="meta">{e(r.get("autor"))} · {" · ".join(bits)}</div>'
                     f'<div class="why">{e(r.get("por_que"))}</div></li>')
        p.append(f'</ul><p class="prac"><b>Práctica:</b> {e(s.get("practica"))}</p></article>')
    p.append(form(code))
    p.append("</section>")
    return "\n".join(p)


def form(code):
    rows = []
    for d, name, w, hi, lo in DIMS:
        opts = "".join(f'<label><input type="radio" name="{e(code)}-{d}" value="{v}"><span>{v}</span></label>' for v in range(5))
        rows.append(f'<div class="dim"><div class="dn"><b>{d} {e(name)}</b> <span class="muted">{w} %</span>'
                    f'<div class="anch"><span>4: {e(hi)}</span><span>0: {e(lo)}</span></div></div>'
                    f'<div class="opts">{opts}</div>'
                    f'<input class="note" type="text" name="{e(code)}-{d}-nota" placeholder="Por qué (opcional)"></div>')
    return (f'<form class="score" data-code="{e(code)}"><h3>Tu calificación de {e(code)}</h3>{"".join(rows)}'
            f'<textarea name="{e(code)}-comentario" placeholder="Comentario general: qué le falta, qué sobra, ¿la usarías?"></textarea>'
            f'<label class="mins">Minutos que te tomó <input type="number" min="0" name="{e(code)}-minutos"></label>'
            f'<p class="total">Puntaje: <span data-total="{e(code)}">—</span> / 100</p></form>')


CSS = """
:root{--bg:#f6f4ef;--ink:#1d1b18;--mut:#6f6a62;--line:#ddd7cc;--acc:#1f5f4a;--card:#fffdf9}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Georgia,'Iowan Old Style',serif}
main{max-width:860px;margin:0 auto;padding:40px 22px 120px}h1{font-size:2rem;line-height:1.15;margin:0 0 8px}
h2{font-size:1.5rem;margin:64px 0 12px;padding-top:18px;border-top:2px solid var(--ink)}h3{font-size:1.05rem;margin:0 0 6px}
a{color:var(--acc)}.muted{color:var(--mut);font-weight:normal;font-size:.9em}.code{font-family:ui-monospace,Consolas,monospace;
background:var(--ink);color:var(--bg);padding:2px 8px;margin-right:6px;font-size:.85em}
.intro p,.intro li{max-width:70ch}table.rub{border-collapse:collapse;width:100%;font-size:.92rem;margin:12px 0}
table.rub td,table.rub th{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
dl.req{display:grid;grid-template-columns:max-content 1fr;gap:2px 16px;margin:8px 0;font-size:.95rem}dt{color:var(--mut)}dd{margin:0}
.syl,.tot{font-size:.95rem}.tot{font-weight:bold}details{margin:8px 0 18px}summary{cursor:pointer;color:var(--acc)}
.step{background:var(--card);border:1px solid var(--line);padding:14px 16px;margin:12px 0}.obj{margin:0 0 8px}
ul.res{list-style:none;padding:0;margin:0}ul.res li{padding:8px 0;border-top:1px dashed var(--line)}
.rt{font-weight:bold}.meta{font-size:.85rem;color:var(--mut);font-family:system-ui,sans-serif}.why{font-size:.92rem;margin-top:3px}
.prac{font-size:.92rem;margin:8px 0 0;padding-top:8px;border-top:1px solid var(--line)}
form.score{background:#e9efe9;border:2px solid var(--acc);padding:16px;margin:24px 0}
.dim{display:grid;grid-template-columns:1fr auto;gap:4px 14px;padding:10px 0;border-bottom:1px solid #cfdccf}
.anch{display:flex;flex-direction:column;font-size:.8rem;color:var(--mut);font-family:system-ui,sans-serif}
.opts{display:flex;gap:4px;align-items:start}.opts label{cursor:pointer}.opts input{position:absolute;opacity:0}
.opts span{display:inline-block;width:38px;height:38px;line-height:36px;text-align:center;border:1px solid var(--acc);
background:#fff;font-family:system-ui,sans-serif;font-weight:bold}.opts input:checked+span{background:var(--acc);color:#fff}
.opts input:focus-visible+span{outline:3px solid #e0a100}.note{grid-column:1/-1;width:100%;padding:6px;border:1px solid #b9c9b9;font:inherit;font-size:.9rem}
textarea{width:100%;min-height:70px;margin-top:12px;padding:8px;font:inherit;font-size:.92rem;border:1px solid #b9c9b9}
.mins{display:block;margin-top:8px;font-size:.92rem}.mins input{width:80px}.total{font-size:1.1rem;font-weight:bold;margin:10px 0 0}
.bar{position:fixed;left:0;right:0;bottom:0;background:var(--ink);color:var(--bg);padding:10px 16px;display:flex;gap:12px;
align-items:center;justify-content:center;flex-wrap:wrap;font-family:system-ui,sans-serif;font-size:.9rem}
.bar button{font:inherit;padding:8px 14px;border:0;background:var(--bg);color:var(--ink);cursor:pointer;font-weight:bold}
.bar a{color:var(--bg)}#sync{opacity:.8}.who{display:block;margin:18px 0;font-weight:bold}
.who input{display:block;width:100%;max-width:420px;margin-top:4px;padding:10px;font:inherit;font-size:16px;border:1px solid var(--ink)}
#out{min-height:160px;font-family:ui-monospace,Consolas,monospace;font-size:13px}@media(max-width:600px){.dim{grid-template-columns:1fr}.opts span{width:44px;height:44px;line-height:42px}}
"""

JS = """
(function(){
var KEY='learnything-calibracion-v1';
var W={D1:20,D2:15,D3:20,D4:20,D5:10,D6:10,D7:5};
var forms=document.querySelectorAll('form.score');
var FIELDS='form.score input,form.score textarea,#rater';
var saved={};try{saved=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(_){}
function fill(o){document.querySelectorAll(FIELDS).forEach(function(el){
  if(!(el.name in o))return;
  if(el.type==='radio'){el.checked=(o[el.name]===el.value)}else{el.value=o[el.name]}})}
fill(saved);
document.querySelectorAll('form.score,#rater').forEach(function(f){f.addEventListener('input',function(){save();totals()})});
document.querySelectorAll('form.score').forEach(function(f){f.addEventListener('submit',function(ev){ev.preventDefault()})});
function collect(){var o={};document.querySelectorAll(FIELDS).forEach(function(el){
  if(el.type==='radio'){if(el.checked)o[el.name]=el.value}else if(el.value!==''){o[el.name]=el.value}});return o}
function save(){var o=collect();try{localStorage.setItem(KEY,JSON.stringify(o))}catch(_){}queueRemote();return o}
var st=document.getElementById('sync');
function say(t){st.textContent=t}
var ref=null,timer=null,busy=false,again=false;
function queueRemote(){if(!ref)return;clearTimeout(timer);timer=setTimeout(push,1500)}
function push(){if(!ref)return;if(busy){again=true;return}busy=true;say('Guardando…');
  ref.set({respuestas:collect(),resultado:JSON.parse(result(true)),actualizado:new Date().toISOString()})
  .then(function(){say('Guardado en línea')},function(e){
    if(e&&e.code==='invalid_argument'){ref=null;say('No se puede guardar en línea: al terminar usa Copiar resultados')}
    else{say('No se pudo guardar en línea; se reintenta con tu próximo cambio')}})
  .then(function(){busy=false;if(again){again=false;push()}})}
if(window.claude&&window.claude.use){say('Conectando…');
  var to=setTimeout(function(){if(!ref)say('Sin guardado en línea: al terminar usa Copiar resultados')},10000);
  Promise.all([window.claude.use('db'),window.claude.use('user')]).then(function(r){
    var db=r[0],u=r[1];if(!db||!u){clearTimeout(to);say('Sin guardado en línea: al terminar usa Copiar resultados');return}
    return u.id().then(function(id){if(!id)throw {code:'no_id'};var d=db.doc('respuestas/'+id);
      return d.get().then(function(s){clearTimeout(to);ref=d;
        if(s.exists&&s.data().respuestas){fill(s.data().respuestas);totals()}
        say(s.exists?'Guardado en línea':'Se guarda en línea mientras calificas');
        if(!s.exists&&Object.keys(collect()).length)push()})})
  }).catch(function(){clearTimeout(to);say('Sin guardado en línea: al terminar usa Copiar resultados')});
  var dl=document.getElementById('dl');if(dl)dl.hidden=true}
function totals(){var done=0;forms.forEach(function(f){var c=f.dataset.code,s=0,n=0;
  Object.keys(W).forEach(function(d){var el=f.querySelector('input[name="'+c+'-'+d+'"]:checked');if(el){n++;s+=el.value/4*W[d]}});
  document.querySelector('[data-total="'+c+'"]').textContent=n===7?s.toFixed(1):(n+'/7 dimensiones');if(n===7)done++});
  document.getElementById('prog').textContent=done+' de '+forms.length+' rutas completas'}
function result(){var o=collect(),now=new Date(),out={calificador:o.rater||'sin nombre',
  fecha:now.getFullYear()+'-'+String(now.getMonth()+1).padStart(2,'0')+'-'+String(now.getDate()).padStart(2,'0'),rutas:{}};
  forms.forEach(function(f){var c=f.dataset.code,r={};Object.keys(W).forEach(function(d){
    r[d]=o[c+'-'+d]!==undefined?Number(o[c+'-'+d]):null;if(o[c+'-'+d+'-nota'])r[d+'_nota']=o[c+'-'+d+'-nota']});
    r.comentario=o[c+'-comentario']||'';r.minutos=o[c+'-minutos']?Number(o[c+'-minutos']):null;out.rutas[c]=r});
  return JSON.stringify(out,null,2)}
document.getElementById('copy').addEventListener('click',function(){save();var t=result(),b=this,box=document.getElementById('out');
  function show(){box.hidden=false;box.value=t;box.focus();box.select();b.textContent='Copia el texto de arriba'}
  try{(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent='Copiado'},show)}catch(_){show()}});
document.getElementById('dl').addEventListener('click',function(){save();var a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([result()],{type:'application/json'}));a.download='humano.json';a.click()});
totals();
})();
"""


def main(codes_path, out_path):
    with open(codes_path, encoding="utf-8") as f:
        codes = json.load(f)
    rows, syl = topic_rows(), syllabi()
    rub = "".join(f"<tr><td><b>{d}</b> {e(n)}</td><td>{w} %</td><td>{e(hi)}</td><td>{e(lo)}</td></tr>" for d, n, w, hi, lo in DIMS)
    nav = " · ".join(f'<a href="#{e(c)}">{e(c)}</a>' for c in codes)
    body = []
    for code, ref in codes.items():
        rnd, tema = ref.split("/")
        with open(os.path.join(ROOT, "runs", rnd, f"{tema}.json"), encoding="utf-8") as f:
            route = json.load(f)
        body.append(render_route(code, route, rows[tema], syl.get(tema)))
    page = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Calibración del juez · learnything</title>
<style>{CSS}</style></head><body><main>
<header class="intro"><h1>Califica 5 rutas a mano</h1>
<p>Con esto medimos si el juez automático piensa como tú (<code>RUBRIC.md</code> §5). Las rutas vienen a ciegas: no dicen de qué
ronda son ni qué les puso el juez. No abras <code>codes.json</code> ni los archivos del juez hasta terminar.</p>
<ul><li>Lee la solicitud de cada ruta y, si hay temario, ojéalo antes de mirar los pasos.</li>
<li>Abre los links que quieras: no hace falta ver los videos completos, basta con saber si el recurso es bueno y es lo que dice.</li>
<li>Califica cada dimensión de 0 a 4 con tu criterio, no con conteos exactos. Si dudas entre dos, elige la más baja.</li>
<li>Tus respuestas se guardan solas mientras calificas (abajo dice dónde). Al final, pulsa <b>Copiar resultados</b> y
manda el texto a quien te pasó la hoja.</li>
<li>Califica solo, sin ver las calificaciones de nadie más: así sirve para medir.</li></ul>
<label class="who">Tu nombre <input id="rater" name="rater" type="text" autocomplete="name" placeholder="Para saber de quién son estas calificaciones"></label>
<table class="rub"><tr><th>Dimensión</th><th>Peso</th><th>4 = excelente</th><th>0 = inaceptable</th></tr>{rub}</table>
<p>Ir a: {nav}</p></header>
{"".join(body)}
<textarea id="out" readonly hidden aria-label="Resultados para copiar"></textarea>
</main><div class="bar"><span id="prog"></span><span id="sync">Se guarda en este navegador</span><button id="copy" type="button">Copiar resultados</button>
<button id="dl" type="button">Descargar humano.json</button></div><script>{JS}</script></body></html>"""
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    print(f"{out_path}: {len(codes)} rutas, {len(page) // 1024} KB")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
