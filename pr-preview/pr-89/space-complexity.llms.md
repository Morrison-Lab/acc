# Space complexity

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-24 22:48:56 (PST)

[Running time](p-and-np.llms.md#def-running-time) counts the steps of a computation, and [space](#def-space-used) counts the memory cells it uses. The two costs differ because a cell can be used again, and a step cannot. So a machine with little memory can still run for a long time, and [polynomial space](#def-class-pspace) is enough to [decide](models-of-computation.llms.md#def-tm-computes) every problem in [NP](p-and-np.llms.md#def-class-np). In the other direction, a machine that [halts](models-of-computation.llms.md#def-turing-machine) cannot run for longer than the number of different [configurations](#def-configuration) that its memory allows, so every problem that logarithmic space can decide is in [P](p-and-np.llms.md#def-class-p).

# 1 Counting memory cells

> **NOTE:**
>
> **Definition 1 (Space used by a Turing machine)** Let $M$ be a [Turing machine](models-of-computation.llms.md#def-turing-machine) that [halts](models-of-computation.llms.md#def-turing-machine) on every input, and whose input head never moves to the right of the first blank after the input. The **space** that $M$ uses on an input $x$ is the number of cells that its heads visit on all tapes but the input tape:
>
> $$\mathrm{space}_M(x) \stackrel{\text{def}}{=}\sum_{j = 2}^{k} \mathopen{}\left(\text{number of cells of tape } j \text{ that head } j \text{ visits on input } x\right)\mathclose{},
> \tag{1}$$
>
> where $k$ is the number of tapes, and tape 1 is the input tape (adapted from [Arora and Barak 2009, chap. 4](#ref-arora2009computational)).

> **NOTE:**
>
> *Remark 1* (The input tape is free, but the input head is confined). A machine can read its input tape but not write on it, so that tape holds no memory of the computation. Leaving it out of [Equation 1](#eq-space-used) lets a machine use less [space](#def-space-used) than the length of its input.
>
> The position of the input head is a different matter. A head that could move any distance into the blanks after the input could store any number as its distance from the input, at no cost in [Equation 1](#eq-space-used). Stopping the head at the first blank removes that free counter.

> **NOTE:**
>
> **Definition 2 (Runs in space** $S(n)$) Let $S$ be a function from the nonnegative integers to the nonnegative integers. Let $M$ be a [Turing machine](models-of-computation.llms.md#def-turing-machine) that meets the conditions of [Definition 1](#def-space-used): it [halts](models-of-computation.llms.md#def-turing-machine) on every input, and its input head stops at the first blank after the input. $M$ **runs in space** $S(n)$ if the [space](#def-space-used) it uses on each input is at most $S$ of the input’s length:
>
> $$\mathrm{space}_M(x) \le S({\mathopen{}\left|x\right|\mathclose{}})
> \quad \text{for every } x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*
> \tag{2}$$
>
> (adapted from [Arora and Barak 2009, chap. 4](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 1 (Checking a palindrome with three numbers)** The machine in [the palindrome example](models-of-computation.llms.md#exm-palindrome-machine) checks whether its input $x$ is a palindrome by copying $x$ onto a work tape, so it writes $n$ symbols for an input of length $n$. A second machine keeps three numbers in binary instead, each at most $n$:
>
> - the input length $n$;
> - a position $i$, which goes from $1$ to $n$;
> - a counter that the machine uses to walk to a position.
>
> For each $i$, the machine sets the counter to $i$, moves the input head to the leftmost cell, and moves it right while it counts down to $0$, so the head stops on symbol $i$ of $x$. It remembers that symbol in its state, walks to symbol $n + 1 - i$ in the same way, and compares the two. It outputs $0$ at the first mismatch, and $1$ if there is none.
>
> A positive integer that is at most $n$ has at most ${\mathopen{}\left\lceil\log_2 (n + 1)\right\rceil\mathclose{}}$ binary digits, so the machine stores at most $3 {\mathopen{}\left\lceil\log_2 (n + 1)\right\rceil\mathclose{}}$ digits at a time. Each tape also has its start cell, and a head may visit the blank after the digits, so the machine [runs in space](#def-runs-in-space) ${O\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}}$. The saving costs time. The second machine walks along the input about $2n$ times, while the first takes at most $3n + 4$ steps in all.
>
> Show code
>
> ``` downlit
> lengths <- 1:200
> machines <- c("copies the input", "keeps three numbers")
> symbols <- tibble::tibble(
>   length = rep(lengths, times = 2),
>   symbols = c(lengths, 3 * ceiling(log2(lengths + 1))),
>   machine = rep(machines, each = length(lengths))
> )
>
> ggplot2::ggplot(
>   symbols,
>   ggplot2::aes(x = length, y = symbols, linetype = machine)
> ) +
>   ggplot2::geom_line() +
>   ggplot2::labs(
>     x = "input length n",
>     y = "symbols on the work tapes",
>     linetype = "machine"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Two lines against input length n from 1 to 200. The solid line rises steadily from 1 to 200. The dashed line starts above it, crosses it near n equal to 12, and rises in steps to 24.](space-complexity_files/figure-html/fig-palindrome-space-1.png)](space-complexity_files/figure-html/fig-palindrome-space-1.png "Figure 1: Symbols that two palindrome machines write on their work tapes for an input of length n, for n from 1 to 200. The copying machine (solid line) writes n symbols. The counting machine (dashed line) holds three numbers of at most \lceil \log_2 (n + 1) \rceil digits each.")
>
> Figure 1: Symbols that two palindrome machines write on their work tapes for an input of length $n$, for $n$ from 1 to 200. The copying machine (solid line) writes $n$ symbols. The counting machine (dashed line) holds three numbers of at most $\lceil \log_2 (n + 1) \rceil$ digits each.
>
> [Figure 1](#fig-palindrome-space) compares the two. For short inputs the three numbers take more room than the copy, and for long inputs they take far less.

# 2 Space classes and time classes

> **NOTE:**
>
> **Definition 3 (Space complexity class)** Let $S$ be a function from the nonnegative integers to the nonnegative real numbers. The class $\mathrm{DSPACE}\mathopen{}\left(S(n)\right)\mathclose{}$ is the set of [decision problems](p-and-np.llms.md#def-decision-problem) that some [Turing machine](models-of-computation.llms.md#def-turing-machine) [decides](models-of-computation.llms.md#def-tm-computes) while [running in space](#def-runs-in-space) that is [big-O](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o) of $S(n)$:
>
> $$\mathrm{DSPACE}\mathopen{}\left(S(n)\right)\mathclose{} \stackrel{\text{def}}{=}
> {\mathopen{}\left\{L : \text{some machine decides } L \text{ and runs in space } S'(n) = {O\mathopen{}\left(S(n)\right)\mathclose{}}\right\}\mathclose{}},
> \tag{3}$$
>
> where $S'$ may be a different function for each $L$ (adapted from [Arora and Barak 2009, chap. 4](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 2 (Two space classes that hold one problem)** Both machines in [Example 1](#exm-palindromes-log-space) [decide](models-of-computation.llms.md#def-tm-computes) whether a string of length $n$ is a palindrome. The copying machine uses [space](#def-space-used) proportional to $n$, so the problem is in $\mathrm{DSPACE}(n)$. The counting machine [runs in space](#def-runs-in-space) ${O\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}}$, so the same problem is in the smaller class $\mathrm{DSPACE}\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}$.

> **NOTE:**
>
> **Definition 4 (Configuration)** A **configuration** of a [Turing machine](models-of-computation.llms.md#def-turing-machine) $M$ on an input $x$ is everything that determines what $M$ does next:
>
> - the state;
> - the position of every head;
> - the contents of every tape but the input tape.
>
> The input tape never changes, so it is left out (adapted from [Arora and Barak 2009, chap. 4](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 3 (Configurations of a parity machine)** A [Turing machine](models-of-computation.llms.md#def-turing-machine) with two tapes (input and output) [decides](models-of-computation.llms.md#def-tm-computes) whether its input holds an odd number of $1$s:
>
> 1.  Move both heads right, off $\triangleright$, and go to the state *even*.
> 2.  Read the input from left to right, and switch between the states *even* and *odd* at each $1$.
> 3.  At the first blank, write $0$ in the state *even* or $1$ in the state *odd*, and [halt](models-of-computation.llms.md#def-turing-machine).
>
> [Table 1](#tbl-parity-configurations) lists its [configurations](#def-configuration) on the input $10$, with the cells of each tape numbered from $1$.
>
> | step | state   | input head | output head | output tape        |
> |:----:|:--------|:----------:|:-----------:|:-------------------|
> |  0   | *start* |     1      |      1      | $\triangleright$   |
> |  1   | *even*  |     2      |      2      | $\triangleright$   |
> |  2   | *odd*   |     3      |      2      | $\triangleright$   |
> |  3   | *odd*   |     4      |      2      | $\triangleright$   |
> |  4   | *halt*  |     4      |      2      | $\triangleright 1$ |
>
> Table 1: The five configurations of the parity machine on the input $10$, from its start to its halt.
>
> Steps 2 and 3 have the same state and the same output tape, and they are different configurations because the input head has moved.

> **NOTE:**
>
> **Theorem 1 (Time** $T$ gives space $T$, and space $S$ takes time at most exponential in $S$) Let $T$ and $S$ be functions from the nonnegative integers to the nonnegative real numbers, and let $S$ be at least logarithmic, meaning that $S(n) \ge \log_2 n$ for every positive integer $n$. A [time complexity class](computability.llms.md#def-dtime) lies in the [space complexity class](#def-dspace) with the same bound, and a space complexity class lies in a union of time complexity classes with exponential bounds:
>
> $$\begin{aligned}
> {\mathrm{DTIME}\mathopen{}\left(T(n)\right)\mathclose{}} &\subseteq \mathrm{DSPACE}\mathopen{}\left(T(n)\right)\mathclose{}, \\
> \mathrm{DSPACE}\mathopen{}\left(S(n)\right)\mathclose{} &\subseteq \bigcup_{d \ge 1} {\mathrm{DTIME}\mathopen{}\left(2^{d \, S(n)}\right)\mathclose{}}
> \end{aligned}
> \tag{4}$$
>
> (adapted from [Arora and Barak 2009, chap. 4](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. *The first inclusion.* Let a [Turing machine](models-of-computation.llms.md#def-turing-machine) $M$ with $k$ tapes [decide](models-of-computation.llms.md#def-tm-computes) $L$ and [run in time](p-and-np.llms.md#def-runs-in-time) $T'(n) = {O\mathopen{}\left(T(n)\right)\mathclose{}}$. [Space](#def-space-used) is defined only for a machine whose input head stops at the first blank after the input, so change $M$ as follows. Add one work tape. When the input head of $M$ would move right from that first blank, leave it there and move the new tape’s head right instead. That head then records how far into the blanks the input head of $M$ would be, and the input head moves again only after the new head is back on its leftmost cell. The new machine takes the same number of steps as $M$.
>
> A head visits at most one new cell in each step, so in $T'(n)$ steps it visits at most $T'(n) + 1$ cells. $M$ takes at least one step to [halt](models-of-computation.llms.md#def-turing-machine), so $T'(n) \ge 1$. The new machine has $k$ tapes besides the input tape, so the space it uses is at most
>
> $$k \mathopen{}\left(T'(n) + 1\right)\mathclose{} \le 2 k \, T'(n) = {O\mathopen{}\left(T(n)\right)\mathclose{}}.
> \tag{5}$$
>
> *The second inclusion.* Let a machine $M$ with $k$ tapes and an alphabet of $a$ symbols decide $L$ and [run in space](#def-runs-in-space) $S'(n) = {O\mathopen{}\left(S(n)\right)\mathclose{}}$. Fix an input $x$ of length $n \ge 1$, and let $s$ denote $S'(n)$. Every head visits the cell it starts on, so $s$ is at least $1$. Count the [configurations](#def-configuration) that $M$ can reach on $x$:
>
> - There are ${\mathopen{}\left|Q\right|\mathclose{}}$ states.
> - The input head has $n + 2$ possible positions: the start cell, the $n$ input symbols, and the first blank.
> - Each of the other $k - 1$ heads stays within the first $s$ cells of its tape, so it has at most $s$ possible positions.
> - Those first $s$ cells hold at most $a^s$ different strings on each of the $k - 1$ tapes, and every later cell is still blank.
>
> So the number $N$ of configurations that $M$ can reach satisfies
>
> $$\begin{aligned}
> N
> &\le {\mathopen{}\left|Q\right|\mathclose{}} \, (n + 2) \, s^{k - 1} \, a^{(k - 1) s} \\
> &\le {\mathopen{}\left|Q\right|\mathclose{}} \, (n + 2) \, 2^{(k - 1) s} \, a^{(k - 1) s} &&\text{since } s \le 2^s \\
> &= {\mathopen{}\left|Q\right|\mathclose{}} \, (n + 2) \, 2^{(k - 1)(1 + \log_2 a) s} &&\text{since } a = 2^{\log_2 a}.
> \end{aligned}
> \tag{6}$$
>
> A configuration determines the next one. If $M$ were in the same configuration at two different steps, it would repeat the steps between them forever. But $M$ halts on $x$, so all of its configurations are different, and it takes fewer than $N$ steps.
>
> Since $S'(n) = {O\mathopen{}\left(S(n)\right)\mathclose{}}$, there is a constant $c > 0$ with $s \le c \, S(n)$ for every large enough $n$. Since $S(n) \ge \log_2 n$,
>
> $$\begin{aligned}
> n + 2
> &\le 3 n &&\text{since } n \ge 1 \\
> &\le 3 \cdot 2^{S(n)} &&\text{since } n = 2^{\log_2 n}.
> \end{aligned}
> \tag{7}$$
>
> Let $d$ be an integer that is at least $1 + c \, (k - 1)(1 + \log_2 a)$. Then for every large enough $n$, $N \le 3 \, {\mathopen{}\left|Q\right|\mathclose{}} \, 2^{d \, S(n)}$, so $M$ [runs in time](p-and-np.llms.md#def-runs-in-time) ${O\mathopen{}\left(2^{d \, S(n)}\right)\mathclose{}}$ and $L$ is in ${\mathrm{DTIME}\mathopen{}\left(2^{d \, S(n)}\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 4 (Counting the configurations of the parity machine)** The machine in [Example 3](#exm-parity-machine) visits 2 cells of its output tape, so it [runs in space](#def-runs-in-space) $S(n) = 2$, whatever the length of the input. It has $k = 2$ tapes, 4 states, and an alphabet of 4 symbols. Let $N$ be the number of [configurations](#def-configuration) it can reach on an input of length $n$. The first line of [Equation 6](#eq-count-configurations) holds for every bound on the [space](#def-space-used), even one below $\log_2 n$, and it gives
>
> $$N \le 4 \, (n + 2) \cdot 2 \cdot 4^2 = 128 \, (n + 2).
> \tag{8}$$
>
> The machine takes $n + 2$ steps: one for the first move, one for each input symbol, and one to write the answer. So it passes through $n + 3$ configurations, counting the one it starts in. For $n = 2$ that is the 5 configurations in [Table 1](#tbl-parity-configurations), and the bound is 512. The bound is far larger because it counts every combination of state, head positions, and tape contents, and the machine reaches few of them.

> **NOTE:**
>
> *Remark 2* (A machine can be simulated in much less space than its running time). The first inclusion in [Theorem 1](#thm-time-vs-space) is not the best possible. Williams ([2025](#ref-williams2025simulating)) showed that for every function $t$ with $t(n) \ge n$, a [Turing machine](models-of-computation.llms.md#def-turing-machine) that [runs in time](p-and-np.llms.md#def-runs-in-time) $t(n)$ can be simulated in [space](#def-space-used) ${O\mathopen{}\left(\sqrt{t(n) \log_2 t(n)}\right)\mathclose{}}$.

# 3 Classes L and PSPACE

> **NOTE:**
>
> **Definition 5 (The class L)** **L** is the set of [decision problems](p-and-np.llms.md#def-decision-problem) that some [Turing machine](models-of-computation.llms.md#def-turing-machine) [decides](models-of-computation.llms.md#def-tm-computes) in logarithmic [space](#def-space-used):
>
> $$\mathrm{L} \stackrel{\text{def}}{=}\mathrm{DSPACE}\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}
> \tag{9}$$
>
> (adapted from [Arora and Barak 2009, chap. 4](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 5 (Recognizing palindromes is in L)** By [Example 2](#exm-dspace-palindromes), the problem of recognizing palindromes is in $\mathrm{DSPACE}\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}$, which is [L](#def-class-l). The copying machine does not prove that, because the [space](#def-space-used) it uses grows in proportion to $n$.

> **NOTE:**
>
> **Definition 6 (The class PSPACE)** **PSPACE** is the set of [decision problems](p-and-np.llms.md#def-decision-problem) that some [Turing machine](models-of-computation.llms.md#def-turing-machine) [decides](models-of-computation.llms.md#def-tm-computes) in polynomial [space](#def-space-used):
>
> $$\mathrm{PSPACE} \stackrel{\text{def}}{=}\bigcup_{c \ge 1} \mathrm{DSPACE}(n^c)
> \tag{10}$$
>
> ([Arora and Barak 2009, chap. 4](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 6 (Satisfiability is in PSPACE)** A machine can [decide](models-of-computation.llms.md#def-tm-computes) [SAT](reductions.llms.md#def-sat) by trying every assignment of true and false to the variables of the formula. For each assignment, it copies the formula with a truth value in place of each variable, and evaluates the copy one operation at a time.
>
> A formula of length $n$ has at most $n$ variables, so one assignment and one copy take a number of cells polynomial in $n$. The next assignment is written over the last one, in the same cells. So SAT is in [PSPACE](#def-class-pspace).
>
> The formula $(a \text{ OR } b) \text{ AND } (\text{NOT } a)$ has 2 variables, so the machine tries at most 4 assignments. It outputs $1$ when it reaches $a$ false and $b$ true. With 100 variables there may be $2^{100}$ assignments to try, and the machine still stores one at a time.

> **NOTE:**
>
> **Corollary 1 (L is contained in P, and P in PSPACE)** Every problem in [L](#def-class-l) is in [P](p-and-np.llms.md#def-class-p), and every problem in P is in [PSPACE](#def-class-pspace):
>
> $$\mathrm{L} \subseteq \mathrm{P}\subseteq \mathrm{PSPACE}
> \tag{11}$$
>
> ([Arora and Barak 2009, chap. 4](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $L$ be a [decision problem](p-and-np.llms.md#def-decision-problem) in the class $\mathrm{L}$. The bound $S(n) = \log_2 (n + 1)$ is at least $\log_2 n$, so by [Theorem 1](#thm-time-vs-space) some machine [decides](models-of-computation.llms.md#def-tm-computes) $L$ in time ${O\mathopen{}\left(2^{d \log_2 (n + 1)}\right)\mathclose{}}$ for some positive integer $d$. That bound is a polynomial:
>
> $$2^{d \log_2 (n + 1)} = (n + 1)^d = {O\mathopen{}\left(n^d\right)\mathclose{}}.
> \tag{12}$$
>
> Now let $L$ be in P. Some machine decides $L$ in time ${O\mathopen{}\left(n^c\right)\mathclose{}}$ for some positive integer $c$, so $L$ is in ${\mathrm{DTIME}\mathopen{}\left(n^c\right)\mathclose{}}$. By [Theorem 1](#thm-time-vs-space), it is in $\mathrm{DSPACE}(n^c)$, which is contained in [PSPACE](#def-class-pspace).

> **NOTE:**
>
> **Example 7 (Recognizing palindromes is in P and PSPACE)** Recognizing palindromes is in [L](#def-class-l) ([Example 5](#exm-class-l)), so by [Corollary 1](#cor-l-p-pspace) it is also in [P](p-and-np.llms.md#def-class-p) and in [PSPACE](#def-class-pspace). No new machine is needed: the counting machine that proves the first claim proves the other two.

> **NOTE:**
>
> **Theorem 2 (NP is contained in PSPACE)** Every problem in [NP](p-and-np.llms.md#def-class-np) is in [PSPACE](#def-class-pspace):
>
> $$\mathrm{NP}\subseteq \mathrm{PSPACE}
> \tag{13}$$
>
> ([Arora and Barak 2009, chap. 4](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $L$ be in NP, with verifier $V$ and polynomial $q$ as in [the definition of NP](p-and-np.llms.md#def-class-np). On an input $x$, a machine first computes $q({\mathopen{}\left|x\right|\mathclose{}})$. It then tries every string $u \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^{q({\mathopen{}\left|x\right|\mathclose{}})}$ in turn:
>
> 1.  Write $u$ on a work tape, starting with the string of all $0$s.
> 2.  Copy $x$ and $u$ onto another work tape, which stands in for the input tape of $V$, and run $V$ on them, with separate work tapes in place of its work and output tapes. If $V(x, u) = 1$, output $1$ and [halt](models-of-computation.llms.md#def-turing-machine).
> 3.  Erase the copy and everything that $V$ wrote, and move the heads on those tapes back to the start. If $u$ is all $1$s, output $0$ and halt. Otherwise, add $1$ to $u$, read as a binary number, and go back to step 2.
>
> The machine outputs $1$ exactly when some $u$ satisfies $V(x, u) = 1$, which is when $x \in L$.
>
> $V$ [runs in time polynomial](p-and-np.llms.md#def-runs-in-time) in ${\mathopen{}\left|x\right|\mathclose{}}$, so it visits a number of cells polynomial in ${\mathopen{}\left|x\right|\mathclose{}}$ in each run. The runs use the same cells, one run after another, so all $2^{q({\mathopen{}\left|x\right|\mathclose{}})}$ runs together need no more cells than the longest one. Computing $q({\mathopen{}\left|x\right|\mathclose{}})$, storing $u$, and copying $x$ and $u$ take polynomially many more cells. So the machine uses [polynomial space](#def-class-pspace), and $L$ is in [PSPACE](#def-class-pspace).

> **NOTE:**
>
> **Example 8 (Independent set in polynomial space)** [INDSET](p-and-np.llms.md#def-indset) is in [NP](p-and-np.llms.md#def-class-np), with [certificates](p-and-np.llms.md#def-class-np) as long as the input ([an earlier example](p-and-np.llms.md#exm-indset-in-np)). So by [Theorem 2](#thm-np-in-pspace) it is in [PSPACE](#def-class-pspace).
>
> For a graph with 100 vertices, the adjacency matrix alone has $100^2 = 10{,}000$ entries. So the machine in the proof may try more than $2^{10{,}000}$ strings in its search for a certificate, and it stores one of them at a time, in about 10,000 cells.

> **NOTE:**
>
> *Remark 3* (At least one inclusion in the chain is strict). [L](#def-class-l), [P](p-and-np.llms.md#def-class-p), [NP](p-and-np.llms.md#def-class-np), and [PSPACE](#def-class-pspace) form a chain, by [Corollary 1](#cor-l-p-pspace), [Theorem 2](#thm-np-in-pspace), and the [theorem](p-and-np.llms.md#thm-p-subset-np) that P is contained in NP:
>
> $$\mathrm{L} \subseteq \mathrm{P}\subseteq \mathrm{NP}\subseteq \mathrm{PSPACE}.
> \tag{14}$$
>
> An analog of [the time hierarchy theorem](computability.llms.md#thm-time-hierarchy) for [space](#def-space-used) shows that L is not equal to PSPACE ([Arora and Barak 2009, chap. 4](#ref-arora2009computational)). So at least one of the three inclusions is strict. As of 2009, no one had proved which.

# 4 Reachability in little space

> **NOTE:**
>
> **Theorem 3 (Savitch’s algorithm: PATH is in squared logarithmic space)** The [reachability problem PATH](p-and-np.llms.md#def-path) can be [decided](models-of-computation.llms.md#def-tm-computes) in [space](#def-space-used) proportional to the square of the logarithm of the input length:
>
> $$\mathrm{PATH} \in \mathrm{DSPACE}\mathopen{}\left(\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}^2\right)\mathclose{}
> \tag{15}$$
>
> (adapted from [Savitch 1970](#ref-savitch1970relationships)).

> **NOTE:**
>
> *Proof*. Let $G$ be a graph with $m$ vertices, directed or undirected. A *walk* from $u$ to $v$ is a sequence of vertices that starts at $u$ and ends at $v$, in which an edge leads from each vertex to the next. It may visit a vertex more than once. [PATH](p-and-np.llms.md#def-path) asks whether $G$ has a walk from $s$ to $t$, because a walk that repeats no vertex is a path, and cutting out the part between two visits to the same vertex always leaves a shorter walk. Let the input be the matrix followed by $s$ and $t$, each written with ${\mathopen{}\left\lceil\log_2 (m + 1)\right\rceil\mathclose{}}$ digits. The machine first counts the input length $n$, then finds $m$ by trying $1, 2, 3, \dots$ until the length of such an input is at least $n$. If that length is not exactly $n$, the input has the wrong form and the machine outputs $0$. These steps take counters of ${O\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}}$ digits. For vertices $u$ and $v$ and an integer $i \ge 0$, let $R(u, v, i)$ be the statement that $G$ has a walk from $u$ to $v$ with at most $2^i$ edges.
>
> - $R(u, v, 0)$ is true exactly when $u$ is $v$ or $G$ has an edge from $u$ to $v$, which the machine reads from the adjacency matrix on the input tape.
> - For $i \ge 1$, cut a walk of at most $2^i$ edges at its middle vertex $w$. Each half has at most $2^{i - 1}$ edges. So $R(u, v, i)$ is true exactly when some vertex $w$ makes both $R(u, w, i - 1)$ and $R(w, v, i - 1)$ true.
>
> If $G$ has a walk from $s$ to $t$, then a shortest one visits no vertex twice, so it has at most $m - 1$ edges. So the answer to PATH is $R(s, t, \ell)$ with $\ell = {\mathopen{}\left\lceil\log_2 m\right\rceil\mathclose{}}$.
>
> A recursive procedure computes $R(u, v, i)$. It tries each $w$ in turn, and calls itself for the first half and then for the second. While a call at level $i$ waits for a call at level $i - 1$, it must remember $u$, $v$, $w$, $i$, and which half it is checking. Each of the vertices and levels is an integer from $0$ to $m$, so this record takes ${O\mathopen{}\left(\log_2 (m + 1)\right)\mathclose{}}$ cells. Only one call at each level is active at a time, and the second half reuses the cells of the first. There are $\ell + 1$ levels, so the records take
>
> $$(\ell + 1) \cdot {O\mathopen{}\left(\log_2 (m + 1)\right)\mathclose{}} = {O\mathopen{}\left(\mathopen{}\left(\log_2 (m + 1)\right)\mathclose{}^2\right)\mathclose{}}
> \tag{16}$$
>
> cells. Finding an entry of the adjacency matrix takes counters with ${O\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}}$ digits. The input holds the $m \times m$ matrix, so its length $n$ is at least $m$. The total is therefore ${O\mathopen{}\left(\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}^2\right)\mathclose{}}$ cells.

> **NOTE:**
>
> **Example 9 (Counting the calls of Savitch’s recursion)** The code in this example runs the recursion from the proof of [Theorem 3](#thm-path-log-squared-space) on the 7-vertex graph of [the breadth-first search example](p-and-np.llms.md#exm-path-in-p), which has a path from vertex 1 to vertex 6 and no path from vertex 1 to vertex 7. It counts the calls to the procedure, and the largest number of calls that are active at once, which is the number of records that the machine must store.
>
> Show code
>
> ``` downlit
> m <- 7
> edge_list <- rbind(
>   c(1, 2), c(1, 3), c(2, 4), c(3, 4), c(3, 5), c(4, 5), c(5, 6)
> )
> adjacency <- diag(m) == 1 # a path with no edges joins u to u
> adjacency[edge_list] <- TRUE
> adjacency[edge_list[, 2:1]] <- TRUE
>
> # returns the answer, the number of calls, and the most active calls
> reach <- function(u, v, i) {
>   if (i == 0) {
>     return(list(found = adjacency[u, v], calls = 1, active = 1))
>   }
>   calls <- 1
>   active <- 1
>   found <- FALSE
>   for (w in seq_len(m)) {
>     first <- reach(u, w, i - 1)
>     calls <- calls + first$calls
>     active <- max(active, 1 + first$active)
>     if (!first$found) next
>     second <- reach(w, v, i - 1)
>     calls <- calls + second$calls
>     active <- max(active, 1 + second$active)
>     found <- second$found
>     if (found) break
>   }
>   list(found = found, calls = calls, active = active)
> }
>
> levels <- ceiling(log2(m))
> search_six <- reach(1, 6, levels)
> search_seven <- reach(1, 7, levels)
> tibble::tibble(
>   target = c(6, 7),
>   found = c(search_six$found, search_seven$found),
>   calls = c(search_six$calls, search_seven$calls),
>   active = c(search_six$active, search_seven$active)
> )
> ```
>
> Breadth-first search handles each of the 7 vertices at most once, but it keeps a mark for every vertex it has reached. The recursion never has more than 4 calls active, and it makes 840 calls to find that vertex 7 cannot be reached, since it forgets the answer to each call and computes it again.
>
> On a graph this small the recursion saves no memory: one mark for each vertex takes 7 cells, and 4 records of several numbers take more. The saving comes when $m$ is large, because the marks take $m$ cells and the records take ${O\mathopen{}\left(\mathopen{}\left(\log_2 (m + 1)\right)\mathclose{}^2\right)\mathclose{}}$ ([Equation 16](#eq-savitch-records)).

> **NOTE:**
>
> *Remark 4* (Undirected reachability takes only logarithmic space). Reingold ([2008](#ref-reingold2008undirected)) proved that [PATH](p-and-np.llms.md#def-path) is in [L](#def-class-l) when the graph is undirected, which improves on [Theorem 3](#thm-path-log-squared-space). For directed graphs, no one had shown as of 2009 that PATH is in L ([Arora and Barak 2009, chap. 4](#ref-arora2009computational)).

# 5 Exercises

> **NOTE:**
>
> **Exercise 1 (Balanced parentheses in logarithmic space)** Read a binary string as a string of parentheses, with $0$ for “(” and $1$ for “)”. The string is *balanced* if every “)” closes an earlier “(” and every “(” is closed. For example, $0011$ and $0101$ are balanced, and $011$ and $10$ are not.
>
> Show that the problem of recognizing balanced strings is in [L](#def-class-l).

> **NOTE:**
>
> *Solution 1*. A string is balanced exactly when no prefix has more $1$s than $0$s and the whole string has as many $1$s as $0$s.
>
> A machine reads the input once from left to right, and keeps one counter in binary on a work tape, which holds the number of $0$s read so far minus the number of $1$s. It starts at $0$, goes up by $1$ at each $0$, and goes down by $1$ at each $1$. If a $1$ arrives when the counter is $0$, some prefix has more $1$s than $0$s, so the machine outputs $0$ and [halts](models-of-computation.llms.md#def-turing-machine). At the end of the input, it outputs $1$ if the counter is $0$, and $0$ otherwise.
>
> On an input of length $n$ the counter is an integer from $0$ to $n$, so it has at most ${\mathopen{}\left\lceil\log_2 (n + 1)\right\rceil\mathclose{}}$ digits, or one digit if $n = 0$. So the machine [runs in space](#def-runs-in-space) ${O\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}}$, and the problem is in [L](#def-class-l).

> **NOTE:**
>
> **Exercise 2 (Finding a triangle in logarithmic space)** A *triangle* in a graph is a set of three different vertices, each joined to the other two by an edge. The input is a graph with $m$ vertices, stored as its $m \times m$ adjacency matrix.
>
> Show that the problem of deciding whether the graph has a triangle is in [L](#def-class-l).

> **NOTE:**
>
> *Solution 2*. A machine first counts the input length $n$ in binary, and then tries $m = 0, 1, 2, \dots$ until $m^2 \ge n$. If $m^2 > n$, the input is not an $m \times m$ matrix, so the machine outputs $0$. If $m^2 = n$, it tries every triple of vertices $u$, $v$, and $w$ with $u < v$ and $v < w$ in turn, and keeps the three numbers in binary on work tapes. For each triple it looks up three entries of the matrix: the ones for $(u, v)$, $(u, w)$, and $(v, w)$. If all three are $1$, it outputs $1$ and [halts](models-of-computation.llms.md#def-turing-machine). If no triple passes, it outputs $0$.
>
> To look up an entry, the machine computes the position of the entry in the input, which is a number that is at most the input length $n$, and counts down from it while the input head moves right, as the counting machine in [Example 1](#exm-palindromes-log-space) does.
>
> The largest number that the machine stores is the last square it tries. When $m \ge 2$, the square before it was too small, so
>
> $$\begin{aligned}
> m^2
> &\le 4 (m - 1)^2 &&\text{since } m \le 2 (m - 1) \\
> &< 4 n &&\text{since } (m - 1)^2 < n.
> \end{aligned}
> \tag{17}$$
>
> The machine stores a fixed number of them, each with ${O\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}}$ digits. So it [runs in space](#def-runs-in-space) ${O\mathopen{}\left(\log_2 (n + 1)\right)\mathclose{}}$, and the problem is in [L](#def-class-l).

# Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, chap. 4](#ref-arora2009computational)): [space-bounded computation](space-complexity.llms.md#def-space-used), [PSPACE](space-complexity.llms.md#def-class-pspace), and Savitch’s theorem. A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).
> - Savitch ([1970](#ref-savitch1970relationships)): the source of [Savitch’s algorithm](space-complexity.llms.md#thm-path-log-squared-space).

# References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Reingold, Omer. 2008. “Undirected Connectivity in Log-Space.” *Journal of the ACM* 55 (4): 17:1–24. <https://doi.org/10.1145/1391289.1391291>.

Savitch, Walter J. 1970. “Relationships Between Nondeterministic and Deterministic Tape Complexities.” *Journal of Computer and System Sciences* 4 (2): 177–92. <https://doi.org/10.1016/S0022-0000(70)80006-X>.

Williams, R. Ryan. 2025. “Simulating Time with Square-Root Space.” *Proceedings of the 57th Annual ACM Symposium on Theory of Computing*, 13–23. <https://doi.org/10.1145/3717823.3718225>.

Back to top
