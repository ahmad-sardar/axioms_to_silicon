+++
title = "Convergence of Real Sequences"
date = 2026-08-02
weight = 3
draft = true


[extra]
pillar = "math"
track = "Real Analysis"
status = "Working Note"
summary = "Working draft on the epsilon-N definition of sequence convergence, the triangle inequality, and uniqueness of limits."
+++

1. The problem
consider a sequence: 1/n
terms are 1, 1/2, 1/3, 1/4...
every terms gets close to 0. Question is whatg is getting closer and closer to 0 mean precisel?

lets try to define it
Attempt: "The sequence $(a_n)$ converges to $L$ if the terms get closer and closer to $L$."

This breaks:
1- let an = 0. the term is not getting closer to 0, it is at 0.
2- a(n) = (-1)^n/n
The terms are: $-1, ; \frac{1}{2}, ; -\frac{1}{3}, ; \frac{1}{4}, ; -\frac{1}{5}, ; \frac{1}{6}, ; \ldots$

This sequence converges to 0. The distances $|a_n - 0| = \frac{1}{n}$ do shrink to zero. But the terms themselves alternate sign. They jump back and forth across 0. The phrase "getting closer and closer" suggests monotone approach, which is misleading.

A better attempt: "The sequence converges to L if the distance |an-L| eventually becomes small".

But how small? small compared to what? The distance |an-0| = 1/n is 0.001 when n=1000. Is that smalll enough? 

Their is no fixed threshold.

Therefore:
The definition should converge without using:
- motion language(approaching, getting closer)
- vague language(small, close enough, eventually)

##The birth of e-N definition

A sequence converges to a real number L if the following is true: 
\forall \varepsilon > 0, \quad \exists N \in \mathbb{N}, \quad \forall n \geq N, \quad |a_n - L| < \varepsilon

in words: for every positive tolerecne e, there exists a starrting position N such that every term from postion N onweard is within e of L. 

if such an L exists, we say the sequence converges, we write limn(->inf) a(n)=L, or a(n)->L. 

If no such L exists, we say the sequence divergess.

lets pause here and understand "converge" in the context of limit:

- The terms of the sequence eventually enter any band around $L$, no matter how narrow the band is.
- Once they enter the band, they stay in the band permanently. No term from that point onward leaves the band.
- The sequence does not need to equal $L$ at any point. It only needs to be close to $L$.
- The sequence does not need to "approach from far away." It can start inside the band. The constant sequence is the extreme case.
- The sequence does not need to decrease its distance to $L$ monotonically at every step. It can wobble, as long as it stays inside the band from some point onward.
- "Converge" is a fossil verb. It suggests motion and arrival. The mathematical meaning is static: it is a statement about distances and inequalities, with no motion involved.

In summary converge is understood in context of limit which in itslf is a short hand to input being within a distance that is calculated from given a tolerence. when a sequence agress to this definition we say it converges.

worked example a(n)= 1/n converges to 0.

Claim: lim(n->inf) 1/n = 0

for every e>0 there exists N element of N such that every n >= N, we have |1/n -0| < e.

#####Proof:

let e > 0 be given.

We need |1/n -0| < e, which simplifies to 1/n < e(since 1/n > for all n elem of N)

This is equivalent to n > 1/e.
By Archimedean property there exists N with N > 1/e.

every n >= N > 1/e, so 1/n <= 1/N < e.

Therefore |a(n) - 0| = 1/n < e for every n >= N.

###example 2
a(n) = n/(n+1) converges to 1.

|n/n+1 - 1| = |n-(n+1)/(n+1)| = | -1/n+1 | = 1/n+1 < e

which is equivalent to n > 1/e -1

####Proof.

e > 0. N > 1/e -1. (if 1/e - 1 < just take N = 1)
Therefore |n/n+1 - 1| < e for every n >= N.

worked example constant lim n->inf 5 = 5

let e > 0. choose N = 1.

for every n >= 1: |a(n) -5| = |5-5| < e.

The condition holds because 0 is less than every positive number.

### The structure of an ε-N proof

Every ε-N convergence proof has the same structure:

1. Write "Let ε > 0 be given." (This starts the universal quantifier $\forall \varepsilon > 0$.)
    
2. Produce a specific $N$ (in terms of ε). (This satisfies the existential quantifier $\exists N$.)
    
3. Show that for every $n \geq N$, the distance $|a_n - L| < \varepsilon$. (This verifies the tail condition $\forall n \geq N$.)
    

The hard part is step 2: finding the right $N$. This is usually done by working backward. You start from the inequality you want ($|a_n - L| < \varepsilon$), simplify it, and solve for $n$. Whatever lower bound on $n$ you find, that is your $N$.

The "working backward then writing forward" nature of these proofs is an important observation. The finished proof reads forward: given ε, choose $N$, verify the inequality. But the discovery process runs backward: start with the inequality, manipulate it to find what $N$ must be. The finished proof hides the discovery process. This is how mathematical proof writing works. But it can be disorienting if you expect the proof to show you how $N$ was found.

The Triangle Inequality

|a-c| <= |a-b| + |b-c|
the distance from $a$ to $c$ directly is less than or equal to the distance from $a$ to $b$ plus the distance from $b$ to $c$.

Said differently: going from $a$ to $c$ through an intermediate point $b$ is never shorter than going directly.

Now the naming explained:

the name comes from geometry in two dimensions. I think that's kind of obvious. Triangle is where sum of two side is greater than or equal to any one side. 
Now the tricky part, on number line these points are collinear, so the traingle is flat here but it still exists. 
Triangle inequality is one of the axioms of how distance is defined. Here in epsilon delta definition we are essentially working with distance . (delta is the difference from the L) hence we need to make sure it is satisfied.

#### reverse triangle inequality

||x| - |y|| <= |x-y|

### uniqueness of limit

if sequence converges then it is unique. if a(n)->L and a(n) ->M,thne M=L.

Proof:

e = |L-M|/2. invented step
a(n)->M, |a(n) - M| < e for all n > N1
a(n)-> L, |a(n) - L| < e for all n > N2
let N = max(N1, N2)
|L-M| <= |L-a(n)| + |a(n) - M| < e + e = 2e = |L+M|
|L-M| < |L-M|; contradiction
