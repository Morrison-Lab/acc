# Searching for nearest neighbors

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-30 23:32:54 (PST)

Some methods predict the outcome of a new observation from the observations most like it. Fitting such a method takes no work, since it only stores the data. Each prediction is a search through the stored data. This page counts the operations that the search takes, and shows how many of them sorting the data first removes.

# 1 Comparing with every data point

> **NOTE:**
>
> **Definition 1 (Nearest neighbor)** Let $n \ge 1$ and $D \ge 1$ be integers. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1, \dots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_n \in \mathbb{R}^D$ be data points, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}} \in \mathbb{R}^D$ be a point called the *query*. A **nearest neighbor** of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}$ is a data point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_i$ whose index $i$ is in the set
>
> $$N(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}) \stackrel{\text{def}}{=}\arg \min_{j \in {\mathopen{}\left\{1, \dots, n\right\}\mathclose{}}} \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_j - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}\right\rVert\mathclose{}
> \tag{1}$$
>
> (adapted from [Friedman et al. 1977](#ref-friedman1977algorithm)). In words, no data point is at a smaller [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) from the query.

> **NOTE:**
>
> **Example 1 (The car model most like a new one)** R’s built-in `mtcars` data hold the weight and the horsepower of 32 car models ([Henderson and Velleman 1981](#ref-henderson1981building)). Suppose that a new car weighs 3000 pounds and has 150 horsepower. Which model is most like it?
>
> The two measurements have different units. Divide each one by its standard deviation over the 32 models, so that neither unit dominates the answer. Each model is then a data point in $\mathbb{R}^2$, and the new car is the query.
>
> Show code
>
> ``` downlit
> query <- c(wt = 3, hp = 150)
> spread <- c(wt = sd(mtcars$wt), hp = sd(mtcars$hp))
> models <- tibble::tibble(
>   model = rownames(mtcars),
>   weight = mtcars$wt / spread[["wt"]],
>   power = mtcars$hp / spread[["hp"]]
> )
> new_car <- query / spread
> weight_gap <- models$weight - new_car[["wt"]]
> power_gap <- models$power - new_car[["hp"]]
> models$distance <- sqrt(weight_gap^2 + power_gap^2)
> nearest <- dplyr::slice_min(models, distance)
> nearest
> ```
>
> Show code
>
> ``` downlit
> ggplot2::ggplot(models, ggplot2::aes(x = weight, y = power)) +
>   ggplot2::geom_point() +
>   ggplot2::annotate(
>     "segment",
>     x = new_car[["wt"]], y = new_car[["hp"]],
>     xend = nearest$weight, yend = nearest$power,
>     color = "firebrick"
>   ) +
>   ggplot2::annotate(
>     "point",
>     x = new_car[["wt"]], y = new_car[["hp"]],
>     shape = 4, size = 3, stroke = 1.5, color = "firebrick"
>   ) +
>   ggplot2::coord_equal() +
>   ggplot2::labs(
>     x = "Weight (standard deviations)",
>     y = "Horsepower (standard deviations)"
>   )
> ```
>
> [![Dots for 32 car models, with weight across and horsepower up, each in standard deviations. The dots rise from the lower left to the upper right. A red cross marks the new car near the middle, and a short red segment joins it to the closest dot.](nearest-neighbors_files/figure-html/fig-nearest-car-1.png)](nearest-neighbors_files/figure-html/fig-nearest-car-1.png "Figure 1: The 32 car models and the new car, the cross. The segment joins the new car to its nearest neighbor. Both axes have the same scale, so distances can be compared by eye.")
>
> Figure 1: The 32 car models and the new car, the cross. The segment joins the new car to its nearest neighbor. Both axes have the same scale, so distances can be compared by eye.
>
> [Figure 1](#fig-nearest-car) shows the answer: the [nearest neighbor](#def-nearest-neighbor) of the new car is the Ferrari Dino.

> **NOTE:**
>
> **Exercise 1 (Comparing the query with every data point)** *Exhaustive search* computes the squared [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) ${\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_i - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}\right\rVert\mathclose{}}^2$ for each data point in turn, and keeps the index of the smallest one so far.
>
> Count the arithmetic operations and comparisons that exhaustive search takes for $n$ data points in $\mathbb{R}^D$.

> **NOTE:**
>
> *Solution 1*. One squared [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) takes $3D - 1$ operations:
>
> - $D$ subtractions, one for each coordinate,
> - $D$ multiplications, to square the differences,
> - $D - 1$ additions, to sum the squares.
>
> The search computes $n$ squared distances. It also makes $n - 1$ comparisons, one for each data point after the first. The total is
>
> $$\begin{aligned}
> n (3D - 1) + (n - 1)
> &= 3nD - n + n - 1
> && \text{(expand)}
> \\
> &= 3nD - 1.
> && \text{(combine)}
> \end{aligned}
> \tag{2}$$
>
> There is no need for square roots: a smaller squared distance means a smaller distance.

> **NOTE:**
>
> **Theorem 1 (Exhaustive search takes one operation per coordinate, up to a constant factor)** Let $T(n, D)$ be the number of arithmetic operations and comparisons that exhaustive search takes to find a [nearest neighbor](#def-nearest-neighbor) among $n$ data points in $\mathbb{R}^D$. Then
>
> $$T(n, D) = 3nD - 1.
> \tag{3}$$
>
> In words, the count is [big-Theta](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-theta) of the number $nD$ of coordinates in the data.

> **NOTE:**
>
> *Proof*. The count is the solution to [Exercise 1](#exr-exhaustive-neighbor-search). Since $nD \ge 1$, it is in $[2nD, 3nD]$, so it is ${\Theta\mathopen{}\left(nD\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 2 (Classifying images by their nearest neighbors)** MNIST is a set of data with $n = 60{,}000$ training images of handwritten digits and $10{,}000$ test images, each a $28 \times 28$ grid of pixels ([LeCun et al. 1998](#ref-lecun1998gradient)). Each pixel is one coordinate, so $D = 784$.
>
> [Exhaustive search takes](#thm-exhaustive-neighbor-search) $3nD - 1$ operations. For one test image that is $3 \cdot 60{,}000 \cdot 784 - 1$, about $141$ million. For all the test images it takes about $1.4$ trillion.
>
> A [nearest-neighbor](#def-nearest-neighbor) method does no work when it is fitted. It does a whole search for every prediction. A linear model is the other way around: once it is fitted, one prediction is an inner product, which takes only $2D - 1$ operations.

# 2 Skipping data points

> **NOTE:**
>
> **Theorem 2 (A search of unprepared data takes at least one read per data point)** Let $n$ be the number of data points in $\mathbb{R}^D$, and suppose that there are at least two of them. Consider a deterministic algorithm that reads coordinates of the data points one at a time, and that returns the index of a [nearest neighbor](#def-nearest-neighbor) for every choice of the data points and the query $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}$. Let $R$ be the number of coordinates it reads on an input where no data point equals $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}$. Then
>
> $$R \ge n.
> \tag{4}$$
>
> In words, such a search takes at least one read per data point: the algorithm reads a coordinate of each one.

> **NOTE:**
>
> *Proof*. Suppose instead that on such an input the algorithm reads no coordinate of some data point $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_j$. Let $i$ be the index that it returns. Changing $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_j$ changes nothing that the algorithm reads, so it still returns $i$.
>
> - **Case** $i \ne j$. Change $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_j$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}$. Now $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_j$ is at [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) $0$ from the query, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_i$ is not, since no data point equals the query. So the answer $i$ is wrong.
> - **Case** $i = j$. There is at least one other data point. Change $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_j$ to a point farther from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{q}}\vphantom{q}}$ than that one. So the answer $j$ is wrong.
>
> Either case contradicts the assumption that the algorithm is right on every input. So it reads a coordinate of each of the $n$ data points.

> **NOTE:**
>
> **Example 3 (Skipping one car model)** Return to the [32 car models](#exm-nearest-neighbor-cars). Suppose that a search skips the model that the example found, and returns the nearest of the other 31 models. Its answer is wrong for the new car in that example.
>
> Suppose instead that the search skips the heaviest model. It gets that query right, but it has no way to know that: until it reads the skipped model, that model may be the closest of all. [Theorem 2](#thm-neighbor-search-lower-bound) says that every skipped data point carries this risk.

# 3 Sorting the data first

> **NOTE:**
>
> **Exercise 2 (Halving a sorted list)** Suppose that each data point is a single number, and that the data points are sorted from smallest to largest. Denote them by $x_1, \dots, x_n$, in that order. Let $m$ be the number of data points that are at most $q$.
>
> *Binary search* finds $m$ by comparing $q$ with a data point in the middle of the possible range, which rules out about half of the possible values of $m$ each time.
>
> Derive a bound on the number of comparisons that binary search needs to find $m$.

> **NOTE:**
>
> *Solution 2*. Before the first comparison, $m$ can be any of the $n + 1$ integers in ${\mathopen{}\left\{0, \dots, n\right\}\mathclose{}}$.
>
> Suppose that $c \ge 2$ consecutive values are still possible. Comparing $q$ with one data point $x_k$ tells whether $m \ge k$. Pick $k$ so that the comparison splits the $c$ values as evenly as it can. At most ${\mathopen{}\left\lceil c/2\right\rceil\mathclose{}}$ of them are then left.
>
> Let $t$ be a positive integer. If $c \le 2^t$, then ${\mathopen{}\left\lceil c/2\right\rceil\mathclose{}} \le 2^{t-1}$. So $t$ comparisons are enough to go from at most $2^t$ values to one. The smallest $t$ with $n + 1 \le 2^t$ is
>
> $$t = {\mathopen{}\left\lceil\log_2 (n + 1)\right\rceil\mathclose{}}.
> \tag{5}$$

> **NOTE:**
>
> **Theorem 3 (Binary search of sorted data takes logarithmically many operations)** Let $n$ be the number of data points, all of them in $\mathbb{R}$ and sorted from smallest to largest. Let $S(n)$ be the largest number of comparisons and subtractions that binary search takes to find a [nearest neighbor](#def-nearest-neighbor) of a query $q \in \mathbb{R}$. Then
>
> $$S(n) \le {\mathopen{}\left\lceil\log_2 (n + 1)\right\rceil\mathclose{}} + 3.
> \tag{6}$$
>
> In words, binary search of sorted data takes at most about $\log_2 n$ operations: doubling the number of data points adds one comparison to the bound.

> **NOTE:**
>
> *Proof*. Let $x_1, \dots, x_n$ be the sorted data points. Let $m$ be the number of data points that are at most $q$. Binary search finds $m$ with at most ${\mathopen{}\left\lceil\log_2 (n + 1)\right\rceil\mathclose{}}$ comparisons, as the solution to [Exercise 2](#exr-sorted-neighbor-search) shows.
>
> Of the data points that are at most $q$, the nearest to $q$ is the last one, $x_m$. Of the data points greater than $q$, the nearest is the first one, $x_{m+1}$. So a [nearest neighbor](#def-nearest-neighbor) is $x_m$ or $x_{m+1}$. If $m$ is $0$ or $n$, only one of them exists, and it is the answer. Otherwise two subtractions give $q - x_m$ and $x_{m+1} - q$, and one comparison tells which is smaller. So at most $3$ operations follow the search for $m$.

> **NOTE:**
>
> **Example 4 (Searching a million sorted numbers)** [Figure 2](#fig-sorted-search) compares two counts for data points with one coordinate: the $3n - 1$ operations of [Theorem 1](#thm-exhaustive-neighbor-search), and the bound of [Theorem 3](#thm-sorted-neighbor-search).
>
> Show code
>
> ``` downlit
> doublings <- 0:20
> counts <- tibble::tibble(
>   n = 2^doublings,
>   exhaustive = 3 * n - 1,
>   binary = ceiling(log2(n + 1)) + 3
> )
> curves <- tidyr::pivot_longer(
>   counts,
>   c(exhaustive, binary),
>   names_to = "search",
>   values_to = "operations"
> )
> line_types <- c(exhaustive = "solid", binary = "dashed")
> line_colors <- c(exhaustive = "firebrick", binary = "navy")
> ggplot2::ggplot(
>   curves,
>   ggplot2::aes(
>     x = n, y = operations,
>     linetype = search, color = search
>   )
> ) +
>   ggplot2::geom_line() +
>   ggplot2::scale_x_log10(labels = scales::label_comma()) +
>   ggplot2::scale_y_log10(labels = scales::label_comma()) +
>   ggplot2::scale_linetype_manual(values = line_types) +
>   ggplot2::scale_color_manual(values = line_colors) +
>   ggplot2::labs(
>     x = "Number of data points, n",
>     y = "Operations",
>     linetype = "Search",
>     color = "Search"
>   )
> ```
>
> [![Two curves against the number of data points, from 1 to about a million, with both axes logarithmic. The solid red curve, exhaustive search, is close to a straight line and ends at about three million operations. The dashed blue curve, binary search, starts at 4 operations and rises only to 24.](nearest-neighbors_files/figure-html/fig-sorted-search-1.png)](nearest-neighbors_files/figure-html/fig-sorted-search-1.png "Figure 2: Operations to find a nearest neighbor among n numbers. Both axes are logarithmic.")
>
> Figure 2: Operations to find a nearest neighbor among $n$ numbers. Both axes are logarithmic.
>
> For a million data points, exhaustive search takes 2,999,999 operations, and binary search takes at most 23.
>
> The small count does not contradict [Theorem 2](#thm-neighbor-search-lower-bound), which is about data points in any order. Sorting the data points first reads them all.

> **NOTE:**
>
> *Remark 1* (Sorting reduces the total operations if there are many queries). Merge sort puts $n$ numbers in order with ${\Theta\mathopen{}\left(n \log n\right)\mathclose{}}$ comparisons ([Cormen et al. 2009, sec. 2.3](#ref-cormen2009introduction)). One exhaustive search takes only ${\Theta\mathopen{}\left(n\right)\mathclose{}}$ operations, so sorting does not help with a single query. The sorted list serves every later query, though. With $Q$ queries, exhaustive search takes ${\Theta\mathopen{}\left(nQ\right)\mathclose{}}$ operations, and sorting followed by $Q$ binary searches takes ${O\mathopen{}\left((n + Q) \log n\right)\mathclose{}}$.

> **NOTE:**
>
> *Remark 2* (Trees for data points with several coordinates). Points in $\mathbb{R}^D$ have no single order to sort by. A $k$-d tree sorts them by one coordinate at a time: it splits the points at the [median](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-median) of one coordinate, then splits each half by a coordinate again, until few points are left in each part ([Bentley 1975](#ref-bentley1975multidimensional)).

> **NOTE:**
>
> *Remark 3* (Trees help most when there are few coordinates). For a fixed $D$, the average time to find a [nearest neighbor](#def-nearest-neighbor) in a $k$-d tree is proportional to $\log n$ ([Friedman et al. 1977](#ref-friedman1977algorithm)). The constant depends on $D$. The bound in that paper on the number of data points examined is exponential in $D$, so with many coordinates the tree may take almost as many operations as exhaustive search.

# 4 Exercises

> **NOTE:**
>
> **Exercise 3 (Finding several neighbors)** A $K$-nearest-neighbor prediction uses the $K$ data points closest to the query, not only one. Suppose that exhaustive search keeps a list of the $K$ smallest squared [distances](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) so far, in any order.
>
> Derive a bound, in [big-O notation](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o), on the operations it takes to find all $K$ neighbors.

> **NOTE:**
>
> *Solution 3*. Computing the $n$ squared [distances](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) takes $n (3D - 1)$ operations, as in the solution to [Exercise 1](#exr-exhaustive-neighbor-search). For each data point, the search finds the largest of the $K$ distances on the list, with $K - 1$ comparisons. It then compares the new distance with that one, and puts the new one in its place if it is smaller. So each data point takes at most $K$ comparisons. Let $T_K(n, D)$ be the total. Then
>
> $$\begin{aligned}
> T_K(n, D)
> &\le n (3D - 1) + nK
> && \text{(add the counts)}
> \\
> &\le 3n (D + K),
> && \text{(compare terms)}
> \end{aligned}
> \tag{7}$$
>
> which is ${O\mathopen{}\left(n (D + K)\right)\mathclose{}}$. If $K \le D$, the bound is ${O\mathopen{}\left(nD\right)\mathclose{}}$, the same as for one neighbor, up to a constant factor.

# References

Bentley, Jon Louis. 1975. “Multidimensional Binary Search Trees Used for Associative Searching.” *Communications of the ACM* 18 (9): 509–17. <https://doi.org/10.1145/361002.361007>.

Cormen, Thomas H., Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. 2009. *Introduction to Algorithms*. 3rd ed. MIT Press.

Friedman, Jerome H., Jon Louis Bentley, and Raphael Ari Finkel. 1977. “An Algorithm for Finding Best Matches in Logarithmic Expected Time.” *ACM Transactions on Mathematical Software* 3 (3): 209–26. <https://doi.org/10.1145/355744.355745>.

Henderson, Harold V., and Paul F. Velleman. 1981. “Building Multiple Regression Models Interactively.” *Biometrics* 37 (2): 391–411. <https://doi.org/10.2307/2530428>.

LeCun, Yann, Léon Bottou, Yoshua Bengio, and Patrick Haffner. 1998. “Gradient-Based Learning Applied to Document Recognition.” *Proceedings of the IEEE* 86 (11): 2278–324. <https://doi.org/10.1109/5.726791>.

Back to top
