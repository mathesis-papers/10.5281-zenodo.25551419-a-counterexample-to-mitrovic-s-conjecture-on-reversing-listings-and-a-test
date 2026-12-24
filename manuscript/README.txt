A counterexample to Mitrović's conjecture on reversing listings and a test for cancellation
Haobo Ma and Wenlin Zhang (2026). CC BY 4.0.

Build the paper with Tectonic 0.17.0 in this directory.

    tectonic note.tex

The bibliography is inline. The Lean source linked in Section 4 proves
the separation criterion and the refutation in Section 1. The interval
realizations, recurrence, corollaries and classification have written proofs.

Run the finite check with Python 3 and its standard library.

    python3 check.py

For each pair of distinct labels choose one orientation or incomparability.
Keeping the transitive relations gives every strict partial order exactly
once. Relabelling by position represents every listing. For each order the
program tests every block of every border set directly, finds the minimal
sets and checks their union against the union of minimal intervals. It also
compares all compatible restrictions with the recurrence after compressing
the allowed borders, including the unrestricted case. The last column counts
pairs of an order and an allowed set of borders.

 n   orders   reversing   reversing with zero character   compatible restrictions
 1        1           1                               0                         1
 2        3           1                               0                         5
 3       19           2                               0                        52
 4      219           9                               0                       995
 5     4231          71                               4                     32281

The four printed strict orders use (i,j) for i below j.
