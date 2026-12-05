# An alternative proof of Cazenave's Laplacian–rank conjecture

**Authors:** Haobo Ma, Wenlin Zhang

Conjecture 5 (#239534) in §7 of Cazenave's Lemmas and Conjectures in Spectral Graph Theory (arXiv:2611.03879v1) asserts that the second largest Laplacian eigenvalue plus the real adjacency rank is at most twice the edge count in a connected simple graph on at least two vertices. The conjecture follows from Zhang and Li's earlier tree bound and elementary trace and rank estimates. Chen gives an explicit proof using a complement bound for non-trees and cuts for trees. Our proof uses the trace bound for non-trees and reduces the tree case to full-rank trees, showing that equality holds only for the single edge, triangle and four-vertex path. For arbitrary simple graphs the only failures are matchings with at least two edges, with or without isolated vertices.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24764902](https://doi.org/10.5281/zenodo.24764902)
- Concept DOI: [https://doi.org/10.5281/zenodo.24764901](https://doi.org/10.5281/zenodo.24764901)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [cazenave-laplacian-rank](https://mathesis-omega-research.apps.chrono-ai.fun/papers/cazenave-laplacian-rank?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). An alternative proof of Cazenave's Laplacian–rank conjecture. Mathesis, version 3. https://doi.org/10.5281/zenodo.24764902

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0d473033b41ebc4d26a823f20744e4376a55e58e/D5/S3/Combinatorics/SpectralGraph/CazenaveLaplacianRankBound.lean#L340) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0d473033b41ebc4d26a823f20744e4376a55e58e/D5/S3/Combinatorics/SpectralGraph/CazenaveLaplacianRankBound.lean#L340) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0d473033b41ebc4d26a823f20744e4376a55e58e/D5/S3/Combinatorics/SpectralGraph/CazenaveLaplacianRankBound.lean#L340) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0d473033b41ebc4d26a823f20744e4376a55e58e/D5/S3/Combinatorics/SpectralGraph/CazenaveLaplacianRankBound.lean#L340) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
