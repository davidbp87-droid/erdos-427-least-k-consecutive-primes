# Adversarial self-audit — #427
- Indexing: n is 0-based start offset, sum is p_{n+1}..p_{n+k} with p_1=2; prefix residue equality is exactly d dividing the block sum.
- Unresolved count is reported per d and is 0 throughout, so extra-prime truncation does not affect values.
- Residue update v=res+p mod d kept in [0,d) by one subtraction since res<d and p mod d<d.
- Negative control: altered max_k rejected against recomputation.
