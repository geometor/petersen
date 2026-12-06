"""Auditable source-first folio-to-codex assembly pipeline for GEOMETOR Petersen.

Deterministically compiles 100% of ``docsrc/methods_and_theories/`` directly from
canonical sources under ``resources/methods_and_theories/``:

* ``structure_map.json["collections"]`` -> all 4 ``.. collection::`` container ``index.rst`` pages
* ``folios/`` (129 scans, 117 visually verified 1879 German Fischer-Benzon transcriptions,
  11 graphic manifests, 13 calibrated ``.g*.svg`` plates) -> ``title-de.rst``, all 14 ``de.rst``
  tracks, all 13 co-located vector graphics, and compact GitHub archival provenance colophons
* ``en/`` -> all 14 English ``index.rst`` tracks (with synchronized ``:folios:`` frontmatter)
* ``summaries/`` -> all 18 ``summary.rst`` tracks (4 containers + 14 leaf units)
* ``notes/`` -> all 14 editorial ``notes.rst`` tracks combined with freshly rendered provenance colophons
* ``glossary.json`` + ``apparatus/`` -> ``glossary.rst``, ``concordance.rst``, and ``people/*.rst``

Usage::

    publish assemble --repo /home/phi/PROJECTS/geometor/petersen --check
    publish assemble --repo /home/phi/PROJECTS/geometor/petersen
    python -m geometor.petersen.assemble --check
    python -m geometor.petersen.assemble
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        assemble_unit_folios,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_colophon,
        strip_superseded_png_pictures,
        sync_unit_graphics,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        assemble_unit_folios,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_colophon,
        strip_superseded_png_pictures,
        sync_unit_graphics,
    )

_repo_src = Path(__file__).resolve().parents[2]
if _repo_src.is_dir() and str(_repo_src) not in sys.path:
    sys.path.insert(0, str(_repo_src))

from geometor.petersen.concordance import apparatus_slug, default_repo_root  # noqa: E402
from geometor.petersen.units_commentary import CANONICAL_SECTIONS  # noqa: E402

__all__ = [
    "EDITION_SLUG",
    "assemble_edition",
    "collect_edition_folios",
    "compose_notes_rst",
    "inject_provenance_into_notes",
    "main",
    "render_glossary_rst",
]

EDITION_SLUG = "methods_and_theories"
PROVENANCE_BEGIN = ".. BEGIN_FOLIO_PROVENANCE"
PROVENANCE_END = ".. END_FOLIO_PROVENANCE"
_UNIT_BREAK_RE = re.compile(r"^\.\.\s+unit-break::\s*(\S+)\s*$")
_FN_DEF_RE = re.compile(r"^\.\.\s+\[(\*|\d+|#[^\]]*)\]")


def _normalize_unit_id(raw: str) -> str:
    """Strip any leading ``methods_and_theories/`` prefix to canonical relative unit ID."""
    cleaned = raw.strip().strip("/")
    prefix = f"{EDITION_SLUG}/"
    return cleaned[len(prefix) :] if cleaned.startswith(prefix) else cleaned


def _split_folio_sequential(
    rec: FolioRecord,
    active_unit: str,
) -> tuple[list[tuple[str, FolioRecord]], str]:
    """Split a multi-unit folio on ``.. unit-break::`` markers, preserving carryover."""
    rec_unit = _normalize_unit_id(rec.unit) if rec.unit else ""
    first_break_idx: int | None = None
    first_break_unit = ""
    for idx, blk in enumerate(rec.body_blocks):
        m = _UNIT_BREAK_RE.match(blk.strip())
        if m:
            first_break_idx = idx
            first_break_unit = _normalize_unit_id(m.group(1))
            break

    if (
        first_break_idx is not None
        and first_break_idx > 0
        and active_unit
        and first_break_unit == rec_unit
    ):
        current_unit = active_unit
    else:
        current_unit = rec_unit or active_unit

    segments: list[tuple[str, list[str]]] = []
    buf: list[str] = []
    for blk in rec.body_blocks:
        m = _UNIT_BREAK_RE.match(blk.strip())
        if m:
            if buf and current_unit:
                segments.append((current_unit, buf))
            current_unit = _normalize_unit_id(m.group(1))
            buf = []
        else:
            buf.append(blk)
    if buf and current_unit:
        segments.append((current_unit, buf))

    if not segments:
        return [], current_unit or active_unit

    if (
        len(segments) == 1
        and segments[0][0] == rec_unit
        and len(segments[0][1]) == len(rec.body_blocks)
    ):
        return [(segments[0][0], rec)], segments[0][0]

    out: list[tuple[str, FolioRecord]] = []
    for seg_unit, seg_blocks in segments:
        seg_text = "\n\n".join(seg_blocks)
        seg_graphics = [
            g
            for g in rec.graphics
            if g.file in seg_text or (g.svg_file and g.svg_file in seg_text)
        ]
        seg_footnotes: list[str] = []
        for fn in rec.footnote_blocks:
            m_fn = _FN_DEF_RE.match(fn.strip())
            if m_fn and f"[{m_fn.group(1)}]_" in seg_text:
                seg_footnotes.append(fn)
        seg_rec = FolioRecord(
            folio_id=rec.folio_id,
            rst_path=rec.rst_path,
            png_path=rec.png_path,
            notes_path=rec.notes_path,
            json_path=rec.json_path,
            page=rec.page,
            book=rec.book,
            section=rec.section,
            title=rec.title,
            language=rec.language,
            status=rec.status,
            unit=seg_unit,
            kind=rec.kind,
            signature=rec.signature,
            frontmatter=rec.frontmatter,
            body_blocks=seg_blocks,
            footnote_blocks=seg_footnotes,
            graphics=seg_graphics,
        )
        out.append((seg_unit, seg_rec))

    return out, out[-1][0]


def collect_edition_folios(repo_root: Path) -> dict[str, list[FolioRecord]]:
    """Load all transcribed content folios and group them by canonical relative unit ID."""
    edition_dir = repo_root / "resources" / EDITION_SLUG
    smap = load_structure_map(edition_dir)
    mapped = smap.get("folios", {}) if isinstance(smap, dict) else {}
    fdir = edition_dir / "folios"

    grouped: dict[str, list[FolioRecord]] = {}
    active_unit = ""
    for rst_path in sorted(fdir.glob("[0-9][0-9][0-9][0-9].rst")):
        if rst_path.name.endswith(".notes.rst"):
            continue
        fid = rst_path.stem
        rec = parse_folio_rst(rst_path, structure_entry=mapped.get(fid))
        if rec.kind in ("archive_boilerplate", "blank", "bound_with"):
            continue
        segs, active_unit = _split_folio_sequential(rec, active_unit)
        for seg_unit, seg_rec in segs:
            grouped.setdefault(seg_unit, []).append(seg_rec)
    return grouped


def compose_notes_rst(
    notes_prose: str,
    folios: list[FolioRecord],
    *,
    repo_root: Path,
    unit_rel_docsrc: str,
) -> str:
    """Combine editorial notes prose with a freshly rendered GitHub archival provenance colophon."""
    colophon_rst = render_provenance_colophon(
        folios,
        repo_root=repo_root,
        gh_org="geometor",
        gh_repo="petersen",
        gh_branch="main",
        unit_rel_docsrc=unit_rel_docsrc,
    ).strip()
    block = f"{PROVENANCE_BEGIN}\n\n{colophon_rst}\n\n{PROVENANCE_END}\n"
    if PROVENANCE_BEGIN in notes_prose and PROVENANCE_END in notes_prose:
        pattern = re.compile(
            re.escape(PROVENANCE_BEGIN) + r".*?" + re.escape(PROVENANCE_END) + r"\n?",
            re.DOTALL,
        )
        return pattern.sub(block, notes_prose, count=1)
    sep = "\n\n----\n\n" if notes_prose.strip() else ""
    return notes_prose.rstrip() + sep + block


def inject_provenance_into_notes(
    notes_path: Path,
    folios: list[FolioRecord],
    *,
    repo_root: Path,
    unit_rel_docsrc: str,
    write: bool = True,
) -> str:
    """Insert or refresh the GitHub scholar-audit provenance table in ``notes_path``."""
    existing = notes_path.read_text(encoding="utf-8") if notes_path.is_file() else ""
    updated = compose_notes_rst(
        existing,
        folios,
        repo_root=repo_root,
        unit_rel_docsrc=unit_rel_docsrc,
    )
    if write:
        notes_path.parent.mkdir(parents=True, exist_ok=True)
        notes_path.write_text(updated, encoding="utf-8")
    return updated


def render_glossary_rst(glossary_json_path: Path) -> str:
    """Deterministically compile ``docsrc/methods_and_theories/glossary.rst`` from ``glossary.json``."""
    glossary = json.loads(glossary_json_path.read_text(encoding="utf-8"))
    blocks: list[str] = []
    for key in sorted(glossary, key=lambda k: glossary[k]["term"].lower()):
        entry = glossary[key]
        slug = apparatus_slug(key)
        danish = entry.get("danish", "")
        danish_tag = f" (*Dansk:* *{danish}*)" if danish else ""
        blocks.append(
            f".. _term-{slug}:\n\n"
            f"**{entry['term']}**{danish_tag}\n"
            f"   {entry['definition']}"
        )
    body = "\n\n".join(blocks)
    return (
        ":navigation: footer\n"
        ":nav_title: Glossary\n"
        "\n"
        ".. _glossary:\n"
        "\n"
        "Glossary\n"
        "========\n"
        "\n"
        ".. rubric:: Technical Glossary of Constructive Geometry (*English · Dansk · Classical*)\n"
        "\n"
        f"{body}\n"
    )


def _sync_text_file(
    target: Path,
    rendered: str,
    *,
    book_dir: Path,
    write: bool,
    written: list[str],
    diffs: list[str],
) -> bool:
    """Compare ``rendered`` against ``target``, writing when ``write=True`` or recording a diff."""
    rel = target.relative_to(book_dir).as_posix()
    existing = target.read_text(encoding="utf-8") if target.is_file() else None
    changed = existing != rendered
    if changed:
        if write:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(rendered, encoding="utf-8")
            written.append(rel)
        else:
            diffs.append(rel)
    return changed


def _check_unit_graphics(
    folios: list[FolioRecord],
    unit_dir: Path,
    book_dir: Path,
) -> list[str]:
    """Return relative paths of missing, stale, or superseded graphics in ``unit_dir``."""
    graphic_diffs: list[str] = []
    for rec in folios:
        if not rec.json_path:
            continue
        src_dir = rec.json_path.parent
        for gfx in rec.graphics:
            src_svg = src_dir / gfx.svg_file
            if gfx.svg_file and src_svg.is_file():
                dst_svg = unit_dir / gfx.svg_file
                if not dst_svg.is_file() or dst_svg.read_bytes() != src_svg.read_bytes():
                    graphic_diffs.append(dst_svg.relative_to(book_dir).as_posix())
            dst_png = unit_dir / gfx.file
            if gfx.publish_png:
                src_png = src_dir / gfx.file
                if src_png.is_file() and not dst_png.is_file():
                    graphic_diffs.append(dst_png.relative_to(book_dir).as_posix())
            elif dst_png.is_file():
                graphic_diffs.append(dst_png.relative_to(book_dir).as_posix())
    return graphic_diffs


def _expected_unit_graphic_paths(
    folios: list[FolioRecord],
    rel_unit: str,
) -> set[str]:
    """Return all expected relative graphic paths under ``book_dir`` for a unit."""
    expected: set[str] = set()
    for rec in folios:
        if not rec.json_path:
            continue
        src_dir = rec.json_path.parent
        for gfx in rec.graphics:
            if gfx.svg_file and (src_dir / gfx.svg_file).is_file():
                expected.add(f"{rel_unit}/{gfx.svg_file}")
            if gfx.publish_png and (src_dir / gfx.file).is_file():
                expected.add(f"{rel_unit}/{gfx.file}")
    return expected


def assemble_edition(
    repo_root: Path | None = None,
    *,
    write: bool = True,
    notes_only: bool = False,
) -> dict[str, Any]:
    """Audit and deterministically compile 100% of ``docsrc/methods_and_theories/`` from source."""
    root = (repo_root or default_repo_root()).resolve()
    edition_dir = root / "resources" / EDITION_SLUG
    book_dir = root / "docsrc" / EDITION_SLUG
    audit = audit_edition_structure(edition_dir)
    smap = load_structure_map(edition_dir)
    grouped = collect_edition_folios(root)

    written: list[str] = []
    diffs: list[str] = []
    missing_sources: list[str] = []
    expected_paths: set[str] = set()

    # 1. Compile declarative `.. collection::` containers + container summaries
    collections_res: list[dict[str, Any]] = []
    container_summaries: list[str] = []
    if not notes_only:
        collections_res = assemble_collection_containers(edition_dir, book_dir, write=write)
        for entry in collections_res:
            rel_path = str(entry["path"])
            expected_paths.add(rel_path)
            if entry.get("written"):
                written.append(rel_path)
            elif not write and entry.get("changed"):
                diffs.append(rel_path)

        for spec in smap.get("collections") or []:
            cpath = str(spec.get("path") or "").strip().strip("/")
            if cpath in ("", ".", "index"):
                src_sum = edition_dir / "summaries" / "index.rst"
                dst_sum = book_dir / "summary.rst"
            else:
                src_sum = edition_dir / "summaries" / cpath / "index.rst"
                dst_sum = book_dir / cpath / "summary.rst"
            if src_sum.is_file():
                rel_sum = dst_sum.relative_to(book_dir).as_posix()
                expected_paths.add(rel_sum)
                rendered_sum = src_sum.read_text(encoding="utf-8").rstrip() + "\n"
                _sync_text_file(
                    dst_sum,
                    rendered_sum,
                    book_dir=book_dir,
                    write=write,
                    written=written,
                    diffs=diffs,
                )
                container_summaries.append(rel_sum)
            else:
                missing_sources.append(src_sum.relative_to(root).as_posix())

    # 2. Compile frontmatter title-de.rst (0005-0011, 0013, 0015)
    title_folios = grouped.get("title-de", [])
    if title_folios and not notes_only:
        heading = "Methoden und Theorien zur Auflösung geometrischer Constructionsaufgaben"
        compiled_title = assemble_unit_folios(
            title_folios,
            edition_slug="",
            heading=heading,
            canonical_id="Titel",
            order=None,
            track_type="book_title",
            rst_class="",
            anchor="methods-and-theories-title-de",
            skip_leading_headings=False,
        )
        head_meta, rest = compiled_title.split("\n\n", 1)
        extra = "\n".join(
            [
                f":title: {heading}",
                ":breadcrumb_title: Methoden und Theorien",
                f":book_title: {heading}",
                ":book_subtitle: Angewandt auf etwa 400 Aufgaben — Dr. Jul. Petersen (Kopenhagen, 1879)",
                ":author: Julius Petersen",
                ":tracks: English: index | German: title-de",
            ]
        )
        compiled_title = head_meta + "\n" + extra + "\n\n" + rest
        expected_paths.add("title-de.rst")
        _sync_text_file(
            book_dir / "title-de.rst",
            compiled_title,
            book_dir=book_dir,
            write=write,
            written=written,
            diffs=diffs,
        )

    # 3. Compile all 14 canonical units (de.rst, index.rst, summary.rst, notes.rst, graphics)
    unit_titles_map = smap.get("units") or {}
    units_report: list[dict[str, Any]] = []
    for spec in CANONICAL_SECTIONS:
        rel_unit = spec.rel_path
        unit_dir = book_dir / rel_unit
        de_path = unit_dir / "de.rst"
        en_path = unit_dir / "index.rst"
        sum_path = unit_dir / "summary.rst"
        notes_path = unit_dir / "notes.rst"
        folios = grouped.get(rel_unit, [])
        if not folios:
            raise ValueError(f"No transcribed folios found for unit {rel_unit}")
        folio_ids = [r.folio_id for r in folios]
        unit_meta = unit_titles_map.get(rel_unit) or {}

        synced_en: list[str] = []
        synced_graphics: list[str] = []

        if not notes_only:
            # 3a. German primary witness track from folios/
            slug_anchor = rel_unit.replace("/", "-")
            heading = str(unit_meta.get("title_de") or spec.de_title).strip()
            if not heading:
                raise ValueError(f"Missing authentic German title for unit {rel_unit}")
            breadcrumb_de = str(
                unit_meta.get("breadcrumb_de") or spec.de_breadcrumb or heading
            ).strip()
            compiled_de = assemble_unit_folios(
                folios,
                edition_slug="",
                heading=heading,
                canonical_id="",
                order=spec.order,
                track_type="de",
                rst_class="",
                anchor=f"petersen-{slug_anchor}-de",
                skip_leading_headings=True,
            )
            head_meta, rest = compiled_de.split("\n\n", 1)
            de_extra = "\n".join(
                [
                    f":title: {heading}",
                    f":breadcrumb_title: {breadcrumb_de}",
                    ":tracks: English: index | German: de | Summary: summary | Notes: notes",
                ]
            )
            compiled_de = head_meta + "\n" + de_extra + "\n\n" + rest
            expected_paths.add(f"{rel_unit}/de.rst")
            _sync_text_file(
                de_path,
                compiled_de,
                book_dir=book_dir,
                write=write,
                written=written,
                diffs=diffs,
            )

            # 3b. English track from resources/methods_and_theories/en/
            src_en = edition_dir / "en" / f"{rel_unit}.rst"
            if src_en.is_file():
                raw_en = src_en.read_text(encoding="utf-8")
                compiled_en = migrate_inline_folios_to_frontmatter(
                    strip_superseded_png_pictures(raw_en, folios),
                    explicit_folios=folio_ids,
                )
                expected_paths.add(f"{rel_unit}/index.rst")
                en_changed = _sync_text_file(
                    en_path,
                    compiled_en,
                    book_dir=book_dir,
                    write=write,
                    written=written,
                    diffs=diffs,
                )
                if write and en_changed:
                    synced_en = folio_ids
            else:
                missing_sources.append(src_en.relative_to(root).as_posix())

            # 3c. Unit summary track from resources/methods_and_theories/summaries/
            src_sum = edition_dir / "summaries" / f"{rel_unit}.rst"
            if src_sum.is_file():
                compiled_sum = src_sum.read_text(encoding="utf-8").rstrip() + "\n"
                expected_paths.add(f"{rel_unit}/summary.rst")
                _sync_text_file(
                    sum_path,
                    compiled_sum,
                    book_dir=book_dir,
                    write=write,
                    written=written,
                    diffs=diffs,
                )
            else:
                missing_sources.append(src_sum.relative_to(root).as_posix())

            # 3d. Calibrated unit graphics from folios/
            expected_paths.update(_expected_unit_graphic_paths(folios, rel_unit))
            if write:
                pre_diffs = _check_unit_graphics(folios, unit_dir, book_dir)
                synced = sync_unit_graphics(
                    folios,
                    unit_dir,
                    invert_art_pngs=True,
                    prune_superseded_pngs=True,
                )
                synced_graphics = synced["copied"]
                written.extend(pre_diffs)
            else:
                diffs.extend(_check_unit_graphics(folios, unit_dir, book_dir))

        # 3e. Unit notes track from resources/methods_and_theories/notes/ + live provenance table
        src_notes = edition_dir / "notes" / f"{rel_unit}.rst"
        if src_notes.is_file():
            notes_prose = src_notes.read_text(encoding="utf-8")
            compiled_notes = compose_notes_rst(
                notes_prose,
                folios,
                repo_root=root,
                unit_rel_docsrc=f"{EDITION_SLUG}/{rel_unit}",
            )
            expected_paths.add(f"{rel_unit}/notes.rst")
            _sync_text_file(
                notes_path,
                compiled_notes,
                book_dir=book_dir,
                write=write,
                written=written,
                diffs=diffs,
            )
        else:
            missing_sources.append(src_notes.relative_to(root).as_posix())

        units_report.append(
            {
                "unit_id": rel_unit,
                "folios": folio_ids,
                "synced_en_folios": synced_en,
                "synced_graphics": synced_graphics,
            }
        )

    # 4. Compile apparatus pages inside docsrc/methods_and_theories/
    apparatus_files: list[str] = []
    if not notes_only:
        glossary_json = edition_dir / "glossary.json"
        if glossary_json.is_file():
            expected_paths.add("glossary.rst")
            _sync_text_file(
                book_dir / "glossary.rst",
                render_glossary_rst(glossary_json),
                book_dir=book_dir,
                write=write,
                written=written,
                diffs=diffs,
            )
            apparatus_files.append("glossary.rst")
        else:
            missing_sources.append(glossary_json.relative_to(root).as_posix())

        apparatus_dir = edition_dir / "apparatus"
        if apparatus_dir.is_dir():
            for src_app in sorted(apparatus_dir.rglob("*.rst")):
                rel_app = src_app.relative_to(apparatus_dir).as_posix()
                expected_paths.add(rel_app)
                rendered_app = src_app.read_text(encoding="utf-8").rstrip() + "\n"
                _sync_text_file(
                    book_dir / rel_app,
                    rendered_app,
                    book_dir=book_dir,
                    write=write,
                    written=written,
                    diffs=diffs,
                )
                apparatus_files.append(rel_app)
        else:
            missing_sources.append(apparatus_dir.relative_to(root).as_posix())

        # 5. Flag any unmanaged/orphan files under docsrc/methods_and_theories/ during --check
        if not write and book_dir.is_dir():
            for disk_file in sorted(book_dir.rglob("*")):
                if not disk_file.is_file():
                    continue
                rel_disk = disk_file.relative_to(book_dir).as_posix()
                if any(part.startswith(".") for part in Path(rel_disk).parts):
                    continue
                if rel_disk not in expected_paths:
                    diffs.append(f"unexpected:{rel_disk}")

    diffs_sorted = sorted(set(diffs))
    written_sorted = sorted(set(written))
    missing_sorted = sorted(set(missing_sources))
    ok = bool(audit["ok"]) and not diffs_sorted and not missing_sorted

    return {
        "ok": ok,
        "edition": EDITION_SLUG,
        "audit": audit,
        "collections": collections_res,
        "collections_count": len(collections_res),
        "container_summaries": container_summaries,
        "title_folios": [r.folio_id for r in title_folios],
        "units": units_report,
        "apparatus_files": sorted(apparatus_files),
        "expected_files_count": len(expected_paths),
        "written": written_sorted,
        "diffs": diffs_sorted,
        "missing_sources": missing_sorted,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for the GEOMETOR Petersen auditable folio assembler."""
    parser = argparse.ArgumentParser(
        description="GEOMETOR Petersen auditable source-first folio-to-codex assembler"
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=default_repo_root(),
        help="Path to petersen repository root",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dry-run audit and assembly without writing files",
    )
    parser.add_argument(
        "--notes-only",
        action="store_true",
        help="Refresh unit notes.rst files and provenance tables only",
    )
    args = parser.parse_args(argv)

    report = assemble_edition(args.repo, write=not args.check, notes_only=args.notes_only)
    audit = report["audit"]
    mode = "DRY-RUN" if args.check else "ASSEMBLED"
    print(
        f"[{mode}] {report['edition']}: {audit['content_folios']}/{audit['total_scans']} content folios, "
        f"graphics={audit['total_graphics']}, collections={report['collections_count']}, "
        f"units={len(report['units'])}, files={report['expected_files_count']}, "
        f"diffs={len(report['diffs'])}, audit_ok={audit['ok']}"
    )
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
