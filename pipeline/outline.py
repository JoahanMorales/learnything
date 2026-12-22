"""S2 outline with a syllabus: the coverage map (plan.md §3 S2; playbook rules 17 and 26).

With syllabus lines, the model sees them as `L1`, `L2`, ... inside a data field and answers, for each ID, the step
that covers it. `mapa_temario` is then written by code from the stored lines, so every `subtema` is the syllabus
line word for word whatever the model does. An answer that leaves a line out, maps one twice, names an unknown
line or step, or repeats personal data seen in a photo is rejected; after one retry the outline fails.

`check_coverage` is the same rule for a finished route: later stages may fuse or cut steps, and the map must
still send every line to a step that exists.
"""
from . import schema, stages
from .contracts import PipelineError
from .intake import has_contact_data, has_private, private_terms

STAGE = "s2_outline"

PROMPT = (
    stages.OUTLINE_PROMPT + " `temario` trae las líneas del temario del alumno, cada una con su ID (L1, L2, ...). "
    "Las ideas y los pasos deben cubrir todas: en `mapa_temario` escribe cada ID exactamente una vez con el número "
    "del paso que enseña esa línea, sin omitir ninguna. Escribe las consultas de búsqueda con el nombre del tema, "
    "no con datos de personas, grupos o escuelas.")

SCHEMA = stages._obj(
    **stages.OUTLINE_SCHEMA["properties"],
    mapa_temario=stages._arr(stages._obj(linea=stages._str(8), paso={"type": "integer"}), 1, 400))


def check_structure(out, pasos_min, pasos_max):
    """The checks of `stages.outline` on ideas and steps (rule 51 sizes, known IDs). Raises ValueError."""
    ids = [c["id"] for c in out["conceptos"]]
    if len(set(ids)) != len(ids):
        raise ValueError("conceptos: repeated id")
    for c in out["conceptos"]:
        if any(p not in ids or p == c["id"] for p in c["prerrequisitos"]):
            raise ValueError(f"concepto {c['id']}: unknown prerequisite")
    if [p["n"] for p in out["pasos"]] != list(range(1, len(out["pasos"]) + 1)):
        raise ValueError("pasos: n must count 1, 2, 3, ...")
    if not pasos_min <= len(out["pasos"]) <= pasos_max:
        raise ValueError(f"pasos: {len(out['pasos'])} steps, expected {pasos_min}-{pasos_max}")
    if any(cid not in ids for p in out["pasos"] for cid in p["conceptos"]):
        raise ValueError("pasos: unknown concept")


def _strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for value in obj.values():
            yield from _strings(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from _strings(value)


def check_private(out, privado):
    """Raises ValueError if any text of `out` repeats a term of `privado`. The message never names the term."""
    terms = private_terms(privado)
    if terms and any(has_private(text, terms) for text in _strings(out)):
        raise ValueError("the outline repeats personal data from the upload")


def _check_map(out, n_lines):
    steps = {p["n"] for p in out["pasos"]}
    wanted = [f"L{i}" for i in range(1, n_lines + 1)]
    seen = [row["linea"] for row in out["mapa_temario"]]
    missing = [i for i in wanted if i not in seen]
    if missing:
        raise ValueError("mapa_temario: syllabus lines not mapped: " + ", ".join(missing[:20]))
    if len(seen) != len(wanted):
        raise ValueError("mapa_temario: a line is mapped twice or is not a line of the syllabus")
    if any(row["paso"] not in steps for row in out["mapa_temario"]):
        raise ValueError("mapa_temario: a line is mapped to a step that does not exist")


def outline(ctx, request, lineas=(), privado=()):
    """The outline of `request`. With `lineas` it carries `mapa_temario`: [{"subtema": line, "paso": n}], in
    syllabus order, one entry per line. `privado` is `Intake.privado`."""
    if not lineas:
        return stages.outline(ctx, request)
    if any(has_contact_data(line) for line in lineas):   # intake drops these; nothing else may bring one in
        raise PipelineError(STAGE, "a syllabus line holds a web address or contact data")
    pasos_min, pasos_max = stages.step_bounds(request.horas_pedidas)

    def validate(out):
        check_structure(out, pasos_min, pasos_max)
        _check_map(out, len(lineas))
        check_private(out, privado)

    out = stages.ask(ctx, STAGE, SCHEMA, {
        "instrucciones": PROMPT, "tema": request.tema, "nivel": request.nivel, "idiomas": list(request.idiomas),
        "formato": "video", "horas_pedidas": request.horas_pedidas, "pasos_min": pasos_min, "pasos_max": pasos_max,
        "temario": [{"id": f"L{i}", "texto": line} for i, line in enumerate(lineas, 1)]}, validate)
    step_of = {row["linea"]: row["paso"] for row in out["mapa_temario"]}
    out["mapa_temario"] = [{"subtema": line, "paso": step_of[f"L{i}"]} for i, line in enumerate(lineas, 1)]
    try:
        schema.reject_urls(out["mapa_temario"])
    except ValueError:
        raise PipelineError(STAGE, "a syllabus line holds a web address") from None
    return out


def uncovered(lineas, route):
    """The syllabus lines that `route` (an outline or a finished route) does not map, word for word, to one of its
    steps."""
    steps = {p.get("n") for p in route.get("pasos") or [] if isinstance(p, dict) and isinstance(p.get("n"), int)}
    mapped = [row.get("subtema") for row in route.get("mapa_temario") or []
              if isinstance(row, dict) and isinstance(row.get("paso"), int) and row["paso"] in steps]
    return [line for line in lineas if line not in mapped]


def check_coverage(lineas, route):
    """Raises PipelineError unless every syllabus line is in `mapa_temario` with a step that exists."""
    missing = uncovered(lineas, route)
    if missing:
        raise PipelineError(STAGE, f"mapa_temario leaves {len(missing)} of {len(lineas)} syllabus lines without a "
                                   f"step (the first is line {list(lineas).index(missing[0]) + 1})")
