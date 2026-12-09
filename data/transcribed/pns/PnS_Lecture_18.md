# PnS Lecture 18

[page 1]
## Towards convergence in probability

- Now define $X_n = n1_{\{U_n \leq \frac{1}{n}\}}$ where $\{U_n\}$ are i.i.d uniform.
- $X_n = n$ when $U_n \leq \frac{1}{n}$ and $X_n = 0$ otherwise.
- What can you say about the sequence $\{X_n\}$ ?
- Is it true that once an $X_n$ is zero, all higher indexed variables are also zero!? No!
- Every time (on every run of the experiment or every sample path), we will have a sequence of zero and non-zero values, where the non-zero values become rarer and rarer but will keep happening once in a while.
- On no sample path would you see convergence to zero but occurrence of non-zero values become rare.
- We now characterize this notion of convergence.

20 / 30

[page 2]
## Convergence in probability (w.h.p)

$X_n$ converges to $X$ in probability if

$$\lim_{n \to \infty} P\left(|X_n - X| > \epsilon\right) = 0 \text{ for all } \epsilon > 0.$$

- How would you compute $P\left(|X_n - X| > \epsilon\right)$ when $X_n, X$ are either continuous or discrete random variables ?
- Ex: $X_n = n$ with probability $\frac{1}{n}$ and $X_n = 0$ otherwise.
- $P(|X_n - X| > \epsilon) = P(X_n > \epsilon) = \frac{1}{n}$ when $n > \epsilon$.
- When $n < \epsilon$, we have $P(|X_n - X| > \epsilon) = 0$.
- Once $n > \epsilon$ we have $\lim_{n \to \infty} P(X_n > \epsilon) = \lim_{n \to \infty} \frac{1}{n} = 0$.
- $X_n$ converges to 0 in probability, but not almost surely.
- a.s. convergence implies convergence in probability

21 / 30

[page 3]
## Convergence in $r^{th}$ mean

$X_n$ converges to $X$ in $r^{th}$ mean if

$$\lim_{n \to \infty} E[|X_n - X|^r] = 0.$$

- How will you compute $E[|X_n - X|^r]$?
- When $r = 2$, it is convergence in mean squared sense. In addition if $X = 0$, it implies that the second moments converge to 0.
- In the convergence in probability example, do we have convergence in mean or mean square?
- Convergence in $r^{th}$ mean implies convergence in probability.

22 / 30

[page 4]
## Weak convergence (in distribution)

$X_n$ converges to $X$ in distribution if

$$\lim_{n \to \infty} F_{X_n}(x) = F_X(x) \text{ for all continuity points of } F_X(\cdot).$$

- a.s. convergence and convergence in probability imply convergence in distribution.
- Example: $X_n$ is an exponential random variable with parameter $\lambda n$.
- In this case, $F_{X_n}(x) = 1 - e^{-n\lambda x}$ and $F_X(x) = 1$ for all $x$.
- Note $x = 0$ is point of discontinuity as $F_X(0) = 1$ and $F_{X_n}(0) = 0$.
- HW EX2: $X_n$ are i.i.d Binomial$(n, \frac{\lambda}{n})$. It converges in distribution to Poisson$(\lambda)$.

23 / 30

[page 5]
## Summary

[Figure: five coloured arrow rows, each naming a mode of convergence with its definition.]

- Pointwise convergence: $\lim_{n \to \infty} X_n(\omega) = X(\omega)$ for every $\omega$
- Almost sure convergence: $\lim_{n \to \infty} X_n(\omega) = X(\omega)$ almost surely
- Convergence in probability: $\lim_{n \to \infty} \mathrm{P}(|X_n - X| > \epsilon) = 0$ for any $\varepsilon > 0$
- Mean-square convergence: $\lim_{n \to \infty} \mathrm{E}[(X_n - X)^2] = 0$
- Convergence in distribution: $\lim_{n \to \infty} F_n(x) = F(x)$ for any continuity point $x$

https://en.wikipedia.org/wiki/Convergence_of_random_variables

24 / 30

[page 6]
## Relation between modes of convergence (no proofs)

[Figure: diagram with arrows from "Almost sure convergence" and from "Mean square convergence" down to "Convergence in probability", and an arrow from "Convergence in probability" down to "Convergence in distribution".]

- Almost sure convergence $\Rightarrow$ Convergence in probability
- Mean square convergence $\Rightarrow$ Convergence in probability
- Convergence in probability $\Rightarrow$ Convergence in distribution

