=========
changelog
=========


0.2.6 (2026-12-08)
------------------

- **fixed**: Cleaned redundant inline heading/rubric repetitions and reading-track folio references at resource roots; verified zero-diff ``publish assemble --check`` and clean Sphinx HTML.

0.2.5 (2026-12-06)
------------------

- **Publication-Grade Title & Track-Language Parity**: Optically verified all 14 opening folios plus the title page and *Inhalt* against the 1879 BSB Munich 300-DPI scans (``0007``–``0120``), restoring authentic 1879 German headings on ``de.rst`` (removing all English headings and ``(Deutsch, 1879)`` tags), aligning English ``index.rst`` titles strictly to faithful direct translations without invented ``Section N:`` / ``(Loci a–k)`` editorial glosses, and fixing ``title-de.rst`` duplicate ``:type:`` metadata and *Additions* pagination (``pp. 95–108``).
- **Provenance Colophon & Hygiene**: Upgraded ``src/geometor/petersen/assemble.py`` to emit compact ``.. container:: provenance-colophon`` blocks via ``render_provenance_colophon``, preserved clean ``docsrc/sources/`` without ``_stats.rst.inc``, and added ``test_title_parity_and_provenance_colophon`` in ``tests/test_assemble.py``.
- **Verification**: Passed ``publish assemble --check`` (``diffs=[]``), ``publish audit-book --strict`` (``0`` errors/warnings), ``publish folio-links`` (274/274 badges resolved), ``pytest`` (15 passed), ``ruff`` (``0`` issues), title-parity validation (``0`` issues), and ``publish build --clean`` (``0`` warnings).

0.2.4 (2026-12-03)
------------------

