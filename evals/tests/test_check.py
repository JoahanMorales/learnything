"""Tests for evals/check.py (gates G1-G7 of evals/RUBRIC.md §3). No network: a Fake fetcher stands in for HTTP."""
import copy
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import check  # noqa: E402

TOPICS_MD = """# Temas

## Desarrollo

| ID | Tema y contexto | Entrada | Idiomas | Formatos | Presupuesto | Ritmo y duración | Nivel |
|---|---|---|---|---|---|---|---|
| T01 | Cálculo diferencial (materia) | temario | es | video, artículo | 0 | 6 h/sem · 8 semanas | bachillerato |
| T03 | Nube y DevOps | nombre | es, en | curso, video, artículo | 100 | 8 h/sem · extensa | Linux |
| T02 | Bases de datos | 📷 temario oficial | es | video, libro, ejercicio | 30 | 5 h/sem · 10 semanas | programa |
"""

REQUESTS = check.parse_topics(TOPICS_MD)


class FakeFetcher:
    """Answers from a dict url -> (ok, detail); records which URLs were asked and how."""

    def __init__(self, dead=()):
        self.dead = set(dead)
        self.calls = []

    def check(self, url):
        self.calls.append(url)
        if url in self.dead:
            return False, "HTTP 404"
        return True, "HTTP 200"


def resource(url, **kw):
    r = {
        "url": url,
        "tipo": "video",
        "titulo": "Límites",
        "autor": "Canal",
        "idioma": "es",
        "minutos": 20,
        "costo_usd": 0,
        "por_que": "Primer contacto con límites.",
        "senales": {"vistas": None, "likes": None, "rating": None, "resenas": None, "publicado": None},
        "obtenido_con": "q-001",
    }
    r.update(kw)
    return r


def base_route():
    return {
        "tema_id": "T01",
        "generador": "test",
        "conceptos": [{"id": "c1", "titulo": "Límites", "prerrequisitos": [], "objetivos": ["calcular límites"]}],
        "pasos": [
            {
                "n": 1,
                "conceptos": ["c1"],
                "objetivo": "Calcular límites",
                "recursos": [
                    resource("https://www.youtube.com/watch?v=abcdefghijk"),
                    resource("https://example.org/limites", tipo="articulo", minutos=15),
                ],
                "practica": "Resolver 10 límites",
            }
        ],
        "horas_totales": 48,
        "costo_total_usd": 0,
        "log_busquedas": [
            {
                "id": "q-001",
                "consulta": "límites cálculo video",
                "herramienta": "web_search",
                "resultados": ["https://www.youtube.com/watch?v=abcdefghijk", "https://example.org/limites/"],
            }
        ],
        "costo_generacion": {"tokens": None, "busquedas": 1, "usd": None, "segundos": None},
    }


def gates_failed(route, fetcher=None):
    res = check.check_route(route, REQUESTS, fetcher or FakeFetcher())
    return {f.gate for f in res.failures}


class GateTests(unittest.TestCase):
    def test_valid_route_passes_all_gates(self):
        self.assertEqual(gates_failed(base_route()), set())

    def test_g1_rejects_missing_fields(self):
        r = base_route()
        del r["pasos"][0]["recursos"][0]["por_que"]
        self.assertIn("G1", gates_failed(r))
        r = base_route()
        r["pasos"][0]["recursos"][0]["tipo"] = "podcast"
        self.assertIn("G1", gates_failed(r))
        r = base_route()
        r["tema_id"] = "T99"
        self.assertIn("G1", gates_failed(r))

    def test_g2_dead_link_fails(self):
        f = FakeFetcher(dead={"https://example.org/limites"})
        self.assertIn("G2", gates_failed(base_route(), f))

    def test_g2_youtube_uses_oembed(self):
        self.assertEqual(
            check.liveness_url("https://youtu.be/abcdefghijk?t=3"),
            "https://www.youtube.com/oembed?url=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3Dabcdefghijk&format=json",
        )
        self.assertEqual(check.liveness_url("https://example.org/a"), "https://example.org/a")
        f = FakeFetcher(dead={check.liveness_url("https://www.youtube.com/watch?v=abcdefghijk")})
        self.assertIn("G2", gates_failed(base_route(), check.LivenessChecker(f)))

    def test_g3_url_not_in_search_log_fails(self):
        r = base_route()
        r["pasos"][0]["recursos"][1]["url"] = "https://invented.example/x"
        self.assertIn("G3", gates_failed(r))
        r = base_route()
        r["pasos"][0]["recursos"][0]["obtenido_con"] = "q-404"
        self.assertIn("G3", gates_failed(r))

    def test_g4_language_not_requested_fails(self):
        r = base_route()
        r["pasos"][0]["recursos"][0]["idioma"] = "en"
        self.assertIn("G4", gates_failed(r))

    def test_g5_over_budget_fails(self):
        r = base_route()
        r["pasos"][0]["recursos"][1]["costo_usd"] = 10
        r["costo_total_usd"] = 10
        self.assertIn("G5", gates_failed(r))
        r = base_route()
        r["costo_total_usd"] = 5  # does not match the sum of costo_usd
        self.assertIn("G5", gates_failed(r))

    def test_g6_duplicate_video_id_fails(self):
        r = base_route()
        dup = resource("https://youtu.be/abcdefghijk")
        r["pasos"][0]["recursos"].append(dup)
        r["log_busquedas"][0]["resultados"].append("https://youtu.be/abcdefghijk")
        self.assertIn("G6", gates_failed(r))

    def test_g7_hours_out_of_range_fails(self):
        r = base_route()
        r["horas_totales"] = 20  # 8 weeks x 6 h = 48; ±25 % is 36-60
        self.assertIn("G7", gates_failed(r))
        r["horas_totales"] = 60
        self.assertNotIn("G7", gates_failed(r))

    def test_g7_does_not_apply_to_extensa(self):
        r = copy.deepcopy(base_route())
        r["tema_id"] = "T03"
        r["horas_totales"] = 500
        self.assertNotIn("G7", gates_failed(r))