https://en.wikipedia.org/wiki/Proofs_of_convergence_of_random_variables

25 / 30

[page 7]
## Towards CLT

- Recall $\hat{\mu}_n = \frac{S_n}{n}$ where $S_n = \sum_{i=1}^{n} X_i$
- $\{X_i\}$ is i.i.d. with mean $\mu$ amnd variance $\sigma^2$.
- $E[\hat{\mu}_n] = \mu$ and $var(\hat{\mu}_n) = \frac{\sigma^2}{n}$
- Now consider $Y_n = \frac{\hat{\mu}_n - \mu}{\frac{\sigma}{\sqrt{n}}}$. (centering and scaling). What is the mean and variance of $Y_n$?
- $E[Y_n] = 0$ and $Var(Y_n) = 1$. What is $F_{Y_n}(\cdot)$?
- What is $\lim_{n \to \infty} F_{Y_n}(\cdot)$ ? ANS: $\Phi(\cdot) = F_{N(0,1)}(\cdot)$
- In other words, $Y_n$ converges to $Y = N(0, 1)$ in distribution.

26 / 30

[page 8]
## CLT

Let $\{X_n, n \geq 0\}$ denote a sequence of i.i.d random variables each with mean $\mu$ and variance $0 < \sigma^2 < \infty$.Denote $\hat{\mu}_n = \frac{\sum_{i=1}^{n} X_i}{n}$ and $Y_n = \frac{\hat{\mu}_n - \mu}{\frac{\sigma}{\sqrt{n}}}$. Then $Y_n$ converges to $N(0, 1)$ in distribution.

- $X_i$ could be ANY discrete or continuous r.v. with finite mean and variance.
- What is the consequence when $E[X_i] = 0$ and $Var(X_i) = 1$.
- In this case, $Y_n = \frac{S_n}{\sqrt{n}}$ and it converges in distribution to $N(0, 1)$.
- $\frac{S_n}{n}$ converges almost surely to 0 but $\frac{S_n}{\sqrt{n}}$ converges to a random variable $\mathcal{N}(0, 1)$.

27 / 30

[page 9]
## CLT

Let $\{X_n, n \geq 0\}$ denote a sequence of i.i.d random variables each with mean $\mu$ and variance $0 < \sigma^2 < \infty$.Denote $\hat{\mu}_n = \frac{\sum_{i=1}^{n} X_i}{n}$ and $Y_n = \frac{\hat{\mu}_n - \mu}{\frac{\sigma}{\sqrt{n}}}$. Then $Y_n$ converges to $N(0, 1)$ in distribution.

- CLT given a way to find approximate disribution of $\hat{\mu}_n$.
- Note that for large enough $n$, we can use the approximation that $Y_n \sim \mathcal{N}(0, 1)$.
- Since Gaussianity is preserved under affine transformation, $\hat{\mu}_n \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$

28 / 30

[page 10]
## Example from probabilitycourse.com

Assumptions:
- $X_1, X_2 \ldots$ are iid Bernoulli(p).
- $Z_n = \frac{X_1 + X_2 + \ldots + X_n - np}{\sqrt{np(1-p)}}$.

We choose $p = \frac{1}{3}$.

$$Z_1 = \frac{X_1 - p}{\sqrt{p(1-p)}}$$

$$Z_2 = \frac{X_1 + X_2 - 2p}{\sqrt{2p(1-p)}}$$

$$Z_3 = \frac{X_1 + X_2 + X_3 - 3p}{\sqrt{3p(1-p)}}$$

$$Z_{30} = \frac{\sum_{i=1}^{30} X_i - 30p}{\sqrt{30p(1-p)}}$$

[Figure: stem plots titled "PMF of $Z_1$", "PMF of $Z_2$", "PMF of $Z_3$" and "PMF of $Z_{30}$", one beside each formula. $Z_1$ has 2 stems, $Z_2$ has 3, $Z_3$ has 4, and $Z_{30}$ has many stems forming a bell shape.]

29 / 30

[page 11]
## Normal Approximation based on CLT

- Let $S_n = X_1 + \ldots X_n$ where $X_i$ are i.i.d. with mean $\mu$ and variance $\sigma^2$. If $n$ is large, CDF of $S_n$ can be approximated as follows.

$$P(S_n < c) \approx \Phi(z) \text{ where } z = \frac{c - n\mu}{\sigma\sqrt{n}}$$

https://www.youtube.com/watch?v=zeJD6dqJ5lo&t=111s

30 / 30
