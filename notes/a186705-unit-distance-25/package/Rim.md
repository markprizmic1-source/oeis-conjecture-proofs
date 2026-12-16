# A short check of the wheel case

This is an alternative to invoking the classification at 18 points and the extension search (see 02-Unit.md in the full research archive). It needs only the same 159 classes on 21 vertices that are used later in the proof. The complete diamond search (see 40-Unit.md in the full research archive) provides another independent route.

Consider the proof in [Reduction.md](Reduction.md) up to the possible regular hexagon. Suppose a middle vertex \(o\) has three low neighbors and the center and six rim points are present as there. In cyclic order the rim is \(i,j,k,a,b,c\), with \(j,a,c\) low and \(i,k,b\) middle. Recall that low means degree five, middle means degree six, and the lows are independent.

Delete \(o,a,b,c\). These form a diamond with five internal edges, leaving \(73-22+5=56\) on 21 vertices. An outside vertex can meet at most one of \(o,b\) and at most one of \(a,c\), as the two common neighbors of either pair are already used. A low outside vertex meets neither \(a\) nor \(c\). Thus every remaining degree is at least four. Any remaining vertex now of degree four must have met \(o\) or \(b\), since otherwise its only possible lost edge was to a low, which would have made it a low adjacent to a low.

Assume the coverage of the 159 graphs (see 39-Unit.md in the full research archive). Just 32 have minimum degree at least four and none has minimum degree five. The remaining rim \(i,j,k\) is an induced path of three degree-four vertices. Among these 32 graphs there are 15 such paths, counting a reversal once. Every other degree-four vertex must meet \(b\), since the center already has all six neighbors on the rim.

1. Five paths leave more than three other degree-four vertices. This exceeds the three available places at \(b\), which already meets \(a,c,o\).
2. Seven more leave a degree-four vertex adjacent to the path. A point off the wheel adjacent to \(b\) cannot meet any path vertex. The pairs \(b,i\) and \(b,k\) already have two common neighbors each on the wheel. The pair \(b,j\) has distance two, with unique common unit neighbor \(o\).
3. Another two paths have a second common neighbor of \(i,k\) in the graph. But \(j,o\) already use both places.

Using zero-based row and vertex labels of [39-Core.g6](39-Core.g6), the last case is row 9 and \((i,j,k)=(10,12,16)\). Write \(p_v\) for each position and identify \(o\) with the center's position. Two unit rhombi give
\[
 p_{10}+p_{16}=p_{12}+o,\qquad
 p_{10}+p_2=p_{12}+p_1.
\]
The edge \(16,2\) then gives \(|o-p_1|=|p_{16}-p_2|=1\), an extra center neighbor. This is impossible.

Run `node Rim.cjs` to check the [path counts and last six edges](Rim.cjs). See [the output](rim.log). The 18-point hypothesis of the reduction is only used to exclude this wheel, so the 159-class assumption can replace it throughout the application.