def credencial(url="https://example.org/constancia", **kw):
    c = {
        "url": url,
        "nombre": "Constancia de cálculo",
        "emisor": "Universidad",
        "tipo": "constancia",
        "costo_usd": 0,
        "idioma": "es",
        "que_prueba": "Terminó el curso y aprobó el examen final.",
        "obtenido_con": "q-001",
    }
    c.update(kw)
    return c


def route_v2(**cred_kw):
    r = base_route()
    r["meta"] = {"objetivo_final": "Derivar funciones", "evidencia_final": "Un cuaderno de problemas resueltos"}
    r["proyecto"] = {"titulo": "Guía", "entregable": "PDF publicado", "destinatario": "compañeros", "pasos": [1]}
    r["credenciales"] = [credencial(**cred_kw)]
    r["log_busquedas"][0]["resultados"].append("https://example.org/constancia")
    return r


class OptionalFieldsTests(unittest.TestCase):
    def test_g1_accepts_optional_meta_proyecto_credenciales(self):
        self.assertEqual(gates_failed(route_v2()), set())
        r = base_route()
        r["credenciales"] = []
        self.assertEqual(gates_failed(r), set())

    def test_g1_rejects_malformed_credencial(self):
        r = route_v2()
        del r["credenciales"][0]["que_prueba"]
        self.assertIn("G1", gates_failed(r))
        self.assertIn("G1", gates_failed(route_v2(tipo="diploma")))
        self.assertIn("G1", gates_failed(route_v2(costo_usd=-1)))
        r = route_v2()
        r["meta"] = {"objetivo_final": "Derivar"}
        self.assertIn("G1", gates_failed(r))
        r = route_v2()
        r["proyecto"]["pasos"] = [7]  # no such step
        self.assertIn("G1", gates_failed(r))
        r = route_v2()
        r["credenciales"] = {"url": "https://example.org/constancia"}
        self.assertIn("G1", gates_failed(r))

    def test_g2_dead_credential_url_fails(self):
        f = FakeFetcher(dead={"https://example.org/constancia"})
        self.assertEqual(gates_failed(route_v2(), f), {"G2"})
        self.assertIn("https://example.org/constancia", f.calls)

    def test_g3_credential_url_not_in_search_log_fails(self):
        r = route_v2(url="https://invented.example/cert")
        self.assertEqual(gates_failed(r), {"G3"})
        self.assertEqual(gates_failed(route_v2(obtenido_con="q-404")), {"G3"})

    def test_g5_credential_cost_counts_in_budget(self):
        r = route_v2(costo_usd=10, tipo="examen")  # T01 budget is 0
        r["costo_total_usd"] = 10
        self.assertEqual(gates_failed(r), {"G5"})
        r = route_v2(costo_usd=10, tipo="examen")  # declared total leaves the credential out
        self.assertIn("G5", gates_failed(r))
        r = route_v2(costo_usd=20, tipo="examen")
        r["tema_id"] = "T02"  # budget 30
        r["horas_totales"] = 50
        r["costo_total_usd"] = 20
        self.assertEqual(gates_failed(r), set())


class TopicsTests(unittest.TestCase):
    def test_parses_request_from_topics_table(self):
        t01 = REQUESTS["T01"]
        self.assertEqual(t01["idiomas"], ["es"])
        self.assertEqual(t01["formatos"], ["video", "articulo"])
        self.assertEqual(t01["presupuesto_usd"], 0)
        self.assertEqual(t01["horas_semana"], 6)
        self.assertEqual(t01["semanas"], 8)
        self.assertIsNone(REQUESTS["T03"]["semanas"])
        self.assertEqual(REQUESTS["T03"]["idiomas"], ["es", "en"])
        self.assertEqual(REQUESTS["T02"]["presupuesto_usd"], 30)

    def test_parses_real_topics_file(self):
        here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with open(os.path.join(here, "topics.md"), encoding="utf-8") as fh:
            reqs = check.parse_topics(fh.read())
        self.assertEqual(len([k for k in reqs if k <= "T14"]), 14)


if __name__ == "__main__":
    unittest.main()
