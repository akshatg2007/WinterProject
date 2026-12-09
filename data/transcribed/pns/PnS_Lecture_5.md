[page 1]
## Definition of a random variables

[Figure: A green circle labelled $\Omega$ with a small hatched region inside it, and a horizontal real line labelled $\mathbb{R}$ with an interval marked on it, labelled $B \in \mathcal{B}(\mathbb{R})$. A blue arrow labelled $X^{-1}$ goes from the interval back to the hatched region in $\Omega$, which is labelled $X^{-1}(B) = \{w \in \Omega : X(w) \in B\} \in \mathcal{F}$.]

A random variable $X$ is a map $X : (\Omega, \mathcal{F}, P) \to (\mathbb{R}, \mathcal{B}(\mathbb{R}), P_X)$ such that for each $B \in \mathcal{B}(\mathbb{R})$, the inverse image $X^{-1}(B) := \{w \in \Omega : X(w) \in B\}$ satisfies

$$\begin{aligned}
&X^{-1}(B) \in \mathcal{F} \text{ and} \\
&P_X(B) = \mathbb{P}(w \in \Omega : X(w) \in B)
\end{aligned}$$

8 / 31

[page 2]
## Random variable

- If $\Omega'$ is countable, then the random variable is called a discrete random variable.
- In this case it is convenient to use $\mathcal{F}'$ as power-set.
- If $\Omega' \subseteq \mathbb{R}$ or uncountable, then the random variable is a continuous random variable.
- In this case, $\mathcal{F}' = \mathcal{B}(\mathbb{R})$ and the definition is a bit tricky. We will deal with it later.
- You can also use $\Omega' = \mathbb{R}$ for a discrete random variable and survive! Lets not get into that.
- Notation: Random variables denoted by capital letters like $X, Y, Z$ etc. anf their realizations by small letters $x, y, z$..

9 / 31

[page 3]
## Discrete random variables

9 / 31

[page 4]
## Example of rolling two dice

- Example of rolling two dice where we are interested in the sum of two dice.
- Suppose $X$ = sum of two dice. Then we have

$$\Omega = \begin{Bmatrix} (1,1), (1,2), \ldots, (1,6) \\ (2,1), (2,2), \ldots, (2,6) \\ \vdots \\ (6,1), (6,2), \ldots, (6,6) \end{Bmatrix} \xrightarrow{X} \Omega' = \{2, 3, \ldots, 12\}$$

