# A348567: fully symmetric recurrent sandpiles, a(n)² = b(n)·2^{A030451(n)}

**Sequence.** a(n) is the number of recurrent sandpiles on the n × n grid that are invariant under the full dihedral group D₄.
Let b(n) = A348566(n,n) count those invariant only under the two axis reflections.

**Conjecture (A. Zabolotskii, Nov 2025).** a(n) = sqrt(b(n)·2^{A030451(n)}), where A030451(n) = 3⌈n/2⌉ − n (that is, a(2m) = m and a(2m+1) = m+2).

**Status.** Proved below. The proof also establishes J. Guillochon's product formula for a(n) (Nov 2026).

## Proof

**Step 1: counting by a determinant.** Florescu, Morar, Perkinson, Salter and Xu (*Sandpiles and dominos*, EJC 22 (2015), Cor. 2.11) prove: if a group H of graph automorphisms fixes the sink, then the number of H-symmetric recurrents equals det Δ̃^H. Here Δ̃^H is the symmetrized reduced Laplacian, with entries (Δ̃^H)_{O,O'} = Σ_{w∈O'} Δ̃(v,w) for v ∈ O and H-orbits O, O' (possibly transposed, depending on convention).

This is exactly the matrix of Δ̃ restricted to H-invariant functions, written in the basis of orbit indicators. So det Δ̃^H is the product of the eigenvalues of Δ̃ on the H-invariant subspace.

**Step 2: eigenvectors.** On the n × n grid, Δ̃ = 4I − A has the orthogonal eigenbasis

  φ_{h,k}(i,j) = sin(hπi/(n+1))·sin(kπj/(n+1)),  λ_{h,k} = 4 − 2cos(hπ/(n+1)) − 2cos(kπ/(n+1)).

- The reflection i ↦ n+1−i multiplies φ_{h,k} by (−1)^{h+1}. So averaging over the axis group V₄ kills φ_{h,k} unless h and k are both odd.
- The diagonal swap maps φ_{h,k} to φ_{k,h}.

Hence:
- the V₄-invariant subspace is spanned by φ_{h,k} with h, k odd;
- the D₄-invariant subspace is spanned by φ_{h,k} + φ_{k,h} with h ≤ k both odd.

These are orthogonal eigenvectors, and their number matches the number of orbits. Therefore

  b(n) = Π_{h,k odd ≤ n} λ_{h,k},  a(n) = Π_{h≤k odd ≤ n} λ_{h,k}.

The formula for a(n) is Guillochon's.

**Step 3: the identity.** Squaring a(n) counts each pair h < k twice and the diagonal twice, so

  a(n)²/b(n) = Π_{h odd ≤ n} λ_{h,h} = Π_{h odd ≤ n} 8 sin²(hπ/(2n+2)).

Let M = n + 1. From Π_{j=1}^{N−1} sin(jπ/N) = N/2^{N−1} with N = 2M and N = M,

  Π_{h odd < 2M} sin(hπ/(2M)) = 2^{1−M}.

The odd h pair up as h ↔ 2M − h, plus h = M (where sin = 1) when M is odd. So Π_{h odd ≤ n} sin² = 2^{−n}, and

  a(n)²/b(n) = 8^{⌈n/2⌉}·2^{−n} = 2^{3⌈n/2⌉ − n} = 2^{A030451(n)}. ∎

## Verification

`scripts/top1000/check_a348567.py` checks:
- the product formula against all 12 DATA terms of a(n) and the available b(n);
- the identity numerically for n < 40;
- that a(n) equals the exact determinant of the D₄-folded reduced Laplacian (sympy) for n ≤ 11, an independent confirmation of Step 1 on this graph.
