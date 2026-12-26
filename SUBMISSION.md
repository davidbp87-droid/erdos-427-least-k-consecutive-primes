# Submission — Erdős Problem #427 (finite exact result)

> **Correction / citation update (2026-12-26).** OEIS A398776 is exactly k(n,d), as the array A(n,k) = the least m such that k divides p(n+1)+...+p(n+m) (submission s7prhi). Cite A398776 with that definition, and make no extension claim over OEIS on the basis of an unlocated definition. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


- Submitter: David Balsa <davidbp87@gmail.com>
- Date: 2026-12-25
- Publish consent: yes
- Repository: https://github.com/davidbp87-droid/erdos-427-least-k-consecutive-primes
- AI disclosure: prepared with Muse Spark 1.3. David Balsa did not
  personally check this work. It has not been peer reviewed.

## Claim

Finite partial result only — not a solution of #427 and no prize claim.

Least k(n,d) exact for n<=200000, d<=1000 (per-d max/argmax/sum in table.csv); overall max k=15970 at (112892,856); mean k approx d.

## How to check

    ./run.sh          # regenerate table + summary + verifier
    python3 verify.py # independent check + negative control

Novelty check 2026-12-25: OEIS A398776 is exactly k(n,d), as the array A(n,k) = least m with k | p(n+1)+...+p(n+m); no extension claim over OEIS is made. A December-2026 conditional Lean formalisation (gist, assuming Shiu) was located earlier and is not duplicated. No December-2026 Zenodo/DataCite record located. Strict "untouched" does not hold; only the least-k table is claimed.