- $\mathcal{F}$ and $\mathcal{F}'$ are power sets of $\Omega$ and $\Omega'$ respectively.
- Is $X$ $(\mathcal{F}, \mathcal{F}')$-measurable?

10 / 31

[page 5]
## Example of rolling two dice

- Example of rolling two dice where we are interested in the sum of two dice.
- Suppose $X$ = sum of two dice. Then we have

$$\Omega = \begin{Bmatrix} (1,1), (1,2), \ldots, (1,6) \\ (2,1), (2,2), \ldots, (2,6) \\ \vdots \\ (6,1), (6,2), \ldots, (6,6) \end{Bmatrix} \xrightarrow{X} \Omega' = \{2, 3, \ldots, 12\}$$

- $\{X = 3\}$ is an event in $\mathcal{F}'$. What is its probability $P_X(\{3\})$?
- $P_X(\{3\}) = \mathbb{P}(\{\omega \in \Omega : X(\omega) = 3\}) = \mathbb{P}(\{(1,2), (2,1)\})$.

In general for $x \in \Omega'$, $P_X(\{x\}) := \mathbb{P}(\{\omega \in \Omega : X(\omega) = x\})$.
Find $P_X(\{x\})$ for all $x \in \Omega'$?

11 / 31

[page 6]
## Sum of two dice

- $\Omega' = \{2, 3, \ldots, 12\}$
- $\mathcal{F}' = \mathcal{P}(\Omega)$
- $P_X(\{x\}) = \begin{cases} \frac{x-1}{36} & \text{for } x \in \{2, 3, \ldots, 7\} \\ \frac{13-x}{36} & \text{for } x \in \{8, 9, \ldots, 12\}. \end{cases}$
- $Z$ =Sum of 4 rolls ? $\Omega$ for 4 rolls is even complicated.
- This is where $X$ is useful. $P(Z = 4) = P(X_1 = 2, X_2 = 2)$
- Here $X_1$ and $X_2$ are independent copies of random variable $X$.

12 / 31

[page 7]
## PMF and CDF

- The function $p_X(x) := P_X(\{x\})$ for $x \in \Omega'$ is called as a probability mass function (PMF) of random variable $X$.
- What is the PMF for a random variable corresponding to coin toss or roll a dice ?
- The cumulative distribution function (CDF) is defined as $F_X(x_1) := \sum_{x \leq x_1} p_X(x) = \mathbb{P}\{\omega \in \Omega : X(\omega) \leq x_1\}$.
- What is the CDF for the random variable corresponding to the coin toss or dice experiment?

13 / 31

[page 8]
## Expectation and Moments

- How do you define the mean of a collection of numbers?
- The mean or expectation of a random variable $X$ is denoted by $E[X]$ and is given by $E[X] = \sum_{x \in \Omega'} x p_X(x)$.
- What is $E[X]$ for the random variable $X$ that corresponds to the outcome of coin toss or dice experiment?
- The $n^{th}$ moment of a random variable $X$ is denoted by $E[X^n]$ and is given by $E[X^n] = \sum_{x \in \Omega'} x^n p_X(x)$.
- For a function $g(\cdot)$ of a random variable $X$, its expectation is given by $E[g(X)] := \sum_{x \in \Omega'} g(x) p_X(x)$

14 / 31

[page 9]
## Consistency of the PMF

- PMF: $p_X(x) = \mathbb{P}(\{\omega \in \Omega : X(\omega) = x\})$ for $x \in \Omega'$.
- How do you check if $p_X$ is legitimate PMF?
- $\sum_{x \in \Omega'} p_X(x) = 1$. Can you prove this?

$$\begin{aligned}
\sum_{x \in \Omega'} p_X(x) &= \sum_{x \in \Omega'} \mathbb{P}(\{\omega \in \Omega : X(\omega) = x\}) \\
&= \mathbb{P}(\cup_{x \in \Omega'} \{\omega \in \Omega : X(\omega) = x\}) \\
&= \mathbb{P}(\Omega) \quad \square
\end{aligned}$$

15 / 31

[page 10]
## Linearity of Expectation

- Recall that $E[X] = \sum_{x \in \Omega'} x p_X(x)$.
- Functions of random variables are random variables.
- Furtermore, $E[g(X)] := \sum_{x \in \Omega'} g(x) p_X(x)$
- For $Y = aX + b$, what is $E[Y]$?

$$\begin{aligned}
E[Y] &= \sum_{x \in \Omega'} (ax + b) p_X(x) \\
&= a \sum_{x \in \Omega'} x p_X(x) + b \\
&= aE[X] + b.
\end{aligned}$$

- What is the PMF of $Y$?

16 / 31

[page 11]
## PMF of $Y$ where $Y = aX + b$.

- Suppose the range of $X$ is $\Omega' = \{x_1, x_2, \ldots, x_n\}$. Then what is the range $\Omega''$ of $Y$ ?
- $\Omega'' = \{y_1, \ldots, y_n\}$ where $y_i = ax_i + b$ for $i \in \{1, 2, \ldots, n\}$.
- It is easy to see that, $p_Y(y_i) = p_X(x_i)$ for $i \in \{1, 2, \ldots, n\}$.

$$\begin{aligned}
E[Y] &= \sum_{y \in \Omega''} y p_Y(y) \\
&= \sum_{x \in \Omega'} (ax + b) p_y(ax + b) \\
&= \sum_{x \in \Omega'} (ax + b) p_x(x) \\
&= aE[X] + b.
\end{aligned}$$

- What if $Y = g(X)$ where the function $g(.)$ is many to one? What is the PMF of $Y$ then ?

17 / 31
