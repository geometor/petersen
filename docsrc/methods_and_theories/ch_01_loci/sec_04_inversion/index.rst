:layout: book
:order: 4
:title: Inverse Figures
:breadcrumb_title: Inverse Figures
:folio: 0050
:folios: 0050, 0051, 0052, 0053, 0054, 0055
:tracks: English: index | German: de | Summary: summary | Notes: notes
:excerpt: Introduces conformal circle inversion mapping circles through the pole to straight lines, solving tangency problems such as constructing a circle tangent to three concurrent circles (Problems 192–201).
:card_image: _static/figures/unit07-inversion-tangent-circle.svg
:media_style: vector

.. _petersen-ch_01_loci-sec_04_inversion:
.. _petersen-ch_01_loci-sec_04_inversion-en:

Inverse Figures
===============

.. rubric:: Julius Petersen — *Methods and Theories* (Authorized Translation by Sophus Haagensen, 1879 · pp. 34–38)

.. contents:: In This Section
   :local:
   :depth: 2
   :backlinks: none

Inverse Figures (pp. 34–38, Problems 192–201)
---------------------------------------------

*[pp. 33–36]* Let a fixed point :math:`P` (*the centre of inversion*) and a constant positive product :math:`I` (*the power of inversion*) be chosen. If on every ray through :math:`P` we associate to each point :math:`A \neq P` the point :math:`A_1` satisfying

.. math::

   PA \times PA_1 = I,

then as :math:`A` traces a curve :math:`k`, :math:`A_1` traces its :term:`inverse curve <inverse-figures>` :math:`k_1`. Petersen establishes four foundational theorems (*pp. 33–36*):

1. **Circle Through the Centre** (*p. 34*): *The inverse curve of a circle passing through the centre of inversion is a straight line* perpendicular to the diameter through :math:`P` (and conversely, the inverse of any straight line not passing through :math:`P` is a circle through :math:`P`).

   .. picture:: 0051.g1.svg
      :alt: Calibrated interactive SVG diagram of Petersen Section 4 inverse of a straight line through P
      :class: euclid-picture

2. **Circle Not Through the Centre** (*p. 34*): *The inverse curve of a circle not passing through* :math:`P` *is another circle, and* :math:`P` *is a centre of similitude of both circles.* In particular, if :math:`I` equals the tangent power of :math:`P` with respect to the given circle, that circle is its **own** inverse!

   .. picture:: 0051.g2.svg
      :alt: Calibrated interactive SVG diagram of Petersen Section 4 inverse of a circle not through centre P
      :class: euclid-picture

3. **Preservation of Contact** (*p. 35, a*): *If two curves intersect or touch each other at* :math:`A \neq P`\ *, their inverse curves intersect or touch each other at the corresponding point* :math:`A_1`.
4. **Conformality** (*pp. 35–36, b*): *If two curves intersect at* :math:`A` *forming a certain angle, their inverse curves intersect at* :math:`A_1` *forming the* **same** *angle* (with opposite orientation).

* **Problem 197** (*p. 36*): *Construct a circle passing through a given point* :math:`P` *and touching two given circles.* Inverting from :math:`P` reduces the sought circle to a **common tangent** of the two inverted circles (and :math:`I` may be chosen equal to the power of :math:`P` with respect to one given circle so that circle remains unaltered!).
* **Problem 199** (*p. 36*): *Construct a circle touching three given circles, which all pass through the same point* :math:`O`. Inverting from :math:`O` transforms the three given circles into three straight lines; the inscribed and escribed circles of that triangle invert into the **four tangent solution circles**!
* **Problems 200–201 — Castillon's Problem** (*pp. 36–37*): *In a given circle to inscribe a quadrilateral (or triangle), each side of which passes through a given point* — solved by composing successive inversions in the given points using their powers with respect to the given circle!

.. toctree::
   :hidden:

   de
   summary
   notes
