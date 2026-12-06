:layout: book
:order: 1
:title: A. Parallel Translation — Summary
:breadcrumb_title: A. Parallel Translation — Summary
:folio: 0065
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _petersen-ch_02_transformation-sec_01_parallel_translation-summary:
.. _petersen-unit-04-parallel-translation-summary:

A. Parallel Translation — Summary
=================================

.. rubric:: Structural & Heuristic Overview — *Parallelverschiebung / Parallelforskydning* (pp. 49–59 · Problems 246–308)

.. contents:: In This Summary
   :local:
   :depth: 2
   :backlinks: none

Architectural Overview (pp. 49–59)
----------------------------------

Chapter II inaugurates **Transformation of the Figure** (*Figurens Omdannelse*): when given lengths and angles lie dispersed across a figure so no constructible sub-triangle exists immediately, we apply an invertible geometric transformation to **gather the scattered data into one auxiliary triangle**, construct that auxiliary figure, and invert the transformation.

Paradigms of Parallel Translation (pp. 49–59, Problems 246–308)
---------------------------------------------------------------

1. *Triangle Medians* (``p. 47, Problem 246``): Shifting sides/medians forms an auxiliary triangle with sides :math:`(2m_a, 2m_b, 2m_c)` (or :math:`(\frac{2}{3}m_a, \frac{2}{3}m_b, \frac{2}{3}m_c)`), turning median problems into standard triangle problems.
2. *Quadrilateral & Trapezoid Gathering* (``pp. 48–49, Problem 259``): Translating two adjacent sides of :math:`ABCD` builds the diagonal parallelogram :math:`BD_1` (area :math:`2[ABCD]`); in a trapezoid (:math:`CD \parallel AB`), translating leg :math:`BC` parallel to :math:`CD` into :math:`ED` concentrates all four given sides :math:`(a, b, c, d)` into the SSS triangle :math:`\triangle AED` of sides :math:`(a - b, c, d)`.
3. *Vector Bridge Between Two Curves* (``pp. 51–52, Problems 271–274``): Placing segment :math:`XY \parallel \vec{m}` of length :math:`|\vec{m}|` with :math:`X \in K_1, Y \in K_2` reduces to intersecting :math:`(K_1 + \vec{m}) \cap K_2`.
4. *Shrinking a Circle to a Point* (``pp. 52–53, Problems 275–278``): Subtracting the smallest radius :math:`r` reduces circle-circle and line-circle tangency problems to tangents through a **point**!

.. picture:: /_static/figures/unit04-trapezoid-translation.svg
   :class: euclid-picture

**Figure 4.1 — Petersen's Problem 259 (p. 49): Trapezoid from its Four Sides via Parallel Translation.** Translating leg :g:`/ B C /` (:math:`c = 13`) parallel to upper base :g:`/ C D /` (:math:`b = 5`) into :g:`/ E D /` gathers all four given lengths into the Euclidean three-side auxiliary triangle :g:`< A E D >` with base :math:`AE = a - b = 14`, :math:`AD = d = 15`, and :math:`ED = c = 13`. Reversing the translation along parallelogram :math:`EBCD` yields :g:`< A B C D >` on the exact integer lattice.
