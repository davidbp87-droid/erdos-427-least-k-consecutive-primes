# Erdős #427 — least k with d dividing a sum of k consecutive primes

> **Correction / citation update (2026-12-26).** OEIS A398776 is exactly k(n,d), as the array A(n,k) = the least m such that k divides p(n+1)+...+p(n+m) (submission s7prhi). Cite A398776 with that definition, and make no extension claim over OEIS on the basis of an unlocated definition. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


Finite partial result only. Erdős #427 (for every n,d does some k have d | p_{n+1}+...+p_{n+k}?) has a positive answer via Shiu's theorem on strings of congruent primes (Pilatte's observation). This package is not a solution
of the original problem and claims no prize.

## Result

Least k(n,d) computed exactly for all 0<=n<=200000 and 1<=d<=1000; `table.csv` gives, per d, max k, argmax n and sum of k (mean k is close to d: mean at d=1000 is 1000.232). Overall maximum k=15970 at (n,d)=(112892,856). Max k at d=10,100,500,1000 is 156, 1634, 6422, 14004 respectively. No unresolved cases (200000 extra primes sufficed for every repeat).

## Method

`solver.c` sieves primes, forms prefix sums modulo d, and scans backwards recording next occurrence of each residue; least k(n,d) is the gap to the next equal prefix residue. Computation run under `nice -n 10`.

## Verification (adversarial)

`verify.py` uses an independent Python prime sieve and recomputes max/sum in full for d in {3,10,100,999,1000}, brute-force direct summation for d<=30, n<200; tamper control rejected. See `ADVERSARIAL.md`. Clean-copy `./run.sh` regenerates
the table, summary and verifier output.

## Novelty check (2026-12-25, dated search, not priority proof)

OEIS A398776 is exactly k(n,d), as the array A(n,k) = least m with k | p(n+1)+...+p(n+m); no extension claim over OEIS is made. A December-2026 conditional Lean formalisation (gist, assuming Shiu) was located earlier and is not duplicated. No December-2026 Zenodo/DataCite record located. Strict "untouched" does not hold; only the least-k table is claimed.
