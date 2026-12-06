:layout: book
:order: 1
:title: A. Geometrical Loci for Points — Summary
:breadcrumb_title: A. Geometrical Loci for Points — Summary
:folio: 0021
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _petersen-ch_01_loci-sec_01_loci_of_points-summary:
.. _petersen-unit-02-loci-of-points-summary:

A. Geometrical Loci for Points — Summary
========================================

.. rubric:: Structural & Heuristic Overview — *Geometriske Steder for Punkter (a–k)* (pp. 5–21 · Problems 1–116)

.. contents:: In This Summary
   :local:
   :depth: 2
   :backlinks: none

Architectural Overview (pp. 5–21)
---------------------------------

Chapter I, Part A builds the complete **dictionary of elementary point loci** (``a``–``k``) so that whenever a problem reduces to locating a single unknown point :math:`P` subject to two conditions :math:`\mathcal{C}_1 \wedge \mathcal{C}_2`, omitting :math:`\mathcal{C}_2` and :math:`\mathcal{C}_1` in turn produces two straight-line or circular loci :math:`\mathcal{L}_1, \mathcal{L}_2` whose intersections :math:`\mathcal{L}_1 \cap \mathcal{L}_2` solve the problem directly.

Complete Dictionary of Point Loci (``a`` – ``k``)
-------------------------------------------------

.. list-table:: Petersen's Eleven Fundamental Point Loci (pp. 7–14)
   :header-rows: 1
   :widths: 12 46 42

   * - Locus
     - Detached Condition on Point :math:`P`
     - Resulting Constructible Curve
   * - **a**
     - Given distance :math:`r` from fixed point :math:`O` (or tangent length / visual angle to a circle)
     - Circle :math:`(O, r)` (or concentric circles :math:`O, R \pm r`)
   * - **b**
     - Given distance :math:`h` from fixed straight line :math:`l` (or fixed triangle area on base :math:`AB`)
     - Pair of straight lines parallel to :math:`l` at distance :math:`\pm h`
   * - **c**
     - Equal distances :math:`PA = PB` from two fixed points
     - Perpendicular bisector of segment :math:`AB`
   * - **d**
     - Equal perpendicular distances from two fixed lines :math:`l_1, l_2`
     - Pair of orthogonal angle bisectors of :math:`(l_1, l_2)`
   * - **e**
     - Segment :math:`AB` seen under given angle :math:`v` (*Pothenot's Problem 19*)
     - Pair of symmetric circular arcs on chord :math:`AB` (single circle on diameter :math:`AB` when :math:`v = 90^\circ`)
   * - **f**
     - Given distance ratio :math:`PA : PB = m : n` (:math:`m \neq n`)
     - :term:`Circle of Apollonius <apollonius-circle>` on harmonic diameter :math:`CC_1` where :math:`(A, B; C, C_1) = -1`
   * - **g**
     - Given ratio :math:`m : n` of distances from two intersecting lines
     - Pair of lines through :math:`l_1 \cap l_2` forming :term:`harmonical rays <harmonical-rays>`
   * - **h**
     - Constant difference of squares :math:`PB^2 - PA^2 = a^2` (or equal tangent powers to two circles)
     - Straight line :math:`\perp AB` (:term:`radical axis <radical-axis>`, concurring at **radical centre** in *Problem 30*)
   * - **i**
     - Constant sum of squares :math:`PA^2 + PB^2 = a^2`
     - Circle centered at midpoint :math:`M` of :math:`AB` with :math:`r^2 = \tfrac{1}{2}a^2 - \tfrac{1}{4}AB^2`
   * - **k**
     - Constant sum or difference :math:`a` of distances from two intersecting lines
     - Four segments of a rectangle (sum) plus eight infinite prolongations (difference)

.. picture:: /_static/figures/unit02-apollonius-two-loci.svg
   :class: euclid-picture

**Figure 2.1 — Petersen's Locus** ``f`` **(Circle of Apollonius) & the Method of Two Loci.** Points :g:`C` and :g:`C1` divide :g:`[ A B ]` internally and externally in ratio :math:`m : n = 2 : 1` so :math:`(A, B; C, C_1) = -1`. The Apollonius circle :g:`( M C )` centered at midpoint :g:`M` meets parallel locus :g:`[ H0 LocusB ]` (:math:`h = 8`) in exact integer solutions :g:`P1` and :g:`P2` with :math:`P_1 A : P_1 B = 2 : 1`, while bisectors :g:`[ P1 C ]` and :g:`[ P1 C1 ]` meet orthogonally.
