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

    def _table(self, files, argv, extra=None):
        with tempfile.TemporaryDirectory() as tmp:
            codes = {}
            for key, val in files.items():
                pairs = val if isinstance(val, list) else [val]
                codes[key] = [c for c, _ in pairs] if isinstance(val, list) else val[0]
                for code, text in pairs:
                    with open(os.path.join(tmp, f"{code}.judge.md"), "w", encoding="utf-8") as fh:
                        fh.write(text)
            for name, text in (extra or {}).items():
                with open(os.path.join(tmp, name), "w", encoding="utf-8") as fh:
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


TABLE = (
    "| paso | aprende | puedo | produce | comprueba | valor | apoyo | usa_previos | horas mías/declaradas |\n"
    "|---|---|---|---|---|---|---|---|---|\n"
    "| 1 | a | sí | sí | sí | propósito | guiado | — | 1/1 |\n"
    "| 2 | b | {puedo2} | sí | {comp2} | propósito | parcial | 1 | 1/1 |\n"
    "| 3 | c | sí | sí | sí | propósito | parcial | 1, 2 | 1/1 |\n"
    "| 4 | d | sí | sí | sí | real | abierto | 1 | 1/1 |\n"
)
DATOS = "Datos: proyecto=real · proyecto_inicia=2 · primer_resultado_pct=10\n"


def v22(code, line, puedo2="sí", comp2="sí", datos=DATOS):
    return f"{code} | {line}\n\nEstado inicial: nada\n" + TABLE.format(puedo2=puedo2, comp2=comp2) + datos