- **100% Canonical Source-First Digital Scriptorium Architecture**: Migrated all non-folio Book Codex tracks and apparatus sources into canonical sibling directories under ``resources/methods_and_theories/`` (``en/`` for all 14 English tracks, ``summaries/`` for all 4 container + 14 unit summaries, ``notes/`` for all 14 provenance-free editorial notes files, and ``apparatus/`` for ``concordance.rst`` and ``people/*.rst``, alongside ``glossary.json``, ``structure_map.json``, and untouched ``folios/``).
- **Full Deterministic Assembly & Idempotence Verification**: Upgraded ``src/geometor/petersen/assemble.py`` so ``publish assemble`` deterministically rebuilds 100% of ``docsrc/methods_and_theories/`` (all 101 files: 4 ``.. collection::`` containers, 4 container summaries, ``title-de.rst``, 14 units × 4 tracks, 13 calibrated ``.g*.svg`` plates, ``glossary.rst``, ``concordance.rst``, and 21 ``people/*.rst`` pages) with exact ``--check`` diff & orphan detection, verified by full scratch-rebuild and idempotence tests in ``tests/test_assemble.py``.

0.2.3 (2026-12-01)
------------------

- **Declarative Collection Container Assembly**: Wired all 4 Book Codex ``.. collection::`` container pages into ``structure_map.json["collections"]`` so ``publish assemble`` deterministically builds every book/chapter container and live ``docsrc/sources/_stats.rst.inc`` coverage stats from source (0 diffs under ``--check``).

0.2.2 (2026-12-01)
------------------

- **changed**: Refine Book Codex collection navigation (removing contrived manual TOCs while preserving authentic historical printed tables of contents), enrich collection cards with curated plain-text ``:excerpt:`` descriptions and representative ``:card_image:`` graphics, and wire Euclid references to canonical ``geometor/euclid`` InterSphinx records via ``publish v0.11.0``.

0.2.1 (2026-11-30)
------------------

- **changed**: Adopted ``photon-platform/publish`` ``v0.9.0``–``v0.10.0`` across all 13 geometric diagram manifests, ``src/geometor/petersen/assemble.py``, and ``units_en.py``: replaced all 13 routine diagram PNGs in ``docsrc/methods_and_theories/`` with calibrated ``.euclid-graphic`` ``.g*.svg`` vectors (preserving original archival crops untouched in ``resources/``), removed inline ``.. folio::`` body milestones for unbroken reading prose, and moved all source-folio links into ``:folios:`` frontmatter for the bottom navigation bar.

0.2.0 (2026-11-30)
------------------

- **added**: Upgraded ``docsrc/methods_and_theories/`` to a synchronized **4-track Book Codex** (*English · German · Summary · Notes*, plus ``title-de.rst``) backed by all 129 BSB Munich 1879 German Fischer-Benzon scans (117 content + 12 non-content) classified in ``resources/methods_and_theories/structure_map.json``, with page-by-page visually verified ``<NNNN>.rst`` transcriptions covering all 410 problems verbatim, ``<NNNN>.notes.rst`` philological logs, 11 graphic manifests covering 13 paired plates, and ``resources/folio_reviews.json`` (117/117 verified).
- **added**: Deterministic ``src/geometor/petersen/assemble.py`` compiler (wired to ``publish assemble``) and ``tests/test_assemble.py`` compiling ``title-de.rst`` and all 14 canonical ``de.rst`` sections, synchronizing English/German ``.. folio::`` milestones, and injecting GitHub PR provenance tables into all 14 ``notes.rst`` files.
- **added**: Universal ``summary.rst`` coverage across all 4 container nodes; relocated 8 modern ``/_static/figures/unit*.svg`` diagrams out of primary tracks into sibling ``summary.rst`` files.
- **fixed**: Removed 4 duplicate child ``.. toctree::`` blocks on ``.. collection::`` containers and corrected an erroneous blank-flyleaf ``.. folio:: 0125`` reference to ``0124``; retired stale OCR ``resources/methods_and_theories/extracted_text/`` dumps.

0.1.4 (2026-11-15)
------------------

- Rebuilt codex documentation with ``photon-platform/publish`` ``v0.4.6`` so every inline ``.euclid-graphic`` SVG carries explicit ``viewBox`` pixel dimensions, per-diagram scoped ``<style>`` rules, and Nocturnal Codex dark/light theme parity.

0.1.3 (2026-11-15)
------------------

- Ensure canonical GEOMETOR ``logo.png`` and ``favicon.ico`` brand assets are provisioned in ``docsrc/_static/`` and rendered in site headers and browser tabs.

0.1.2 (2026-11-14)
------------------

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.1 (2026-11-14)
------------------

* Standardized Book Title Page with publication metadata, reading instructions, and structured navigation.
* Added top-level Header Navigation (``Book``, ``People``, ``Bibliography``, ``Usage``) and dedicated Reader's Guide (``docsrc/usage/``).
* Enhanced ``People`` directory with featured Author and Translator biographical profiles.
* Standardized structural section headings and terminology in English across codex indices.

0.1.0 (2026-04-12)
------------------

* **3-Track Synchronized Digital Scriptorium Book Codex** (``docsrc/methods_and_theories/``):
  Compiled seven ``:layout: book`` units (*English 1879 · Summary · Notes*) optically verified against Sophus Haagensen's authorized 1879 English translation of Julius Petersen's *Methods and Theories for the Solution of Problems of Geometrical Constructions, Applied to 410 Problems* (pp. 1–102), preserving Petersen's four-stage problem schema, point loci ``a``–``k``, tangential line loci ``l``–``p``, parallel translation, replacing, axial reflection, Chapter III *Theory of Revolution*, homothety, circle inversion, Malfatti/Gergonne circle systems, and Appendix III straightedge-and-compass constructibility (including the 1879 pre-Lindemann :math:`\pi` remark on p. 101).
* **Exact Symbolic Pattern Library** (``geometor.petersen.constructions``):
  Implemented eight 100% float-free SymPy ``@proposition`` constructions over :math:`\mathbb{Q}` and :math:`\mathbb{Q}(\sqrt{3})` verified via ``Model(..., auto_intersect=False)`` and Rational Trigonometry invariants (``quadrance``, ``line_spread``, ``cross_ratio``):
  ``inscribe_square_by_homothety`` (Prob. 155), ``equilateral_on_three_parallels`` (Prob. 349), ``trapezoid_from_four_sides`` (Prob. 259), ``apollonius_two_loci`` (Locus ``f``), ``tangent_circle_by_inversion`` (Prob. 199), ``discussion_mean_proportional`` (Prob. 42), ``equal_chords_line_locus`` (Prob. 220), and ``hero_reflection_shortest_path`` (Prob. 338).
* **Theme-Adaptive Interactive SVG Renderer & Demos** (``geometor.petersen.render``, ``demos/``):
  Exported eight calibrated ``.euclid-graphic`` SVGs with interactive ``:g:`` ``data-ref`` wiring, 3-vertex midpoint ``<path>`` lines, and light/dark CSS support, paired with five Rich-formatted CLI demonstration scripts.
* **Scholarly Apparatus & Cross-Repository Concordance** (``resources/methods_and_theories/``):
  Curated structured registries for ``concordance.json``, ``persons.json``, ``citations.json``, ``glossary.json``, and ``sources_manifest.json`` cross-referenced to ``euclid``, ``elements``, ``pappus``, ``lemoine``, ``hilbert``, ``altshiller-court``, and ``etc``.
