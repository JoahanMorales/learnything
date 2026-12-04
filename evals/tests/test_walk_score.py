"""Tests for evals/tools/walk_score.py: per-step table parser and continuous D7/D8 (judge-v2.md v2.2). No network."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import walk_score  # noqa: E402

HEAD = (
    "Estado inicial: no sabe nada\n\n"
    "| paso | aprende | puedo | produce | comprueba | valor | apoyo | usa_previos | horas mías/declaradas |\n"
    "|---|---|---|---|---|---|---|---|---|\n"
)


def table(*rows):
    return HEAD + "".join(f"| {r} |\n" for r in rows) + "\nCierre: primer resultado a las 3 h\n"


def row(n, puedo="sí", produce="sí", comprueba="sí", valor="propósito", apoyo="parcial", usa="—"):
    return f"{n} | algo | {puedo} | {produce} | {comprueba} | {valor} | {apoyo} | {usa} | 2/2"


class ParseRowsTests(unittest.TestCase):
    def test_reads_one_row_per_step_with_normalized_values(self):
        rows = walk_score.parse_rows(table(
            row(1, "sí (sale con el video)", "sí", "sí (salida esperada)", "propósito", "guiado"),
            row("2 HTML Foundations", "con ayuda: falta instalar", "sigue", "no", "relleno", "parcial", "1"),
            row(3, "atorado (pide SQL)", "consume", "no", "Relleno", "abierto", "1, 2 (por el objetivo)"),
            row(4, "Sí", "sí", "sí", "real (publicado)", "abierto", "1–3"),
        ))
        self.assertEqual([r["n"] for r in rows], [1, 2, 3, 4])
        self.assertEqual([r["puedo"] for r in rows], ["sí", "con ayuda", "atorado", "sí"])
        self.assertEqual([r["produce"] for r in rows], ["sí", "sigue", "consume", "sí"])
        self.assertEqual([r["comprueba"] for r in rows], ["sí", "no", "no", "sí"])
        self.assertEqual([r["valor"] for r in rows], ["propósito", "relleno", "relleno", "real"])
        self.assertEqual([r["apoyo"] for r in rows], ["guiado", "parcial", "abierto", "abierto"])
        self.assertEqual([r["usa"] for r in rows], [[], [1], [1, 2], [1, 2, 3]])

    def test_sin_dato_cells_become_none(self):
        rows = walk_score.parse_rows(table(
            row(1), row(2, "sí", "sí", "sin dato (no abrió)", "propósito"), row(3, *["sin dato"] * 5, usa="sin dato")))
        self.assertIsNone(rows[1]["comprueba"])
        self.assertEqual(rows[1]["puedo"], "sí")
        self.assertEqual([rows[2][k] for k in ("puedo", "produce", "comprueba", "valor", "apoyo")], [None] * 5)
        self.assertEqual(walk_score.sin_dato(rows), {"practica": [2, 3], "recorrido": [3]})

    def test_pipe_inside_a_cell_does_not_shift_columns(self):
        rows = walk_score.parse_rows(table(
            "1 | notación, |x|, por partes | sí | sí | sí (área 100) | propósito | parcial | — | 4/3",
            "2 | derivada | con ayuda | sí | no (|x| con dos pendientes) | propósito | guiado | 1 | 5/4",
        ))
        self.assertEqual([(r["puedo"], r["comprueba"], r["apoyo"]) for r in rows],
                         [("sí", "sí", "parcial"), ("con ayuda", "no", "guiado")])

    def test_usa_previos_ignores_numbers_that_are_not_previous_steps(self):
        rows = walk_score.parse_rows(table(row(1), row(2, usa="ninguno"), row(3, usa="1-2, 3, 9 (explícitos: 9, 10)")))
        self.assertEqual([r["usa"] for r in rows], [[], [], [1, 2]])

    def test_unknown_value_or_missing_table_raises(self):
        with self.assertRaises(ValueError):
            walk_score.parse_rows(table(row(1, comprueba="quizá")))
        with self.assertRaises(ValueError):
            walk_score.parse_rows("J101 | D1 3\nsin tabla\n")


class ParseDatosTests(unittest.TestCase):
    def test_reads_project_and_first_result(self):
        d = walk_score.parse_datos("x\nDatos: proyecto=real · proyecto_inicia=4 · primer_resultado_pct=12.5\n")
        self.assertEqual(d, {"proyecto": "real", "inicia": 4, "primer_pct": 12.5})
        d = walk_score.parse_datos("Datos: proyecto=sin destinatario · proyecto_inicia=16 · primer_resultado_pct=nunca")
        self.assertEqual(d, {"proyecto": "sin destinatario", "inicia": 16, "primer_pct": 100.0})
        d = walk_score.parse_datos("**Datos:** proyecto=no · proyecto_inicia=— · primer_resultado_pct=5 %")
        self.assertEqual(d, {"proyecto": "no", "inicia": None, "primer_pct": 5.0})

    def test_missing_or_invalid_line(self):
        self.assertIsNone(walk_score.parse_datos("Conteos: D7 v=92% proyecto=sí\n"))
        with self.assertRaises(ValueError):
            walk_score.parse_datos("Datos: proyecto=quizá · proyecto_inicia=2 · primer_resultado_pct=3")


def rows_of(*specs):
    return walk_score.parse_rows(table(*specs))


NO_PROJECT = {"proyecto": "no", "inicia": None, "primer_pct": 5.0}


class D7Tests(unittest.TestCase):
    def test_formula_is_three_quarters_v_plus_one_quarter_project(self):
        rows = rows_of(row(1), row(2), row(3, comprueba="no"), row(4, usa="1"))
        r = walk_score.d7(rows, NO_PROJECT)
        self.assertAlmostEqual(r["v"], 0.75)
        self.assertEqual(r["p"], 0)
        self.assertAlmostEqual(r["valor"], 4 * 0.75 * 0.75)
        self.assertEqual(r["ajustes"], [])

    def test_v_needs_produce_comprueba_and_not_relleno(self):
        rows = rows_of(row(1), row(2, produce="sigue"), row(3, valor="relleno"), row(4, comprueba="no"),
                       row(5), row(6, valor="real"))
        self.assertAlmostEqual(walk_score.d7(rows, NO_PROJECT)["v"], 3 / 6)

    def test_project_levels(self):
        rows = rows_of(*[row(i) for i in range(1, 10)])  # 9 steps: last third = 7, 8, 9
        p = lambda proyecto, inicia: walk_score.d7(rows, {"proyecto": proyecto, "inicia": inicia, "primer_pct": 5})["p"]
        self.assertEqual(p("real", 6), 1.0)
        self.assertEqual(p("real", 7), 0.75)
        self.assertEqual(p("real", None), 0.75)
        self.assertEqual(p("sin destinatario", 2), 0.5)
        self.assertEqual(p("no", None), 0.0)
        full = walk_score.d7(rows, {"proyecto": "real", "inicia": 2, "primer_pct": 5})
        self.assertAlmostEqual(full["valor"], 4.0)

    def test_sin_dato_steps_leave_v(self):
        rows = rows_of(row(1), row(2, comprueba="no"), row(3, comprueba="sin dato"), row(4, *["sin dato"] * 5))
        r = walk_score.d7(rows, NO_PROJECT)
        self.assertAlmostEqual(r["v"], 0.5)
        self.assertEqual(r["n"], 2)

    def test_minus_one_for_open_practice_in_first_third_or_last_third_all_guided(self):
        base = [row(i, usa="1" if i > 1 else "—") for i in range(1, 7)]  # 6 steps: thirds of 2
        open_first = rows_of(row(1, apoyo="abierto"), *base[1:])
        self.assertAlmostEqual(walk_score.d7(open_first, NO_PROJECT)["valor"], 3.0 - 1)
        guided_end = rows_of(*base[:4], row(5, apoyo="guiado"), row(6, apoyo="guiado"))
        self.assertAlmostEqual(walk_score.d7(guided_end, NO_PROJECT)["valor"], 3.0 - 1)
        both = rows_of(row(1, apoyo="abierto"), *base[1:4], row(5, apoyo="guiado"), row(6, apoyo="guiado"))
        self.assertAlmostEqual(walk_score.d7(both, NO_PROJECT)["valor"], 3.0 - 1)  # one adjustment, not two
        open_late = rows_of(*base[:5], row(6, apoyo="abierto"))
        self.assertAlmostEqual(walk_score.d7(open_late, NO_PROJECT)["valor"], 3.0)

    def test_minus_one_for_more_than_two_passive_steps_in_a_row(self):
        two = rows_of(row(1), row(2, produce="consume", comprueba="no"), row(3, produce="sigue"), row(4), row(5), row(6))
        self.assertEqual(walk_score.d7(two, NO_PROJECT)["ajustes"], [])
        three = rows_of(row(1), row(2, produce="consume"), row(3, produce="sigue"), row(4, produce="consume"),
                        row(5), row(6))
        r = walk_score.d7(three, NO_PROJECT)
        self.assertEqual(len(r["ajustes"]), 1)
        self.assertAlmostEqual(r["valor"], 4 * 0.75 * 0.5 - 1)
        broken = rows_of(row(1), row(2, produce="consume"), row(3, *["sin dato"] * 5), row(4, produce="consume"),
                         row(5, produce="consume"), row(6))
        self.assertEqual(walk_score.d7(broken, NO_PROJECT)["ajustes"], [])

    def test_fewer_than_three_steps_with_data_is_sin_dato(self):
        # v2.2.1: 0, 1 or 2 steps with data do not carry a D7; 3 do
        none = rows_of(*[row(i, *["sin dato"] * 5) for i in range(1, 5)])
        one = rows_of(row(1), row(2, comprueba="sin dato"), row(3, *["sin dato"] * 5), row(4, valor="sin dato"))
        two = rows_of(row(1), row(2, comprueba="no"), row(3, comprueba="sin dato"))
        for rows, n in ((none, 0), (one, 1), (two, 2)):
            r = walk_score.d7(rows, NO_PROJECT)
            self.assertIsNone(r["valor"])
            self.assertEqual(r["n"], n)
        three = rows_of(row(1), row(2, comprueba="no"), row(3), row(4, comprueba="sin dato"))
        r = walk_score.d7(three, NO_PROJECT)
        self.assertEqual(r["n"], 3)
        self.assertAlmostEqual(r["valor"], 4 * 0.75 * 2 / 3)
        # D8 keeps its number: the rule is only about D7
        self.assertIsNotNone(walk_score.d8(two, NO_PROJECT)["valor"])

    def test_floor_at_zero(self):
        rows = rows_of(*[row(i, produce="consume", comprueba="no", valor="relleno", apoyo="guiado") for i in range(1, 7)])
        self.assertEqual(walk_score.d7(rows, NO_PROJECT)["valor"], 0.0)


class D8Tests(unittest.TestCase):
    def test_formula_counts_con_ayuda_as_half_and_half_point_per_atorado(self):
        rows = rows_of(row(1), row(2, "con ayuda"), row(3, "atorado"), row(4, usa="1"))
        r = walk_score.d8(rows, NO_PROJECT)
        self.assertAlmostEqual(r["a"], 2.5 / 4)
        self.assertEqual(r["t"], 1)
        self.assertAlmostEqual(r["valor"], 4 * 2.5 / 4 - 0.5)

    def test_sin_dato_in_puedo_leaves_a_and_t(self):
        rows = rows_of(row(1), row(2, "con ayuda"), row(3, *["sin dato"] * 5), row(4, comprueba="sin dato"))
        r = walk_score.d8(rows, NO_PROJECT)
        self.assertEqual(r["n"], 3)
        self.assertAlmostEqual(r["a"], 2.5 / 3)

    def test_minus_one_when_first_result_comes_after_15_percent(self):
        rows = rows_of(row(1), row(2), row(3))
        self.assertAlmostEqual(walk_score.d8(rows, {"proyecto": "no", "inicia": None, "primer_pct": 15.0})["valor"], 4.0)
        late = walk_score.d8(rows, {"proyecto": "no", "inicia": None, "primer_pct": 15.1})
        self.assertAlmostEqual(late["valor"], 3.0)
        self.assertEqual(len(late["ajustes"]), 1)
        unknown = walk_score.d8(rows, {"proyecto": "no", "inicia": None, "primer_pct": None})
        self.assertAlmostEqual(unknown["valor"], 4.0)

    def test_minus_one_when_long_route_never_reuses_a_step_three_back(self):
        near = rows_of(*[row(i, usa=str(i - 1) if i > 1 else "—") for i in range(1, 8)])
        self.assertAlmostEqual(walk_score.d8(near, NO_PROJECT)["valor"], 3.0)
        far = rows_of(*[row(i, usa="1" if i == 4 else "—") for i in range(1, 8)])
        self.assertAlmostEqual(walk_score.d8(far, NO_PROJECT)["valor"], 4.0)
        short = rows_of(*[row(i) for i in range(1, 7)])  # 6 steps: rule does not apply
        self.assertAlmostEqual(walk_score.d8(short, NO_PROJECT)["valor"], 4.0)

    def test_floor_at_zero(self):
        rows = rows_of(*[row(i, "atorado") for i in range(1, 8)])
        self.assertEqual(walk_score.d8(rows, {"proyecto": "no", "inicia": None, "primer_pct": 80})["valor"], 0.0)


class JudgeBriefTests(unittest.TestCase):
    def test_brief_keeps_the_rules_and_drops_history_and_route_names(self):
        import judge_brief

        here = os.path.dirname(os.path.abspath(__file__))
        text = open(os.path.join(here, "..", "judge-v2.md"), encoding="utf-8").read()
        b = judge_brief.brief(text)
        for must in ("Definiciones por paso", "Datos:", "sin dato", "## Benchmark", "D7 = 4 × (0.75 × v + 0.25 × p)"):
            self.assertIn(must, b)
        for leak in ("Historial", "Odin", "CS50", "Full Stack Open", "T09", "T11", "Validado", "expectativa"):
            self.assertNotIn(leak, b)



def row23(n, puedo="sí", produce="sí", comprueba="sí", valor="propósito", apoyo="parcial", usa="—"):
    return row(n, puedo, produce, comprueba, valor, apoyo, usa)


class V23Tests(unittest.TestCase):
    """judge-v2.md v2.3: graded `comprueba`, graded project, proportional support adjustment."""

    def d7(self, rows, datos):
        text = table(*rows) + f"Datos: {datos}\n"
        return walk_score.detail(text, version="2.3")["D7"]

    def test_declared_and_weak_checks_earn_half_and_no_earns_nothing(self):
        d = self.d7([row23(1), row23(2, comprueba="declarada (no cargó el PDF)"), row23(3, comprueba="débil (solo cuenta partes)"),
                     row23(4, comprueba="no")], "proyecto=no · proyecto_inicia=— · primer_resultado_pct=5")
        self.assertAlmostEqual(d["v"], (1 + 0.5 + 0.5 + 0) / 4)
        self.assertAlmostEqual(d["valor"], 4 * 0.75 * 0.5)
        self.assertEqual(d["comprueba"]["declarada"], 1)
        self.assertEqual(d["comprueba"]["débil"], 1)

    def test_unopened_checks_take_the_rate_of_the_attempted_ones(self):
        rows = [row23(1, comprueba="abierta (clave en la página)"), row23(2, comprueba="abierta"),
                row23(3, comprueba="declarada (video sin contenido)"), row23(4, comprueba="no (abierta: la página no trae clave)"),
                row23(5, comprueba="sin abrir"), row23(6, comprueba="sin abrir")]
        d = self.d7(rows, "proyecto=no · proyecto_inicia=— · primer_resultado_pct=5")
        self.assertAlmostEqual(d["tasa"], (2 + 0.5) / 4)
        self.assertAlmostEqual(d["v"], (2 + 0.5 + 0 + 2 * 0.625) / 6)
        self.assertEqual(d["comprueba"]["no"], 1)

    def test_unopened_checks_earn_half_with_fewer_than_three_attempts(self):
        d = self.d7([row23(1, comprueba="abierta"), row23(2, comprueba="sin abrir"), row23(3)],
                    "proyecto=no · proyecto_inicia=— · primer_resultado_pct=5")
        self.assertAlmostEqual(d["tasa"], 0.5)
        self.assertAlmostEqual(d["v"], 2.5 / 3)

    def test_named_person_earns_less_than_a_verified_public_destination(self):
        rows = [row23(n) for n in range(1, 7)]
        pub = self.d7(rows, "proyecto=público · proyecto_inicia=1 · proyecto_pasos=1, 3–6 · primer_resultado_pct=5")
        per = self.d7(rows, "proyecto=persona · proyecto_inicia=1 · proyecto_pasos=1, 3–6 · primer_resultado_pct=5")
        sin = self.d7(rows, "proyecto=sin destinatario · proyecto_inicia=1 · proyecto_pasos=1, 3–6 · primer_resultado_pct=5")
        self.assertAlmostEqual(pub["p"], 1.0)
        self.assertAlmostEqual(per["p"], 0.75)
        self.assertAlmostEqual(sin["p"], 0.5)
        self.assertAlmostEqual(pub["valor"], 4.0)
        self.assertAlmostEqual(per["valor"], 3.75)
        self.assertAlmostEqual(per["verificado"], 3.5)

    def test_project_feasibility_comes_from_puedo_of_the_project_steps(self):
        rows = [row23(1), row23(2, puedo="atorado"), row23(3, puedo="con ayuda"), row23(4, puedo="atorado"), row23(5), row23(6)]
        d = self.d7(rows, "proyecto=público · proyecto_inicia=1 · proyecto_pasos=1, 3, 4, 5 · primer_resultado_pct=5")
        self.assertAlmostEqual(d["f"], 3 / 4)  # con ayuda is feasible, atorado is not
        self.assertAlmostEqual(d["p"], 0.75)

    def test_project_start_is_graded_between_one_third_and_two_thirds(self):
        rows = [row23(n) for n in range(1, 8)]
        datos = "proyecto=público · proyecto_inicia={} · proyecto_pasos={} · primer_resultado_pct=5"
        self.assertAlmostEqual(self.d7(rows, datos.format(3, 3))["m"], 1.0)      # position 2/6
        self.assertAlmostEqual(self.d7(rows, datos.format(4, 4))["m"], 0.875)    # position 3/6
        self.assertAlmostEqual(self.d7(rows, datos.format(5, 5))["m"], 0.75)     # position 4/6
        self.assertAlmostEqual(self.d7(rows, datos.format(7, 7))["m"], 0.75)

    def test_guided_last_third_is_penalized_in_proportion(self):
        base = [row23(n) for n in range(1, 7)]
        two = base + [row23(7, apoyo="guiado"), row23(8, apoyo="guiado"), row23(9)]
        three = base + [row23(7, apoyo="guiado"), row23(8, apoyo="guiado"), row23(9, apoyo="guiado")]
        one = base + [row23(7, apoyo="guiado"), row23(8), row23(9)]
        datos = "proyecto=no · proyecto_inicia=— · primer_resultado_pct=5"
        self.assertAlmostEqual(self.d7(one, datos)["valor"], 3.0)
        self.assertAlmostEqual(self.d7(two, datos)["valor"], 3.0 - 1 / 3)
        self.assertAlmostEqual(self.d7(three, datos)["valor"], 2.0)

    def test_v22_formula_ignores_the_new_grades_and_stays_as_published(self):
        rows = [row23(1), row23(2, comprueba="declarada"), row23(3), row23(4)]
        text = table(*rows) + "Datos: proyecto=real · proyecto_inicia=1 · primer_resultado_pct=5\n"
        self.assertAlmostEqual(walk_score.detail(text)["D7"]["valor"], 4 * (0.75 * 0.75 + 0.25))
        self.assertEqual(walk_score.parse_datos(text), {"proyecto": "real", "inicia": 1, "primer_pct": 5.0})

    def test_a_v22_table_scored_with_v23_keeps_full_credit_for_si_and_real(self):
        rows = [row23(n) for n in range(1, 5)]
        text = table(*rows) + "Datos: proyecto=real · proyecto_inicia=1 · primer_resultado_pct=5\n"
        self.assertAlmostEqual(walk_score.detail(text, version="2.3")["D7"]["valor"], 4.0)


class V24Tests(unittest.TestCase):
    """judge-v2.md v2.4: the open-practice adjustment of the first third is proportional; the rest is v2.3."""

    DATOS = "proyecto=no · proyecto_inicia=— · primer_resultado_pct=5"

    def d7(self, rows, version="2.4"):
        return walk_score.detail(table(*rows) + f"Datos: {self.DATOS}" + chr(10), version=version)["D7"]

    def test_open_practice_in_first_third_is_penalized_by_its_share(self):
        rest = [row23(n) for n in range(5, 13)]
        one = [row23(1, apoyo="abierto"), row23(2), row23(3), row23(4)] + rest
        two = [row23(1, apoyo="abierto"), row23(2, apoyo="abierto"), row23(3), row23(4)] + rest
        full = [row23(n, apoyo="abierto") for n in range(1, 5)] + rest
        self.assertAlmostEqual(self.d7(one)["valor"], 3.0 - 0.25)
        self.assertAlmostEqual(self.d7(two)["valor"], 3.0 - 0.5)
        self.assertAlmostEqual(self.d7(full)["valor"], 2.0)

    def test_open_first_third_and_guided_last_third_do_not_add_up_the_larger_one_counts(self):
        rows = ([row23(1, apoyo="abierto"), row23(2), row23(3), row23(4)] + [row23(n) for n in range(5, 9)]
                + [row23(n, apoyo="guiado") for n in range(9, 13)])
        self.assertAlmostEqual(self.d7(rows)["valor"], 2.0)   # guided: 2 * 1 - 1 = 1 > open: 0.25
        rows[-1] = row23(12)
        self.assertAlmostEqual(self.d7(rows)["valor"], 3.0 - 0.5)   # guided 3 of 4: 0.5 > open 0.25
        rows[-2] = row23(11)
        self.assertAlmostEqual(self.d7(rows)["valor"], 3.0 - 0.25)  # guided 2 of 4: 0 < open 0.25

    def test_a_sin_dato_step_of_the_first_third_leaves_the_share(self):
        rows = [row23(1, apoyo="abierto"), row23(2, apoyo="sin dato"), row23(3)] + [row23(n) for n in range(4, 10)]
        self.assertAlmostEqual(self.d7(rows)["valor"], 3.0 - 0.5)

    def test_v23_keeps_the_whole_point_and_everything_else_is_equal(self):
        rows = [row23(1, apoyo="abierto"), row23(2), row23(3), row23(4)] + [row23(n) for n in range(5, 13)]
        self.assertAlmostEqual(self.d7(rows, "2.3")["valor"], 2.0)
        same = [row23(1), row23(2, comprueba="declarada"), row23(3, comprueba="sin abrir"), row23(4, comprueba="débil")]
        a, b = self.d7(same, "2.3"), self.d7(same, "2.4")
        self.assertEqual((a["valor"], a["verificado"], a["v"], a["p"]), (b["valor"], b["verificado"], b["v"], b["p"]))


if __name__ == "__main__":
    unittest.main()
