"""Tests for the auditable source-first folio-to-codex assembly pipeline in ``geometor.petersen``."""

from __future__ import annotations

import errno
import json
import os
import re
import shutil
from pathlib import Path

from geometor.petersen.assemble import (
    EDITION_SLUG,
    PROVENANCE_BEGIN,
    PROVENANCE_END,
    assemble_edition,
)
from geometor.petersen.units_commentary import CANONICAL_SECTIONS

REPO_ROOT = Path(__file__).resolve().parents[1]
_SCAN_PNG_RE = re.compile(r"^\d{4}\.png$")


def _stage_edition_resources(src_edition: Path, dst_edition: Path) -> None:
    """Copy ``resources/methods_and_theories/`` into ``tmp_path`` quickly without copying PDFs or 130MB scan PNGs."""
    for src in sorted(src_edition.rglob("*")):
        rel = src.relative_to(src_edition)
        if rel.parts and rel.parts[0] == "pdfs":
            continue
        dst = dst_edition / rel
        if src.is_dir():
            dst.mkdir(parents=True, exist_ok=True)
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        if _SCAN_PNG_RE.match(src.name):
            try:
                os.link(src, dst)
            except OSError as exc:
                if exc.errno == errno.EXDEV:
                    dst.write_bytes(b"")
                else:
                    raise
        else:
            shutil.copy2(src, dst)


def test_petersen_auditable_folio_pipeline_dry_run() -> None:
    """Verify all 129 scans, 117 content folios, 13 plates, 4 collections, 14 units, and 101 files pass dry-run."""
    report = assemble_edition(REPO_ROOT, write=False)
    audit = report["audit"]

    assert audit["has_structure_map"] is True
    assert audit["total_scans"] == 129
    assert audit["content_folios"] == 117
    assert audit["unmapped_scans"] == []
    assert audit["missing_rst"] == []
    assert audit["missing_notes"] == []
    assert audit["missing_crops"] == []
    assert audit["missing_svgs"] == []
    assert audit["ok"] is True
    assert report["ok"] is True
    assert report["diffs"] == []
    assert report["missing_sources"] == []
    assert report["collections_count"] == 4
    assert len(report["container_summaries"]) == 4
    assert len(report["title_folios"]) == 9
    assert len(report["units"]) == 14
    assert report["expected_files_count"] == 101


def test_source_first_resources_completeness() -> None:
    """Verify every non-folio book track and apparatus source exists cleanly under ``resources/methods_and_theories/``."""
    edition_dir = REPO_ROOT / "resources" / EDITION_SLUG

    # All 14 units have canonical en/, summaries/, and provenance-free notes/ sources
    for spec in CANONICAL_SECTIONS:
        rel = spec.rel_path
        en_src = edition_dir / "en" / f"{rel}.rst"
        sum_src = edition_dir / "summaries" / f"{rel}.rst"
        notes_src = edition_dir / "notes" / f"{rel}.rst"
        assert en_src.is_file(), f"Missing EN source: {en_src}"
        assert sum_src.is_file(), f"Missing summary source: {sum_src}"
        assert notes_src.is_file(), f"Missing notes source: {notes_src}"
        notes_txt = notes_src.read_text(encoding="utf-8")
        assert PROVENANCE_BEGIN not in notes_txt
        assert PROVENANCE_END not in notes_txt

    # All 4 container summaries exist
    for rel_sum in (
        "summaries/index.rst",
        "summaries/ch_01_loci/index.rst",
        "summaries/ch_02_transformation/index.rst",
        "summaries/appendix/index.rst",
    ):
        assert (edition_dir / rel_sum).is_file(), f"Missing container summary source: {rel_sum}"

    # Apparatus sources exist
    assert (edition_dir / "glossary.json").is_file()
    assert (edition_dir / "apparatus" / "concordance.rst").is_file()
    assert (edition_dir / "apparatus" / "people" / "index.rst").is_file()
    assert len(list((edition_dir / "apparatus" / "people").glob("*.rst"))) == 21


