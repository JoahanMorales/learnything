"""Tests for evals/tools/score_table.py: v1 line (7 dims), v2 line (8 dims) and the benchmark formula. No network."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import score_table  # noqa: E402

V1 = "J101 | D1 4 | D2 3 | D3 2 | D4 4 | D5 3 | D6 4 | D7 4\nConteos: ...\n"
V2 = "J202 | D1 4 | D2 3 | D3 2 | D4 4 | D5 3 | D6 4 | D7 1 | D8 2\nEstado inicial: ...\n"
BENCH = "J303 | D2 4 | D3 3 | D6 2 | D7 1 | D8 4\n"


class ScoreLineTests(unittest.TestCase):
    def test_v1_line_keeps_v1_weights(self):
        d = score_table.parse(V1)
        self.assertEqual(list(d), ["D1", "D2", "D3", "D4", "D5", "D6", "D7"])
        # 20 + 11.25 + 10 + 20 + 7.5 + 10 + 5
        self.assertAlmostEqual(score_table.score(d), 83.75)

    def test_v2_line_uses_v2_weights(self):
        d = score_table.parse(V2)
        self.assertEqual(d["D8"], 2)
        # 15 + 7.5 + 5 + 15 + 7.5 + 10 + 3.75 + 7.5
        self.assertAlmostEqual(score_table.score(d), 71.25)
        self.assertAlmostEqual(score_table.score({k: 4 for k in score_table.W2}), 100.0)

    def test_benchmark_formula(self):
        d = score_table.parse(BENCH)
        self.assertEqual(list(d), ["D2", "D3", "D6", "D7", "D8"])
        # (4*10 + 3*10 + 2*10 + 1*15 + 4*15) / 4 / 60 * 100
        self.assertAlmostEqual(score_table.score(d), 68.75)
        # an 8-dimension line scored as benchmark uses only D2, D3, D6, D7, D8
        self.assertAlmostEqual(score_table.benchmark_score(score_table.parse(V2)), (30 + 20 + 40 + 15 + 30) / 240 * 100)
        self.assertAlmostEqual(score_table.benchmark_score({k: 4 for k in score_table.W2}), 100.0)

    def test_score_line_found_after_phase_a(self):
        text = (
            "Estado inicial: sabe J202 nada\n| paso | aprende | puedo |\n| 1 | D1 3 de 4 | sí |\n"
            "Cierre: ...\n" + V2
        )
        self.assertEqual(score_table.parse(text), score_table.parse(V2))
        with self.assertRaises(ValueError):
            score_table.parse("sin línea de puntajes\n")

    def _table(self, files, argv):
        with tempfile.TemporaryDirectory() as tmp:
            codes = {}
            for key, (code, text) in files.items():
                codes[key] = code
                with open(os.path.join(tmp, f"{code}.judge.md"), "w", encoding="utf-8") as fh:
                    fh.write(text)
            cpath = os.path.join(tmp, "codes.json")
            with open(cpath, "w", encoding="utf-8") as fh:
                json.dump(codes, fh)
            out = io.StringIO()
            old = sys.argv
            sys.argv = ["score_table.py", cpath, tmp] + argv
            try:
                with contextlib.redirect_stdout(out):
                    score_table.main()
            finally:
                sys.argv = old
            return out.getvalue().splitlines()

    def test_v1_table_output_unchanged(self):
        lines = self._table({"r1/T01": ("J101", V1)}, ["r1"])
        self.assertEqual(lines[0], "| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | Puntaje |")
        self.assertEqual(lines[2], "| T01 | 4 | 3 | 2 | 4 | 3 | 4 | 4 | 83.8 |")
        self.assertEqual(lines[3], "| **Promedio** | **4.00** | **3.00** | **2.00** | **4.00** | **3.00** | **4.00** | **4.00** | **83.8** |")

    def test_v2_table_has_eight_dimensions(self):
        lines = self._table({"r2/T01": ("J202", V2)}, ["r2"])
        self.assertEqual(lines[0], "| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje |")
        self.assertEqual(lines[2], "| T01 | 4 | 3 | 2 | 4 | 3 | 4 | 1 | 2 | 71.2 |")

    def test_benchmark_table_uses_benchmark_formula(self):
        lines = self._table({"bench/cs50x": ("J303", BENCH), "bench/odin": ("J202", V2)}, ["bench", "--benchmark"])
        self.assertEqual(lines[0], "| Tema | D2 | D3 | D6 | D7 | D8 | Puntaje |")
        self.assertEqual(lines[2], "| cs50x | 4 | 3 | 2 | 1 | 4 | 68.8 |")
        self.assertEqual(lines[3], "| odin | 3 | 2 | 4 | 1 | 2 | 56.2 |")



class BenchmarkPackTests(unittest.TestCase):
    def test_benchmark_blind_hides_labels_and_keeps_profile(self):
        import benchmark_pack

        route = {"tema_id": "C02", "nombre": "roadmap.sh", "tipo_benchmark": "control", "fuente": {}, "notas": ["x"],
                 "perfil": {"nivel": "desde cero"}, "pasos": [{"n": 1}]}
        b = benchmark_pack.blind(route, "J123")
        self.assertEqual(b, {"tema_id": "J123", "perfil": {"nivel": "desde cero"}, "pasos": [{"n": 1}]})
        self.assertEqual(route["tema_id"], "C02")


if __name__ == "__main__":
    unittest.main()
