# Communication complexity

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-24 22:51:54 (PST)

Two parties each hold half of an input, and they must compute a function of the whole input. [Communication complexity](#def-communication-complexity) counts the bits they must send each other, and ignores the time that each one spends computing. This count can often be bounded from below by a short proof, and such a bound also limits other kinds of computation: the section [Memory for data streams](#sec-streaming-memory) uses one to show that an algorithm that reads a data stream once needs a lot of memory to count the distinct items exactly.

# 1 Protocols

> **NOTE:**
>
> **Definition 1 (Communication protocol)** Let $n$ be a positive integer. Alice and Bob are two parties. A **communication protocol** is a set of rules by which they compute an output from an input $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ that only Alice sees and an input $y \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ that only Bob sees. They send bits one at a time, and both see every bit sent. The rules fix the following for each [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of bits that may have been sent so far:
>
> - whether the protocol stops, and, if it stops, its output, which is $0$ or $1$;
> - if it does not stop, which party sends the next bit, and that bit as a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the sender’s own input.
>
> Every run of the protocol stops (adapted from [Arora and Barak 2009, sec. 13.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 2 (Transcript)** Let $\pi$ be a [communication protocol](#def-communication-protocol). The **transcript** of $\pi$ on the input pair $(x, y)$ is the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of all bits sent, in order, when $\pi$ runs on $(x, y)$.

> **NOTE:**
>
> **Definition 3 (Computing a function by a protocol)** Let $n$ be a positive integer, let $f$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$, and let $\pi(x, y)$ denote the output of the [protocol](#def-communication-protocol) $\pi$ on the input pair $(x, y)$. The protocol $\pi$ **computes** $f$ if
>
> $$\pi(x, y) = f(x, y)
> \quad \text{for all } x, y \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n
> \tag{1}$$
>
> ([Arora and Barak 2009, sec. 13.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 4 (Protocol cost)** Let $n$ be a positive integer. The **protocol cost**, or cost for short, of a [protocol](#def-communication-protocol) $\pi$ is the length of its longest [transcript](#def-transcript):
>
> $$\max_{x, y \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n} \mathopen{}\left(\text{length of } \pi\text{'s transcript on } (x, y)\right)\mathclose{}
> \tag{2}$$
>
> ([Arora and Barak 2009, sec. 13.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 5 (Communication complexity)** Let $n$ be a positive integer, and let $f$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$. The **communication complexity** of $f$ is the smallest [cost](#def-protocol-cost) among the [protocols](#def-communication-protocol) that [compute](#def-protocol-computes) $f$:
>
> $$D(f) = \min {\mathopen{}\left\{\text{cost of } \pi : \pi \text{ computes } f\right\}\mathclose{}}
> \tag{3}$$
>
> (adapted from [Arora and Barak 2009, sec. 13.1](#ref-arora2009computational); [Wikipedia contributors 2026a](#ref-wikipedia_communication_complexity)).

> **NOTE:**
>
> **Example 1 (Parity costs two bits)**  
>
> Let $n$ be a positive integer. For $x, y \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, let $f(x, y)$ be $1$ when $x$ and $y$ together hold an odd number of $1$s, and $0$ otherwise. The following [protocol computes](#def-protocol-computes) $f$:
>
> 1.  Alice sends $1$ if $x$ holds an odd number of $1$s, and $0$ otherwise.
> 2.  Bob sends $1$ if $y$ holds an odd number of $1$s, and $0$ otherwise.
> 3.  The output is $1$ when the two bits differ, and $0$ when they agree.
>
> Its [cost](#def-protocol-cost) is $2$, so $D(f) \le 2$.
>
> No [protocol](#def-communication-protocol) of cost $1$ or less computes $f$. In such a protocol at most one party sends a bit, so the output does not depend on the other party’s input. But changing one bit of either input changes $f(x, y)$. So $D(f) = 2$, however long the inputs are (adapted from [Arora and Barak 2009, sec. 13.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Theorem 1 (The communication complexity of a function is at most one plus the length of each input)** Let $n$ be a positive integer. Every function $f$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ has [communication complexity](#def-communication-complexity)
>
> $$D(f) \le n + 1
> \tag{4}$$
>
> ([Arora and Barak 2009, sec. 13.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Alice sends the $n$ bits of $x$. Bob now knows both inputs, so he computes $f(x, y)$ and sends it. The output is the last bit sent. This [protocol](#def-communication-protocol) sends $n + 1$ bits on every input.

> **NOTE:**
>
> **Example 2 (Functions of two 3-bit inputs)**  
>
> There are $2^3 \cdot 2^3 = 64$ pairs of 3-bit inputs, so there are $2^{64}$ functions from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^3 \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^3$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$. By [Theorem 1](#thm-communication-upper-bound), each of them has [communication complexity](#def-communication-complexity) at most $3 + 1 = 4$. By [Example 1](#exm-parity-protocol), one of them, the parity function, has communication complexity $2$.

# 2 Lower bounds from rectangles

> **NOTE:**
>
> **Definition 6 (Equality function)** Let $n$ be a positive integer. The **equality function** $\mathrm{EQ}_n$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that tests whether two inputs of $n$ bits are the same:
>
> $$\mathrm{EQ}_n(x, y) =
> \begin{cases}
> 1 &\text{if } x = y, \\
> 0 &\text{if } x \ne y
> \end{cases}
> \tag{5}$$
>
> ([Arora and Barak 2009, sec. 13.2](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 7 (Rectangle)** Let $n$ be a positive integer. A **rectangle** is a set of input pairs that is a [Cartesian product](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-cartesian-product)
>
> $$A \times B,
> \quad \text{where } A, B \subseteq {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n
> \tag{6}$$
>
> ([Arora and Barak 2009, sec. 13.2](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 8 (Monochromatic rectangle)** Let $n$ be a positive integer, and let $f$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$. A [rectangle](#def-rectangle) $A \times B$ is **monochromatic** for $f$ if $f$ takes the same value on all of its pairs:
>
> $$\begin{aligned}
> &f(x, y) = f(x', y') \\
> &\quad \text{for all } (x, y), (x', y') \in A \times B
> \end{aligned}
> \tag{7}$$
>
> ([Arora and Barak 2009, sec. 13.2](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 3 (Rectangles in the table of equality)** [Figure 1](#fig-equality-matrix) shows the values of the [equality function](#def-equality-function) $\mathrm{EQ}_3$. The eight $1$s are on the diagonal. Take the two at $(000, 000)$ and $(011, 011)$. A [rectangle](#def-rectangle) that holds both also holds the pairs $(000, 011)$ and $(011, 000)$, where the value is $0$. The same holds for any other two of the $1$s. So no [monochromatic rectangle](#def-monochromatic-rectangle) holds two of the $1$s (adapted from [Arora and Barak 2009, sec. 13.2](#ref-arora2009computational)).
>
> Show code
>
> ``` downlit
> # the values are printed in the cells, so the figure needs no legend
> inputs <- c("000", "001", "010", "011", "100", "101", "110", "111")
> cells <- tidyr::expand_grid(
>   row = seq_along(inputs),
>   column = seq_along(inputs)
> ) |>
>   dplyr::mutate(value = as.integer(row == column))
> corners <- match(c("000", "011"), inputs)
> outlined <- cells |>
>   dplyr::filter(row %in% corners, column %in% corners)
>
> ggplot2::ggplot(cells, ggplot2::aes(x = column, y = row)) +
>   ggplot2::geom_tile(
>     ggplot2::aes(fill = factor(value)),
>     show.legend = FALSE
>   ) +
>   ggplot2::geom_text(ggplot2::aes(label = value)) +
>   ggplot2::geom_tile(
>     data = outlined, width = 1, height = 1, fill = NA,
>     color = "black", linewidth = 1.2
>   ) +
>   ggplot2::scale_fill_manual(
>     values = c("0" = "white", "1" = "#9ecae1")
>   ) +
>   ggplot2::scale_x_continuous(
>     breaks = seq_along(inputs), # check-unexplained-choices: allow
>     labels = inputs, position = "top"
>   ) +
>   ggplot2::scale_y_reverse(
>     breaks = seq_along(inputs), # check-unexplained-choices: allow
>     labels = inputs
>   ) +
>   ggplot2::coord_equal() +
>   ggplot2::labs(x = "Bob's input y", y = "Alice's input x") +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(
>     panel.grid = ggplot2::element_blank(),
>     axis.title.x.top = ggplot2::element_text(
>       margin = ggplot2::margin(b = 8)
>     )
>   )
> ```
>
> [![An 8 by 8 grid with rows and columns labeled 000 to 111 in order. The cells on the diagonal hold 1 and all other cells hold 0. Four cells are outlined: the diagonal cells at 000 and at 011, which hold 1, and the cells where their rows and columns cross, which hold 0.](communication-complexity_files/figure-html/fig-equality-matrix-1.png)](communication-complexity_files/figure-html/fig-equality-matrix-1.png "Figure 1: The values of the equality function on all pairs of 3-bit inputs. The four outlined cells are the rectangle whose rows and columns are both 000 and 011. Two of the four have value 1 and two have value 0, so this rectangle is not monochromatic.")
>
> Figure 1: The values of the equality function on all pairs of 3-bit inputs. The four outlined cells are the rectangle whose rows and columns are both 000 and 011. Two of the four have value 1 and two have value 0, so this rectangle is not monochromatic.

> **NOTE:**
>
> **Theorem 2 (The input pairs with the same transcript are a monochromatic rectangle)** Let $n$ be a positive integer, let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$, and let $\pi$ be a [protocol](#def-communication-protocol) of [cost](#def-protocol-cost) $c$ that [computes](#def-protocol-computes) $f$. Group the input pairs by their [transcript](#def-transcript). Then every group is a [monochromatic rectangle](#def-monochromatic-rectangle) for $f$. The number of groups is bounded:
>
> $$\text{number of groups} \le 2^c
> \tag{8}$$
>
> (adapted from [Arora and Barak 2009, sec. 13.2](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. For each string $t$ of bits, let $R_t$ be the set of pairs $(x, y)$ on which the bits sent begin with $t$. We show by induction on the length of $t$ that $R_t$ is a [rectangle](#def-rectangle).
>
> For the empty string, $R_t$ is ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, which is a rectangle.
>
> Now suppose that $R_t$ is a rectangle $A \times B$, and let $b$ be a bit. Let $tb$ denote the string $t$ followed by $b$.
>
> - If $R_t$ is empty, or the [protocol](#def-communication-protocol) stops after $t$, then $R_{tb}$ is empty, and the empty set is the rectangle $\varnothing \times \varnothing$.
>
> - Otherwise, if Alice sends the next bit, that bit is $g(x)$ for some function $g$ of her input, so $R_{tb}$ is the rectangle
>
>   $$R_{tb} = {\mathopen{}\left\{x \in A : g(x) = b\right\}\mathclose{}} \times B.
>   \tag{9}$$
>
> - Otherwise, Bob sends the next bit. That bit is $h(y)$ for some function $h$ of his input, so $R_{tb}$ is the rectangle
>
>   $$R_{tb} = A \times {\mathopen{}\left\{y \in B : h(y) = b\right\}\mathclose{}}.
>   \tag{10}$$
>
> If $t$ is the [transcript](#def-transcript) on some pair, the protocol stops after $t$ on every pair in $R_t$, since the rules depend only on the bits sent. So the group with transcript $t$ is $R_t$, which is a rectangle. The rules also fix the output from the transcript, so the output is the same on the whole group. That output is $f(x, y)$, so the group is [monochromatic](#def-monochromatic-rectangle).
>
> It remains to count the transcripts. The protocol stops after each transcript, so no transcript is the beginning of a longer one. Add $0$s to the end of each transcript until its length is $c$. Two different transcripts stay different: if they became equal, the shorter one would be the beginning of the other. There are $2^c$ strings of $c$ bits, so there are at most $2^c$ transcripts.

> **NOTE:**
>
> **Example 4 (The rectangles of the parity protocol)** Take the [protocol](#def-communication-protocol) of [Example 1](#exm-parity-protocol) with $n = 2$. Its four [transcripts](#def-transcript) are $00$, $01$, $10$, and $11$. The set of inputs $x$ for which Alice sends $0$ is ${\mathopen{}\left\{00, 11\right\}\mathclose{}}$, and the set for which she sends $1$ is ${\mathopen{}\left\{01, 10\right\}\mathclose{}}$. Bob’s two sets are the same. So the pairs with transcript $01$, for example, form the [rectangle](#def-rectangle) ${\mathopen{}\left\{00, 11\right\}\mathclose{}} \times {\mathopen{}\left\{01, 10\right\}\mathclose{}}$, where $f$ is $1$. [Figure 2](#fig-parity-rectangles) shows all four rectangles.
>
> Show code
>
> ``` downlit
> # the values are printed in the cells, so the figure needs no legend
> inputs <- c("00", "11", "01", "10")
> is_odd <- c(0, 0, 1, 1)
> cells <- tidyr::expand_grid(row = 1:4, column = 1:4) |>
>   dplyr::mutate(value = as.integer(is_odd[row] != is_odd[column]))
> blocks <- tidyr::expand_grid(alice = 0:1, bob = 0:1)
>
> ggplot2::ggplot(cells) +
>   ggplot2::geom_tile(
>     ggplot2::aes(x = column, y = row, fill = factor(value)),
>     show.legend = FALSE
>   ) +
>   ggplot2::geom_text(ggplot2::aes(x = column, y = row, label = value)) +
>   ggplot2::geom_rect(
>     data = blocks,
>     mapping = ggplot2::aes(
>       xmin = 2 * bob + 0.5, xmax = 2 * bob + 2.5,
>       ymin = 2 * alice + 0.5, ymax = 2 * alice + 2.5
>     ),
>     fill = NA, color = "black", linewidth = 1.2
>   ) +
>   ggplot2::scale_fill_manual(
>     values = c("0" = "white", "1" = "#9ecae1")
>   ) +
>   ggplot2::scale_x_continuous(
>     breaks = 1:4, # check-unexplained-choices: allow
>     labels = inputs, position = "top"
>   ) +
>   ggplot2::scale_y_reverse(
>     breaks = 1:4, # check-unexplained-choices: allow
>     labels = inputs
>   ) +
>   ggplot2::coord_equal() +
>   ggplot2::labs(x = "Bob's input y", y = "Alice's input x") +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(
>     panel.grid = ggplot2::element_blank(),
>     axis.title.x.top = ggplot2::element_text(
>       margin = ggplot2::margin(b = 8)
>     )
>   )
> ```
>
> [![A 4 by 4 grid of 0s and 1s, with rows and columns labeled 00, 11, 01, 10. Thick lines split the grid into four 2 by 2 blocks. The upper left block, transcript 00, and the lower right block, transcript 11, hold only 0s. The upper right block, transcript 01, and the lower left block, transcript 10, hold only 1s.](communication-complexity_files/figure-html/fig-parity-rectangles-1.png)](communication-complexity_files/figure-html/fig-parity-rectangles-1.png "Figure 2: The values of the parity function for all pairs of 2-bit inputs. The rows and columns are ordered so that the inputs with an even number of 1s come first. Each outlined block holds the pairs with one transcript of the protocol, and all values in a block are equal.")
>
> Figure 2: The values of the parity function for all pairs of 2-bit inputs. The rows and columns are ordered so that the inputs with an even number of 1s come first. Each outlined block holds the pairs with one transcript of the protocol, and all values in a block are equal.

> **NOTE:**
>
> **Definition 9 (Fooling set)** Let $n$ be a positive integer, let $f$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$, and let $b \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}$. A **fooling set** for $f$ with value $b$ is a set $S$ of input pairs on which $f$ takes only the value $b$, such that swapping the second inputs of any two different pairs in $S$ gives at least one pair on which $f$ does not take the value $b$:
>
> $$\begin{aligned}
> &f(x, y) = b \\
> &\quad \text{for every } (x, y) \in S, \\
> &f(x, y') \ne b \text{ or } f(x', y) \ne b \\
> &\quad \text{for all different } (x, y), (x', y') \in S
> \end{aligned}
> \tag{11}$$
>
> ([Arora and Barak 2009, sec. 13.2.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 5 (The diagonal is a fooling set for equality)**  
>
> Let $S$ be the set of the eight pairs $(x, x)$ with $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^3$, the diagonal of [Figure 1](#fig-equality-matrix). The [equality function](#def-equality-function) $\mathrm{EQ}_3$ is $1$ on each of them. Swapping the second inputs of two different pairs $(x, x)$ and $(x', x')$ gives $(x, x')$ and $(x', x)$, where $\mathrm{EQ}_3$ is $0$. So $S$ is a [fooling set](#def-fooling-set) for $\mathrm{EQ}_3$ with value $1$.

> **NOTE:**
>
> **Theorem 3 (The communication complexity is at least the logarithm of one plus the size of a fooling set)** Let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$, where $n$ is a positive integer. If $f$ takes both values $0$ and $1$, and has a [fooling set](#def-fooling-set) $S$, then its [communication complexity](#def-communication-complexity) satisfies
>
> $$D(f) \ge \log_2 \mathopen{}\left({\mathopen{}\left|S\right|\mathclose{}} + 1\right)\mathclose{}
> \tag{12}$$
>
> (adapted from [Arora and Barak 2009, sec. 13.2.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $\pi$ be a [protocol](#def-communication-protocol) of [cost](#def-protocol-cost) $D(f)$ that [computes](#def-protocol-computes) $f$, and group the input pairs by their [transcript](#def-transcript). By [Theorem 2](#thm-protocol-rectangles), each group is a [monochromatic rectangle](#def-monochromatic-rectangle), and there are at most $2^{D(f)}$ groups. Let $b$ be the value of the [fooling set](#def-fooling-set) $S$.
>
> Suppose two different pairs $(x, y)$ and $(x', y')$ of $S$ were in one group $A \times B$. Then $x$ and $x'$ are in $A$, and $y$ and $y'$ are in $B$, so $(x, y')$ and $(x', y)$ would be in the group too. Since $f$ takes only the value $b$ on the group, it would take the value $b$ on both of these pairs. This contradicts [Equation 11](#eq-fooling-set-definition). So the pairs of $S$ are in ${\mathopen{}\left|S\right|\mathclose{}}$ different groups.
>
> The function also takes the value $1 - b$ on some pair. The group of that pair holds no pair of $S$. So there are at least ${\mathopen{}\left|S\right|\mathclose{}} + 1$ groups:
>
> $${\mathopen{}\left|S\right|\mathclose{}} + 1 \le 2^{D(f)}.
> \tag{13}$$
>
> Taking $\log_2$ of both sides gives [Equation 12](#eq-fooling-set).

> **NOTE:**
>
> **Example 6 (Equality of 3-bit inputs costs four bits)**  
>
> The [fooling set](#def-fooling-set) of [Example 5](#exm-equality-fooling-set) has $8$ pairs, and $\mathrm{EQ}_3$ takes both values, so [Theorem 3](#thm-fooling-set) gives
>
> $$D(\mathrm{EQ}_3) \ge \log_2 (8 + 1) \approx 3.17.
> \tag{14}$$
>
> The [communication complexity](#def-communication-complexity) is an integer, so it is at least $4$. By [Theorem 1](#thm-communication-upper-bound), it is at most $3 + 1 = 4$. So it is exactly $4$.

> **NOTE:**
>
> **Theorem 4 (The communication complexity of equality is one plus the length of each input)** For every positive integer $n$, the [equality function](#def-equality-function) has [communication complexity](#def-communication-complexity)
>
> $$D(\mathrm{EQ}_n) = n + 1
> \tag{15}$$
>
> (adapted from [Arora and Barak 2009, sec. 13.2.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. By [Theorem 1](#thm-communication-upper-bound), $D(\mathrm{EQ}_n)$ is at most $n + 1$.
>
> For the lower bound, let $S$ be the set of the pairs $(x, x)$ with $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. The [equality function](#def-equality-function) is $1$ on every pair of $S$. Swapping the second inputs of two different pairs $(x, x)$ and $(x', x')$ of $S$ gives the pair $(x, x')$ with $x \ne x'$, where the equality function is $0$. So $S$ is a [fooling set](#def-fooling-set) with value $1$. It has $2^n$ pairs. Since $n \ge 1$, there are two different inputs, so $\mathrm{EQ}_n$ also takes the value $0$. By [Theorem 3](#thm-fooling-set),
>
> $$\begin{aligned}
> D(\mathrm{EQ}_n)
> &\ge \log_2 \mathopen{}\left({\mathopen{}\left|S\right|\mathclose{}} + 1\right)\mathclose{} \\
> &> \log_2 {\mathopen{}\left|S\right|\mathclose{}} \\
> &= \log_2 2^n \\
> &= n.
> \end{aligned}
> \tag{16}$$
>
> The [communication complexity](#def-communication-complexity) is an integer greater than $n$, so it is at least $n + 1$.

> **NOTE:**
>
> **Example 7 (Comparing two files exactly)**  
>
> Two servers hold copies of a file of $n = 8{,}000{,}000$ bits (one megabyte), and want to know whether the copies are the same. By [Theorem 4](#thm-equality-communication), every [protocol](#def-communication-protocol) that never errs sends at least $8{,}000{,}001$ bits on some pair of files.

# 3 Protocols with shared random bits

> **NOTE:**
>
> **Definition 10 (Public-coin protocol)** Let $m$ and $n$ be positive integers. A **public-coin protocol** is a list of [protocols](#def-communication-protocol),
>
> $$\pi_r
> \quad \text{for } r \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^m,
> \tag{17}$$
>
> one for each string $r$ of $m$ bits. Before Alice and Bob start, a string $r$ is drawn at random, with all $2^m$ strings equally likely. Both parties see $r$, and they run $\pi_r$. The largest [cost](#def-protocol-cost) of any $\pi_r$ is the cost of the public-coin protocol, which does not count the bits of $r$ (adapted from [Kushilevitz and Nisan 1996, chap. 3](#ref-kushilevitz1996communication)).

> **NOTE:**
>
> **Definition 11 (Computing a function with bounded error)** Let $m$ and $n$ be positive integers, let $\varepsilon$ be a number in $[0, 1/2)$, and let $f$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$. A [public-coin protocol](#def-public-coin-protocol) with [protocols](#def-communication-protocol) $\pi_r$ for $r \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$ computes $f$ **with error at most** $\varepsilon$ if, on every input pair, the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p(x, y)$ of drawing a string $r$ that gives a wrong output is at most $\varepsilon$:
>
> $$\begin{aligned}
> &p(x, y) = {\Pr\mathopen{}\left(\pi_r(x, y) \ne f(x, y)\right)\mathclose{}} \le \varepsilon \\
> &\quad \text{for all } x, y \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n
> \end{aligned}
> \tag{18}$$
>
> (adapted from [Kushilevitz and Nisan 1996, chap. 3](#ref-kushilevitz1996communication)).

> **NOTE:**
>
> **Example 8 (Comparing 2-bit inputs with one random check)**  
>
> Take $n = 2$ and $m = 2$. The shared string $r$ has two bits. Alice sends $1$ if the number of positions where $x$ and $r$ both hold $1$ is odd, and $0$ otherwise. Bob does the same count for $y$, and sends $1$ if his result equals Alice’s bit, and $0$ otherwise. The output is Bob’s bit.
>
> This [public-coin protocol](#def-public-coin-protocol) has cost $2$. On the pair $x = 01$ and $y = 11$, where the right output for [equality](#def-equality-function) is $0$, the four strings $r$ give:
>
> | $r$  | Alice’s result | Bob’s result |   Output    |
> |:----:|:--------------:|:------------:|:-----------:|
> | $00$ |      $0$       |     $0$      | $1$ (wrong) |
> | $01$ |      $1$       |     $1$      | $1$ (wrong) |
> | $10$ |      $0$       |     $1$      |     $0$     |
> | $11$ |      $1$       |     $0$      |     $0$     |
>
> Table 1: The random check on $x = 01$ and $y = 11$, for each shared string $r$.
>
> On this pair the output is wrong with probability $2/4 = 1/2$, so one check alone does not meet [Equation 18](#eq-public-coin-error) for any $\varepsilon$ below $1/2$. Repeating the check with new random bits makes the error smaller.

> **NOTE:**
>
> **Theorem 5 (Shared random bits reduce the cost of equality to a number that does not depend on the length of the inputs)** Let $n$ be a positive integer, and let $k$ be an integer greater than one. Some [public-coin protocol](#def-public-coin-protocol) of cost $k + 1$, with [protocols](#def-communication-protocol) $\pi_r$, computes the [equality function](#def-equality-function) $\mathrm{EQ}_n$ [with error at most](#def-public-coin-error) $2^{-k}$:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(\pi_r(x, y) \ne \mathrm{EQ}_n(x, y)\right)\mathclose{}} \le 2^{-k} \\
> &\quad \text{for all } x, y \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n
> \end{aligned}
> \tag{19}$$
>
> (adapted from [Kushilevitz and Nisan 1996, chap. 3](#ref-kushilevitz1996communication)).

> **NOTE:**
>
> *Proof*. Use random strings $r$ of $m = k n$ bits. Split $r$ into $k$ strings $r_1, \dots, r_k$ of $n$ bits each. For $x, s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, let $q(x, s)$ be $1$ if the number of positions where $x$ and $s$ both hold $1$ is odd, and $0$ otherwise. The [protocol](#def-communication-protocol) $\pi_r$ is:
>
> 1.  Alice sends the $k$ bits $q(x, r_1), \dots, q(x, r_k)$.
> 2.  Bob sends $1$ if $q(y, r_i) = q(x, r_i)$ for every $i$, and $0$ otherwise.
> 3.  The output is Bob’s bit.
>
> This protocol sends $k + 1$ bits.
>
> If $x = y$, Bob always sends $1$, which is correct.
>
> Suppose $x \ne y$. The output is wrong exactly when $q(x, r_i) = q(y, r_i)$ for every $i$. Some position $j$ has $x_j \ne y_j$. Pair each string $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ with the string $s'$ that differs from it only in position $j$. One of $x_j$ and $y_j$ is $1$ and the other is $0$, so replacing $s$ by $s'$ changes exactly one of the two bits $q(x, s)$ and $q(y, s)$. So the two bits agree for exactly one string of each pair, and therefore for exactly half of the strings $s$. Each $r_i$ is equally likely to be any string, so for each $i$
>
> $${\Pr\mathopen{}\left(q(x, r_i) = q(y, r_i)\right)\mathclose{}} = \frac{1}{2}.
> \tag{20}$$
>
> The strings $r_1, \dots, r_k$ are independent, so the probability of a wrong output is
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(q(x, r_i) = q(y, r_i) \text{ for every } i\right)\mathclose{}} \\
> &\quad = \prod_{i=1}^{k} {\Pr\mathopen{}\left(q(x, r_i) = q(y, r_i)\right)\mathclose{}} \\
> &\quad = \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^k \\
> &\quad = 2^{-k}.
> \end{aligned}
> \tag{21}$$

> **NOTE:**
>
> **Example 9 (Comparing two files with random checks)**  
>
> Take the two files of [Example 7](#exm-equality-files) again. By [Theorem 5](#thm-equality-public-coin) with $k = 30$, a [public-coin protocol](#def-public-coin-protocol) compares them by sending $31$ bits instead of $8{,}000{,}001$. It errs with probability at most $2^{-30}$, which is less than one in a billion. The $31$ bits are enough for files of any length, but they do not count the shared random string. In the proof of the theorem, that string has $kn = 240{,}000{,}000$ bits.

> **NOTE:**
>
> *Remark 1* (Random bits do not help every function). Shared random bits lower the [cost](#def-protocol-cost) of [equality](#def-equality-function) from $n + 1$ to a number that does not depend on $n$. They do not do so for every function. For disjointness, which tests whether two subsets of ${\mathopen{}\left\{1, \dots, n\right\}\mathclose{}}$ have no element in common, every [public-coin protocol](#def-public-coin-protocol) whose [error is at most](#def-public-coin-error) a fixed number below $1/2$ still has cost ${\Omega\mathopen{}\left(n\right)\mathclose{}}$ ([Kalyanasundaram and Schnitger 1992](#ref-kalyanasundaram1992probabilistic)).

# 4 Memory for data streams

> **NOTE:**
>
> **Definition 12 (One-pass algorithm)** Let $s$ be a nonnegative integer. A **one-pass algorithm** with $s$ bits of memory reads a list of items once, in order ([Wikipedia contributors 2026b](#ref-wikipedia_one-pass_algorithm)). Its memory always holds a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $s$ bits, which starts at a fixed value. Reading an item replaces the memory by a string that depends only on the old memory and the item. After the last item, the algorithm gives an output that depends only on the memory.

> **NOTE:**
>
> **Example 10 (The largest item needs little memory)**  
>
> A [one-pass algorithm](#def-one-pass-algorithm) finds the largest item of a list of numbers from ${\mathopen{}\left\{1, \dots, 1000\right\}\mathclose{}}$ with $10$ bits of memory. The memory holds the largest number read so far, starting at $0$. That number has 1001 possible values, and 10 bits have 1024, so 10 bits are enough, however long the list is.

> **NOTE:**
>
> **Theorem 6 (Counting distinct items exactly in one pass requires at least one bit of memory for every two items)** Let $n$ be a positive integer. Suppose a [one-pass algorithm](#def-one-pass-algorithm) with $s$ bits of memory outputs the number of distinct items of every list of $2n$ items from ${\mathopen{}\left\{1, \dots, 2n\right\}\mathclose{}}$. Then the algorithm requires at least one bit of memory for every two items:
>
> $$s \ge n.
> \tag{22}$$
>
> (adapted from [Alon et al. 1999, sec. 3.3](#ref-alon1999space)).

> **NOTE:**
>
> *Proof*. We turn the algorithm into a [protocol](#def-communication-protocol) for the [equality function](#def-equality-function) $\mathrm{EQ}_n$. For $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, let $L(x)$ be the list of the $n$ numbers
>
> $$2i - 1 + x_i
> \quad \text{for } i = 1, \dots, n.
> \tag{23}$$
>
> The $i$th number is $2i - 1$ or $2i$, so the numbers of $L(x)$ are all different, and they are all in ${\mathopen{}\left\{1, \dots, 2n\right\}\mathclose{}}$. The lists $L(x)$ and $L(y)$ have the same $i$th number exactly when $x_i = y_i$. Numbers at different positions are never equal. So the list $L(x)$ followed by $L(y)$ has $2n$ items, and its number of distinct items is
>
> $$n + (\text{number of positions } i \text{ with } x_i \ne y_i).
> \tag{24}$$
>
> This number is $n$ exactly when $x = y$.
>
> The protocol is:
>
> 1.  Alice runs the algorithm on $L(x)$, and sends the $s$ bits then in its memory.
> 2.  Bob continues the run from that memory on $L(y)$. He sends $1$ if the output is $n$, and $0$ otherwise.
> 3.  The output of the protocol is Bob’s bit.
>
> By [Equation 24](#eq-distinct-count-equality), this [protocol computes](#def-protocol-computes) $\mathrm{EQ}_n$. Its [cost](#def-protocol-cost) is $s + 1$, which is at least the [communication complexity](#def-communication-complexity) of $\mathrm{EQ}_n$. By [Theorem 4](#thm-equality-communication),
>
> $$s + 1 \ge D(\mathrm{EQ}_n) = n + 1.
> \tag{25}$$
>
> Subtracting $1$ from both sides gives [Equation 22](#eq-distinct-count-memory).

> **NOTE:**
>
> **Example 11 (Counting distinct visitors)**  
>
> A web site has $2{,}000{,}000$ registered users, and its log lists $2{,}000{,}000$ visits, each by one of those users. By [Theorem 6](#thm-distinct-count-memory) with $n = 1{,}000{,}000$, a [one-pass algorithm](#def-one-pass-algorithm) that always counts the distinct visitors exactly needs at least $1{,}000{,}000$ bits of memory. Keeping one bit per user, set to $1$ at the user’s first visit, takes $2{,}000{,}000$ bits, so this simple method uses at most twice the memory that any exact one-pass algorithm needs.

> **NOTE:**
>
> *Remark 2* (Approximate counts with random bits need less memory). [Theorem 6](#thm-distinct-count-memory) is about algorithms that are always exactly right. For lists of numbers from ${\mathopen{}\left\{1, \dots, n\right\}\mathclose{}}$, a [one-pass algorithm](#def-one-pass-algorithm) that uses random bits, and may miss the number of distinct items by a constant factor, needs only ${O\mathopen{}\left(\log_2 n\right)\mathclose{}}$ bits of memory. It is allowed to fail with a small [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ([Alon et al. 1999](#ref-alon1999space), proposition 2.3). Neither change is enough alone: an algorithm without random bits whose answer is always within 10% of the true number, and an algorithm with random bits that is exactly right with a fixed probability above $1/2$, both need ${\Omega\mathopen{}\left(n\right)\mathclose{}}$ bits ([Alon et al. 1999](#ref-alon1999space), propositions 3.7, 3.8).

# 5 Exercises

> **NOTE:**
>
> **Exercise 1 (The communication complexity of disjointness)** Let $n$ be a positive integer. A string $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ stands for the set of positions $i$ with $x_i = 1$. Let $\mathrm{DISJ}_n(x, y)$ be $1$ if the sets of $x$ and $y$ have no position in common, and $0$ otherwise.
>
> Find the [communication complexity](#def-communication-complexity) of $\mathrm{DISJ}_n$, using a [fooling set](#def-fooling-set) for the lower bound.

> **NOTE:**
>
> *Solution 1*. For $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, let $\bar{x}$ be the string that differs from $x$ in every position. Let $S$ be the set of the pairs $(x, \bar{x})$ with $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, which has $2^n$ pairs.
>
> No position holds $1$ in both $x$ and $\bar{x}$, so $\mathrm{DISJ}_n$ is $1$ on every pair of $S$. Now take two different pairs $(x, \bar{x})$ and $(z, \bar{z})$ of $S$. Then $x \ne z$, so $x_i \ne z_i$ for some position $i$.
>
> - If $x_i = 1$ and $z_i = 0$, then $x$ and $\bar{z}$ both hold $1$ in position $i$, so $\mathrm{DISJ}_n$ is $0$ on $(x, \bar{z})$.
> - If $x_i = 0$ and $z_i = 1$, then $z$ and $\bar{x}$ both hold $1$ in position $i$, so $\mathrm{DISJ}_n$ is $0$ on $(z, \bar{x})$.
>
> So $S$ is a [fooling set](#def-fooling-set) with value $1$.
>
> When $x$ and $y$ both hold $1$ in every position, $\mathrm{DISJ}_n(x, y)$ is $0$, so the function takes both values. By [Theorem 3](#thm-fooling-set),
>
> $$\begin{aligned}
> D(\mathrm{DISJ}_n)
> &\ge \log_2 \mathopen{}\left({\mathopen{}\left|S\right|\mathclose{}} + 1\right)\mathclose{} \\
> &> \log_2 {\mathopen{}\left|S\right|\mathclose{}} \\
> &= \log_2 2^n \\
> &= n.
> \end{aligned}
> \tag{26}$$
>
> The [communication complexity](#def-communication-complexity) is an integer greater than $n$, so it is at least $n + 1$. By [Theorem 1](#thm-communication-upper-bound), it is at most $n + 1$. So it is exactly $n + 1$:
>
> $$D(\mathrm{DISJ}_n) = n + 1.
> \tag{27}$$
>
> The fooling set is from Arora and Barak ([2009, sec. 13.2.1](#ref-arora2009computational)).

# Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, chap. 13](#ref-arora2009computational)): [protocols](communication-complexity.llms.md#def-communication-protocol), four ways to prove lower bounds on their [cost](communication-complexity.llms.md#def-protocol-cost), and protocols with more than two parties. A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).
> - Kushilevitz and Nisan ([1996](#ref-kushilevitz1996communication)): a whole book on the subject, with protocols that use random bits and many applications.

# References

Alon, Noga, Yossi Matias, and Mario Szegedy. 1999. “The Space Complexity of Approximating the Frequency Moments.” *Journal of Computer and System Sciences* 58 (1): 137–47. <https://doi.org/10.1006/jcss.1997.1545>.

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Kalyanasundaram, Bala, and Georg Schnitger. 1992. “The Probabilistic Communication Complexity of Set Intersection.” *SIAM Journal on Discrete Mathematics* 5 (4): 545–57. <https://doi.org/10.1137/0405044>.

Kushilevitz, Eyal, and Noam Nisan. 1996. *Communication Complexity*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511574948>.

Wikipedia contributors. 2026a. *Communication Complexity — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Communication_complexity>.

Wikipedia contributors. 2026b. *One-Pass Algorithm — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/One-pass_algorithm>.

Back to top