def test_source_first_scratch_rebuild_and_idempotence(tmp_path: Path) -> None:
    """Rebuilding ``docsrc/methods_and_theories/`` from empty matches the real repo byte-for-byte and is idempotent."""
    tmp_repo = tmp_path / "petersen"
    _stage_edition_resources(
        REPO_ROOT / "resources" / EDITION_SLUG,
        tmp_repo / "resources" / EDITION_SLUG,
    )

    # 1. Full build into a completely empty docsrc/methods_and_theories/
    built = assemble_edition(tmp_repo, write=True)
    assert built["ok"] is True
    assert built["diffs"] == []
    assert built["missing_sources"] == []
    assert built["expected_files_count"] == 101

    real_book = REPO_ROOT / "docsrc" / EDITION_SLUG
    tmp_book = tmp_repo / "docsrc" / EDITION_SLUG
    real_files = sorted(p.relative_to(real_book).as_posix() for p in real_book.rglob("*") if p.is_file())
    tmp_files = sorted(p.relative_to(tmp_book).as_posix() for p in tmp_book.rglob("*") if p.is_file())
    assert tmp_files == real_files
    assert len(tmp_files) == 101

    for rel in real_files:
        assert (tmp_book / rel).read_bytes() == (real_book / rel).read_bytes(), f"Byte mismatch in {rel}"

    # 2. Dry-run --check passes with 0 diffs
    checked = assemble_edition(tmp_repo, write=False)
    assert checked["ok"] is True
    assert checked["diffs"] == []

    # 3. Second write pass is a complete no-op (idempotent)
    second = assemble_edition(tmp_repo, write=True)
    assert second["ok"] is True
    assert second["written"] == []
    assert second["diffs"] == []

    # 4. --check detects stale content and unexpected orphan files
    (tmp_book / "intro" / "index.rst").write_text("stale\n", encoding="utf-8")
    (tmp_book / "orphan.rst").write_text("unexpected\n", encoding="utf-8")
    dirty = assemble_edition(tmp_repo, write=False)
    assert dirty["ok"] is False
    assert "intro/index.rst" in dirty["diffs"]
    assert "unexpected:orphan.rst" in dirty["diffs"]


def test_title_parity_and_provenance_colophon() -> None:
    """Verify authentic 1879 German headings, English title parity, and provenance colophons across all 14 units."""
    edition_dir = REPO_ROOT / "resources" / EDITION_SLUG
    book_dir = REPO_ROOT / "docsrc" / EDITION_SLUG
    smap = json.loads((edition_dir / "structure_map.json").read_text(encoding="utf-8"))
    units_meta = smap["units"]
    assert len(units_meta) == 14

    title_de = (book_dir / "title-de.rst").read_text(encoding="utf-8")
    assert title_de.count(":type:") == 1
    assert ":type: book_title\n" in title_de
    assert ":title: Methoden und Theorien zur Auflösung geometrischer Constructionsaufgaben\n" in title_de
    assert ":breadcrumb_title: Methoden und Theorien\n" in title_de

    for spec in CANONICAL_SECTIONS:
        rel = spec.rel_path
        meta = units_meta[rel]
        de_txt = (book_dir / rel / "de.rst").read_text(encoding="utf-8")
        en_txt = (book_dir / rel / "index.rst").read_text(encoding="utf-8")
        notes_txt = (book_dir / rel / "notes.rst").read_text(encoding="utf-8")

        assert "(Deutsch, 1879)" not in de_txt
        assert f":title: {meta['title_de']}\n" in de_txt
        assert f":breadcrumb_title: {meta['breadcrumb_de']}\n" in de_txt
        assert f"\n{meta['title_de']}\n{'=' * len(meta['title_de'])}\n" in de_txt

        assert f":title: {meta['title_en']}\n" in en_txt
        assert f":breadcrumb_title: {meta['breadcrumb_en']}\n" in en_txt
        assert f"\n{meta['title_en']}\n{'=' * len(meta['title_en'])}\n" in en_txt

        assert ".. container:: provenance-colophon" in notes_txt
        assert "Primary-Source Folio Traceability" not in notes_txt
        assert PROVENANCE_BEGIN in notes_txt
        assert PROVENANCE_END in notes_txt
