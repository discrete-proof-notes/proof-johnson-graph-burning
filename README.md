# Burning Johnson graphs at small ranks and an improved saturation threshold

[Original question / 原题](https://arxiv.org/abs/2508.17559)

Tanaka and Tokushige give upper and lower bounds for the burning number of the Johnson graph J(n,k) and show it reaches k+1 when n>k². Write B(n,k) for this number. Here are exact values for three entire ranks in their range n≥2k. The lines count as one result. [Original paper, Theorem 3](https://arxiv.org/html/2508.17559v1#S1)

| Rank | Values in order of increasing n |
|---|---|
| 3 | 3 for n=6,7. Then 4 for every n≥8. |
| 4 | 3 for n=8. Then 4 for 9≤n≤12, and 5 for n≥13. |
| 5 | 4 for n=10,11. Then 5 for 12≤n≤16, and 6 for n≥17. |

**Reduction.** A burning sequence of length b covers by balls of radii b−1,b−2,…,0. Distances are k minus subset intersection size. In a length-k cover the first ball covers exactly those k-sets meeting its center A. All remaining targets lie in the (n−k)-element complement. Intersecting each later center with that complement and padding back to k elements there can only improve coverage of these targets. Conversely centers in that complement, preceded by A, cover the full graph. Thus B(n,k)≤k if and only if B(n−k,k)≤k−1. Here n≥2k, and the graph of k-sets on k points has burning number one. More generally B(n,k) is nondecreasing in n for fixed k: restrict to a smaller ground set and pad the centers. We use B(n,k)=B(n,n−k) by complementation.

**Rank three.** J(4,3) is a complete graph, so two steps suffice and hence B(7,3)≤3. In J(5,3), which is isomorphic to J(5,2), two steps fail. After the first radius-one ball the three pairs on the complementary triple are left, and the last ball covers just one. The reduction now gives B(8,3)=4. The original lower bound and monotonicity give the rest.

**Rank four.** The original bounds give B(8,4)=3 and B(n,4)=4 for n=9,…,12. In particular B(9,4)>3. The reduction gives B(13,4)=5 and the remaining large n follow.

**Rank five.** On eleven elements take two disjoint five-sets. Any five-set outside their balls of radii three and two would meet the centers in at most one and two points respectively. Only one point remains outside the two centers, a contradiction. Hence B(11,5)≤4. On twelve elements, the first two centers A,B reduce by relabeling to six choices indexed by their intersection size j=0,…,5. The minimum, over the third center C, of the number of five-sets outside the balls of radii 3,2,1 is respectively 35,71,98,130,160,160. The final ball covers only one point. The attached exact enumeration ranges over all 792 choices of C and all targets for each of these six cases, giving B(12,5)>4. The original bounds give equality 5 for n=13,…,15. Monotonicity gives B(12,5)=5. Applying the reduction to n=16,17 and the original lower bound at n=16 gives the rest.

**Arbitrary rank.** For any integer 0≤t<k with m=n−tk≥2k and m>k²/(t+1), one has B(n,k)=k+1. Indeed suppose a k-step cover exists. Take an m-element subset avoiding the first t centers, possible because their union has at most tk points. Those first t balls cannot reach any k-set in this subset. Padding the remaining centers gives B(m,k)≤k−t. But Theorem 3 of the original paper gives B(m,k)≥ceil(k−k²/m)+1>k−t, a contradiction. Taking t near √k−1 gives a sufficient threshold asymptotic to 2k^(3/2), improving the previously stated sufficient n>k². For the intended range one may take t=floor(√k)−1: m>k²/(t+1) implies m≥2k for k≥4. The threshold is sufficient, and the small-rank classification above is exact. AI-assisted note for independent review.


## Reproduce

- `python batch4-johnson-check.py`
