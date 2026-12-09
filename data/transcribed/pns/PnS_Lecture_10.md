[page 1]
## Independence

- Back with the running example of coin and dice.
- Write down $p_{XY}(x, y)$ and $F_{XY}(x, y)$.
- Notice that $p_{XY}(1, i) = p_X(1) p_Y(i)$ and $F_{XY}(1, i) = F_X(1) F_Y(i)$.
- In general, if $p_{XY}(x, y) = p_X(x) p_Y(y)$ and $F_{XY}(x, y) = F_X(x) F_Y(y)$ we say $X$ and $Y$ are independent.

Two random variables, $X$ and $Y$ are independent if the following is true:
$p_{XY}(x, y) = p_X(x) p_Y(y)$ and $F_{XY}(x, y) = F_X(x) F_Y(y)$

12 / 26

[page 2]
## Independence

Two random variables, $X$ and $Y$ are independent if the following is true:
$p_{XY}(x, y) = p_X(x) p_Y(y)$ and $F_{XY}(x, y) = F_X(x) F_Y(y)$

- How does this relate to $\mathbb{P}(A \cap B) = \mathbb{P}(A) \mathbb{P}(B)$?
- $A = \{\omega \in \Omega : X(\omega) \leq x\}$ and $B = \{\omega \in \Omega : Y(\omega) \leq y\}$.
- $F_{XY}(x, y) := \mathbb{P}\{\omega \in \Omega : X(w) \leq x \text{ and } Y(\omega) \leq y\} = \mathbb{P}(A \cap B)$.

13 / 26

[page 3]
## $E[XY]$

- $E[X] = \sum_x x p_X(x)$ and $E[Y] = \sum_y y p_Y(y)$
- $E[X] = \sum_x \sum_y x p_{XY}(x, y)$ and $E[Y] = \sum_x \sum_y y p_{XY}(x, y)$
- How do we define $E[XY]$?
- You want to search over all values $X \times Y$ can take $(\{1, 2, .., 6\})$ and weight it by the corresponding probabilities.
- $E[XY] = \sum_x \sum_y xy p_{XY}(x, y) = 1.75 = E[X]E[Y]$.

If $X$ and $Y$ are independent, $E[XY] = E[X]E[Y]$.

14 / 26

[page 4]
## Example where $X$ and $Y$ are Dependent

- Now consider rolling a dice.
- $X = \begin{cases} 1 \text{ if outcome is odd} \\ 0 \text{ otherwise .} \end{cases}$ and $Y = \begin{cases} 1 \text{ if outcome is even} \\ 0 \text{ otherwise .} \end{cases}$
- What is $p_X(x), p_Y(y), p_{XY}(x, y)$ and $F_{XY}(x, y)$?
- What is $E[XY]$?

15 / 26

[page 5]
## Consistency conditions

- $\sum_{x, y} p_{XY}(x, y) = 1$.
- $F_{XY}(\infty, \infty) = 1$.
- $F_{XY}(-\infty, -\infty) = 0$.
- $F_{XY}(-\infty, \infty) = 0$.
- $F_{XY}(\infty, -\infty) = 0$
- $F_{XY}(x, \infty) = F_X(x)$ (marginal CDF)
- $F_{XY}(\infty, y) = F_Y(y)$ (marginal CDF)

16 / 26

[page 6]
## Multiple continuous random variables

- Pick a number uniformly at random from a unit square centered at $(.5, .5)$.
- Random variables $X$ and $Y$ represent the respective $x$ and $y$ coordinate of the point chosen.
- $F_{X,Y}(x, y)$ denotes the probability that the point chosen lies below and to left of point $(x, y)$.
- In this example, $F_{X,Y}(x, y) = xy$.
- Now visualize $F_{X,Y}(x + h, y) - F_{X,Y}(x, y)$. This is the probability that the point chosen lies in the thin strip below $y$ and between $x$ and $x + h$.

17 / 26

[page 7]
## Multiple continuous random variables

- Visualize $F_{X,Y}(x + h, y) - F_{X,Y}(x, y)$. This is the probability that the point chosen lies in the thin strip below $y$ and between $x$ and $x + h$.
- $\frac{\partial F_{XY}(x, y)}{\partial x} = lim_{h \to 0} \frac{F_{X,Y}(x + h, y) - F_{X,Y}(x, y)}{h}$.
- This is the rate of change of the joint CDF $F_{XY}(x, y)$ in the x direction.

18 / 26

[page 8]
## Multiple continuous random variables

