:layout: book
:order: 3
:title: The Method of Similitude — Summary
:breadcrumb_title: The Method of Similitude — Summary
:folio: 0044
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _petersen-ch_01_loci-sec_03_similitude-summary:
.. _petersen-unit-06-method-of-similitude-summary:

The Method of Similitude — Summary
==================================

.. rubric:: Structural & Heuristic Overview — *Die Aehnlichkeitsmethode / Ligedannethedsmethoden* (pp. 28–33 · Problems 150–191)

.. contents:: In This Summary
   :local:
   :depth: 2
   :backlinks: none

Architectural Overview (pp. 28–33)
----------------------------------

Section 3 develops the :term:`Method of Similitude <method-of-similitude>` (*pp. 28–33*)—which corresponds algebraically to exploiting scale homogeneity by relaxing the single inhomogeneous or boundary condition until the last step:

* **Method of Similitude — Case a: Shape Then Scale** (``pp. 27–28, Problems 146–153``):
  - When angles, ratios, and **only one linear magnitude** are given (e.g., *Problem 152*: triangle from three altitudes :math:`h_a, h_b, h_c`), construct any convenient similar prototype first (using :math:`a : b : c = \frac{1}{h_a} : \frac{1}{h_b} : \frac{1}{h_c}`) and rescale by fourth-proportional similarity.
* **Method of Similitude — Case b: Positional Homothety** (``pp. 28–33, Problems 154–191``):
  - Suppress one boundary incidence (e.g., in *Problem 155*, omit :math:`F \in BC` when inscribing square :math:`DEFG` in :math:`\triangle ABC`). All prototype squares resting on :math:`AB` with upper-left vertex on :math:`AC` are homothetic from :math:`A`, so their free vertex traces a **straight ray** :math:`AF_0` whose single intersection :math:`F = AF_0 \cap BC` solves the problem over :math:`\mathbb{Q}` without solving any quadratic equation!

.. picture:: /_static/figures/unit06-homothety-inscribed-square.svg
   :class: euclid-picture

**Figure 6.1 — Petersen's Problem 155 (p. 29): Inscribing a Square in a Given Triangle by Homothety.** Suppressing the condition that the upper-right vertex lie on :g:`[ B C ]`, we erect prototype square :g:`< D0 E0 F0 C >` of side :math:`h_c = 12` resting on base :g:`[ A B ]` with upper-left vertex at :g:`C` on :g:`[ A C ]`. Taking :g:`A` as **centre of similitude**, the locus of the free vertex is ray :g:`[ A F0 ]`, which intersects :g:`[ B C ]` at :g:`F` :math:`= (119/13, 84/13)`, yielding exact inscribed square :g:`< D E F G >` of side :math:`84/13`.
