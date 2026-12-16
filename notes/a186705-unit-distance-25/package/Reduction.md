# A short reduction for 25 points

**Lemma.** Consider the full unit-distance graph of 25 distinct points in the plane. Suppose it has 73 edges, minimum degree five, independent degree-five vertices, and no 18-point induced subgraph with 46 or more edges. At least one of the following occurs.

* There are 22 vertices inducing 59 edges with minimum degree at least four. The three omitted vertices form either a path of degrees 5, 6, 5 in order or a triangle of degrees 5, 6, 6, where degrees are measured before deletion.
* There are 21 vertices inducing 56 edges with minimum degree at least five.

This reduction needs no enumeration. Its first step is from the diamond argument (see 33-Unit.md in the full research archive). The counting and final coloring argument below bypass the larger case searches. The hypotheses themselves require separate justification. In particular the 18-point condition follows from the extremal subset check (see 02-Unit.md in the full research archive).

Call vertices of degree five low, of degree six middle, and of larger degree high. Two distinct points have at most two common unit neighbors. If two exist then the four form a rhombus, with the two pairs of opposite vertices having the same vector sum.

## Diamonds

Suppose the first outcome never occurs. Deleting a low–middle–low path or a low–middle–middle triangle leaves exactly 59 edges. Someone must now have degree at most three.

* For the path, that vertex must be middle and meet all three. A remaining low can lose only the middle neighbor.
* For the triangle, it must be low and meet the two middles. A middle meeting all three would give four mutually equidistant planar points.

In both cases the four vertices form a diamond, two adjacent middles each meeting the same two lows.

No middle can meet three lows. Every pair among the three would have to subtend an angle of 120 degrees at that middle, by the associated diamond. They and the three other middle vertices therefore alternate on a regular unit hexagon around the middle. Deleting the center and rim removes a degree sum of 39 with 12 internal edges, leaving \(73-39+12=46\) on 18 vertices, impossible.

Each middle of a diamond consequently has exactly two low neighbors, with a unique middle partner by circle intersection. Delete the diamond. No remaining low loses a neighbor. No outside vertex meets both lows or both middles, as both common neighbors in each case are already accounted for. A remaining middle cannot even meet a mixed pair. The resulting triangle would force a second diamond partner for one of the original middles. So a middle loses at most one neighbor and a high loses at most two. There are \(73-22+5=56\) edges left and minimum degree at least five. This is the second outcome.

## Counting neighbors if there is no diamond

Every middle now meets at most one low, and no low makes a triangle with two middles. Write \(k,m,h\) for the numbers of lows, middles and highs. Since the degree sum is \(146=6\cdot25-4\), the total excess over six among highs is \(k-4\). Thus \(k\ge4\), \(h\le k-4\), and \(h=0\) precisely when \(k=4\). Also \(5k\le73\) by independence, so \(k\le14\).

Suppose \(5\le k\le14\). For each low \(i\), let \(d_i\) count its high neighbors and \(H=\sum_i d_i\). Counting incidences and common neighbors gives
\[
 H\ge5k-m=6k+h-25=:B,\qquad
 H(H-k)\le k\sum_i d_i(d_i-1)\le 2kh(h-1).
\]
Here the first inequality on the second side uses Cauchy–Schwarz. For each of these ten \(k\), \(B\ge k\), and \(B(B-k)-2kh(h-1)\) is concave in \(h\) on \(1\le h\le k-4\). It is strictly positive at both endpoints. Indeed, at \(h=1\) it is \((6k-24)(5k-24)>0\). At \(h=k-4\), putting \(t=k-5\), it is
\[
  (7t+6)(6t+1)-2(t+5)(t+1)t
  =6+33t+(30-2t)t^2>0
\]
for \(0\le t\le9\), a contradiction.

## Four lows

We are left with four lows and 21 middles. Each low has a disjoint independent neighborhood of five middles. Write \(r\) for the single middle outside those four sets. As \(r\) has only six neighbors, choose a low whose five neighbors meet \(r\) in at most one edge.

Translate this low to the origin and label its neighbors \(a_0,\ldots,a_4\), distinct unit vectors. They send 25 edges to the other 16 middles. Each of these middles receives at most two, since a unit circle centered away from the origin meets the origin's unit circle in at most two points. Thus at least nine middles receive two. Such a middle must equal \(a_i+a_j\) for a unique pair \(ij\), by the rhombus identity. It cannot be \(r\).

Color each of these nine or ten pairs by the other low adjacent to that middle. There are three available colors. Within any color each label has degree at most two, by the common-neighbor bound for the label and the corresponding low. If \(ij,ik\) have the same color, the corresponding low must equal \(a_i+a_j+a_k\), by the rhombus identity applied with the label \(a_i\). Hence if \(jk\) is present it has this color as well.

There can be no monochromatic triangle. Of the other two labels, at least one joins all three triangle labels because at most one pair is missing. Those three joins must use the other two colors by the degree bound. Two then have the same color, forcing a triangle edge to have that color too. With all ten pairs present, two of the four edges at any label have the same color, immediately forcing a monochromatic triangle.

So one pair is missing, say \(04\). At each \(i=1,2,3\) the four incident pairs must have a repeated color, which must occur on \(0i,i4\) since only \(04\) is missing. These three repeated colors are distinct, or a monochromatic triangle would occur at label 0. For \(\{i,j,k\}=\{1,2,3\}\), the pair \(jk\) must now have the repeated color of \(i\), since the colors at \(j,k\) are saturated there. Thus
\[
 |a_0+a_4+a_i-a_j-a_k|=1\qquad(i=1,2,3).
\]
Writing \(T=a_1+a_2+a_3-a_0-a_4\), the three distinct unit vectors \(a_1,a_2,a_3\) all lie on the circle of radius \(1/2\) centered at \(T/2\). Two circles of different radii cannot have three common points. This proves the lemma.