- $\frac{\partial F_{XY}(x, y)}{\partial y} = \lim_{h \to 0} \frac{F_{X,Y}(x, y + h) - F_{X,Y}(x, y)}{h}$ denotes the rate of change of the joint CDF in the $y$ direction.
- $f_{X,Y}(x, y) := \frac{\partial^2 F_{XY}(x, y)}{\partial x \partial y}$ represents the joint probability density function.
- $f_{X,Y}(x, y) dxdy$ denotes the probability that $(X, Y)$ are in a rectangle of area $dxdy$ around $(x, y)$.
- In this example, $f_{X,Y}(x, y) = 1$.
- $F_{XY}(x, y) := \int_{-\infty}^{x} \int_{-\infty}^{y} f_{XY}(s, t) dsdt$.

19 / 26

[page 9]
## Summary for Continuous random variable

- $f_{XY}(x, y)$ denotes the joint pdf for $X$ and $Y$.
- $F_{XY}(x, y) := \int_{-\infty}^{x} \int_{-\infty}^{y} f_{XY}(s, t) dsdt$. $f_{X,Y}(x, y) := \frac{\partial^2 F_{XY}(x, y)}{\partial x \partial y}$.

The marginal pdf's $f_X$ and $f_Y$ can be obtained from the joint PDF as follows:
$f_X(x) = \int_{-\infty}^{\infty} f_{XY}(x, y) dy$ and $f_Y(y) = \int_{-\infty}^{\infty} f_{XY}(x, y) dx$

Two random variables, $X$ and $Y$ are independent if the following is true:
$f_{XY}(x, y) = f_X(x) f_Y(y), F_{XY}(x, y) = F_X(x) F_Y(y)$ and $E[XY] = E[X]E[Y]$.

- Rules similar for more than 2 random variables.

20 / 26

[page 10]
## Towards $E[g(X, Y)]$

- What about $E[aX + bY + c]$?

$$\begin{aligned}
E[aX + bY + c] &= \sum_{x,y} (ax + by + c) p_{XY}(x, y) \\
&= a \sum_{x,y} x p_{XY}(x, y) + b \sum_{x,y} y p_{XY}(x, y) \\
&\quad + c \sum_{x,y} p_{XY}(x, y) \\
&= aE[X] + bE[Y] + c.
\end{aligned}$$

- What is $E[aX + bY + c]$ for the running example?
- Along similar lines, one would expect:

$E[g(X, Y)] = \sum_x \sum_y g(x, y) p_{XY}(x, y)$

21 / 26

[page 11]
## Finding $p_Z(\cdot)$ where $Z = g(X, Y)$.

- Suppose $Z = g(X)$. Then what is $p_Z(z)$ ?
- $p_Z(z) = \sum_{\{x : g(x) = z\}} p_X(x)$.
- Now suppose $Z = g(X, Y)$ then we have

$p_Z(z) = \sum_{\{x, y : g(x, y) = z\}} p_{XY}(x, y)$

Does this need a proof? No if you are an unconscious statistician!

22 / 26

[page 12]
## $E[g(X, Y)]$

- How do we define $E[g(X, Y)]$?
- One way is to define $Z = g(X, Y)$ and find $E[Z] = \sum_z z p_Z(z)$
- Recall $p_Z(z) = \sum_{\{x, y : g(x, y) = z\}} p_{XY}(x, y)$
- This gives us $E[Z] = \sum_z \sum_{\{x, y : g(x, y) = z\}} z p_{XY}(x, y)$.
- This is same as $E[g(X, Y)] = \sum_{\{x, y\}} g(x, y) p_{XY}(x, y)$.

$E[g(X, Y)] = \sum_{xy} g(x, y) p_{XY}(xy)$

$E[g(X, Y)] = \int_{-\infty}^{\infty} \int_{-\infty}^{\infty} g(x, y) f_{XY}(x, y) dxdy$ (for continuous r.v)

23 / 26

[page 13]
## Example of function of Random variables

- Suppose $X$ and $Y$ are continuous independent random variables. Let $Z = max(X, Y)$ and $Z = min(X, Y)$ Find the CDF and pdf of $Z$ for each case.
- HW: When $X$ and $Y$ are exponential with parameters $\lambda_1$ and $\lambda_2$ then $Z$ is also exponential with parameter $\lambda_1 + \lambda_2$.

24 / 26

[page 14]
## Covariance of $X$ and $Y$

- $Cov(X, Y) = E[(X - E[X])(Y - E[Y])] = E[XY] - E[X]E[Y]$.
- When Covariance is zero, they are said to be uncorrelated.
- (Section 4.2 Bertsekas)
- https://en.wikipedia.org/wiki/Covariance

25 / 26

[page 15]
## Covariance of $X$ and $Y$

[Figure: Three scatter plots of $Y$ against $X$, stacked vertically. Top: a cloud of points sloping downward, labelled $cov(X, Y) < 0$. Middle: a round cloud with no slope, labelled $cov(X, Y) \approx 0$. Bottom: a cloud sloping upward, labelled $cov(X, Y) > 0$.]

26 / 26
