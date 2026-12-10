# TheCosmicPattern

> *"The universe is open source now."*

A silly motto for a serious habit: treating mathematical discovery the way good software gets built — out in the open, tested on every change, and never pretending a draft is the final word.

Exact-remainder arithmetic, verified finite-code geometry, zero-dependency Python and Lean 4 diagnostics, and single-header C99 neural-network kernels live side by side here. Every repository ships the programs that check its own claims and keeps the exact remainder next to every estimate.

## Where to start

| You came from, or you want to... | Start here |
| :--- | :--- |
| **The `riemann-masullo` formalization threads** ([issue 5571](https://github.com/mccorvie/riemann-masullo/issues/5571), [PR 7982](https://github.com/mccorvie/riemann-masullo/pull/7982)) | The Lean files and standard-library checks behind this account's comments are in three gists: [the two-channel bridge (PR 7982)](https://gist.github.com/TheCosmicPattern/1da226058f1344d554e7fa22d38cf8fb), [the differential reading (issue 5571)](https://gist.github.com/TheCosmicPattern/9adfb0207fcab4721b87cea2242e8740), [the criterion note and scans (issue 5571)](https://gist.github.com/TheCosmicPattern/e4b809fdbf592cb4ee8d86dd80730021). Each `.py` check runs with `python3` alone and passes; each `.lean` file targets Mathlib. The work they are drawn from, `relational-distinction`, is a private pre-release. Lean from this account that builds here as published is in [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) (`lake build`, no `sorry`). |
| Run or benchmark single-header C99 kernels on `bfloat16` weights | [`kernels`](https://github.com/TheCosmicPattern/kernels) |
| Keep the exact remainder in Python: integer torsion, Simpson reversals, broken graph links, BF16 cliffs | [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) |
| Split a repeating decimal into cyclotomic digit channels and check them against the OEIS | [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens) |
| A verified `[7,4,3]` / `[8,4,4]` code core with its horizon and governance notes | [`Rubicon`](https://github.com/TheCosmicPattern/Rubicon) |
| Lint code and prose for Unicode homographs, Trojan Source controls and SI unit-case slips | [`mathlint`](https://github.com/TheCosmicPattern/mathlint) |
| An exact-arithmetic Python library, its demonstrators, or the Collatz manuscript | [`axioms`](https://github.com/TheCosmicPattern/axioms) · [`dossiers`](https://github.com/TheCosmicPattern/dossiers) · [`collatz`](https://github.com/TheCosmicPattern/collatz) |
| Short standalone technical notes | [`notes`](https://github.com/TheCosmicPattern/notes) |

> **Cross-Repository Map:** [`TheCosmicPattern — Ecosystem & Verification Map`](https://github.com/users/TheCosmicPattern/projects/2)

## An Ongoing Open-Source Mindset

This work is ongoing with a software-developer and analytical-engineer's mindset: follow the minimal packing relations where they actually lead, measure what changes, and keep refining the formulation until there are no more findings left to uncover. Rather than locking results behind a finished-paper curtain, everything stays live and inspectable so improvements can land as soon as a test, counterexample, or sharper equivalence shows up.

Take whatever is useful to you — fork it, test it against your own problems, or challenge where it breaks. When you build on it, please link back to the repository (or commit) you used and feed your findings, benchmarks, or corrections back in. That loop is how the whole thing gets sharper.

---

## Six-Pillar Architecture

| Pillar | Repository | Role & Verification |
| :--- | :--- | :--- |
| **1. Theory & Formal Proofs** | `relational-distinction` *(private pre-release)* | Unified four-law residual homotopy & constructive obstruction calculus, 7 standalone `.tex` papers, and 72 zero-`sorry` Lean 4 theorems (plus Arb, Z3, PARI/GP). |
| **2. Engineering Diagnostics (PRCT)** | [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) | Zero-dependency Python 3.9+ CLI, library, GitHub Action, pre-commit hooks, and interactive workbench (`97` suites / `41,068` checks + `51` Lean 4 theorems) catching $\mathbb{Z}$-torsion, Simpson reversals, broken graph links, BF16 cliffs, and interval traps. |
| **3. First-Principles Grammar** | [`axioms`](https://github.com/TheCosmicPattern/axioms) | `pure-relations` zero-float core library (`68` classes), `15` mutually translating $K_6$ Axiom Faces, `23` domain compendia, and `M01–M16` live paradoxes. |
| **4. Bare-Metal Execution** | [`kernels`](https://github.com/TheCosmicPattern/kernels) | Eight standalone single-header C99 kernels (`bf16_wind13.h`, `exact_dot_f40.h`, `argmax_prescreen.h`, `tier_gemv.h`, `bf16_secded_inplace.h`, `mersenne_tess.h`, `epoch_stream.h`, `safetensors_locate.h`) benchmarked against `SmolLM2-135M-Instruct` checkpoints alongside explicit refutations. |
| **5. Applied Demonstrators** | [`dossiers`](https://github.com/TheCosmicPattern/dossiers) | `19` standalone zero-dependency applied demonstrators, `10` benchmarks, and `139` symbol/role dossiers. |
| **6. Horizon, Crossing & Governance** | [`Rubicon`](https://github.com/TheCosmicPattern/Rubicon) | Minimal verified `[7,4,3]` / `[8,4,4]` finite-code core (`38` exact checks + `-O` refusal gate), three-tier horizon & bowled-evert lens, four-level ethics & non-misuse charter, defensive public prior-art notice, and March 2026 errata. |

### Focused Satellites
- **[`collatz`](https://github.com/TheCosmicPattern/collatz)** — *When Remainders Are Retained: Structure and Descent in the $3x+1$ Process*: the arXiv `amsart` manuscript (Propositions 1–11, Lemmas 1–9, 8 pure-vector figures) and its gate `./verify_all.sh`, whose claim-phrasing check passes `46/46`. The classical conjecture stays `UNRESOLVED` in the repository's theorem graph.
- **[`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens)** — Cyclotomic digit channels (`142857`), LODA program interpreter, `[8,4,4]` $S_8$ remainder actions, and OEIS sequence discovery.
- **[`notes`](https://github.com/TheCosmicPattern/notes)** — Applied engineering letters and standalone verification notes (`3` LaTeX letters, `4` exact Python verifiers) complementing `dossiers` and `exact-residuals`.
- **[`mathlint`](https://github.com/TheCosmicPattern/mathlint)** — Zero-dependency Python and `pre-commit` linter for Unicode homographs, PEP-3131 NFKC identifier collisions, invisible MathML operators, the nine Trojan Source bidi controls, and SI unit-case slips; run on 1,092 files across eight of these repositories, it reports one place to look.
- **[`riemann-masullo`](https://github.com/TheCosmicPattern/riemann-masullo)** — A fork of an open, multi-contributor Lean 4 formalization of A. M. Masullo's *The Music of the Primes*, tracking gaps and repairs in public. Its history is its contributors'.

---

*Every repository above other than the fork `riemann-masullo` is published as a single-identity export: one entity as author and committer of its default branch, and no personal information in any file, path, author string or commit message on any branch.*
