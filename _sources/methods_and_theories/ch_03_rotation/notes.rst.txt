:layout: book
:order: 4
:folio: 0086
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _petersen-ch_03_rotation-notes:
.. _petersen-unit-05-axial-reflection-and-rotation-notes:

Chapter III — The Theory of Revolution — Notes
==============================================

.. rubric:: Historical, Mathematical & Cross-Repository Commentary (pp. 70–94)

.. folio:: 0086
   :page: 70

.. contents:: In These Notes
   :local:
   :depth: 2
   :backlinks: none

Historical, Mathematical & GEOMETOR Commentary
----------------------------------------------

1. Petersen's *Theory of Revolution* as Complex Multiplication
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Petersen's **Chapter III** (*pp. 65–68 / 70–94*) is one of the earliest and cleanest elementary expositions of **planar spiral similarity**. Placing the :term:`pivot point <pivot-point>` :math:`O` at :math:`0 \in \mathbb{C}`, Petersen's revolution :math:`(O, v, f)` is multiplication by the complex constant :math:`\lambda = f e^{i v}`:

.. math::

   z_A = f e^{i v} z_a.

Look at how transparently this explains **§ 5 (Miquel's Pivot Point, p. 68)** and **Problem 349 (p. 67)**:

* Any non-translation direct similarity :math:`z \mapsto \lambda z + \mu` (:math:`\lambda \neq 1`) has a **unique fixed point** :math:`z_O = \mu / (1 - \lambda)`—Petersen's *pivot point*, constructed synthetically via the Miquel circles :math:`(PAa) \cap (PBb)`.
* In **Problem 349** (*equilateral triangle with vertices on three parallel lines* :math:`L_1, L_2, L_3`), multiplication around :math:`P \in L_1` by :math:`e^{i\pi/3} = \frac{1 + i\sqrt{3}}{2}` (:math:`v = 60^\circ, f = 1`) maps :math:`Q \in L_2` to :math:`R \in e^{i\pi/3}(L_2) \cap L_3`, solving the problem in a single line-line intersection!

2. Exact ``geometor.model`` Realization: ``equilateral_on_three_parallels``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In :func:`~geometor.petersen.constructions.equilateral_on_three_parallels` (*Problem 349, p. 67*): On :math:`y_1 = 0, y_2 = 1, y_3 = 3` with pivot :math:`P = (0, 0)`, rotating :math:`L_2` by :math:`+60^\circ` via *Euclid I.1* circles produces :math:`L'_2: \sqrt{3}\,x - y + 2 = 0`, meeting :math:`L_3` at :math:`R = (\frac{\sqrt{3}}{3}, 3)` and rotating back to :math:`Q = (\frac{5\sqrt{3}}{3}, 1)` in :math:`\mathbb{Q}(\sqrt{3})`. All three side quadrances equal :math:`\frac{28}{3}`, and all interior spreads equal :math:`\frac{3}{4}` (:math:`\sin^2 60^\circ`).

Cross-Repository Concordance Links
----------------------------------

*(See the full* :ref:`Petersen Master Concordance <concordance>` *for complete tables, and* :doc:`/demos/index` *for executable SymPy demonstrations.)*

* **Chapter III, The Theory of Revolution §§ 1–5 (pp. 65–68)** (*Problems 349, 350, 352, 357*) (:ref:`concordance-theory-of-revolution-spiral`): Introduces planar spiral similarity (pivot point O, angle of revolution v, ratio of revolution f = OA/Oa), solves placing an equilateral triangle on three parallel lines or concentric circles via v = 60°, f = 1 (Problems 349–350), and constructs the Miquel pivot point of two similar figures (§ 5, p. 68).
  - :external+altshiller_court:doc:`geometor/altshiller-court — Chapter I (Rotation & Similitude Transformations) <college_geometry/ch01-geometric-constructions/index>`: Adapts Petersen's 60° and 90° rotation constructions (Problems 349–350) into standard synthetic exercises.

----

.. BEGIN_FOLIO_PROVENANCE

Folio Audit Trail & Scholarly Provenance
----------------------------------------

Every paragraph and figure in this section is compiled directly from visually vetted per-folio transcriptions. Scholars can inspect the original 300-DPI scan, diplomatic transcription, and philological decision log for each folio below, or propose refinements directly via a GitHub Pull Request:

.. list-table:: Primary-Source Folio Traceability
   :header-rows: 1
   :widths: 14 14 14 58

   * - Folio
     - Printed Page
     - Signature
     - Source Witness & Decision Log (GitHub)
   * - ``0086``
     - 70
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0086.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0086.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0086.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0086.json>`_
   * - ``0087``
     - 71
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0087.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0087.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0087.notes.rst>`_
   * - ``0088``
     - 72
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0088.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0088.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0088.notes.rst>`_
   * - ``0089``
     - 73
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0089.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0089.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0089.notes.rst>`_
   * - ``0090``
     - 74
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0090.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0090.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0090.notes.rst>`_
   * - ``0091``
     - 75
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0091.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0091.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0091.notes.rst>`_
   * - ``0092``
     - 76
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0092.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0092.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0092.notes.rst>`_
   * - ``0093``
     - 77
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0093.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0093.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0093.notes.rst>`_
   * - ``0094``
     - 78
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0094.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0094.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0094.notes.rst>`_
   * - ``0095``
     - 79
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0095.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0095.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0095.notes.rst>`_
   * - ``0096``
     - 80
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0096.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0096.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0096.notes.rst>`_
   * - ``0097``
     - 81
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0097.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0097.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0097.notes.rst>`_
   * - ``0098``
     - 82
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0098.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0098.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0098.notes.rst>`_
   * - ``0099``
     - 83
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0099.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0099.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0099.notes.rst>`_
   * - ``0100``
     - 84
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0100.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0100.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0100.notes.rst>`_
   * - ``0101``
     - 85
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0101.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0101.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0101.notes.rst>`_
   * - ``0102``
     - 86
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0102.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0102.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0102.notes.rst>`_
   * - ``0103``
     - 87
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0103.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0103.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0103.notes.rst>`_
   * - ``0104``
     - 88
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0104.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0104.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0104.notes.rst>`_
   * - ``0105``
     - 89
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0105.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0105.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0105.notes.rst>`_
   * - ``0106``
     - 90
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0106.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0106.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0106.notes.rst>`_
   * - ``0107``
     - 91
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0107.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0107.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0107.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0107.json>`_
   * - ``0108``
     - 92
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0108.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0108.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0108.notes.rst>`_
   * - ``0109``
     - 93
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0109.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0109.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0109.notes.rst>`_
   * - ``0110``
     - 94
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/petersen/main/resources/methods_and_theories/folios/0110.png>`_ · `Transcription (.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0110.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/petersen/blob/main/resources/methods_and_theories/folios/0110.notes.rst>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `methods_and_theories/ch_03_rotation <https://github.com/geometor/petersen/blob/main/docsrc/methods_and_theories/ch_03_rotation>`_.

.. END_FOLIO_PROVENANCE
