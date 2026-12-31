# Hardness of approximation

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 02:54:18 (PST)

[An approximation algorithm](approximation-algorithms.llms.md#def-approximation-algorithm) gets close to the best answer of an [NP-hard](reductions.llms.md#def-np-complete) problem. For some problems it can come as close as we like, and for others there is a limit. Such limits come from the [PCP theorem](pcp-theorem.llms.md#thm-pcp). It is equivalent to [a gap between the values of constraint systems](#thm-pcp-constraints), and that gap carries over to [formulas](#thm-gap-three-cnf) and [independent sets](#cor-independent-set-hard).

# 1 Systems of constraints

> **NOTE:**
>
> **Definition 1 (System of constraints)** Let $q$, $m$, and $n$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). A $q$-constraint system on $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) $u_1, \dots, u_n$ is a list of $m$ *constraints*. Each constraint is true or false, and depends on at most $q$ of the bits. This definition is adapted from Arora and Barak ([2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 2 (Value of a system of constraints)** Let $\phi$ be a $q$-constraint system with $m$ constraints on $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), and let $N_\phi(u)$ be the number of constraints that are true for the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $u$. The **value** of $\phi$ is the largest share of the constraints that one string makes true:
>
> $$\text{val}(\phi) = \max_{u \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n} \frac{N_\phi(u)}{m}
> \tag{1}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 1 (Neighbors that must differ around a cycle)** Put five [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) around a circle, with one constraint for each pair of neighbors: the two bits differ. This $2$-constraint system has five constraints. [Figure 1](#fig-five-cycle) shows a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) that makes four of them true. No string makes all five true, because the bits would alternate around the circle, and five is [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd). So the [value](#def-constraint-system-value) of the system is $4/5$.
>
> Show code
>
> ``` downlit
> angle <- 2 * pi * (0:4) / 5
> corners <- tibble::tibble(
>   x = sin(angle), y = cos(angle), bit = c(0, 1, 0, 1, 0)
> )
> following <- corners[c(2:5, 1), ]
> sides <- tibble::tibble(
>   x = corners$x, y = corners$y,
>   x_end = following$x, y_end = following$y,
>   equal = corners$bit == following$bit
> )
>
> ggplot2::ggplot(corners, ggplot2::aes(x, y)) +
>   ggplot2::geom_segment(
>     ggplot2::aes(xend = x_end, yend = y_end, linetype = equal),
>     data = sides
>   ) +
>   ggplot2::geom_point(size = 9, shape = 21, fill = "white") +
>   ggplot2::geom_text(ggplot2::aes(label = bit)) +
>   ggplot2::coord_equal(clip = "off") +
>   ggplot2::theme_void() +
>   ggplot2::theme(legend.position = "none")
> ```
>
> [![A pentagon with a bit at each corner. Clockwise from the top the bits are 0, 1, 0, 1, and 0. Four sides are solid, and the side between the last 0 and the first 0 is dashed.](hardness-of-approximation_files/figure-html/fig-five-cycle-1.png)](hardness-of-approximation_files/figure-html/fig-five-cycle-1.png "Figure 1: Five bits in a cycle. A solid line joins two neighbors that differ, and the dashed line joins two that are equal.")
>
> Figure 1: Five bits in a cycle. A solid line joins two neighbors that differ, and the dashed line joins two that are equal.

> **NOTE:**
>
> **Definition 3 (Conjunctive normal form with short clauses)** A *literal* is a variable or its negation, and a *clause* is an OR of one or more literals. A [formula](reductions.llms.md#def-sat) is a **3-CNF formula** if it is an AND of clauses with at most three literals each ([Wikipedia contributors 2026a](#ref-wikipedia_conjunctive_normal_form)). It is also a $3$-constraint system, whose constraints are the clauses. So it has a [value](#def-constraint-system-value), which is $1$ if some assignment makes the formula true.

> **NOTE:**
>
> **Example 2 (A formula that always misses one clause of eight)** On three variables there are eight clauses of three different variables, one for each choice of negations. Take the [3-CNF formula](#def-three-cnf-formula) with all eight. In [Figure 2](#fig-eight-clauses) each assignment makes exactly one clause false. So the [value](#def-constraint-system-value) of the formula is $7/8$.
>
> Show code
>
> ``` downlit
> bits <- expand.grid(z = 0:1, y = 0:1, x = 0:1)
> assignment <- paste0(bits$x, bits$y, bits$z)
> literal <- function(name, bit) {
>   ifelse(bit == 1, paste("not", name), name)
> }
> clause <- paste(
>   literal("x", bits$x), "or",
>   literal("y", bits$y), "or", literal("z", bits$z)
> )
> grid <- tidyr::expand_grid(row = 1:8, column = 1:8)
> grid$clause <- factor(clause[grid$row], levels = rev(clause))
> grid$assignment <- assignment[grid$column]
> grid$result <- ifelse(grid$row == grid$column, "false", "true")
>
> ggplot2::ggplot(grid, ggplot2::aes(assignment, clause)) +
>   ggplot2::geom_tile(ggplot2::aes(fill = result), color = "gray") +
>   ggplot2::scale_fill_manual(values = c("black", "white")) +
>   ggplot2::coord_equal() +
>   ggplot2::labs(
>     x = "values of x, y, and z", y = "clause", fill = "clause is"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![A grid of 8 clauses by 8 assignments. Each row and each column has one black square. The black squares form a diagonal from the top left to the bottom right.](hardness-of-approximation_files/figure-html/fig-eight-clauses-1.png)](hardness-of-approximation_files/figure-html/fig-eight-clauses-1.png "Figure 2: The eight clauses on three variables, and the assignment that makes each one false (black).")
>
> Figure 2: The eight clauses on three variables, and the assignment that makes each one false (black).

> **NOTE:**
>
> **Proposition 1 (A random assignment makes seven eighths of the clauses true on average)** Let $\phi$ be a [3-CNF formula](#def-three-cnf-formula) with $m$ clauses, each on three different variables, and let $N_\phi(u)$ be the number of clauses that an assignment $u$ makes true. Draw an assignment $U$ [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice). The [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) share of true clauses is seven eighths:
>
> $${\mathbb{E}\mathopen{}\left[\frac{N_\phi(U)}{m}\right]\mathclose{}} = \frac{7}{8}
> \tag{2}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. A clause on three different variables is false for only one of the eight choices of their values. So it is true with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $7/8$. The number of true clauses is a sum of $m$ indicators, one per clause. The [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of a sum is the sum of the expectations, which is $7m/8$.

> **NOTE:**
>
> **Example 3 (The average for two clauses)** Take the [formula](reductions.llms.md#def-sat) with the two clauses ($x$ OR $y$ OR $z$) and (NOT $x$ OR $y$ OR $z$).
>
> - If $y$ or $z$ is true, both clauses are true. Six of the eight assignments are of this kind.
> - If $y$ and $z$ are both false, one clause is true. Two assignments are of this kind.
>
> The average share of true clauses is the number that [Proposition 1](#prp-random-assignment) gives:
>
> $$\frac{1}{8} \mathopen{}\left(6 \cdot 1 + 2 \cdot\frac{1}{2}\right)\mathclose{} = \frac{7}{8}
> \tag{3}$$

> **NOTE:**
>
> *Remark 1* (No such formula has a value below seven eighths). Some assignment does at least as well as the average in [Proposition 1](#prp-random-assignment). So every [3-CNF formula](#def-three-cnf-formula) whose clauses have three different variables has a [value](#def-constraint-system-value) of at least $7/8$. The formula in [Example 2](#exm-eight-clauses) shows that this bound cannot be raised.

# 2 Gaps between values

> **NOTE:**
>
> **Definition 4 (Approximating the value of a system)** Let $0 < \rho$ and $\rho \le 1$. An [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $\rho$-approximates the value of a kind of [constraint system](#def-constraint-system) if it [runs in polynomial time](p-and-np.llms.md#def-runs-in-time) and turns each such system $\phi$ into a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $A(\phi)$ whose share of true constraints is at least $\rho$ times the [value](#def-constraint-system-value):
>
> $$\frac{N_\phi(A(\phi))}{m} \ge \rho \cdot\text{val}(\phi)
> \tag{4}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 4 (The better of two constant assignments)** Take a [3-CNF formula](#def-three-cnf-formula). Try two assignments: all true, and all false. Each clause has a [literal](#def-three-cnf-formula), and one of the two assignments makes that literal true. So one of them makes at least half of the clauses true. Returning the better one $\frac{1}{2}$-approximates the value.

> **NOTE:**
>
> **Definition 5 (NP-hard gap)** Let $0 < \rho$ and $\rho \le 1$. A kind of [constraint system](#def-constraint-system) has an **NP-hard gap** below $\rho$ if for every problem $L$ in [NP](p-and-np.llms.md#def-class-np) there is a function $f$, computable in [polynomial time](p-and-np.llms.md#def-runs-in-time), that turns each input $x$ into such a system, whose [value](#def-constraint-system-value) is $1$ or below $\rho$:
>
> $$\begin{aligned}
> \text{val}(f(x)) &= 1 &&\quad \text{if } x \in L, \\
> \text{val}(f(x)) &< \rho &&\quad \text{if } x \notin L
> \end{aligned}
> \tag{5}$$
>
> ([Wikipedia contributors 2026b](#ref-wikipedia_gap_reduction); adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 5 (An ordinary reduction leaves no gap)** Take a [reduction](reductions.llms.md#def-reduction) from a problem $L$ to [formulas](reductions.llms.md#def-sat), and let $f(x)$ have $1000$ clauses. For $x \notin L$, the reduction only promises that the formula cannot be made true. One false clause is enough, so the [value](#def-constraint-system-value) may be $0.999$. A function for an [NP-hard gap](#def-np-hard-gap) below $0.9$ promises much more, as [Figure 3](#fig-np-hard-gap) shows: more than $100$ clauses are false for every assignment.
>
> Show code
>
> ``` downlit
> bars <- tibble::tibble(
>   kind = c("ordinary reduction", "NP-hard gap below 0.9"),
>   end = c(0.999, 0.9)
> )
>
> ggplot2::ggplot(bars, ggplot2::aes(y = kind)) +
>   ggplot2::geom_segment(
>     ggplot2::aes(x = 0, xend = end, color = "x outside L"),
>     linewidth = 4
>   ) +
>   ggplot2::geom_point(
>     ggplot2::aes(x = 1, color = "x in L"), size = 4
>   ) +
>   ggplot2::labs(x = "value of the system", y = NULL, color = NULL) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two number lines from 0 to 1. On both, inputs in L have a single point at 1. For an ordinary reduction, the bar for inputs outside L reaches almost to 1. For an NP-hard gap, that bar ends at 0.9.](hardness-of-approximation_files/figure-html/fig-np-hard-gap-1.png)](hardness-of-approximation_files/figure-html/fig-np-hard-gap-1.png "Figure 3: Values that the system f(x) can have.")
>
> Figure 3: Values that the system $f(x)$ can have.

> **NOTE:**
>
> **Proposition 2 (No algorithm approximates a value past an NP-hard gap, unless P equals NP)** Suppose that a kind of [constraint system](#def-constraint-system) has an [NP-hard gap](#def-np-hard-gap) below $\rho$. If an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $\rho$-approximates its value, then every problem in [NP](p-and-np.llms.md#def-class-np) can be solved in [polynomial time](p-and-np.llms.md#def-runs-in-time):
>
> $$\mathrm{P}= \mathrm{NP}
> \tag{6}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $L$ be a problem in [NP](p-and-np.llms.md#def-class-np). [Definition 5](#def-np-hard-gap) gives a function $f$ for it. On input $x$, first compute the system $f(x)$. Then run the [approximation algorithm](#def-maximization-approximation) on it. Accept if the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) it returns makes a share of at least $\rho$ of the constraints true.
>
> - If $x \in L$, the [value](#def-constraint-system-value) of the system is $1$, so the string reaches the share $\rho$.
> - If $x \notin L$, the value is below $\rho$, so no string reaches that share.
>
> Every step takes [polynomial time](p-and-np.llms.md#def-runs-in-time), so $L$ is in [the class P](p-and-np.llms.md#def-class-p).

> **NOTE:**
>
> **Example 6 (Counting true constraints decides the problem)** Suppose that a kind of [constraint system](#def-constraint-system) has an [NP-hard gap](#def-np-hard-gap) below $0.9$, and that an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $0.9$-approximates its value. Let $L$ be a problem in [NP](p-and-np.llms.md#def-class-np), and take an input $x$ whose system $f(x)$ has $1000$ constraints.
>
> - If $x \in L$, the algorithm returns a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) that makes at least $900$ constraints true.
> - If $x \notin L$, every string makes fewer than $900$ true.
>
> So counting the true constraints tells whether $x$ is in $L$.

# 3 Verifiers as constraint systems

> **NOTE:**
>
> **Theorem 1 (The PCP theorem is equivalent to an NP-hard gap for constraint systems)** Two statements are equivalent:
>
> - Every problem in [NP](p-and-np.llms.md#def-class-np) has a [verifier](pcp-theorem.llms.md#def-pcp-verifier) that draws $O(\log {\mathopen{}\left|x\right|\mathclose{}})$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) on an input $x$ and reads a constant number of bits, as the [PCP theorem](pcp-theorem.llms.md#thm-pcp) says.
> - For some constant number $q$ of bits and some constant ratio $\rho$ less than one, $\rho < 1$, the $q$-constraint systems have an [NP-hard gap](#def-np-hard-gap) below $\rho$.
>
> In symbols, the first statement is
>
> $$\mathrm{NP}= \text{PCP}(\log_2 n, 1),
> \tag{7}$$
>
> and it holds if and only if such a gap exists. One half of that equation holds without any gap: [every problem in PCP](pcp-theorem.llms.md#thm-pcp-log-in-np)$(\log_2 n, 1)$ is in NP. This theorem is adapted from Arora and Barak ([2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. **From checks to constraints.** The constant number of [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) may differ from problem to problem, so take one [NP-complete problem](reductions.llms.md#def-np-complete) $L_0$, such as [SAT](reductions.llms.md#thm-cook-levin). Let $V$ be such a [verifier](pcp-theorem.llms.md#def-pcp-verifier) for $L_0$, which reads at most $q$ bits. Fix an input $x$. Each draw $r$ of the verifier gives one constraint on the proof: the verifier accepts if it draws $r$. The positions that it reads depend only on $x$ and $r$, so the constraint depends on at most $q$ bits of the proof. The [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $u$ of the system holds the bits at the positions that some draw reads. The number of draws is $2^{O(\log {\mathopen{}\left|x\right|\mathclose{}})}$, which is at most a polynomial in the length of $x$, so the whole list can be computed in [polynomial time](p-and-np.llms.md#def-runs-in-time). The share of true constraints is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $V$ accepts the proof.
>
> - If $x \in L_0$, some proof is always accepted, so the [value](#def-constraint-system-value) is $1$.
> - If $x \notin L_0$, no proof is accepted with probability above $1/2$, so the value is below $3/4$.
>
> For any other problem $L$ in NP, first apply a [reduction](reductions.llms.md#def-reduction) from $L$ to $L_0$, and then build the system for its output. So the same $q$ and the same $\rho = 3/4$ work for every $L$.
>
> **From constraints to checks.** Let $f$ be the function for a problem $L$ from [Definition 5](#def-np-hard-gap). The new verifier stores the answers for inputs of one bit, because it may draw no bits there. On a longer input $x$, it computes the system $f(x)$. It treats its proof as the string $u$. Let $m$ be the number of constraints, and let $2^k$ be the smallest power of two with $m \le 2^k$. The verifier draws $k$ bits, which give a number from $1$ to $2^k$. Call that number $j$. If $j \le m$, the verifier checks constraint $j$, which takes at most $q$ reads. Otherwise it accepts.
>
> - If $x \in L$, some $u$ makes every constraint true, and it is always accepted.
> - If $x \notin L$, every $u$ makes more than $(1 - \rho) m$ constraints false. Since $2^k < 2m$, the verifier rejects with probability above $(1 - \rho)/2$.
>
> Repeat the check for $t$ rounds with fresh draws, and accept if every round accepts. For $x \notin L$, the rounds are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so all of them accept with a probability that shrinks with $t$:
>
> $${\Pr\mathopen{}\left(\text{all } t \text{ rounds accept}\right)\mathclose{}} < \mathopen{}\left(1 - \frac{1 - \rho}{2}\right)\mathclose{}^t.
> \tag{8}$$
>
> Some constant $t$ makes the right side at most $1/2$. The $t$ rounds draw $t k$ bits, which is $O(\log {\mathopen{}\left|x\right|\mathclose{}})$ because $m$ is at most a polynomial in the length of $x$. They read at most $t q$ bits, which is a constant number.

> **NOTE:**
>
> **Example 7 (One object with two names)** [Table 1](#tbl-pcp-constraints) matches the parts of a [verifier](pcp-theorem.llms.md#def-pcp-verifier) with those of its [constraint system](#def-constraint-system), following the proof of [Theorem 1](#thm-pcp-constraints).
>
> | [verifier](pcp-theorem.llms.md#def-pcp-verifier) | [constraint system](#def-constraint-system) |
> |:---|:---|
> | proof | [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $u$ |
> | length of the proof | number of [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) $n$ |
> | one draw | one constraint |
> | number of random bits | $\log_2$ of the number of constraints |
> | number of bits read | $q$ |
> | [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of accepting a proof | share of constraints that $u$ makes true |
>
> Table 1: A verifier and its constraint system.
>
> The verifier that [reads one clause of a formula](pcp-theorem.llms.md#exm-read-one-clause) is the simplest case: its constraint system is the formula itself.

> **NOTE:**
>
> *Remark 2* (Too many random bits give too many constraints). The [verifier that reads 168 bits of a long proof](pcp-theorem.llms.md#thm-np-long-proofs) also gives a [constraint system](#def-constraint-system), with $q = 168$ and a gap. But it draws polynomially many [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), not logarithmically many, so the system has exponentially many constraints. No [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) can list them in [polynomial time](p-and-np.llms.md#def-runs-in-time). The [PCP theorem](pcp-theorem.llms.md#thm-pcp) needs both few reads and few random bits.

# 4 Formulas with short clauses

> **NOTE:**
>
> **Proposition 3 (A long clause is equivalent to several short ones with new variables)** Let $C$ be an OR of $k$ [literals](#def-three-cnf-formula) $a_1, \dots, a_k$, where the number $k$ is more than three: $k > 3$. There is a [3-CNF formula](#def-three-cnf-formula) of $k - 2$ clauses, with $k - 3$ new variables $y_1, \dots, y_{k-3}$:
>
> $$\begin{aligned}
> &(a_1 \operatorname{OR}a_2 \operatorname{OR}y_1) \\
> &(\text{NOT } y_{j-1} \operatorname{OR}a_{j+1} \operatorname{OR}y_j) \quad \text{for } j = 2, \dots, k - 3 \\
> &(\text{NOT } y_{k-3} \operatorname{OR}a_{k-1} \operatorname{OR}a_k)
> \end{aligned}
> \tag{9}$$
>
> For $k = 4$ the range of $j$ is empty, and only the first and the last clause remain. Some values of the new variables make all the clauses true if and only if $C$ is true. This result is adapted from Arora and Barak ([2009, chap. 2](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. *If* $C$ is true, some [literal](#def-three-cnf-formula) $a_i$ is true. Set the new variables of the clauses before the one with $a_i$ to true, and all others to false. Each clause before it holds through its last new variable, and each clause after it through its negated one.
>
> *If* $C$ is false, every $a_i$ is false. Suppose that all the clauses were true. Then the first clause needs $y_1$ to be true. In each middle clause, a true $y_{j-1}$ forces $y_j$ to be true, so $y_{k-3}$ is true. But the last clause needs $y_{k-3}$ to be false, a contradiction.

> **NOTE:**
>
> **Example 8 (A clause with five literals)** By the rule in [Proposition 3](#prp-split-clause), the clause ($a$ OR $b$ OR $c$ OR $d$ OR $e$) becomes three clauses:
>
> $$\begin{aligned}
> &(a \operatorname{OR}b \operatorname{OR}y_1) \\
> &(\text{NOT } y_1 \operatorname{OR}c \operatorname{OR}y_2) \\
> &(\text{NOT } y_2 \operatorname{OR}d \operatorname{OR}e)
> \end{aligned}
> \tag{10}$$
>
> Suppose that only $d$ is true. Then setting $y_1$ and $y_2$ to true makes all three clauses true. Suppose instead that only $a$ is true. Then setting both to false makes all three clauses true.

> **NOTE:**
>
> **Theorem 2 (Formulas with three literals per clause have an NP-hard gap)** There is a constant ratio $\rho$ less than one, $\rho < 1$, for which the [3-CNF formulas](#def-three-cnf-formula) have an [NP-hard gap](#def-np-hard-gap) below $\rho$:
>
> $$\begin{aligned}
> \text{val}(f(x)) &= 1 &&\quad \text{if } x \in L, \\
> \text{val}(f(x)) &< \rho &&\quad \text{if } x \notin L
> \end{aligned}
> \tag{11}$$
>
> for every problem $L$ in [NP](p-and-np.llms.md#def-class-np) and some function $f$ that is computable in [polynomial time](p-and-np.llms.md#def-runs-in-time). Arora et al. ([1998](#ref-arora1998proof)) proved this theorem, and the proof here is adapted from Arora and Barak ([2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. The [PCP theorem](pcp-theorem.llms.md#thm-pcp) and [Theorem 1](#thm-pcp-constraints) give constants $q$ and $\rho_0$, with $\rho_0 < 1$, for which the $q$-constraint systems have an [NP-hard gap](#def-np-hard-gap) below $\rho_0$. We can take $q \ge 3$. A constraint that depends on no [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) can be read as one that depends on a single bit. Turn each constraint of such a system into short clauses, in two steps:
>
> 1.  For each of the at most $2^q$ settings of its bits that make the constraint false, take the clause that is false for this setting only. The constraint is the AND of these clauses.
> 2.  Split each clause that has more than three [literals](#def-three-cnf-formula), [with new variables](#prp-split-clause). It becomes fewer than $q$ clauses.
>
> If no constraint can be false, the two steps give no clause, and we take one clause that can be made true instead. So $m$ constraints become $M$ clauses, where
>
> $$M \le q \, 2^q \, m.
> \tag{12}$$
>
> - If one [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) makes all constraints true, then the new variables can be set to make all clauses true, so the [value](#def-constraint-system-value) stays $1$.
> - If every string makes more than $(1 - \rho_0) m$ constraints false, then each false constraint has a false clause, whatever the new variables are.
>
> In the second case, the share of false clauses is large enough for a gap:
>
> $$\frac{(1 - \rho_0) m}{M} \ge \frac{1 - \rho_0}{q \, 2^q}.
> \tag{13}$$
>
> So the value is below $\rho$ if we set
>
> $$\rho = 1 - \frac{1 - \rho_0}{q \, 2^q}.
> \tag{14}$$

> **NOTE:**
>
> **Example 9 (Two clauses for two equal bits)** Take the constraint that two [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) $u_1$ and $u_2$ are equal. Two settings make it false: $u_1 = 1$ with $u_2 = 0$, and $u_1 = 0$ with $u_2 = 1$. Step 1 of the proof of [Theorem 2](#thm-gap-three-cnf) gives one clause for each setting:
>
> $$(\text{NOT } u_1 \operatorname{OR}u_2) \text{ AND } (u_1 \operatorname{OR}\text{NOT } u_2)
> \tag{15}$$
>
> Neither clause has more than three [literals](#def-three-cnf-formula), so step 2 leaves them as they are. If the two bits differ, one of the two clauses is false. So an unequal pair turns one false constraint out of one into one false clause out of two. This kind of loss is why the gap for [formulas](reductions.llms.md#def-sat) is narrower than the gap that the proof starts from.

> **NOTE:**
>
> *Remark 3* (Seven eighths is the exact limit). The proof of [Theorem 2](#thm-gap-three-cnf) gives a constant $\rho$ very close to $1$. Håstad ([2001](#ref-hastad2001optimal)) proved the [NP-hard gap](#def-np-hard-gap) below every $\rho > 7/8$, even for clauses with three different variables. For those [formulas](reductions.llms.md#def-sat), [a greedy choice of the variables](#cor-fix-variables) reaches seven eighths. So unless P equals NP, no [polynomial-time](p-and-np.llms.md#def-runs-in-time) [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) has a better guarantee than the average of a random assignment.

# 5 Independent sets

> **NOTE:**
>
> **Theorem 3 (The largest independent set counts the clauses that can be true together)** Every [3-CNF formula](#def-three-cnf-formula) $\phi$ with $m$ clauses and [value](#def-constraint-system-value) $\text{val}(\phi)$ can be turned in [polynomial time](p-and-np.llms.md#def-runs-in-time) into a [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-simple-graph) $G$, whose largest [independent set](p-and-np.llms.md#def-indset) has $\alpha(G)$ vertices, one for each clause that a best assignment makes true:
>
> $$\alpha(G) = \text{val}(\phi) \cdot m
> \tag{16}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Give $G$ one vertex for each [literal](#def-three-cnf-formula) in each clause. Join two vertices if they are in the same clause, or if one is the negation of the other.
>
> **From an assignment to a set.** Take an assignment that makes $k$ clauses true, and pick one true literal in each of those clauses. No two of these $k$ vertices share a clause or contradict each other, so they form an [independent set](p-and-np.llms.md#def-indset).
>
> **From a set to an assignment.** Take an independent set of $k$ vertices. They are in $k$ different clauses, and no two contradict each other. So one assignment makes all $k$ literals true, and with them $k$ clauses.
>
> So the largest $k$ is the same for both.

> **NOTE:**
>
> **Example 10 (Four clauses that cannot all be true)** [Figure 4](#fig-clauses-to-independent-set) shows the [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-simple-graph) from [Theorem 3](#thm-clauses-to-independent-set) for the [formula](reductions.llms.md#def-sat)
>
> $$\begin{aligned}
> &(x \operatorname{OR}y) \text{ AND } (x \operatorname{OR}\text{NOT } y) \\
> &\text{AND } (\text{NOT } x \operatorname{OR}y) \text{ AND } (\text{NOT } x \operatorname{OR}\text{NOT } y).
> \end{aligned}
> \tag{17}$$
>
> Each assignment makes three of the four clauses true, and no [independent set](p-and-np.llms.md#def-indset) has more than three vertices.
>
> Show code
>
> ``` downlit
> ggplot2::ggplot(spots, ggplot2::aes(x, y)) +
>   ggplot2::geom_segment(
>     ggplot2::aes(xend = x_end, yend = y_end, linetype = joins),
>     data = clause_edges, color = "gray40"
>   ) +
>   ggplot2::geom_label(
>     ggplot2::aes(label = label, fill = picked), show.legend = FALSE
>   ) +
>   ggplot2::scale_fill_manual(values = c("white", "gold")) +
>   ggplot2::scale_linetype_manual(values = c("dashed", "solid")) +
>   ggplot2::expand_limits(x = c(-0.5, 5.5), y = c(-0.5, 3.5)) +
>   ggplot2::labs(linetype = "vertices joined by") +
>   ggplot2::theme_void() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Eight vertices in four pairs, one pair per clause. A solid line joins the two vertices of each pair. Dashed lines join every x to every not x, and every y to every not y. Three vertices are filled: x in the first clause, x in the second, and y in the third.](hardness-of-approximation_files/figure-html/fig-clauses-to-independent-set-1.png)](hardness-of-approximation_files/figure-html/fig-clauses-to-independent-set-1.png "Figure 4: The graph of a formula with four clauses. The filled vertices are an independent set, and make three clauses true with x and y both true.")
>
> Figure 4: The graph of a formula with four clauses. The filled vertices are an independent set, and make three clauses true with $x$ and $y$ both true.

> **NOTE:**
>
> **Corollary 1 (Nearly largest independent sets are NP-hard to find)** Take the constant ratio $\rho$ from [Theorem 2](#thm-gap-three-cnf), which is less than one: $\rho < 1$. Suppose that a [polynomial-time](p-and-np.llms.md#def-runs-in-time) [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) finds, in every [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-simple-graph) $G$, an [independent set](p-and-np.llms.md#def-indset) $S$ that is nearly largest:
>
> $${\mathopen{}\left|S\right|\mathclose{}} \ge \rho \cdot\alpha(G).
> \tag{18}$$
>
> Then P equals NP. This result is adapted from Arora and Barak ([2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Run the [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) on the [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-simple-graph) of a [3-CNF formula](#def-three-cnf-formula) with $m$ clauses. The proof of [Theorem 3](#thm-clauses-to-independent-set) turns the set $S$ into an assignment that makes at least $\rho \cdot\alpha(G)$ clauses true. That number is $\rho \cdot\text{val}(\phi) \cdot m$. So the two steps together $\rho$-approximate the value of 3-CNF formulas. [Proposition 2](#prp-gap-rules-out-approximation) then says that P equals NP.

> **NOTE:**
>
> **Example 11 (The size of a set separates two kinds of formulas)** Take a [3-CNF formula](#def-three-cnf-formula) with $1000$ clauses, and let $G$ be its [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-simple-graph). Suppose that $\rho = 0.99$.
>
> - If some assignment makes all clauses true, the largest [independent set](p-and-np.llms.md#def-indset) of $G$ has $1000$ vertices. The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) in [Corollary 1](#cor-independent-set-hard) finds one with at least $990$.
> - If every assignment makes fewer than $990$ clauses true, no independent set has $990$ vertices.
>
> So the size of the set that the algorithm finds separates the two cases.

> **NOTE:**
>
> *Remark 4* (No constant factor is possible for independent sets). [Corollary 1](#cor-independent-set-hard) rules out only ratios close to $1$. For [independent sets](p-and-np.llms.md#def-indset) much more is true: unless P equals NP, no constant ratio can be reached in [polynomial time](p-and-np.llms.md#def-runs-in-time) at all ([Arora et al. 1998](#ref-arora1998proof)). The [vertex cover problem](approximation-algorithms.llms.md#def-vertex-cover-number) looks similar, because the vertices outside a cover form an independent set. But it has [an algorithm with ratio](approximation-algorithms.llms.md#thm-matching-cover) $2$.

# 6 Exercises

> **NOTE:**
>
> **Exercise 1 (Fixing the variables one at a time)** Let $\phi$ be a [3-CNF formula](#def-three-cnf-formula) whose clauses each have three different variables. An [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) fixes the variables one after another. Each time it takes the value with the larger [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of true clauses, where the remaining variables are drawn [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice).
>
> Show that the final assignment makes at least seven eighths of the clauses true.

> **NOTE:**
>
> *Solution 1*. Let the [formula](reductions.llms.md#def-sat) have $n$ variables and $m$ clauses, and let $E_i$ be the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of true clauses after $i$ of the variables are fixed. [Proposition 1](#prp-random-assignment) gives the start:
>
> $$E_0 = \frac{7}{8} m.
> \tag{19}$$
>
> Before variable $i + 1$ is fixed, it is true or false with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$ each. So $E_i$ is the average of the two expected numbers after fixing it. The larger of the two is at least the average:
>
> $$E_{i + 1} \ge E_i.
> \tag{20}$$
>
> At the end nothing is random, so $E_n$ is the number of true clauses. It is at least $E_0$, which is seven eighths of $m$.
>
> Each expected number is a sum over the clauses, so the whole procedure takes [polynomial time](p-and-np.llms.md#def-runs-in-time).

> **NOTE:**
>
> **Corollary 2 (An algorithm without random bits can make seven eighths of the clauses true)** Some [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) turns every [3-CNF formula](#def-three-cnf-formula) $\phi$ whose $m$ clauses each have three different variables into an assignment $A(\phi)$ with at least seven eighths of the clauses true, in [polynomial time](p-and-np.llms.md#def-runs-in-time). In symbols, with $N_\phi(u)$ for the number of clauses that an assignment $u$ makes true:
>
> $$N_\phi(A(\phi)) \ge \frac{7}{8} m.
> \tag{21}$$

> **NOTE:**
>
> *Proof*. This result is the solution to [Exercise 1](#exr-fix-variables), which starts from the average in [Proposition 1](#prp-random-assignment).

> **NOTE:**
>
> **Example 12 (Three steps for two clauses)** The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) of [Exercise 1](#exr-fix-variables) runs on the [formula](reductions.llms.md#def-sat) of [Example 3](#exm-random-assignment). At the start the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of true clauses is $7/8 + 7/8 = 7/4$.
>
> 1.  For $x$, both values keep that number: one clause becomes true, and the other is true with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $3/4$. Take $x$ true.
> 2.  For $y$, the value true makes both clauses true, and the value false gives $3/2$. Take $y$ true.
> 3.  For $z$, both values give $2$.
>
> The final assignment makes both clauses true, which is at least $7/4$ clauses.

> **NOTE:**
>
> **Exercise 2 (A value that no system can go below)** Let $\phi$ be a $q$-constraint system in which every constraint can be made true by some setting of its [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit).
>
> Find a lower bound on its [value](#def-constraint-system-value) that depends only on $q$.

> **NOTE:**
>
> *Solution 2*. Let $\phi$ be the system in [Exercise 2](#exr-value-lower-bound), whose constraints each depend on at most $q$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). Draw all bits [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice). A constraint depends on at most $q$ of them, and at least one of their at most $2^q$ settings makes it true. So it is true with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $2^{-q}$. The [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) share of true constraints is then also at least $2^{-q}$, and some [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) reaches the average:
>
> $$\text{val}(\phi) \ge 2^{-q}.
> \tag{22}$$
>
> For the clauses of [Example 2](#exm-eight-clauses) this bound is only $1/8$, because it ignores that seven of the eight settings make a clause true.

# Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, 11 and 22](#ref-arora2009computational)): [NP-hard gaps](hardness-of-approximation.llms.md#def-np-hard-gap), their [equivalence with the PCP theorem](hardness-of-approximation.llms.md#thm-pcp-constraints), and stronger results, which this page leaves out. A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).

# References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Arora, Sanjeev, Carsten Lund, Rajeev Motwani, Madhu Sudan, and Mario Szegedy. 1998. “Proof Verification and the Hardness of Approximation Problems.” *Journal of the ACM* 45 (3): 501–55. <https://doi.org/10.1145/278298.278306>.

Håstad, Johan. 2001. “Some Optimal Inapproximability Results.” *Journal of the ACM* 48 (4): 798–859. <https://doi.org/10.1145/502090.502098>.

Wikipedia contributors. 2026a. *Conjunctive Normal Form — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Conjunctive_normal_form>.

Wikipedia contributors. 2026b. *Gap Reduction — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Gap_reduction>.

Back to top
