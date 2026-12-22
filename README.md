# ML degrees of graphical scattering equations on joins

**Author:** Patrick S J Loughran

## Abstract

Betti, Borovik, Finkel, Sturmfels and Zacovic study the scattering equations of a
graph G on n vertices and the number μ(G) of their solutions for generic
kinematics ([arXiv:2511.07316v3](https://arxiv.org/abs/2511.07316v3)). This note
proves their Conjecture 8.7, that the bipyramid on n vertices has μ = n − 4. It
proves their Conjecture 7.1, a formula for μ(G) in terms of partitions into
independent sets, for every join G = A ∗ B in which both factors have an edge, or
one factor is independent and the other is connected with an edge, and shows that
every other join fails a hypothesis of that conjecture. In these cases the very
affine variety M_G is the space of configurations of n points on the projective
line in which adjacent points are distinct.

## Contents

| Path | What it is |
|---|---|
| [paper/main.pdf](paper/main.pdf) | The manuscript (5 pages). Source in [paper/main.tex](paper/main.tex). |
| [checks/](checks/) | Three exact computations. See [checks/README.md](checks/README.md). |
| [checks/data/](checks/data/) | The published tables of ML degrees used by one check (third-party data, see Licence). |
| [verification/](verification/) | Recorded output of the checks. |
| [SHA256SUMS.txt](SHA256SUMS.txt) | SHA-256 digests of every other file in the repository. |

## Reproduce

Python 3.13 with SymPy 1.14.0 for the second script; the other two use the
standard library only.

```sh
python checks/octahedron.py
python checks/bipyramid_counts.py
python checks/join_compare.py
```

Expected output is in `verification/octahedron.log`,
`verification/bipyramid_counts.log` and `verification/join_compare.log`.

## Scope

- Theorem 1 covers bipyramids on n ≥ 6 vertices.
- Theorem 2 and Proposition 3 cover joins, that is, graphs with disconnected
  complement. Conjecture 7.1 for graphs that are not joins is not addressed.
- The proofs use Theorem 5.3 and Proposition 8.5 of the paper cited above.
- The computations are exact but finite: bipyramids on 6, 7 and 8 vertices over
  four finite fields, and the 699 joins among the published graphs with at most
  8 vertices.
- The proofs are written arguments. They are not machine-checked and have had
  no independent human review.
- Priority is provisional as of 18 December 2026.

## Related work

The space of configurations of n points on the projective line in which
adjacent points are distinct is the space M_{0,G} of Fry and Yang. The formula
for its Euler characteristic in terms of partitions into independent sets, and
the programme of comparing M_{0,G} with the very affine variety M_G, are due to
Yang ([arXiv:2608.11487](https://arxiv.org/abs/2608.11487), Theorem E and
Corollary F). What this note adds is the identification of M_G with M_{0,G} for
the joins listed under Scope, and the proof of Conjecture 8.7. The manuscript in
`paper/`, dated 18 December 2026, does not cite that paper; this section records
the credit.

## AI provenance

Under my direction, AI systems assisted with the arguments, developed the
proofs, wrote the verification code and helped draft and check this note. I
take responsibility for its contents.

## Licence

- Manuscript and exposition (`paper/`, the README files):
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Verification code and recorded outputs (`checks/*.py`, `verification/`):
  [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
- `checks/data/Data4.csv` to `Data8.csv` are unmodified files from Barbara
  Betti, Viktoriia Borovik, Bella Finkel, Bernd Sturmfels and Bailee Zacovic,
  *Graphical Scattering Equations*, Zenodo,
  [doi:10.5281/zenodo.17629175](https://doi.org/10.5281/zenodo.17629175),
  CC BY 4.0. The tables `joins.csv`, `excluded.csv` and `differences.csv` in
  `verification/` are derived from them.
