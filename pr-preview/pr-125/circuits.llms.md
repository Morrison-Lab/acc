# Boolean circuits

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-30 18:55:06 (PST)

A [Turing machine](models-of-computation.llms.md#def-turing-machine) handles inputs of every length with one finite program. A [Boolean circuit](#def-boolean-circuit) is a fixed network of AND, OR, and NOT gates that handles inputs of one length only, so a problem needs one circuit for each input length. The [size](#def-circuit-size) of those circuits, the number of their inputs, constants, and gates, gives a second measure of cost, alongside the [running time](p-and-np.llms.md#def-running-time) of a machine. Every problem in [P](p-and-np.llms.md#def-class-p) is decided by a [circuit family](#def-circuit-family) of polynomial size, so proving that no circuit family of polynomial size [decides](#def-circuit-family-decides) some problem in [NP](p-and-np.llms.md#def-class-np) would show that $\mathrm{P}\ne \mathrm{NP}$.

# 1 Circuits for one input length

> **NOTE:**
>
> **Definition 1 (Boolean circuit)** Let $n$ be a nonnegative integer. A **Boolean circuit** with $n$ inputs is a finite [directed graph with no cycles](https://en.wikipedia.org/wiki/Directed_acyclic_graph) whose vertices each have one of the following types:
>
> - *input* vertices $x_1, \dots, x_n$, one for each input bit, with no incoming edges (none when $n = 0$);
> - *constant* vertices, each with a label in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ and no incoming edges (a circuit may have any number of them);
> - *gates* labeled AND ($\land$) or OR ($\lor$), each with two incoming edges, and gates labeled NOT ($\lnot$), each with one incoming edge.
>
> One vertex is marked as the *output*. On an input $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, each input vertex $x_i$ takes the value of the $i$th bit of $x$, each constant vertex takes its own value, and each gate takes the value of its operation applied to the values of the vertices on its incoming edges. Let $C(x)$ denote the value of the output vertex of the circuit $C$ (adapted from [Arora and Barak 2009, sec. 6.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 2 (Computing a Boolean function)** Let $n$ be a nonnegative integer, and let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$. A [Boolean circuit](#def-boolean-circuit) $C$ with $n$ inputs **computes** $f$ if
>
> $$C(x) = f(x) \quad \text{for every } x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n
> \tag{1}$$
>
> ([Arora and Barak 2009, sec. 6.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 3 (Circuit size)** The **size** $|C|$ of a [Boolean circuit](#def-boolean-circuit) $C$ is its number of vertices. The count includes the input vertices and the constant vertices (adapted from [Arora and Barak 2009, sec. 6.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 1 (A circuit for exclusive or)** Two bits $x_1$ and $x_2$ have exclusive or $1$ when exactly one of them is $1$. Their exclusive or equals
>
> $$(x_1 \lor x_2) \land (\lnot (x_1 \land x_2))
> \tag{2}$$
>
> since the first factor says that at least one bit is $1$ and the second says that not both are. [Figure 1](#fig-xor-circuit) draws [Equation 2](#eq-xor-circuit) as a [Boolean circuit](#def-boolean-circuit). The circuit has 2 input vertices and 4 gates, so its [size](#def-circuit-size) is 6. On the input $x = 10$, the OR gate gives $1$. The AND gate that reads both inputs gives $0$, so the NOT gate gives $1$. The output gate then gives $1 \land 1$, which is $1$.
>
> Show code
>
> ``` downlit
> # the gates label themselves, so the figure needs no legend
> vertices <- tibble::tibble(
>   name = c("x1", "x2", "or", "and", "not", "out"),
>   label = c(
>     "x1 = 1", "x2 = 0", "OR: 1", "AND: 0", "NOT: 1", "AND (output): 1"
>   ),
>   x = c(0, 2, 0, 2, 2, 1),
>   y = c(3, 3, 2, 2, 1, 0)
> )
> from <- c("x1", "x2", "x1", "x2", "and", "or", "not")
> to <- c("or", "or", "and", "and", "not", "out", "out")
> from_row <- match(from, vertices$name)
> to_row <- match(to, vertices$name)
> # stop each arrow short of the box it points to
> shorten <- 0.8
> edges <- tibble::tibble(
>   x = vertices$x[from_row],
>   y = vertices$y[from_row],
>   xend = x + shorten * (vertices$x[to_row] - x),
>   yend = y + shorten * (vertices$y[to_row] - y)
> )
> arrow_head <- ggplot2::arrow(length = ggplot2::unit(0.08, "inches"))
>
> ggplot2::ggplot() +
>   ggplot2::geom_segment(
>     data = edges,
>     mapping = ggplot2::aes(x = x, y = y, xend = xend, yend = yend),
>     arrow = arrow_head
>   ) +
>   ggplot2::geom_label(
>     data = vertices,
>     mapping = ggplot2::aes(x = x, y = y, label = label)
>   ) +
>   ggplot2::scale_x_continuous(expand = ggplot2::expansion(add = 0.6)) +
>   ggplot2::scale_y_continuous(expand = ggplot2::expansion(add = 0.3)) +
>   ggplot2::theme_void()
> ```
>
> [![Six labeled boxes in four rows, with arrows pointing down. The top row holds the inputs x1 = 1 and x2 = 0. Both inputs feed an OR gate, with value 1, and an AND gate, with value 0. The AND gate feeds a NOT gate, with value 1. The OR gate and the NOT gate feed the output AND gate, with value 1.](circuits_files/figure-html/fig-xor-circuit-1.png)](circuits_files/figure-html/fig-xor-circuit-1.png "Figure 1: A Boolean circuit of size 6 that computes the exclusive or of x_1 and x_2. Each vertex shows its value on the input x = 10. Each arrow points from a vertex to a gate that reads it.")
>
> Figure 1: A Boolean circuit of size 6 that computes the exclusive or of $x_1$ and $x_2$. Each vertex shows its value on the input $x = 10$. Each arrow points from a vertex to a gate that reads it.

> **NOTE:**
>
> **Theorem 1 (Every Boolean function has a circuit)** Let $n$ be a positive integer. Every function $f$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ is [computed](#def-circuit-computes) by a [Boolean circuit](#def-boolean-circuit) $C$ with
>
> $$|C| \le n 2^n + 2n
> \tag{3}$$
>
> (adapted from [Arora and Barak 2009, sec. 6.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. If $f(a) = 0$ for every $a \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, take the $n$ input vertices and the constant vertex $0$ as the output, a circuit of [size](#def-circuit-size) $n + 1$, which is at most $n 2^n + 2n$ since $n \ge 1$.
>
> Otherwise, start with the $n$ input vertices $x_1, \dots, x_n$ and add a NOT gate on each one, which gives $2n$ vertices. For each $a \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ with $f(a) = 1$, and for each $i = 1, \dots, n$, let $a_i$ be the $i$th bit of $a$, and let $y_i$ be the vertex $x_i$ if $a_i = 1$ and the NOT gate on $x_i$ if $a_i = 0$. Let $g_1 = y_1$, and for $k = 2, \dots, n$ add an AND gate $g_k$ that reads $g_{k - 1}$ and $y_k$. This uses $n - 1$ AND gates, and $g_n$ is $1$ on the input $x$ exactly when $x = a$. Call $g_n$ the vertex for $a$. Let $m$ be the number of strings $a$ with $f(a) = 1$. Some such string exists, and there are $2^n$ strings in all, so $m \in {\mathopen{}\left\{1, \dots, 2^n\right\}\mathclose{}}$. List the vertices for these strings as $v_1, \dots, v_m$. Let $h_1 = v_1$, and for $k = 2, \dots, m$ add an OR gate $h_k$ that reads $h_{k - 1}$ and $v_k$. This uses $m - 1$ OR gates. Mark $h_m$ as the output. The output is $1$ on $x$ exactly when $x$ equals some $a$ with $f(a) = 1$, that is, when $f(x) = 1$. Counting the input vertices and NOT gates, the AND gates for each of the $m$ strings, and the OR gates gives
>
> $$\begin{aligned}
> |C|
> &= 2n + m (n - 1) + (m - 1) \\
> &\le 2n + 2^n (n - 1) + (2^n - 1) &&\text{since } m \le 2^n \\
> &= n 2^n + 2n - 1 \\
> &< n 2^n + 2n.
> \end{aligned}
> \tag{4}$$

# 2 Circuit families and P/poly

> **NOTE:**
>
> **Definition 4 (Circuit family)** A **circuit family** is a sequence $C_0, C_1, C_2, \dots$ of [Boolean circuits](#def-boolean-circuit) in which each circuit $C_n$ has $n$ inputs (adapted from [Arora and Barak 2009, sec. 6.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 5 (Deciding a problem with a circuit family)** A [circuit family](#def-circuit-family) $C_0, C_1, \dots$ **decides** a [decision problem](p-and-np.llms.md#def-decision-problem) $L$ if each circuit $C_n$ outputs $1$ on the strings of length $n$ in $L$ and $0$ on the other strings of length $n$. That is, for every $n \ge 0$ and every $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$,
>
> $$C_n(x) = {\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}},
> \tag{5}$$
>
> where the indicator ${\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}$ is $1$ if $x \in L$ and $0$ otherwise (adapted from [Arora and Barak 2009, sec. 6.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 6 (Circuit size class)** Let $T$ be a function from the nonnegative integers to the nonnegative real numbers. The **circuit size class** $\mathrm{SIZE}\mathopen{}\left(T(n)\right)\mathclose{}$ is the set of [decision problems](p-and-np.llms.md#def-decision-problem) $L$ such that some [circuit family](#def-circuit-family) $C_0, C_1, \dots$ [decides](#def-circuit-family-decides) $L$ and has [size](#def-circuit-size) $|C_n| = {O\mathopen{}\left(T(n)\right)\mathclose{}}$ ([big-O notation](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o)):
>
> $$\mathrm{SIZE}\mathopen{}\left(T(n)\right)\mathclose{} \stackrel{\text{def}}{=}{\mathopen{}\left\{L : \text{some circuit family } C_0, C_1, \dots \text{ with } |C_n| = {O\mathopen{}\left(T(n)\right)\mathclose{}} \text{ decides } L\right\}\mathclose{}}
> \tag{6}$$
>
> (adapted from [Arora and Barak 2009, sec. 6.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 7 (The class P/poly)** **P/poly** is the set of [decision problems](p-and-np.llms.md#def-decision-problem) that are in the [circuit size class](#def-size-class) $\mathrm{SIZE}\mathopen{}\left(n^c\right)\mathclose{}$ for some constant $c \ge 1$:
>
> $$\mathrm{P}/\mathrm{poly} \stackrel{\text{def}}{=}\bigcup_{c \ge 1} \mathrm{SIZE}\mathopen{}\left(n^c\right)\mathclose{}
> \tag{7}$$
>
> ([Arora and Barak 2009, sec. 6.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 2 (A circuit family for the all-ones strings)** Let $L$ be the [decision problem](p-and-np.llms.md#def-decision-problem) whose yes inputs are the strings of all $1$s, including the empty string. Let $C_0$ be the circuit whose only vertex is the constant $1$, which is the output, and let $C_1$ be the circuit whose output is its input vertex $x_1$. For $n \ge 2$, let $C_n$ join $x_1, \dots, x_n$ with a chain of $n - 1$ AND gates, and let the last AND gate be the output. Each $C_n$ outputs $1$ exactly when every input bit is $1$, so this [circuit family](#def-circuit-family) [decides](#def-circuit-family-decides) $L$. For $n \ge 1$ the circuit $C_n$ has $n$ input vertices and $n - 1$ gates, so its [size](#def-circuit-size) is $|C_n| = n + (n - 1) = 2n - 1$, which is ${O\mathopen{}\left(n\right)\mathclose{}}$, and $L$ is in $\mathrm{SIZE}\mathopen{}\left(n\right)\mathclose{}$. Taking $c = 1$ in [Equation 7](#eq-p-poly) shows that $L$ is in [P/poly](#def-p-poly). [Figure 2](#fig-all-ones-family) draws the circuit $C_4$ on the input $1101$.
>
> Show code
>
> ``` downlit
> # the vertices label themselves, so the figure needs no legend
> input_bits <- c(1, 1, 0, 1)
> and_values <- cumprod(input_bits)[-1]
> vertices <- tibble::tibble(
>   name = c("x1", "x2", "x3", "x4", "g1", "g2", "g3"),
>   label = c(
>     paste0("x", 1:4, " = ", input_bits),
>     paste0("AND: ", and_values[1:2]),
>     paste0("AND (output): ", and_values[3])
>   ),
>   x = c(0, 1, 2, 3, 0.5, 1.5, 2.5),
>   y = c(2, 2, 2, 2, 1, 0.5, 0)
> )
> from <- c("x1", "x2", "g1", "x3", "g2", "x4")
> to <- c("g1", "g1", "g2", "g2", "g3", "g3")
> from_row <- match(from, vertices$name)
> to_row <- match(to, vertices$name)
> # stop each arrow short of the box it points to
> shorten <- 0.75
> edges <- tibble::tibble(
>   x = vertices$x[from_row],
>   y = vertices$y[from_row],
>   xend = x + shorten * (vertices$x[to_row] - x),
>   yend = y + shorten * (vertices$y[to_row] - y)
> )
> arrow_head <- ggplot2::arrow(length = ggplot2::unit(0.08, "inches"))
>
> ggplot2::ggplot() +
>   ggplot2::geom_segment(
>     data = edges,
>     mapping = ggplot2::aes(x = x, y = y, xend = xend, yend = yend),
>     arrow = arrow_head
>   ) +
>   ggplot2::geom_label(
>     data = vertices,
>     mapping = ggplot2::aes(x = x, y = y, label = label)
>   ) +
>   ggplot2::scale_x_continuous(expand = ggplot2::expansion(add = 0.6)) +
>   ggplot2::scale_y_continuous(expand = ggplot2::expansion(add = 0.3)) +
>   ggplot2::theme_void()
> ```
>
> [![Four input boxes in a row, x1 = 1, x2 = 1, x3 = 0 and x4 = 1, above a chain of three AND gates. The first AND gate reads x1 and x2 and has value 1. The second reads the first gate and x3 and has value 0. The third, the output, reads the second gate and x4 and has value 0.](circuits_files/figure-html/fig-all-ones-family-1.png)](circuits_files/figure-html/fig-all-ones-family-1.png "Figure 2: The circuit C_4 of the family that decides the all-ones strings, with the value of each vertex on the input 1101. Each arrow points from a vertex to a gate that reads it. The circuit has 4 input vertices and 3 AND gates, so its size is 7.")
>
> Figure 2: The circuit $C_4$ of the family that decides the all-ones strings, with the value of each vertex on the input $1101$. Each arrow points from a vertex to a gate that reads it. The circuit has 4 input vertices and 3 AND gates, so its size is 7.

> **NOTE:**
>
> **Theorem 2 (Polynomial-time problems have polynomial-size circuits)** Every [decision problem](p-and-np.llms.md#def-decision-problem) in [P](p-and-np.llms.md#def-class-p) is in $\mathrm{P}/\mathrm{poly}$:
>
> $$\mathrm{P}\subseteq \mathrm{P}/\mathrm{poly}
> \tag{8}$$
>
> ([Arora and Barak 2009, sec. 6.1.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $L$ be in P. Some [Turing machine](models-of-computation.llms.md#def-turing-machine) [decides](p-and-np.llms.md#def-decision-problem) $L$ and [runs in time](p-and-np.llms.md#def-runs-in-time) $T(n) = a n^k + a$ for some positive integers $a$ and $k$. Raising $k$ never lowers $T(n)$, so we may take $k \ge 2$. This $T$ is [time-constructible](models-of-computation.llms.md#def-time-constructible). Since $k \ge 2$, $T(n) \ge n^2$, so $T(n) \ge n$. A machine can count the input length $n$ in binary with a counter of ${\mathopen{}\left\lceil\log_2 (n + 2)\right\rceil\mathclose{}}$ bits, using ${O\mathopen{}\left(n \log_2 (n + 2)\right)\mathclose{}}$ steps, and then compute $a n^k + a$ by arithmetic on numbers of ${O\mathopen{}\left(\log_2 (n + 2)\right)\mathclose{}}$ bits, using a number of steps polynomial in $\log_2 (n + 2)$. Both counts are ${O\mathopen{}\left(n^2\right)\mathclose{}}$, so they are ${O\mathopen{}\left(T(n)\right)\mathclose{}}$. By [the robustness theorem](models-of-computation.llms.md#thm-tm-robustness), part 2, a single-tape machine $M$ decides $L$ and runs in time $t(n)$, a nonnegative integer for each $n$, with
>
> $$t(n) = {O\mathopen{}\left((T(n))^2\right)\mathclose{}} = {O\mathopen{}\left(n^{2k}\right)\mathclose{}} = {O\mathopen{}\left(n^c\right)\mathclose{}},
> \quad \text{where } c = 2k.
> \tag{9}$$
>
> Fix $n$, and let $W = n + t(n) + 3$. In $t(n)$ steps the head of $M$ never moves past cell $t(n)$, and the input fills cells $1$ to $n$, so $M$ never uses a cell numbered $W$ or more.
>
> Picture the run of $M$ on an input $x$ of length $n$ as a table with rows $0, 1, \dots, t(n)$ and columns $0, 1, \dots, W - 1$. Row $r$ records the tape after $r$ steps: the entry in column $j$ gives the symbol in cell $j$, whether the head is on cell $j$, and, if it is, the state of $M$. If $M$ [halts](models-of-computation.llms.md#def-turing-machine) before step $t(n)$, copy its last row into the rows below. Each entry fits in a fixed number $b$ of bits, which depends on $M$ but not on $n$. Choose the encoding so that the entries for a cell without the head holding $0$ and holding $1$ differ only in one bit, and that bit equals the symbol.
>
> The head moves at most one cell per step, so the entry in row $r + 1$ and column $j$ depends only on the entries in row $r$ and columns $j - 1$, $j$, and $j + 1$. That dependence is one function $D$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^{3b}$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^b$, the same for every row and column. $D$ leaves column $j$ unchanged when no head is in columns $j - 1$, $j$, and $j + 1$, and when the head there is in the halting state. So once $M$ halts, $D$ copies the last row into the rows below. Columns $0$ and $W - 1$ have only one neighbor in the table. In place of the missing neighbor they read constant vertices holding the entry for a blank cell without the head, so no head enters from outside the table.
>
> Each of the $b$ output bits of $D$ is a function of $3b$ bits, so it has a [Boolean circuit](#def-boolean-circuit) of fixed [size](#def-circuit-size), by [Theorem 1](#thm-every-function-has-circuit). Put the $b$ [circuits](#def-boolean-circuit) side by side, and let them share their $3b$ input vertices. Let $d$ be the number of vertices of these $b$ circuits other than their input vertices. This $d$ depends on $M$ but not on $n$. A copy of $D$ for one entry of row $r + 1$ uses the vertices of row $r$ in columns $j - 1$, $j$, and $j + 1$ as its $3b$ inputs, so each copy adds at most $d$ vertices.
>
> Build $C_n$ as follows:
>
> 1.  Build row $0$ from the input vertices and constant vertices: column $0$ holds $\triangleright$, the head, and the start state, columns $1$ to $n$ hold the input bits, and the other columns hold blanks. By the choice of encoding, column $j$ for $j \in {\mathopen{}\left\{1, \dots, n\right\}\mathclose{}}$ uses the input vertex $x_j$ for the symbol bit and constant vertices for the other $b - 1$ bits.
> 2.  Build each of the rows $1$ to $t(n)$ from the row above, with one copy of $D$ per entry.
> 3.  Let the output be $1$ when the last row has a $1$ in column $1$ and a symbol other than $0$ or $1$ in column $2$, that is, when the [output](models-of-computation.llms.md#def-turing-machine) of $M$ is the string $1$. This test reads a fixed number of bits, so it has a circuit of fixed size.
>
> Then $C_n(x) = 1$ exactly when $x \in L$. The copies of $D$ add at most $t(n) \cdot W \cdot d$ vertices, and row $0$, the constant vertices for the missing neighbors, and the output test add ${O\mathopen{}\left(n + W\right)\mathclose{}}$ more. By [Equation 9](#eq-p-in-p-poly-time), $W = n + t(n) + 3 = {O\mathopen{}\left(n^c\right)\mathclose{}}$, since $c \ge 1$, so
>
> $$|C_n| \le t(n) \cdot W \cdot d + {O\mathopen{}\left(n + W\right)\mathclose{}}
> = {O\mathopen{}\left(n^c \cdot n^c\right)\mathclose{}}
> = {O\mathopen{}\left(n^{2c}\right)\mathclose{}}.
> \tag{10}$$
>
> So $L$ is in $\mathrm{SIZE}\mathopen{}\left(n^{2c}\right)\mathclose{}$, and taking $2c$ for $c$ in [Equation 7](#eq-p-poly) shows that $L$ is in $\mathrm{P}/\mathrm{poly}$.

> **NOTE:**
>
> **Theorem 3 (P/poly contains an undecidable problem)** Let UHALT be the [decision problem](p-and-np.llms.md#def-decision-problem)
>
> $$\text{UHALT} \stackrel{\text{def}}{=}{\mathopen{}\left\{1^n : n \ge 1 \text{ and } z_n \in \text{HALT}\right\}\mathclose{}},
> \tag{11}$$
>
> where $1^n$ is the string of $n$ copies of $1$, $z_n$ is the string left after deleting the leading $1$ from $n$ written in binary, and [HALT](computability.llms.md#def-halting-problem) is the [halting problem](computability.llms.md#def-halting-problem). Then UHALT is in $\mathrm{P}/\mathrm{poly}$, and UHALT is [undecidable](computability.llms.md#def-decidable) ([Arora and Barak 2009, sec. 6.1.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. For each $n$, let $C_n$ be the circuit of [Example 2](#exm-all-ones-family) if $1^n$ is in UHALT. Otherwise, let $C_n$ have the $n$ input vertices and one constant vertex $0$, which is the output. In the first case $C_n(x) = 1$ exactly when $x = 1^n$, and in the second case $C_n(x) = 0$ for every $x$, and no string of length $n$ is in UHALT. So this [circuit family](#def-circuit-family) [decides](#def-circuit-family-decides) UHALT. In the first case $|C_n| = 2n - 1$ for $n \ge 1$, and in the second case $|C_n| = n + 1$. Both are at most $2n + 1 = {O\mathopen{}\left(n\right)\mathclose{}}$, so UHALT is in $\mathrm{SIZE}\mathopen{}\left(n\right)\mathclose{}$, and taking $c = 1$ in [Equation 7](#eq-p-poly) shows that UHALT is in $\mathrm{P}/\mathrm{poly}$.
>
> Suppose a [Turing machine](models-of-computation.llms.md#def-turing-machine) $U$ [decides](computability.llms.md#def-decidable) UHALT. On an input $z$, a machine can compute the number $n$ whose binary form is $1z$, write $1^n$ on a work tape, and return the output of $U$ on $1^n$. The binary form of $n$ starts with $1$, so $n \ge 1$. Deleting that leading $1$ gives back $z$, so $z_n$ is $z$. Then $1^n$ is in UHALT exactly when $z$ is in [HALT](computability.llms.md#def-halting-problem). So this machine outputs $1$ exactly when $z$ is in HALT, and this machine decides HALT, which contradicts [the undecidability of HALT](computability.llms.md#thm-halting-undecidable). So no Turing machine decides UHALT.

> **NOTE:**
>
> **Definition 8 (Nonuniform model of computation)**  
>
> A model of computation is **nonuniform** when it may [decide](#def-circuit-family-decides) the inputs of each length $n$ with a different computing object, such as the [circuit](#def-boolean-circuit) $C_n$ of a [circuit family](#def-circuit-family), and does not require that some algorithm produce the object for length $n$ from $n$.

> **NOTE:**
>
> *Remark 1* (Circuit families need not be computable). A [circuit family](#def-circuit-family) may use a different circuit for each input length, with no rule for producing $C_n$ from $n$. The family in the proof of [Theorem 3](#thm-p-poly-undecidable) exists, but no algorithm can write it down, since choosing $C_n$ needs the answer to a question about the [halting problem HALT](computability.llms.md#def-halting-problem). For this reason circuit families are called a [nonuniform model of computation](#def-nonuniform). Consider the circuit families $C_0, C_1, \dots$ for which some [Turing machine](models-of-computation.llms.md#def-turing-machine) prints $C_n$ on the input $1^n$ in [polynomial time](p-and-np.llms.md#def-runs-in-time). The problems that such families [decide](#def-circuit-family-decides) are exactly the problems in [P](p-and-np.llms.md#def-class-p) ([Arora and Barak 2009, sec. 6.2](#ref-arora2009computational)).

# 3 Circuit lower bounds

> **NOTE:**
>
> **Theorem 4 (Some Boolean function has no small circuit)** For every positive integer $n$, some function $f$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ is not [computed](#def-circuit-computes) by any [Boolean circuit](#def-boolean-circuit) $C$ with
>
> $$|C| \le \frac{2^n}{10 n}
> \tag{12}$$
>
> (adapted from [Arora and Barak 2009, sec. 6.5](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $S = \mathopen{}\left\lfloor 2^n / (10 n)\right\rfloor\mathclose{}$. If $S = 0$, the claim holds, since every circuit has at least one vertex. Otherwise $S \ge 1$. For $s \in {\mathopen{}\left\{1, \dots, S\right\}\mathclose{}}$, call a *list of length* $s$ any sequence that gives, for each of the vertex numbers $1$ to $s$, a type (one of the $n$ inputs, one of the $2$ constants, AND, OR, or NOT) and an ordered pair of vertex numbers, followed by the number of an output vertex. There are $n + 5$ types and $s^2$ pairs for each vertex, and $s$ choices of output vertex, so there are exactly $(n + 5)^s s^{2s} s$ lists of length $s$.
>
> A [Boolean circuit](#def-boolean-circuit) of [size](#def-circuit-size) $s$ gives a list of length $s$ once its vertices are numbered $1$ to $s$. An AND or OR gate reads both vertices of its pair, a NOT gate reads only the first, and an input or constant vertex reads neither. So the list fixes every edge of the circuit, and two [circuits](#def-boolean-circuit) with the same list compute the same function. A list that comes from no circuit gives no function. So each list gives at most one function.
>
> Let $N$ be the number of lists of length at most $S$. Summing over the lengths $s$, and bounding each term by the last one, since each term grows with $s$, gives
>
> $$\begin{aligned}
> N
> &= \sum_{s = 1}^{S} (n + 5)^s s^{2s + 1} \\
> &\le S (n + 5)^S S^{2S + 1} \\
> &= (n + 5)^S S^{2S + 2}.
> \end{aligned}
> \tag{13}$$
>
> Since $S \le 2^n$, $\log_2 S \le n$. For $n \ge 1$, $n + 5 \le 6 n \le 8^n = 2^{3 n}$, so $\log_2 (n + 5) \le 3 n$. Since $S \ge 1$, $N \ge 1$, so $\log_2 N$ is defined. Taking $\log_2$ of [Equation 13](#eq-shannon-circuit-count) then gives
>
> $$\begin{aligned}
> \log_2 N
> &\le S \log_2 (n + 5) + (2 S + 2) \log_2 S \\
> &\le 3 S n + (2 S + 2) n \\
> &= 5 S n + 2 n \\
> &\le 5 S n + 2 S n &&\text{since } S \ge 1 \\
> &= 7 S n \\
> &\le \frac{7}{10} 2^n &&\text{since } S \le \frac{2^n}{10 n} \\
> &< 2^n,
> \end{aligned}
> \tag{14}$$
>
> so
>
> $$N < 2^{2^n}.
> \tag{15}$$
>
> Every circuit of size at most $S$ gives one of these $N$ lists, and each list gives at most one function, so circuits of size at most $S$ compute fewer than $2^{2^n}$ functions. There are $2^{2^n}$ functions from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$, so some function has no such circuit.

> **NOTE:**
>
> *Remark 2* (Circuit lower bounds and P versus NP). By [Theorem 2](#thm-p-in-p-poly), every problem in [P](p-and-np.llms.md#def-class-p) is in $\mathrm{P}/\mathrm{poly}$. So a proof that some problem in [NP](p-and-np.llms.md#def-class-np) is not in $\mathrm{P}/\mathrm{poly}$ would prove that $\mathrm{P}\ne \mathrm{NP}$. [Theorem 4](#thm-shannon-counting) shows that some function of $n$ bits needs [circuits](#def-boolean-circuit) of [size](#def-circuit-size) more than $2^n / (10 n)$, but its counting argument names no particular function. As of 2009, the largest lower bound proved for the [circuit size](#def-circuit-size) needed to [decide](#def-circuit-family-decides) a problem in NP grew only linearly in $n$ ([Arora and Barak 2009, sec. 6.5](#ref-arora2009computational)).

# 4 Exercises

> **NOTE:**
>
> **Exercise 1 (A circuit for parity)** Let $n$ be a positive integer, and let $f$ be the function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ whose value on $x$ is $1$ when $x$ has an odd number of $1$s, and $0$ otherwise.
>
> Build a [Boolean circuit](#def-boolean-circuit) that [computes](#def-circuit-computes) $f$ and has [size](#def-circuit-size) $5 n - 4$, using copies of the 4 gates of [Example 1](#exm-xor-circuit).

> **NOTE:**
>
> *Solution 1*. For $n = 1$, $f(x) = x_1$, so the circuit whose output is its input vertex has [size](#def-circuit-size) $1 = 5 \cdot 1 - 4$.
>
> For $n \ge 2$, build vertices $p_1, \dots, p_n$ such that $p_k$ is $1$ exactly when $x_1, \dots, x_k$ hold an odd number of $1$s. Let $p_1$ be the vertex $x_1$. For $k = 2, \dots, n$, the bits $x_1, \dots, x_k$ hold an odd number of $1$s exactly when one of the following is true, but not both: $x_1, \dots, x_{k - 1}$ hold an odd number of $1$s, or $x_k = 1$. So add a copy of the 4 gates of [Example 1](#exm-xor-circuit) that reads $p_{k - 1}$ and $x_k$ in place of $x_1$ and $x_2$, and let $p_k$ be the copy of its output AND gate. Mark $p_n$ as the output, so the circuit computes $f$. The circuit has $n$ input vertices and $4 (n - 1)$ gates, so its size is $n + 4 (n - 1) = n + 4 n - 4 = 5 n - 4$.

# Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, chap. 6](#ref-arora2009computational)): [Boolean circuits](circuits.llms.md#def-boolean-circuit), [the class P/poly](circuits.llms.md#def-p-poly), and lower bounds on [circuit size](circuits.llms.md#def-circuit-size). A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).

# References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Back to top
