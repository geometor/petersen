:date: 26.334-071000
:author: phiarchitect
:type: log
:categories: curation
:tags: folio-pipeline, petersen, codex, release

4-Track Codex Upgrade & 117-Folio German Fischer-Benzon Pipeline (v0.2.0)
=========================================================================

.. summary::

   Upgraded ``geometor/petersen`` from a 3-track to a synchronized 4-track
   Book Codex (*English · German · Summary · Notes*) backed by all 129 BSB
   Munich scans of Dr. R. von Fischer-Benzon's authorized 1879 German edition
   (*Methoden und Theorien zur Auflösung geometrischer Constructionsaufgaben*).

Highlights
----------

- **Multimodal Edition Discovery & 100% Transcription**: Visual inspection of
  the 129 BSB Munich scans (``bsb11390623``) confirmed the authorized 1879
  German Fischer-Benzon witness. Classified all 129 scans (117 content + 12
  non-content) in ``structure_map.json``, visually transcribed all 117 content
  folios covering all 410 problems verbatim into ``<NNNN>.rst`` + ``<NNNN>.notes.rst``,
  seeded 11 graphic manifests covering 13 paired plates, and retired stale OCR dumps.
- **Deterministic Compilation & Track Purity**: Added ``src/geometor/petersen/assemble.py``
  and ``tests/test_assemble.py`` compiling ``title-de.rst`` and all 14 ``de.rst``
  sections, synchronized English/German ``.. folio::`` milestones, added 4 container
  ``summary.rst`` pages, relocated 8 modern ``/_static/figures/unit*.svg`` diagrams
  into ``summary.rst``, and injected GitHub PR provenance tables into all 14 ``notes.rst`` files.

Verification
------------

- ``publish audit-book --strict``: 0 issues, 0 advisories.
- ``publish assemble --check``: 117/129 content folios, 13 graphics, 14 units, ``audit_ok=True``.
- ``publish folio-links``: 129 tracked scans, 275/275 directives, 60/60 badges resolved.
- ``pytest`` (12/12 passed), ``ruff check`` (0 errors), ``publish build --clean`` (0 warnings).
