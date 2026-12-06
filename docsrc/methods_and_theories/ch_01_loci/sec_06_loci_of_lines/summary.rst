:layout: book
:order: 6
:title: B. Geometrical Loci for Lines — Summary
:breadcrumb_title: B. Geometrical Loci for Lines — Summary
:folio: 0058
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _petersen-ch_01_loci-sec_06_loci_of_lines-summary:
.. _petersen-unit-03-loci-of-lines-summary:

B. Geometrical Loci for Lines — Summary
=======================================

.. rubric:: Structural & Heuristic Overview — *Geometriske Steder for Linier (l–p)* (pp. 42–48 · Problems 220–245)

.. contents:: In This Summary
   :local:
   :depth: 2
   :backlinks: none

Architectural Overview (pp. 42–48)
----------------------------------

Chapter I, Part B dualizes the Method of Two Loci from **unknown points** to **unknown straight lines**. Omitting one condition on a sought line produces a one-parameter family of lines (:term:`locus of lines <locus-of-lines>`) that envelopes a constructible circle or passes through a fixed point (finite or at infinity). Intersecting two such line-loci reduces every two-condition secant or chord problem to drawing:

1. The straight line joining two points (*two point-pencils*);
2. The tangents from a point to a circle (*one point-pencil + one circular envelope*, *Problem 16 / 220*); or
3. The four common tangents to two circles (*two circular envelopes*, *Problem 137 / 221 / 275*).

Complete Dictionary of Line Loci (``l`` – ``p``)
------------------------------------------------

.. list-table:: Petersen's Five Fundamental Line Loci (pp. 40–41)
   :header-rows: 1
   :widths: 12 46 42

   * - Locus
     - Detached Condition on Straight Line :math:`L`
     - Resulting Envelope / Pencil Vertex
   * - **l**
     - Cuts off chords of given length :math:`2c` from given circle :math:`(O, R)`
     - Concentric envelope circle :math:`(O, \sqrt{R^2 - c^2})` (*Problem 220*)
   * - **m**
     - Distances from two fixed points :math:`A, B` have given ratio :math:`m : n`
     - Two fixed points dividing :math:`AB` internally and externally in ratio :math:`m : n`
   * - **n**
     - Algebraic distances from :math:`A, B` have given sum :math:`s` (or given difference :math:`d`)
     - Circle centered at midpoint of :math:`AB` with radius :math:`s/2` (or two parallel directions at :math:`\infty`)
   * - **o**
     - Divides inscribed angles on arc :math:`AB` in a fixed ratio/difference (e.g. bisectors)
     - Fixed point on the opposite circular arc :math:`AB` (*Problems 232, 236*)
   * - **p**
     - Common chords of all circles through :math:`A, B` meeting a fixed circle :math:`\Gamma`
     - Fixed radical-centre point :math:`O \in AB` (*Problem 238*, PPC Apollonius case)

.. picture:: /_static/figures/unit03-equal-chords-envelope.svg
   :class: euclid-picture

**Figure 3.1 — Petersen's Locus** ``l`` **& Problem 220 (pp. 40, 42).** Every line intercepting a chord of given length :math:`L = 16` from outer circle :g:`( O A )` (:math:`R = 17`) lies at constant distance :math:`r = \sqrt{17^2 - 8^2} = 15` from :g:`O` and therefore touches the concentric envelope circle :g:`( O E0 )`. Drawing tangents :g:`[ P T1 ]` and :g:`[ P T2 ]` from :g:`P` (:math:`(25, 0)`) solves the secant problem directly, intercepting exact chord :g:`/ X1 Y1 /`.