class V22Tests(ScoreLineTests):
    def test_score_line_accepts_decimals(self):
        d = score_table.parse("J303 | D2 4 | D3 3 | D6 2 | D7 2.5 | D8 3.25\n")
        self.assertEqual(d, {"D2": 4, "D3": 3, "D6": 2, "D7": 2.5, "D8": 3.25})
        self.assertAlmostEqual(score_table.score(d), (40 + 30 + 20 + 2.5 * 15 + 3.25 * 15) / 240 * 100)
        with self.assertRaises(ValueError):
            score_table.parse("J303 | D2 4 | D3 3 | D6 2 | D7 4.5 | D8 3\n")

    def test_v22_line_has_no_d7_d8_and_they_come_from_the_table(self):
        self.assertEqual(list(score_table.parse("J1 | D1 4 | D2 3 | D3 2 | D4 4 | D5 3 | D6 4\n")),
                         ["D1", "D2", "D3", "D4", "D5", "D6"])
        self.assertEqual(list(score_table.parse("J1 | D2 3 | D3 2 | D6 4\n")), ["D2", "D3", "D6"])
        d = score_table.judge_scores(v22("J1", "D2 3 | D3 2 | D6 4", comp2="no"))
        self.assertEqual(list(d), ["D2", "D3", "D6", "D7", "D8"])
        self.assertAlmostEqual(d["D7"], 4 * (0.75 * 0.75 + 0.25))  # v = 3/4, real project from step 2
        self.assertAlmostEqual(d["D8"], 4.0)

    def test_v22_without_datos_line_or_sidecar_fails(self):
        with self.assertRaises(ValueError):
            score_table.judge_scores(v22("J1", "D2 3 | D3 2 | D6 4", datos=""))
        d = score_table.judge_scores(v22("J1", "D2 3 | D3 2 | D6 4", datos=""),
                                     datos={"proyecto": "no", "inicia": None, "primer_pct": 10})
        self.assertAlmostEqual(d["D7"], 3.0)

    def test_derive_replaces_the_integers_of_a_v21_output(self):
        old = v22("J9", "D1 4 | D2 3 | D3 2 | D4 4 | D5 3 | D6 4 | D7 2 | D8 3", puedo2="atorado", datos="")
        self.assertEqual(score_table.judge_scores(old)["D7"], 2)
        d = score_table.judge_scores(old, datos={"proyecto": "sin destinatario", "inicia": 4, "primer_pct": 10},
                                     derive=True)
        self.assertAlmostEqual(d["D7"], 4 * (0.75 + 0.125))
        self.assertAlmostEqual(d["D8"], 4 * 0.75 - 0.5)
        self.assertEqual(d["D1"], 4)

    def test_two_judges_are_averaged_and_the_gap_is_reported(self):
        lines = self._table({"bench/cs50x": [("J1", v22("J1", "D2 4 | D3 3 | D6 2")),
                                             ("J2", v22("J2", "D2 3 | D3 3 | D6 4", puedo2="con ayuda", comp2="no"))],
                             "bench/odin": [("J3", v22("J3", "D2 4 | D3 4 | D6 4"))]}, ["bench", "--v22"])
        self.assertEqual(lines[0], "| Tema | D2 | D3 | D6 | D7 | D8 | Puntaje | Jueces |")
        # D7: 4.00 and 3.25 -> 3.62 (3.625); D8: 4.00 and 3.50 -> 3.75
        self.assertEqual(lines[2], "| cs50x | 3.50 | 3.00 | 3.00 | 3.62 | 3.75 | 85.7 | 2 |")
        self.assertEqual(lines[3], "| odin | 4.00 | 4.00 | 4.00 | 4.00 | 4.00 | 100.0 | 1 |")
        start = lines.index("| Tema | ΔD2 | ΔD3 | ΔD6 | ΔD7 | ΔD8 | ΔPuntaje |")
        self.assertEqual(lines[start + 2], "| cs50x | 1.00 | 0.00 | 2.00 | 0.75 | 0.50 | 3.6 |")
        self.assertEqual(lines[start + 3],
                         "| **Brecha media** | **1.00** | **0.00** | **2.00** | **0.75** | **0.50** | **3.6** |")
        self.assertFalse(any(l.startswith("| odin |") for l in lines[start:]))

    def test_d7_sin_dato_is_shown_and_left_out_of_score_average_and_gap(self):
        # v2.2.1: fewer than 3 steps with data for D7 -> `sin dato`, not a number
        hollow = ("J5 | D2 4 | D3 4 | D6 4\n\n" + TABLE.format(puedo2="sí", comp2="sin dato")
                  .replace("| 3 | c | sí | sí | sí |", "| 3 | c | sí | sí | sin dato |")
                  .replace("| 4 | d | sí | sí | sí |", "| 4 | d | sí | sí | sin dato |") + DATOS)
        self.assertIsNone(score_table.judge_scores(hollow)["D7"])
        lines = self._table({"bench/fcc": [("J5", hollow), ("J6", hollow.replace("J5", "J6"))],
                             "bench/mix": [("J7", hollow.replace("J5", "J7")), ("J8", v22("J8", "D2 4 | D3 4 | D6 4"))],
                             "bench/odin": [("J3", v22("J3", "D2 4 | D3 2 | D6 4"))]}, ["bench", "--v22"])
        # score without D7: weights of the dimensions with data only, marked with *
        self.assertEqual(lines[2], "| fcc | 4.00 | 4.00 | 4.00 | sin dato | 4.00 | 100.0* | 2 |")
        # one judge with data: the average is that judge's D7
        self.assertEqual(lines[3], "| mix | 4.00 | 4.00 | 4.00 | 4.00 | 4.00 | 100.0 | 2 |")
        self.assertEqual(lines[4], "| odin | 4.00 | 2.00 | 4.00 | 4.00 | 4.00 | 91.7 | 1 |")
        # the D7 average counts only routes with data
        self.assertEqual(lines[5], "| **Promedio** | **4.00** | **3.33** | **4.00** | **4.00** | **4.00** | **97.2** | |")
        start = lines.index("| Tema | ΔD2 | ΔD3 | ΔD6 | ΔD7 | ΔD8 | ΔPuntaje |")
        self.assertEqual(lines[start + 2], "| fcc | 0.00 | 0.00 | 0.00 | — | 0.00 | 0.0 |")
        self.assertEqual(lines[start + 3], "| mix | 0.00 | 0.00 | 0.00 | — | 0.00 | 0.0 |")
        self.assertTrue(any("J5 · D7 sin dato (v=100 % de 1" in l for l in lines))
        self.assertTrue(any(l.startswith("(*) D7 `sin dato`") for l in lines))

    def test_v22_uses_sidecar_datos_for_outputs_without_datos_line(self):
        old = v22("J9", "D1 4 | D2 3 | D3 2 | D4 4 | D5 3 | D6 4 | D7 2 | D8 3", datos="")
        lines = self._table({"r2/T11": ("J9", old)}, ["r2", "--v22"],
                            extra={"datos.json": json.dumps({"J9": {"proyecto": "sin destinatario", "inicia": 4,
                                                                    "primer_pct": 10}})})
        self.assertEqual(lines[0], "| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje | Jueces |")
        self.assertEqual(lines[2], "| T11 | 4.00 | 3.00 | 2.00 | 4.00 | 3.00 | 4.00 | 3.50 | 4.00 | 88.1 | 1 |")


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
