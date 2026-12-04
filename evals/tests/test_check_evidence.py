"""check_evidence.py: which pages enter the pack, what text is kept and when a page counts as read. Offline."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import check_evidence as ce  # noqa: E402

REFERENCE = {
    "pasos": [
        {"n": 1, "recursos": [{"url": "https://curso.test/semana/1"}], "practica": "Problemas A y B.",
         "comprobacion": [{"url": "https://curso.test/problemas/a", "que": "autocalificador", "como_se_encontro": "índice"},
                          {"url": "https://curso.test/problemas/b#pruebas", "que": "…", "como_se_encontro": "…"}]},
        {"n": 2, "recursos": [{"url": "https://curso.test/semana/2"}], "practica": "Sin tarea.", "comprobacion": []},
    ],
    "proyecto": {"titulo": "Final", "destino": [{"url": "https://curso.test/galeria"}]},
}
GENERATED = {
    "pasos": [
        {"n": 1, "recursos": [{"url": "https://a.test/leccion"}, {"url": "https://a.test/clave.pdf"}],
         "practica": "Haz los ejercicios. Comprueba: con la calculadora https://b.test/calc (da el total)."},
        {"n": 2, "recursos": [{"url": "https://a.test/leccion#parte-2"}], "practica": "Sigue con https://b.test/calc."},
    ],
    "proyecto": {"destinatario": "Publícalo en https://c.test/subir, y avisa."},
}


class PlanTests(unittest.TestCase):
    def test_reference_route_takes_only_its_check_urls_and_the_project_destination(self):
        plan = ce.plan(REFERENCE)
        self.assertEqual([(p, u) for p, u, _ in plan],
                         [(1, "https://curso.test/problemas/a"), (1, "https://curso.test/problemas/b#pruebas"),
                          ("proyecto", "https://curso.test/galeria")])
        self.assertEqual({o for _, _, o in plan}, {"comprobacion", "destino"})

    def test_generated_route_takes_every_resource_and_every_url_written_in_the_practice_and_the_project(self):
        plan = ce.plan(GENERATED)
        self.assertEqual([(p, u) for p, u, _ in plan],
                         [(1, "https://a.test/leccion"), (1, "https://a.test/clave.pdf"), (1, "https://b.test/calc"),
                          (2, "https://a.test/leccion#parte-2"), (2, "https://b.test/calc"),
                          ("proyecto", "https://c.test/subir")])

    def test_a_page_is_read_once_whatever_its_fragment(self):
        self.assertEqual(ce.key("https://a.test/leccion#parte-2"), ce.key("https://a.test/leccion"))
        self.assertNotEqual(ce.key("https://a.test/leccion"), ce.key("https://a.test/otra"))
        self.assertEqual(len({ce.key(u) for _, u, _ in ce.plan(GENERATED)}), 4)


class TextTests(unittest.TestCase):
    def test_text_keeps_what_is_on_the_page_and_drops_code_and_styles(self):
        html = ("<html><head><title>Cash</title><style>p{color:red}</style><script>var x='oculto';</script></head>"
                "<body><h1>Cash</h1><p>Run <code>check50 cs50/problems/cash</code> to test.</p>"
                "<ul><li>uno</li><li>dos</li></ul><noscript>activa JS</noscript></body></html>")
        text = ce.page_text(html)
        self.assertIn("Run check50 cs50/problems/cash to test.", text)
        self.assertIn("uno\ndos", text)
        for gone in ("oculto", "color:red", "activa JS"):
            self.assertNotIn(gone, text)

    def test_an_empty_or_error_page_is_not_read_and_says_why(self):
        self.assertEqual(ce.status("x" * 500, "<html>…</html>")[0], "leída")
        estado, motivo, _ = ce.status("Menú", "<html></html>")
        self.assertEqual(estado, "no leída")
        self.assertIn("sin texto", motivo)
        estado, motivo, _ = ce.status("This site can’t be reached ERR_CONNECTION_REFUSED " + "x" * 300,
                                      '<div id="main-frame-error">')
        self.assertEqual(estado, "no leída")
        self.assertIn("ERR_CONNECTION_REFUSED", motivo)

    def test_a_read_page_that_looks_blocked_keeps_its_text_and_carries_a_warning(self):
        estado, _, avisos = ce.status("Just a moment... Verify you are human " + "x" * 300, "<html></html>")
        self.assertEqual(estado, "leída")
        self.assertTrue(avisos)

    def test_a_short_page_that_is_only_a_firewall_or_access_denied_notice_is_not_read(self):
        estado, motivo, _ = ce.status("The URL you requested has been blocked\nWeb Page Blocked!\n" + "x" * 200, "<html></html>")
        self.assertEqual(estado, "no leída")
        self.assertIn("bloqueo", motivo)
        self.assertEqual(ce.status("Access Denied\nYou don't have permission to access this server. " + "x" * 150,
                                   "<html></html>")[0], "no leída")
        self.assertEqual(ce.status("A lesson that explains why access denied errors happen. " + "x" * 3000,
                                   "<html></html>")[0], "leída")


class PackTests(unittest.TestCase):
    def test_pack_copies_the_same_text_for_every_judge_and_lists_unreadable_pages(self):
        with tempfile.TemporaryDirectory() as tmp:
            store, out = os.path.join(tmp, "store"), os.path.join(tmp, "out")
            ce.save(store, "https://curso.test/problemas/a", "Cash\nRun check50 to test.\n" + "x" * 300, "leída", "",
                    [], "chromium", 200)
            ce.save(store, "https://curso.test/problemas/b", "", "no leída", "sin texto (0 caracteres)", [], "chromium", 403)
            for code in ("J1", "J2"):
                ce.pack(REFERENCE, store, code, out)
            index = open(os.path.join(out, "J1.checks.md"), encoding="utf-8").read()
            self.assertIn("| 1 | https://curso.test/problemas/a | 01.txt | leída |", index)
            self.assertIn("no leída: sin texto (0 caracteres)", index)
            self.assertIn("| proyecto | https://curso.test/galeria | — | no leída: no se intentó", index)
            one = open(os.path.join(out, "J1.checks", "01.txt"), encoding="utf-8").read()
            two = open(os.path.join(out, "J2.checks", "01.txt"), encoding="utf-8").read()
            self.assertEqual(one, two)
            self.assertIn("Run check50 to test.", one)
            self.assertIn("URL: https://curso.test/problemas/a", one)
            self.assertEqual(json.load(open(os.path.join(out, "J1.checks", "resumen.json"), encoding="utf-8")),
                             {"paginas": 3, "leidas": 1, "no_leidas": 2})


if __name__ == "__main__":
    unittest.main()
