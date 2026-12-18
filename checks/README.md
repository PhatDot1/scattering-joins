# Checks

- `octahedron.py` counts the points over F_5, F_7, F_11, F_13 of the ideal of
  M_G printed in Example 5.1 of arXiv:2511.07316v3 and compares them with
  q^3 - 6q^2 + 14q - 11.
- `bipyramid_counts.py` computes a Groebner basis over Q of the ideal of M_G for
  the bipyramids on 6, 7 and 8 vertices in the coordinates z_i = x_{i+1}/x_i and
  (1 - z_i)/(1 - z_0), writes it to `verification/ideal{6,7,8}.txt`, counts its
  points over the same four fields and compares them with the formula at the
  end of Section 2 of the manuscript.
- `join_compare.py` verifies the MD5 checksums of the published tables in
  `data/`, finds every join among them, classifies it by the cases of Theorem 2
  and Proposition 3, evaluates formula (38) in two ways (enumeration of
  partitions into independent sets, and interpolation of the chromatic
  polynomial) and compares it with the published ML degree. It writes
  `joins.csv`, `excluded.csv` and `differences.csv` to `verification/`. Graph
  identifiers are one-based data rows.
