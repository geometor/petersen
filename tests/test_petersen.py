"""Comprehensive exact symbolic & Book Codex test suite for ``geometor.petersen``."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import sympy as sp
import sympy.geometry as spg
from geometor.model import cross_ratio, line_spread, quadrance

from geometor.petersen import (
    ALL_CONSTRUCTIONS,
    __version__,
    apollonius_two_loci,
    discussion_mean_proportional,
    equal_chords_line_locus,
    equilateral_on_three_parallels,
    export_euclid_svg,
    hero_reflection_shortest_path,
    inscribe_square_by_homothety,
    load_apparatus,
    render_euclid_svg,
    tangent_circle_by_inversion,
    trapezoid_from_four_sides,
)
from geometor.petersen.__main__ import main as cli_main
from geometor.petersen.units_commentary import (
    CANONICAL_CHAPTERS,
    CANONICAL_SECTIONS,
)

REPO_ROOT = Path(__file__).resolve().parents[1]


def _assert_zero_floats(model, summary: dict) -> None:
    """Assert that neither ``model`` nor ``summary`` contains any ``sp.Float`` or ``float``."""
    for el in model:
        if hasattr(el, "atoms"):
            assert not el.atoms(sp.Float), f"Element {el!r} contains forbidden sp.Float!"
    for key, val in summary.items():
        assert not isinstance(val, float), f"Summary[{key!r}] is a Python float!"
        if hasattr(val, "atoms"):
            assert not val.atoms(sp.Float), f"Summary[{key!r}]={val!r} contains sp.Float!"


def _assert_has_conclude(model) -> None:
    """Assert that the deductive ``@proposition`` proof recorded steps ending in ``conclude``."""
    assert len(model.steps) >= 3
    kinds = [s.kind for s in model.steps]
    assert "conclude" in kinds


def test_package_version_and_registry() -> None:
    assert __version__ == "0.2.5"
    assert len(ALL_CONSTRUCTIONS) == 8


def test_prob_155_inscribe_square_by_homothety() -> None:
    model, summary = inscribe_square_by_homothety()
    _assert_zero_floats(model, summary)
    _assert_has_conclude(model)

    assert summary["D0"] == spg.Point2D(5, 0)
    assert summary["E0"] == spg.Point2D(17, 0)
    assert summary["F0"] == spg.Point2D(17, 12)
    assert summary["D"] == spg.Point2D(sp.Rational(35, 13), 0)
    assert summary["E"] == spg.Point2D(sp.Rational(119, 13), 0)
    assert summary["F"] == spg.Point2D(sp.Rational(119, 13), sp.Rational(84, 13))
    assert summary["G"] == spg.Point2D(sp.Rational(35, 13), sp.Rational(84, 13))
    assert summary["side_length"] == sp.Rational(84, 13)
    assert summary["side_quadrance"] == sp.Rational(7056, 169)
    assert summary["homothety_ratio_squared"] == sp.Rational(49, 169)

    # Parametric generality: right triangle (0,0)-(6,0)-(0,3) -> side = 6*3/(6+3) = 2
    model2, summary2 = inscribe_square_by_homothety(A=(0, 0), B=(6, 0), C=(0, 3))
    _assert_zero_floats(model2, summary2)
    assert summary2["F"] == spg.Point2D(2, 2)
    assert summary2["side_quadrance"] == 4


def test_prob_349_equilateral_on_three_parallels() -> None:
    model, summary = equilateral_on_three_parallels()
    _assert_zero_floats(model, summary)
    _assert_has_conclude(model)

    rt3 = sp.sqrt(3)
    assert summary["P"] == spg.Point2D(0, 0)
    assert summary["R"] == spg.Point2D(rt3 / 3, 3)
    assert summary["Q"] == spg.Point2D(5 * rt3 / 3, 1)
    assert summary["side_quadrance"] == sp.Rational(28, 3)
    assert quadrance(summary["Q"], summary["R"]) == sp.Rational(28, 3)
    assert quadrance(summary["R"], summary["P"]) == sp.Rational(28, 3)
    assert summary["interior_spread"] == sp.Rational(3, 4)

    # Symmetric spacing y1=0, y2=2, y3=4 -> Q = 4/3*(0+4+16-0-8-0) = 16 -> side 4!
    model2, summary2 = equilateral_on_three_parallels(y1=0, y2=2, y3=4)
    _assert_zero_floats(model2, summary2)
    assert summary2["side_quadrance"] == 16


def test_prob_259_trapezoid_from_four_sides() -> None:
    model, summary = trapezoid_from_four_sides()
    _assert_zero_floats(model, summary)
    _assert_has_conclude(model)

    assert summary["A"] == spg.Point2D(0, 0)
    assert summary["E"] == spg.Point2D(14, 0)
    assert summary["B"] == spg.Point2D(19, 0)
    assert summary["D"] == spg.Point2D(9, 12)
    assert summary["C"] == spg.Point2D(14, 12)
    assert summary["altitude_quadrance"] == 144

    # Parametric generality: symmetric isosceles 3-4-5 legs (a=11, b=5, c=5, d=5 -> AE=6, D=(3,4))
    model2, summary2 = trapezoid_from_four_sides(a=11, b=5, c=5, d=5)
    _assert_zero_floats(model2, summary2)
    assert summary2["D"] == spg.Point2D(3, 4)
    assert summary2["C"] == spg.Point2D(8, 4)


def test_locus_f_apollonius_two_loci() -> None:
    model, summary = apollonius_two_loci()
    _assert_zero_floats(model, summary)
    _assert_has_conclude(model)

    assert summary["C"] == spg.Point2D(10, 0)
    assert summary["C1"] == spg.Point2D(30, 0)
    assert summary["M"] == spg.Point2D(20, 0)
    assert summary["harmonic_cross_ratio"] == -1
    assert cross_ratio(summary["A"], summary["B"], summary["C"], summary["C1"]) == -1
    assert summary["apollonius_radius_quadrance"] == 100
    assert {summary["P1"], summary["P2"]} == {spg.Point2D(14, 8), spg.Point2D(26, 8)}
    assert quadrance(summary["P1"], summary["A"]) == 4 * quadrance(summary["P1"], summary["B"])

    ln_p1c = model.get_element_by_ID("P1C")
    ln_p1c1 = model.get_element_by_ID("P1C1")
    assert line_spread(ln_p1c, ln_p1c1) == 1


def test_prob_199_tangent_circle_by_inversion() -> None:
    model, summary = tangent_circle_by_inversion()
    _assert_zero_floats(model, summary)
    _assert_has_conclude(model)

    assert summary["V1"] == spg.Point2D(12, -8)
    assert summary["V2"] == spg.Point2D(-6, 16)
    assert summary["V3"] == spg.Point2D(-6, -8)
    assert summary["Jp"] == spg.Point2D(0, -2)
    assert summary["inverse_incircle"].radius == 6

    assert summary["T1"] == spg.Point2D(sp.Rational(-108, 5), sp.Rational(-36, 5))
    assert summary["T2"] == spg.Point2D(0, -18)
    assert summary["T3"] == spg.Point2D(27, 9)
    assert summary["J"] == spg.Point2D(0, 9)
    assert summary["solution_circle"].radius == 27
    assert summary["solution_radius_quadrance"] == 729

    # Internal enveloping tangency: |JM_i| = 27 - r_i (27-12=15, 27-9=18, 27-15=12)
    assert quadrance(summary["J"], summary["M1"]) == 225
    assert quadrance(summary["J"], summary["M2"]) == 324
    assert quadrance(summary["J"], summary["M3"]) == 144


def test_companion_unit_constructions() -> None:
    # Unit I: Problem 42 (Discussion & Mean Proportional)
    m1, s1 = discussion_mean_proportional()
    _assert_zero_floats(m1, s1)
    _assert_has_conclude(m1)
    assert {s1["A1"], s1["A2"]} == {spg.Point2D(2, 4), spg.Point2D(8, 4)}
    assert s1["discriminant_margin"] == 9

    # Unit III: Problem 220 (Equal Chords via Concentric Line-Locus Envelope)
    m3, s3 = equal_chords_line_locus()
    _assert_zero_floats(m3, s3)
    _assert_has_conclude(m3)
    assert s3["envelope_circle"].radius == 15
    assert {s3["T1"], s3["T2"]} == {spg.Point2D(9, 12), spg.Point2D(9, -12)}
    assert s3["chord_quadrance"] == 256

    # Unit V.a: Problem 338 (Hero's Mirror Reflection Shortest Path)
    m5, s5 = hero_reflection_shortest_path()
    _assert_zero_floats(m5, s5)
    _assert_has_conclude(m5)
    assert s5["A1"] == spg.Point2D(2, -6)
    assert s5["X"] == spg.Point2D(sp.Rational(13, 2), 0)
    assert s5["minimum_path_quadrance"] == 400


def test_symbolic_float_rejection_and_domain_guards() -> None:
    with pytest.raises(TypeError, match="Floating-point"):
        inscribe_square_by_homothety(A=(0.0, 0))
    with pytest.raises(TypeError, match="Floating-point"):
        trapezoid_from_four_sides(a=sp.Float(19.0))
    with pytest.raises(TypeError, match=r"sp\.Float"):
        trapezoid_from_four_sides(a="19.0 + sqrt(2)")
    with pytest.raises(ValueError, match="distinct"):
        equilateral_on_three_parallels(y1=1, y2=1, y3=3)
    with pytest.raises(ValueError, match="unequal"):
        apollonius_two_loci(ratio=(2, 2))
    with pytest.raises(ValueError, match="altitude < hypotenuse / 2"):
        discussion_mean_proportional(hypotenuse=10, altitude=5)


def test_euclid_graphic_svg_renderer_contract(tmp_path: Path) -> None:
    model, _ = inscribe_square_by_homothety()
    svg_text = render_euclid_svg(model, title="Test Petersen Graphic")
    assert 'class="euclid-graphic"' in svg_text
    assert "@media (prefers-color-scheme: dark)" in svg_text
    assert 'id="geom-tick-1"' in svg_text
    assert 'data-ref="[ A B ]"' in svg_text
    assert 'data-ref="F"' in svg_text

    root = ET.fromstring(svg_text)
    ids = {el.attrib.get("id") for el in root.iter() if "id" in el.attrib}
    assert {"elements", "graphics", "highlights", "points", "labels"}.issubset(ids)

    # Verify lines/segments use 3-vertex M ... L ... L ... path geometry for midpoint markers
    ns = {"svg": "http://www.w3.org/2000/svg"}
    line_paths = root.findall(".//svg:g[@id='graphics']/svg:path", ns)
    assert len(line_paths) >= 4
    for p_el in line_paths:
        d_attr = p_el.attrib["d"]
        assert d_attr.count(" L ") == 2, f"Expected 3-vertex path, got {d_attr!r}"

    out_file = export_euclid_svg(model, tmp_path / "test_fig.svg", title="Export Check")
    assert out_file.is_file()


def test_book_codex_and_apparatus_integrity(tmp_path: Path) -> None:
    apparatus = load_apparatus()
    assert len(apparatus.entries) >= 11
    assert sum(len(e.cross_refs) for e in apparatus.entries) >= 20
    assert apparatus.concordance == apparatus.entries
    assert "petersen" in apparatus.persons
    assert "haagensen" in apparatus.persons
    assert "petersen:1879" in apparatus.citations
    assert "method-of-two-loci" in apparatus.glossary
    assert len(apparatus.sources_manifest.get("witnesses", [])) >= 3

    codex_root = REPO_ROOT / "docsrc" / "methods_and_theories"
    assert len(CANONICAL_CHAPTERS) == 5
    for ch in CANONICAL_CHAPTERS:
        ch_dir = codex_root / ch.slug
        assert ch_dir.is_dir(), f"Missing chapter directory {ch_dir}"
        ch_idx = ch_dir / "index.rst"
        assert ch_idx.is_file(), f"Missing chapter index {ch_idx}"
        ch_txt = ch_idx.read_text(encoding="utf-8")
        assert f":folio: {ch.folio}" in ch_txt

    assert len(CANONICAL_SECTIONS) == 14
    all_folios: list[int] = []
    for spec in CANONICAL_SECTIONS:
        sec_dir = codex_root / spec.rel_path
        assert sec_dir.is_dir(), f"Missing section directory {sec_dir}"
        for fname in ("index.rst", "summary.rst", "notes.rst"):
            track_rst = sec_dir / fname
            assert track_rst.is_file(), f"Missing track file {track_rst}"
            content = track_rst.read_text(encoding="utf-8")
            assert content.startswith(":layout: book\n")
            assert f":folio: {spec.folio}" in content
            assert ".. py_file::" not in content
            assert "$" not in content
            if fname == "index.rst":
                assert ".. folio::" not in content
                m_fms = re.search(r"^:folios:\s*(.+)$", content, re.M)
                assert m_fms, f"Missing :folios: frontmatter in {track_rst}"
                found = [int(m) for m in re.findall(r"\b(\d{4})\b", m_fms.group(1))]
                assert found == sorted(found), f"Non-monotonic folios in {track_rst}: {found}"
                all_folios.extend(found)

        if spec.figure_svg:
            fig_svg = REPO_ROOT / "docsrc" / "_static" / "figures" / spec.figure_svg
            assert fig_svg.is_file(), f"Missing calibrated SVG {fig_svg}"

    assert all_folios == sorted(all_folios), f"Global folio sequence not monotonic: {all_folios}"
    max_gap = max(b - a for a, b in zip(all_folios, all_folios[1:]))
    assert max_gap <= 5, f"Unexpected folio gap > 5 in codex: max_gap={max_gap}"

    # Verify CLI status command succeeds
    assert cli_main(["status"]) == 0


def test_archival_plates_and_calibrated_svgs() -> None:
    codex_root = REPO_ROOT / "docsrc" / "methods_and_theories"
    paired_plates = [
        ("ch_01_loci/sec_01_loci_of_points", "0023.g1"),
        ("ch_01_loci/sec_01_loci_of_points", "0024.g1"),
        ("ch_01_loci/sec_01_loci_of_points", "0024.g2"),
        ("ch_01_loci/sec_01_loci_of_points", "0025.g1"),
        ("ch_01_loci/sec_01_loci_of_points", "0026.g1"),
        ("ch_01_loci/sec_02_multiplication", "0038.g1"),
        ("ch_01_loci/sec_04_inversion", "0051.g1"),
        ("ch_01_loci/sec_04_inversion", "0051.g2"),
        ("ch_02_transformation/sec_01_parallel_translation", "0066.g1"),
        ("ch_02_transformation/sec_01_parallel_translation", "0067.g1"),
        ("ch_03_rotation", "0086.g1"),
        ("ch_03_rotation", "0107.g1"),
        ("appendix/sec_02_circle_systems", "0115.g1"),
    ]
    ns = {"svg": "http://www.w3.org/2000/svg"}

    res_folios = REPO_ROOT / "resources" / "methods_and_theories" / "folios"
    for rel_dir, gid in paired_plates:
        sec_dir = codex_root / rel_dir
        png_path = sec_dir / f"{gid}.png"
        res_png = res_folios / f"{gid}.png"
        svg_path = sec_dir / f"{gid}.svg"
        assert not png_path.exists(), f"Superseded diagram PNG should not be in docsrc: {png_path}"
        assert res_png.is_file(), f"Missing archival witness crop {res_png}"
        assert svg_path.is_file(), f"Missing calibrated SVG {svg_path}"

        idx_txt = (sec_dir / "index.rst").read_text(encoding="utf-8")
        assert f".. picture:: {gid}.png" not in idx_txt
        assert f".. picture:: {gid}.svg" in idx_txt
        assert ":align:" not in idx_txt
        assert ":width:" not in idx_txt

        svg_txt = svg_path.read_text(encoding="utf-8")
        assert 'class="euclid-graphic"' in svg_txt
        assert "@media (prefers-color-scheme: dark)" in svg_txt
        assert 'id="geom-tick-1"' in svg_txt
        root = ET.fromstring(svg_txt)
        ids = {el.attrib.get("id") for el in root.iter() if "id" in el.attrib}
        assert {"elements", "graphics", "highlights", "points", "labels"}.issubset(ids)

        for p_el in root.findall(".//svg:g[@id='graphics']/svg:path", ns):
            if p_el.attrib.get("data-type") in {"segment", "line"}:
                d_attr = p_el.attrib["d"]
                assert d_attr.count(" L ") == 2, f"Expected 3-vertex path in {gid}: {d_attr!r}"
