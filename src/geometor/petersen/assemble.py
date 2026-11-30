"""Auditable folio-to-codex assembly pipeline for GEOMETOR Petersen.

Compiles the 117 visually verified 1879 German Fischer-Benzon folio
transcriptions under ``resources/methods_and_theories/folios/`` into
``title-de.rst`` and all 14 canonical Book Codex ``de.rst`` sections under
``docsrc/methods_and_theories/``, synchronizes all 13 paired archival plates
(``.g*.png`` + ``.g*.svg``), synchronizes English/German folio milestones, and
injects live GitHub scholar-audit provenance tables into every section's
``notes.rst``.

Usage::

    python -m geometor.petersen.assemble --check
    python -m geometor.petersen.assemble
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_table,
        strip_superseded_png_pictures,
        sync_unit_graphics,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_table,
        strip_superseded_png_pictures,
        sync_unit_graphics,
    )

_repo_src = Path(__file__).resolve().parents[2]
if _repo_src.is_dir() and str(_repo_src) not in sys.path:
    sys.path.insert(0, str(_repo_src))

from geometor.petersen.concordance import default_repo_root  # noqa: E402
from geometor.petersen.units_commentary import CANONICAL_SECTIONS  # noqa: E402

__all__ = [
    "EDITION_SLUG",
    "assemble_edition",
    "collect_edition_folios",
    "inject_provenance_into_notes",
    "main",
]

EDITION_SLUG = "methods_and_theories"
PROVENANCE_BEGIN = ".. BEGIN_FOLIO_PROVENANCE"
PROVENANCE_END = ".. END_FOLIO_PROVENANCE"
_UNIT_BREAK_RE = re.compile(r"^\.\.\s+unit-break::\s*(\S+)\s*$")
_FN_DEF_RE = re.compile(r"^\.\.\s+\[(\*|\d+|#[^\]]*)\]")
_FOLIO_DIRECTIVE_RE = re.compile(r"(?m)^\.\.\s+folio::\s+(\d{4})\b")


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

    if first_break_idx is not None and first_break_idx > 0 and active_unit and first_break_unit == rec_unit:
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

    if len(segments) == 1 and segments[0][0] == rec_unit and len(segments[0][1]) == len(rec.body_blocks):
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


def _sync_en_folio_milestones(
    en_path: Path,
    folios: list[FolioRecord],
    *,
    write: bool = True,
) -> list[str]:
    """Ensure English ``index.rst`` carries monotonic ``.. folio::`` milestones matching ``de.rst``."""
    text = en_path.read_text(encoding="utf-8")
    existing_ordered = _FOLIO_DIRECTIVE_RE.findall(text)
    existing_set = set(existing_ordered)
    missing = [r for r in folios if r.folio_id not in existing_set]
    if not missing:
        return []

    # Insert each missing folio immediately before the next larger existing folio (or before toctree)
    # so the global folio sequence across index.rst stays strictly monotonic.
    updated = text
    for rec in missing:
        fid_int = int(rec.folio_id)
        block = f".. folio:: {rec.folio_id}"
        if rec.page:
            block += f"\n   :page: {rec.page}"
        # Find first existing .. folio:: directive with folio > fid_int
        inserted = False
        for m in _FOLIO_DIRECTIVE_RE.finditer(updated):
            if int(m.group(1)) > fid_int:
                pos = m.start()
                updated = updated[:pos] + block + "\n\n" + updated[pos:]
                inserted = True
                break
        if not inserted:
            toc_idx = updated.find("\n.. toctree::")
            if toc_idx != -1:
                updated = updated[:toc_idx].rstrip() + "\n\n" + block + "\n" + updated[toc_idx:]
            else:
                updated = updated.rstrip() + "\n\n" + block + "\n"

    if write:
        en_path.write_text(updated, encoding="utf-8")
    return [r.folio_id for r in missing]


def inject_provenance_into_notes(
    notes_path: Path,
    folios: list[FolioRecord],
    *,
    repo_root: Path,
    unit_rel_docsrc: str,
    write: bool = True,
) -> str:
    """Insert or refresh the GitHub scholar-audit provenance table in ``notes_path``."""
    table_rst = render_provenance_table(
        folios,
        repo_root=repo_root,
        gh_org="geometor",
        gh_repo="petersen",
        gh_branch="main",
        unit_rel_docsrc=unit_rel_docsrc,
    ).strip()
    block = f"{PROVENANCE_BEGIN}\n\n{table_rst}\n\n{PROVENANCE_END}\n"
    existing = notes_path.read_text(encoding="utf-8") if notes_path.is_file() else ""
    if PROVENANCE_BEGIN in existing and PROVENANCE_END in existing:
        pattern = re.compile(
            re.escape(PROVENANCE_BEGIN) + r".*?" + re.escape(PROVENANCE_END) + r"\n?",
            re.DOTALL,
        )
        updated = pattern.sub(block, existing, count=1)
    else:
        sep = "\n\n----\n\n" if existing.strip() else ""
        updated = existing.rstrip() + sep + block
    if write:
        notes_path.write_text(updated, encoding="utf-8")
    return updated


def assemble_edition(
    repo_root: Path | None = None,
    *,
    write: bool = True,
) -> dict[str, Any]:
    """Audit and compile ``title-de.rst`` and all 14 German leaves of Petersen (1879)."""
    root = (repo_root or default_repo_root()).resolve()
    edition_dir = root / "resources" / EDITION_SLUG
    book_dir = root / "docsrc" / EDITION_SLUG
    audit = audit_edition_structure(edition_dir)
    grouped = collect_edition_folios(root)

    # 1. Compile frontmatter title-de.rst (0005-0011, 0013, 0015)
    title_folios = grouped.get("title-de", [])
    if title_folios:
        heading = "Methoden und Theorien zur Auflösung geometrischer Constructionsaufgaben"
        compiled_title = assemble_unit_folios(
            title_folios,
            edition_slug="",
            heading=heading,
            canonical_id="Titel",
            order=None,
            track_type="de",
            rst_class="",
            anchor="methods-and-theories-title-de",
            skip_leading_headings=False,
        )
        head_meta, rest = compiled_title.split("\n\n", 1)
        extra = "\n".join(
            [
                ":type: book_title",
                ":book_title: Methoden und Theorien zur Auflösung geometrischer Constructionsaufgaben",
                ":book_subtitle: Angewandt auf etwa 400 Aufgaben — Dr. Jul. Petersen (Kopenhagen, 1879)",
                ":author: Julius Petersen",
                ":tracks: English: index | German: title-de",
            ]
        )
        compiled_title = head_meta + "\n" + extra + "\n\n" + rest
        if write:
            (book_dir / "title-de.rst").write_text(compiled_title, encoding="utf-8")

    # 2. Compile all 14 canonical German sections
    units_report: list[dict[str, Any]] = []
    for spec in CANONICAL_SECTIONS:
        rel_unit = spec.rel_path
        unit_dir = book_dir / rel_unit
        de_path = unit_dir / "de.rst"
        en_path = unit_dir / "index.rst"
        notes_path = unit_dir / "notes.rst"
        folios = grouped.get(rel_unit, [])
        if not folios:
            raise ValueError(f"No transcribed folios found for unit {rel_unit}")

        slug_anchor = rel_unit.replace("/", "-")
        heading = f"{spec.title} (Deutsch, 1879)"
        compiled = assemble_unit_folios(
            folios,
            edition_slug="",
            heading=heading,
            canonical_id="",
            order=spec.order,
            track_type="de",
            rst_class="",
            anchor=f"petersen-{slug_anchor}-de",
            skip_leading_headings=False,
        )
        head_meta, rest = compiled.split("\n\n", 1)
        compiled = (
            head_meta
            + "\n:tracks: English: index | German: de | Summary: summary | Notes: notes"
            + "\n\n"
            + rest
        )
        if write:
            de_path.write_text(compiled, encoding="utf-8")

        folio_ids = [r.folio_id for r in folios]
        synced_en: list[str] = []
        if write and en_path.is_file():
            en_orig = en_path.read_text(encoding="utf-8")
            en_clean = migrate_inline_folios_to_frontmatter(
                strip_superseded_png_pictures(en_orig, folios),
                explicit_folios=folio_ids,
            )
            if en_clean != en_orig:
                en_path.write_text(en_clean, encoding="utf-8")
                synced_en = folio_ids
        synced = (
            sync_unit_graphics(folios, unit_dir, invert_art_pngs=True, prune_superseded_pngs=True)
            if write
            else {"copied": [], "inverted_png": [], "pruned_png": [], "missing_png": [], "missing_svg": []}
        )
        inject_provenance_into_notes(
            notes_path,
            folios,
            repo_root=root,
            unit_rel_docsrc=f"{EDITION_SLUG}/{rel_unit}",
            write=write,
        )
        units_report.append(
            {
                "unit_id": rel_unit,
                "folios": [r.folio_id for r in folios],
                "synced_en_folios": synced_en,
                "synced_graphics": synced["copied"],
            }
        )

    return {
        "edition": EDITION_SLUG,
        "audit": audit,
        "title_folios": [r.folio_id for r in title_folios],
        "units": units_report,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for the GEOMETOR Petersen auditable folio assembler."""
    parser = argparse.ArgumentParser(
        description="GEOMETOR Petersen auditable folio-to-codex assembler"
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
    args = parser.parse_args(argv)

    report = assemble_edition(args.repo, write=not args.check)
    audit = report["audit"]
    mode = "DRY-RUN" if args.check else "ASSEMBLED"
    print(
        f"[{mode}] {report['edition']}: {audit['content_folios']}/{audit['total_scans']} content folios, "
        f"graphics={audit['total_graphics']}, units={len(report['units'])}, audit_ok={audit['ok']}"
    )
    return 0 if audit["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
