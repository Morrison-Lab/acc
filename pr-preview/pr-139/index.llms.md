# Algorithmic Computability and Complexity

Code

Published

Last modified: 2026-12-31 18:09:58 (PST)

## Welcome

Computability asks which problems any algorithm can solve at all. Computational complexity asks how much time, memory or randomness a problem needs, whatever algorithm solves it. Data science meets complexity whenever fitting a model exactly turns out to be computationally hard, which is one reason practical methods use greedy search or a convex surrogate loss.

These notes collect the computability and complexity that computer science and data science courses use, with examples from data science where they fit. They are new. The pages written so far are:

- [Asymptotic notation](asymptotic-notation.llms.md): links to the definitions of [big-O](asymptotic-notation.llms.md#def-big-o), [big-Omega](asymptotic-notation.llms.md#def-big-omega) and [big-Theta](asymptotic-notation.llms.md#def-big-theta), and what it means for a computation to cost $O(D)$
- [The cost of matrix operations](matrix-operations.llms.md): operation counts for matrix products, solving a linear system, computing a [Cholesky factor](matrix-operations.llms.md#sec-cholesky-cost), and least squares by the [normal equations](matrix-operations.llms.md#eq-normal-equations) or by [gradient descent](matrix-operations.llms.md#sec-gradient-descent-cost)
- [Searching for nearest neighbors](nearest-neighbors.llms.md): how many operations it takes to find the [data point closest to a query](nearest-neighbors.llms.md#def-nearest-neighbor), why no search can skip a data point, and how few are left after [sorting the data first](nearest-neighbors.llms.md#thm-sorted-neighbor-search)
- [Models of computation](models-of-computation.llms.md): [Turing machines](models-of-computation.llms.md#def-turing-machine), why the details of the model hardly matter, and the universal machine that runs every other machine
- [Computability](computability.llms.md): problems that no algorithm [decides](models-of-computation.llms.md#def-tm-computes), such as the [halting problem](computability.llms.md#def-halting-problem), and the theorem that more time decides more problems
- [P and NP](p-and-np.llms.md): [decision problems](p-and-np.llms.md#def-decision-problem), polynomial [running time](p-and-np.llms.md#def-running-time), and the classes P and NP
- [Reductions and NP-completeness](reductions.llms.md): [polynomial-time reductions](reductions.llms.md#def-reduction) and [NP-complete](reductions.llms.md#def-np-complete) problems
- [Hard fitting problems](hard-fitting-problems.llms.md): why [sparse regression](hard-fitting-problems.llms.md#def-sparse-regression), k-means clustering, and [training a three-node network](hard-fitting-problems.llms.md#rem-three-node-hard) are computationally hard
- [Approximation algorithms](approximation-algorithms.llms.md): what to do when a problem is hard: fast algorithms whose [answers are proved close to the best](approximation-algorithms.llms.md#def-approximation-algorithm), [relaxations](approximation-algorithms.llms.md#def-vertex-cover-relaxation), and [greedy search](approximation-algorithms.llms.md#def-greedy-degree-search)
- [Boolean circuits](circuits.llms.md): [circuits](circuits.llms.md#def-boolean-circuit) of AND, OR, and NOT gates, [the class P/poly](circuits.llms.md#def-p-poly) of problems with polynomial-size circuits, and why some functions need large circuits
- [Space complexity](space-complexity.llms.md): the [memory](space-complexity.llms.md#def-space-used) that a computation uses, how it limits [running time](p-and-np.llms.md#def-running-time) and is limited by it, and the classes [L](space-complexity.llms.md#def-class-l) and [PSPACE](space-complexity.llms.md#def-class-pspace)
- [Randomized computation](randomized-computation.llms.md): [algorithms that toss coins](randomized-computation.llms.md#def-probabilistic-turing-machine) and may give a wrong answer, [the class BPP](randomized-computation.llms.md#def-class-bpp) of problems that they solve in [polynomial time](randomized-computation.llms.md#def-probabilistic-running-time), and why repeating an algorithm makes its error small
- [Pseudorandom generators](pseudorandom-generators.llms.md): strings that [no small circuit can tell from coin tosses](pseudorandom-generators.llms.md#def-pseudorandom-distribution), how they would [replace the coins of an algorithm](pseudorandom-generators.llms.md#thm-generator-derandomizes), and how hard functions give them
- [Hardness amplification](hardness-amplification.llms.md): how to turn a function that is [hard on a few inputs](hardness-amplification.llms.md#def-hard-on-share) into one that small circuits [barely compute better than a coin toss does](hardness-amplification.llms.md#thm-yao-xor)
- [Randomness extractors](extractors.llms.md): how to turn [biased and dependent bits](extractors.llms.md#def-weak-source) into nearly uniform ones with the help of [a short seed](extractors.llms.md#def-extractor)
- [One-way functions and cryptography](cryptography.llms.md): functions that are [fast to compute and hard to invert](cryptography.llms.md#def-one-way-function), and how they give [a cipher with a short key](cryptography.llms.md#thm-stream-cipher-hides)
- [The PCP theorem](pcp-theorem.llms.md): proofs that a [verifier](pcp-theorem.llms.md#def-pcp-verifier) checks by reading a few [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), and [a test for linear functions](pcp-theorem.llms.md#thm-linearity-test)
- [Hardness of approximation](hardness-of-approximation.llms.md): how the [PCP theorem](pcp-theorem.llms.md#thm-pcp) shows that [some best answers cannot be approached](hardness-of-approximation.llms.md#prp-gap-rules-out-approximation) unless P equals NP
- [Average-case complexity](average-case-complexity.llms.md): what it means to be [fast on random inputs](average-case-complexity.llms.md#def-average-polynomial-time), and [a problem that is as hard on average as any other](average-case-complexity.llms.md#thm-bounded-halting-complete) in [distNP](average-case-complexity.llms.md#def-dist-np)
- [Random constraint satisfaction problems](random-csps.llms.md): [random formulas](random-csps.llms.md#def-random-three-cnf) and the [satisfiability threshold](random-csps.llms.md#def-satisfiability-threshold), where their [solutions](random-csps.llms.md#def-formula-solution) disappear
- [Streaming algorithms](streaming.llms.md): what a program can compute about [data that it reads once](streaming.llms.md#def-streaming-algorithm), why an exact [count of distinct items](streaming.llms.md#def-distinct-count) needs a lot of memory, and [a random algorithm](streaming.llms.md#def-kmv) that estimates it with little
- [Sketched least squares](sketched-least-squares.llms.md): how a [sparse embedding matrix](sketched-least-squares.llms.md#def-sparse-embedding) compresses the rows of a large regression, and why [the solution of the small problem](sketched-least-squares.llms.md#cor-sketched-least-squares) fits the full data well
- [Kolmogorov complexity](kolmogorov-complexity.llms.md): the length of the shortest program that prints a string, why most strings are incompressible and no program computes it, and how its average per symbol approaches Shannon [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy)
- [Communication complexity](communication-complexity.llms.md): the number of bits that two parties must send each other to compute a function of both their inputs, why testing two inputs for [equality](communication-complexity.llms.md#def-equality-function) costs so many, what that says about the memory of an algorithm that reads its data once, and which statistics of a [data set on two machines](communication-complexity.llms.md#def-split-data-set) need few bits
- [Information complexity](information-complexity.llms.md): how much two parties must learn about each other’s inputs to compute a function of both, and why this amount adds up exactly over [many input pairs](information-complexity.llms.md#def-k-fold-version)

Information theory has its own library, [*Information Theory for Data Science*](https://morrison-lab.github.io/itds/). Results that connect the two live in the library that holds their main statement, and the other links to them.

## Starting materials

These notes are written fresh, but they draw on the following books and Stanford course pages.

- *Computational Complexity: A Modern Approach* ([Arora and Barak 2009](#ref-arora2009computational)), the main starting point for complexity theory. A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).
- [CS154: Introduction to the Theory of Computation](https://theory.stanford.edu/~liyang/teaching/computability.html) (Omer Reingold and Li-Yang Tan), which covers automata, computability and complexity, using Michael Sipser’s *Introduction to the Theory of Computation*, with lecture slides and videos.
- [CS154: Introduction to Automata and Complexity Theory](https://theory.stanford.edu/~rajeev/cs154.html) (Spring 2009, with Rajeev Motwani among the course staff), with handouts, homework and a reading list.
- [*Introduction to Automata Theory, Languages, and Computation*](http://infolab.stanford.edu/~ullman/ialc.html) (Jeff Ullman’s home page for the book), the textbook the 2009 CS154 page links. The page has solutions to starred exercises, errata, slides, and past CS154 course materials.
- [CS254: Computational Complexity](https://theory.stanford.edu/~liyang/teaching/complexity.html) (Li-Yang Tan), which covers space complexity, the polynomial hierarchy, randomized and non-uniform computation, and interactive proofs. It uses Arora and Barak and Avi Wigderson’s *Mathematics and Computation*, and links a reading for each lecture.

## Using these notes in another site

Course sites link to these pages by URL. They do not include this repository as a git submodule. A host site that keeps a copy of this repository at its root, named `acc`, can still include fragments with paths that start with `acc/`. This site includes its own fragments the same way, through an `acc` symlink that points at the repository root.

Quarto resolves `@id` cross-references only within one rendered page, so a host site that links to a result here uses an explicit link to the page and anchor.

## References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Back to top
