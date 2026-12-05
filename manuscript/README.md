# An alternative proof of Cazenave's Laplacian–rank conjecture

`note.tex` is self-contained. Build with `tectonic note.tex` (Tectonic 0.17.0)
or run `pdflatex note.tex` twice. The bibliography is in the source file.

The note gives a bridge-deletion proof of the Laplacian–rank inequality and
classifies equality and failure when connectedness is dropped.
The [Lean declaration `CazenaveLaplacianRankBound.result`](https://github.com/the-omega-institute/trureturing/blob/0d473033b41ebc4d26a823f20744e4376a55e58e/D5/S3/Combinatorics/SpectralGraph/CazenaveLaplacianRankBound.lean#L340)
proves the inequality for connected graphs. The tree matching form, equality
cases, rank-free bound and disconnected classification have written proofs.

Run `python3 verify.py` to check the equality and failure classifications on
all 33,866 labeled simple graphs on two through six vertices, of which 27,475
are connected. The check uses integer symmetric
elimination: a nonzero pivot splits off a one-dimensional form, and the
Schur complement is multiplied by the positive absolute value of the pivot.
If all diagonal entries vanish but an off-diagonal entry is nonzero, replacing
one corresponding basis vector by their sum provides a nonzero pivot.
The nullity of the adjacency matrix gives its rank. For the Laplacian shifted
by `2m - rank(A)`, at least two positive eigenvalues signal failure. Equality
means at most one positive eigenvalue and at least two nonnegative ones.
The same test with the shift `2m - n` checks the rank-free statement on
connected graphs. Neither rounding nor eigenvalue approximations are used.
The counts are in `verification.txt`.

License: CC BY 4.0.
