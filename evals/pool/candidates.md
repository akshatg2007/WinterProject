# Candidate source pages

For each question: pages that some retriever ranked in its top results but that
are not labelled. Mark the ones that really answer the question.

## pns-001 · definition
**Question:** When can a Poisson distribution be used as an approximation of a binomial one?

**Answer:** When $n$ is large and $p$ is small, with $np \to \lambda$: the Poisson PMF
$p_X(k) = e^{-\lambda} \frac{\lambda^k}{k!}$ is the limit of $\text{Binomial}(n, p)$.

**Current sources:** pns/PnS_Lecture_6#p11

### pns/PnS_Lecture_14#p3  (found by: rerank)

```
## MGF examples

- For $Exp(\lambda)$ variable, $M_X(t) = \frac{\lambda}{\lambda - t}$ for $t < \lambda$.
- For $Z \sim \mathcal{N}(\mu, \sigma^2)$, we have $M_Z(t) = e^{(\mu t + \frac{1}{2} \sigma^2 t^2)}$
- https://proofwiki.org/wiki/Moment_Generating_Function_of_Gaussian_Distribution
- HW: Find the MGF for a random variable $X$ that has the following distributions: Binomial(n,p), Normal $\mathcal{N}(0, 1)$, Poisson($\lambda$)

3 / 23
```

### pns/PnS_Lecture_18#p4  (found by: baseline, bge_small)

```
## Weak convergence (in distribution)

$X_n$ converges to $X$ in distribution if

$$\lim_{n \to \infty} F_{X_n}(x) = F_X(x) \text{ for all continuity points of } F_X(\cdot).$$

- a.s. convergence and convergence in probability imply convergence in distribution.
- Example: $X_n$ is an exponential random variable with parameter $\lambda n$.
- In this case, $F_{X_n}(x) = 1 - e^{-n\lambda x}$ and $F_X(x) = 1$ for all $x$.
- Note $x = 0$ is point of discontinuity as $F_X(0) = 1$ and $F_{X_n}(0) = 0$.
- HW EX2: $X_n$ are i.i.d Binomial$(n, \frac{\lambda}{n})$. It converges in distribution to Poisson$(\lambda)$.

23 / 30
```

### pns/PnS_Lecture_18#p5  (found by: bge_small)

```
## Summary

[Figure: five coloured arrow rows, each naming a mode of convergence with its definition.]

- Pointwise convergence: $\lim_{n \to \infty} X_n(\omega) = X(\omega)$ for every $\omega$
- Almost sure convergence: $\lim_{n \to \infty} X_n(\omega) = X(\omega)$ almost surely
- Convergence in probability: $\lim_{n \to \infty} \mathrm{P}(|X_n - X| > \epsilon) = 0$ for any $\varepsilon > 0$
- Mean-square convergence: $\lim_{n \to \infty} \mathrm{E}[(X_n - X)^2] = 0$
- Convergence in distribution: $\lim_{n \to \infty} F_n(x) = F(x)$ for any continuity point $x$

https://en.wikipedia.org/wiki/Convergence_of_random_variables

24 / 30
```

### pns/PnS_Lecture_22#p22  (found by: baseline, fixed_all, rerank)

```
## Example: MLE for Poisson Distribution

- $X_1, \ldots, X_n \sim \text{Poisson}(\lambda)$
- PMF: $P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}$
- Log-likelihood:

$$\ln L(\lambda) = \sum_{i=1}^{n} \left(x_i \ln \lambda - \lambda - \ln x_i!\right) = n\bar{x} \ln \lambda - n\lambda + C$$

- Maximize:

$$\frac{d}{d\lambda} \ln L = \frac{n\bar{x}}{\lambda} - n = 0 \Rightarrow \hat{\lambda}_{ML} = \bar{x}$$

30 / 53
```

## pns-002 · multi-slide
**Question:** Which distributions in the course have the memoryless property, and what does that property say?

**Answer:** The geometric (discrete) and the exponential (continuous) distributions.
Geometric: $P(N > k + m \mid N > k) = P(N > m)$.
Exponential: $P(X > a + h \mid X > a) = \frac{e^{-\lambda(a+h)}}{e^{-\lambda a}} = e^{-\lambda h} = P(X > h)$.
How long you have already waited doesn't change the distribution of the remaining wait.

**Current sources:** pns/PnS_Lecture_6#p10, pns/PnS_Lecture_7#p59, pns/PnS_Lecture_7#p61, pns/PnS_Lecture_7#p62

### osn/book/OSTEP_02_Introduction#p5  (found by: baseline, fixed_all)

```
INTRODUCTION TO OPERATING SYSTEMS 5
1 #include <unistd.h>
2 #include <stdio.h>
3 #include <stdlib.h>
4 #include "common.h"
5
6 int
7 main(int argc, char *argv[])
8 {
9 int *p = malloc(sizeof(int)); // a1
10 assert(p != NULL);
11 printf("(%d) address pointed to by p: %p\n",
12 getpid(), p); // a2
13 *p = 0; // a3
14 while (1) {
15 Spin(1);
16 *p = *p + 1;
17 printf("(%d) p: %d\n", getpid(), *p); // a4
18 }
19 return 0;
20 }
Figure 2.3: A Program That Accesses Memory (mem.c)
2.2 Virtualizing Memory
Now let’s consider memory. The model of physical memory pre-
sented by modern machines is very simple. Memory is just an array of
bytes; to read memory, one must specify an address to be able to access
the data stored there; to write (or update) memory, one must also specify
the data to be written to the given address.
Memory is accessed all the time when a program is running. A pro-
gram keeps all of its data structures in memory, and accesses them through
various instructions, like loads and stores or other explicit instructions
that access memory in doing their work. Don’t forget that each instruc-
tion of the program is in memory too; thus memory is accessed on each
instruction fetch.
Let’s take a look at a program (in Figure 2.3) that allocates some mem-
ory by calling malloc(). The output of this program can be found here:
prompt> ./mem
(2134) address pointed to by p: 0x200000
(2134) p: 1
(2134) p: 2
(2134) p: 3
(2134) p: 4
(2134) p: 5
ˆC
© 2008–25, ARPACI-DUSSEAU THREE EASY
PI [...]
```

### pns/PnS_Lecture_13#p1  (found by: bge_small)

```
## Topics

We have seen

- Conditioning
- Law of Iterated Expectations

This class ..

- Sums of random variables & Convolutions
- Bayes Rule revisited
- Variance of sums of random variables
- Moment Generating functions

2 / 18
```

### pns/PnS_Lecture_13#p2  (found by: bge_small)

```
## Sums of independent random variable

- Consider $Z = X + Y$. What is the pdf of $Z$ when $X$ and $Y$?
- What is $p_Z(z)$ or $f_Z(z)$?
- $p_Z(z) = \sum_{\{(x,y) : x + y = z\}} p_{X,Y}(x, y)$
- $f_Z(z) = \int_{\{(x,y) : x + y = z\}} f_{X,Y}(x, y) dxdy$.
- If $X$ and $Y$ are independent $p_{X,Y}(x, y) = p_X(x) p_Y(y)$ and $f_{X,Y}(x, y) = f_X(x) f_Y(y)$. This gives us

Convolution formula
$$\begin{aligned}
p_Z(z) &= \sum_x p_X(x) p_Y(z - x) \\
f_Z(z) &= \int_{-\infty}^{\infty} f_X(x) f_Y(z - x) dx
\end{aligned}$$

HW: What if $X$ and $Y$ are not independent?

3 / 18
```

### pns/PnS_Lecture_7#p60  (found by: baseline, rerank)

```
## Significance of Exponential r.v.

- Building blocks for Continuous time Markov Chains.
- Demonstrate memory-less property.
- $P(X > a + h | X > a) =$

11 / 26
```

## pns-003 · handwritten
**Question:** If I subtract the mean from a normal random variable and divide by its standard deviation, what mean and variance does the result have?

**Answer:** $Y = \frac{X - \mu}{\sigma}$ has $E[Y] = 0$ and $Var(Y) = \frac{1}{\sigma^2} Var(X - \mu) = 1$.

**Current sources:** pns/PnS_Lecture_8#p3

### pns/PnS_Lecture_18#p7  (found by: bge_small)

```
## Towards CLT

- Recall $\hat{\mu}_n = \frac{S_n}{n}$ where $S_n = \sum_{i=1}^{n} X_i$
- $\{X_i\}$ is i.i.d. with mean $\mu$ amnd variance $\sigma^2$.
- $E[\hat{\mu}_n] = \mu$ and $var(\hat{\mu}_n) = \frac{\sigma^2}{n}$
- Now consider $Y_n = \frac{\hat{\mu}_n - \mu}{\frac{\sigma}{\sqrt{n}}}$. (centering and scaling). What is the mean and variance of $Y_n$?
- $E[Y_n] = 0$ and $Var(Y_n) = 1$. What is $F_{Y_n}(\cdot)$?
- What is $\lim_{n \to \infty} F_{Y_n}(\cdot)$ ? ANS: $\Phi(\cdot) = F_{N(0,1)}(\cdot)$
- In other words, $Y_n$ converges to $Y = N(0, 1)$ in distribution.

26 / 30
```

### pns/PnS_Lecture_18#p8  (found by: bge_small)

```
## CLT

Let $\{X_n, n \geq 0\}$ denote a sequence of i.i.d random variables each with mean $\mu$ and variance $0 < \sigma^2 < \infty$.Denote $\hat{\mu}_n = \frac{\sum_{i=1}^{n} X_i}{n}$ and $Y_n = \frac{\hat{\mu}_n - \mu}{\frac{\sigma}{\sqrt{n}}}$. Then $Y_n$ converges to $N(0, 1)$ in distribution.

- $X_i$ could be ANY discrete or continuous r.v. with finite mean and variance.
- What is the consequence when $E[X_i] = 0$ and $Var(X_i) = 1$.
- In this case, $Y_n = \frac{S_n}{\sqrt{n}}$ and it converges in distribution to $N(0, 1)$.
- $\frac{S_n}{n}$ converges almost surely to 0 but $\frac{S_n}{\sqrt{n}}$ converges to a random variable $\mathcal{N}(0, 1)$.

27 / 30
```

### pns/PnS_Lecture_22#p6  (found by: baseline, fixed_all)

```
## Point Estimators for Mean and Variance

- We know by now that the sample mean ($\hat{\mu}_n$) is an unbiased estimator for the mean and its MSE is $\frac{\sigma^2}{n}$. It is also consistent.
- What about sample variance ? How can it be defined ?
- Since $\sigma^2 = E[(X - \mu)^2]$, we can define sample variance estimator as $\hat{\sigma}^2 = \frac{1}{n}\sum_{i=1}^{n}(X_i - \mu)^2$.
- Problem with this estimator is that it needs the true mean which will not be available!
- What if we replace true mean by sample mean in the above formula?

15 / 53
```

### pns/PnS_Lecture_22#p7  (found by: fixed_all)

```
## Point Estimators for Mean and Variance

- Let $S^2 = \frac{1}{n}\sum_{i=1}^{n}(X_i - \hat{\mu}_n)^2$ denote the sample variance (with divisor $n$).
- HW: Is $S^2$ an unbiased estimator of the true variance $\sigma^2$? If not, compute the bias.
- **Step 1:** Expand using total variance identity:

$$\begin{aligned}
\mathbb{E}[(X_i - \hat{\mu}_n)^2] &= \mathbb{E}[(X_i - \mu + \mu - \hat{\mu}_n)^2] \\
&= \mathbb{E}[(X_i - \mu)^2] + \mathbb{E}[(\hat{\mu}_n - \mu)^2] - 2\mathbb{E}[(X_i - \mu)(\hat{\mu}_n - \mu)]
\end{aligned}$$

16 / 53
```

### pns/PnS_Lecture_6#p5  (found by: rerank)

```
## Variance

- $E[g(X)] = E[(X - E[X])^2]$ is called as the variance of random variable $X$.
- $Var(X) := E[(X - E[X])^2]$
- HW: Prove that $E[(X - E[X])^2] = E[X^2] - E[X]^2$
- $\sigma_X = \sqrt{Var(X)}$ is called as the standard deviation of $X$.
- For a fair coin toss, instead of $\Omega' = \{1, -1\}$, what if we use $\{+100, -100\}$ ? The latter has more variance!
- HW: What is $Var(Y)$ where $Y = aX + b$?

22 / 31
```

### pns/PnS_Lecture_7#p32  (found by: baseline)

```
## Mean, Variance, Moments

6 / 26
```

### pns/PnS_Lecture_8#p13  (found by: bge_small)

```
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ? How do you even solve this? ($= \sqrt{2\pi}$)
- The CDF of standard normal, denoted by $\Phi(x)$ is given by

$$\Phi(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-\frac{t^2}{2}} dt$$

- $\Phi$ =These values are recorded in a table. (Fig. 3.10 in Bertsekas)

Handwritten notes:
- $\Phi(x)$ is circled; the right-hand side of the formula and "in a table" are underlined.
- $X = \mathcal{N}(\mu, \sigma^2)$ (underlined)
- $\mu = 0$, $\sigma^2 = 1$

13 / 26
```

### pns/PnS_Lecture_8#p14  (found by: bge_small)

```
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ? How do you even solve this? ($= \sqrt{2\pi}$)
- The CDF of standard normal, denoted by $\Phi(x)$ is given by

$$\Phi(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-\frac{t^2}{2}} dt$$

- $\Phi$ =These values are recorded in a table. (Fig. 3.10 in Bertsekas)
- https://en.wikipedia.org/wiki/Gaussian_function

Handwritten notes:
- $\Phi(x)$ is circled; "function" in the URL is underlined.
- $F_X(x_1)$ written next to the title (a symbol before it is scribbled out).
- $X \sim \mathcal{N}(\mu, \sigma^2)$ (double-underlined)

13 / 26
```

### pns/PnS_Lecture_8#p19  (found by: fixed_all)

```
## Significance of Gaussian r.v.

- Key role in Central limit theorem.
- $\frac{1}{n}\sum_{i=1}^{n} X_i \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ where $X_i$ is any random variable with mean $\mu$ and variance $\sigma^2$.

Handwritten notes:
- $\frac{1}{n}\sum X_i$, $X_i$, $\mathcal{N}(\mu, \frac{\sigma^2}{n})$ and $\frac{\sigma^2}{n}$ are circled.
- $E\left[\frac{1}{n}\sum_{i=1}^{n} X_i\right] = \frac{1}{n}\sum_{i=1}^{n} E[X_i] = \frac{1}{n}\sum_{i=1}^{n} \mu = \mu$ ($E[X_i] = \mu$ noted above)
- $Var(X_1 + X_2) = Var(X_1) + Var(X_2)$
- $Var\left(\frac{1}{n}\sum_{i=1}^{n} X_i\right) = \sum_{i=1}^{n} \frac{1}{n^2}\sigma_i^2 = \frac{n\sigma_i^2}{n^2} = \frac{\sigma_i^2}{n}$ (last result circled)

15 / 26
```

### pns/PnS_Lecture_8#p4  (found by: fixed_all)

```
## Gaussian random variable ($\mathcal{N}(\mu, \sigma^2)$)

- This is a real valued r.v. with two parameters, $\mu$ and $\sigma$.
- Its pdf $f_X(x) = \frac{1}{\sqrt{2\pi\sigma^2}} e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}$ for all $x \in \mathbb{R}$.
- Verify: $\int_{-\infty}^{\infty} f_X(x)dx = 1$, $E[X] = \mu$ and $Var(X) = \sigma^2$.

[Figure: two plots. Left: pdfs $\varphi_{\mu,\sigma^2}(x)$ for $x \in [-5, 5]$ with legend $\mu=0, \sigma^2=0.2$ (blue); $\mu=0, \sigma^2=1.0$ (red); $\mu=0, \sigma^2=5.0$ (orange); $\mu=-2, \sigma^2=0.5$ (green). Right: the corresponding CDFs $\Phi_{\mu,\sigma^2}(x)$ with the same legend.]

Handwritten notes:
- $E[X^2] - E[X]^2$ written next to the title.
- The pdf formula is underlined; in the Verify line, $1$ is underlined and $\mu$ and $\sigma^2$ are circled.
- $F_X(x_1) = \int_{-\infty}^{x_1} f_X(x)\,dx$
- On the left plot: the peaks of the curves and the point $x = 0$ are circled, the flat orange curve is traced over, and the legend entries $\sigma^2 = 5.0$ and $\mu = -2$ are underlined and bracketed.
- $\int_{-\infty}^{\infty} x f_X(x)\,dx = \mu$
- $E[(X-\mu)^2]$

12 / 26
```

### pns/PnS_Lecture_8#p5  (found by: fixed_all)

```
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

Handwritten notes:
- "Standard Normal" is underlined, and the $0$ and $1$ in $\mathcal{N}(0,1)$ are double-underlined.

13 / 26
```

### pns/PnS_Lecture_8#p6  (found by: baseline, bge_small, fixed_all, rerank)

```
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.

13 / 26
```

### pns/PnS_Lecture_8#p7  (found by: bge_small, fixed_all)

```
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.

Handwritten notes:
- "standard normal" is underlined; $\frac{1}{\sqrt{2\pi}}$ and the exponent are double-underlined.
- $\int_{-\infty}^{\infty} f_X(x)\,dx = 1$
- $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}}\,dx = \sqrt{2\pi}$ (the integral is circled; $\sqrt{2\pi}$ is double-underlined)
- "C" written below.

13 / 26
```

### pns/PnS_Lecture_8#p8  (found by: rerank)

```
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ?

13 / 26
```

## pns-004 · formula
**Question:** If $X$ is normal with mean $\mu$ and variance $\sigma^2$, what is the distribution of $aX + b$?

**Answer:** Also normal: $aX + b \sim \mathcal{N}(a\mu + b, a^2\sigma^2)$.

**Current sources:** pns/PnS_Lecture_8#p15, pns/PnS_Lecture_8#p16

### pns/PnS_Lecture_23#p11  (found by: bge_small)

```
## Example 2: Gaussain Pior, Likelihood & Posterior

- Suppose we observe realisation $x = (x_1, \ldots, x_n)$ of $X = (X_1, \ldots, X_n)$ where $X_i$ are i.i.d with true mean $\theta^*$ and true variance $\sigma^2$. Suppose we know $\sigma^2$ but not $\theta^*$ and also know that $X_i$ is Gaussian. How do we infer $\theta^*$?
- Lets model $\theta*$ by a Gaussian random variable $\Theta \sim \mathcal{N}(\mu_0, \sigma^2)$.
- Since $X_i$ are i.i.d, the likelihood are given by

$$f_{X|\Theta}(x|\theta) = \prod_{i=1}^{n} f_{X_i|\Theta}(x_i|\theta)$$

- Now show that $f_{\Theta|X}(\theta|x)$ is Gaussian with mean $\frac{\sum_{i=1}^{n} x_i. + \mu_0}{n}$ and variance $\frac{\sigma^2}{n+1}$.
- What happens as $n \to \infty$?

41 / 53
```

### pns/PnS_Lecture_23#p12  (found by: bge_small)

```
## Likelihood and Prior

- Likelihood of $X = (X_1, \ldots, X_n)$ given $\Theta = \theta$:

$$f_{X|\Theta}(x|\theta) = \prod_{i=1}^{n} f_{X_i|\Theta}(x_i|\theta).$$

- Using the Gaussian form:

$$f_{X|\Theta}(x|\theta) = \left(\frac{1}{\sqrt{2\pi\sigma^2}}\right)^n \exp\left(-\frac{1}{2\sigma^2}\sum_{i=1}^{n}(x_i - \theta)^2\right).$$

- Prior on $\Theta$:

$$f_\Theta(\theta) = \frac{1}{\sqrt{2\pi\sigma^2}} \exp\left(-\frac{(\theta - \mu_0)^2}{2\sigma^2}\right).$$

- Bayes' theorem for the posterior:

$$f_{\Theta|X}(\theta|x) \propto f_{X|\Theta}(x|\theta) f_\Theta(\theta).$$

42 / 53
```

### pns/PnS_Lecture_8#p13  (found by: rerank)

```
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ? How do you even solve this? ($= \sqrt{2\pi}$)
- The CDF of standard normal, denoted by $\Phi(x)$ is given by

$$\Phi(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-\frac{t^2}{2}} dt$$

- $\Phi$ =These values are recorded in a table. (Fig. 3.10 in Bertsekas)

Handwritten notes:
- $\Phi(x)$ is circled; the right-hand side of the formula and "in a table" are underlined.
- $X = \mathcal{N}(\mu, \sigma^2)$ (underlined)
- $\mu = 0$, $\sigma^2 = 1$

13 / 26
```

### pns/PnS_Lecture_8#p14  (found by: rerank)

```
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ? How do you even solve this? ($= \sqrt{2\pi}$)
- The CDF of standard normal, denoted by $\Phi(x)$ is given by

$$\Phi(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-\frac{t^2}{2}} dt$$

- $\Phi$ =These values are recorded in a table. (Fig. 3.10 in Bertsekas)
- https://en.wikipedia.org/wiki/Gaussian_function

Handwritten notes:
- $\Phi(x)$ is circled; "function" in the URL is underlined.
- $F_X(x_1)$ written next to the title (a symbol before it is scribbled out).
- $X \sim \mathcal{N}(\mu, \sigma^2)$ (double-underlined)

13 / 26
```

### pns/PnS_Lecture_8#p3  (found by: baseline, bge_small, fixed_all)

```
## Gaussian random variable ($\mathcal{N}(\mu, \sigma^2)$)

- This is a real valued r.v. with two parameters, $\mu$ and $\sigma$.
- Its pdf $f_X(x) = \frac{1}{\sqrt{2\pi\sigma^2}} e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}$ for all $x \in \mathbb{R}$.

Handwritten notes:
- $\mu$ and $\sigma^2$ in the title are underlined; the pdf formula is boxed, $f_X(x)$ and $x$ are underlined, and the term $\frac{x-\mu}{\sigma}$ is circled.
- $\left(\frac{x-\mu}{\sigma}\right)^2$
- $X \to \mu$, mean; $\sigma^2$, variance
- $Y = \frac{X-\mu}{\sigma}$ (circled)
- $E[Y] = 0$
- $Var(Y) = \frac{1}{\sigma^2} Var(X-\mu) = 1$
- $Var(aX) = a^2 Var(X)$ (written twice on the page)

12 / 26
```

### pns/PnS_Lecture_8#p4  (found by: bge_small, fixed_all)

```
## Gaussian random variable ($\mathcal{N}(\mu, \sigma^2)$)

- This is a real valued r.v. with two parameters, $\mu$ and $\sigma$.
- Its pdf $f_X(x) = \frac{1}{\sqrt{2\pi\sigma^2}} e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}$ for all $x \in \mathbb{R}$.
- Verify: $\int_{-\infty}^{\infty} f_X(x)dx = 1$, $E[X] = \mu$ and $Var(X) = \sigma^2$.

[Figure: two plots. Left: pdfs $\varphi_{\mu,\sigma^2}(x)$ for $x \in [-5, 5]$ with legend $\mu=0, \sigma^2=0.2$ (blue); $\mu=0, \sigma^2=1.0$ (red); $\mu=0, \sigma^2=5.0$ (orange); $\mu=-2, \sigma^2=0.5$ (green). Right: the corresponding CDFs $\Phi_{\mu,\sigma^2}(x)$ with the same legend.]

Handwritten notes:
- $E[X^2] - E[X]^2$ written next to the title.
- The pdf formula is underlined; in the Verify line, $1$ is underlined and $\mu$ and $\sigma^2$ are circled.
- $F_X(x_1) = \int_{-\infty}^{x_1} f_X(x)\,dx$
- On the left plot: the peaks of the curves and the point $x = 0$ are circled, the flat orange curve is traced over, and the legend entries $\sigma^2 = 5.0$ and $\mu = -2$ are underlined and bracketed.
- $\int_{-\infty}^{\infty} x f_X(x)\,dx = \mu$
- $E[(X-\mu)^2]$

12 / 26
```

## pns-005 · formula
**Question:** What does the integral of $e^{-x^2/2}$ over the whole real line come out to?

**Answer:** $\int_{-\infty}^{\infty} e^{-x^2/2}\,dx = \sqrt{2\pi}$, which is why the standard normal
pdf has the constant $\frac{1}{\sqrt{2\pi}}$.

**Current sources:** pns/PnS_Lecture_8#p7, pns/PnS_Lecture_8#p10, pns/PnS_Lecture_8#p11, pns/PnS_Lecture_8#p12, pns/PnS_Lecture_8#p13, pns/PnS_Lecture_8#p14

### pns/PnS_Lecture_8#p2  (found by: rerank)

```
## Gaussian random variable ($\mathcal{N}(\mu, \sigma^2)$)

- This is a real valued r.v. with two parameters, $\mu$ and $\sigma$.

Handwritten notes:
- $\mu$ and $\sigma$ are circled in the bullet.
- $\frac{1}{\lambda}$ written in the top-right corner.
- $X \in \mathbb{R}$
- $E[X] = \mu$, $Var(X) = \sigma^2$
- [Handwritten sketch: a bell curve over the real line labelled "pdf of $\mathcal{N}(\mu, \sigma^2)$", peak above $\mu$; the origin $0$ is marked to the left of $\mu$; a vertical band around the peak is shaded with a zigzag; the left tail region is scribbled over and labelled $\mathbb{R}$.]

12 / 26
```

### pns/PnS_Lecture_8#p3  (found by: rerank)

```
## Gaussian random variable ($\mathcal{N}(\mu, \sigma^2)$)

- This is a real valued r.v. with two parameters, $\mu$ and $\sigma$.
- Its pdf $f_X(x) = \frac{1}{\sqrt{2\pi\sigma^2}} e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}$ for all $x \in \mathbb{R}$.

Handwritten notes:
- $\mu$ and $\sigma^2$ in the title are underlined; the pdf formula is boxed, $f_X(x)$ and $x$ are underlined, and the term $\frac{x-\mu}{\sigma}$ is circled.
- $\left(\frac{x-\mu}{\sigma}\right)^2$
- $X \to \mu$, mean; $\sigma^2$, variance
- $Y = \frac{X-\mu}{\sigma}$ (circled)
- $E[Y] = 0$
- $Var(Y) = \frac{1}{\sigma^2} Var(X-\mu) = 1$
- $Var(aX) = a^2 Var(X)$ (written twice on the page)

12 / 26
```

### pns/PnS_Lecture_8#p4  (found by: rerank)

```
## Gaussian random variable ($\mathcal{N}(\mu, \sigma^2)$)

- This is a real valued r.v. with two parameters, $\mu$ and $\sigma$.
- Its pdf $f_X(x) = \frac{1}{\sqrt{2\pi\sigma^2}} e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}$ for all $x \in \mathbb{R}$.
- Verify: $\int_{-\infty}^{\infty} f_X(x)dx = 1$, $E[X] = \mu$ and $Var(X) = \sigma^2$.

[Figure: two plots. Left: pdfs $\varphi_{\mu,\sigma^2}(x)$ for $x \in [-5, 5]$ with legend $\mu=0, \sigma^2=0.2$ (blue); $\mu=0, \sigma^2=1.0$ (red); $\mu=0, \sigma^2=5.0$ (orange); $\mu=-2, \sigma^2=0.5$ (green). Right: the corresponding CDFs $\Phi_{\mu,\sigma^2}(x)$ with the same legend.]

Handwritten notes:
- $E[X^2] - E[X]^2$ written next to the title.
- The pdf formula is underlined; in the Verify line, $1$ is underlined and $\mu$ and $\sigma^2$ are circled.
- $F_X(x_1) = \int_{-\infty}^{x_1} f_X(x)\,dx$
- On the left plot: the peaks of the curves and the point $x = 0$ are circled, the flat orange curve is traced over, and the legend entries $\sigma^2 = 5.0$ and $\mu = -2$ are underlined and bracketed.
- $\int_{-\infty}^{\infty} x f_X(x)\,dx = \mu$
- $E[(X-\mu)^2]$

12 / 26
```

### pns/PnS_Lecture_8#p8  (found by: baseline)

```
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ?

13 / 26
```

### pns/PnS_Lecture_8#p9  (found by: baseline)

```
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ? How do you even solve this?

13 / 26
```

## pns-006 · formula
**Question:** How do you get the pdf of $Y = g(X)$ when $g$ is monotone and differentiable?

**Answer:** $f_Y(y) = f_X(h(y)) \left|\frac{dh}{dy}(y)\right|$, where $h$ is the inverse of $g$.
For $Y = aX + b$ this gives $f_Y(y) = \frac{1}{|a|} f_X\left(\frac{y-b}{a}\right)$.

**Current sources:** pns/PnS_Lecture_8#p39, pns/PnS_Lecture_8#p40, pns/PnS_Lecture_8#p41, pns/PnS_Lecture_8#p42, pns/PnS_Lecture_8#p43, pns/PnS_Lecture_8#p44, pns/PnS_Lecture_8#p45, pns/PnS_Lecture_8#p46

### pns/PnS_Lecture_19#p4  (found by: bge_small)

```
## Covariance matrix: Properties

- The covariance matrix $C_{\mathbf{X}}$ is always positive semi-definite, i.e., for any vector $a \neq 0$ we have $a^T C_{\mathbf{X}} a \geq 0$. Why ?

  Let $u = a^T(\mathbf{X} - E[\mathbf{X}])$, then $a^T C_{\mathbf{X}} a = E[uu^T] = E[u^2] \geq 0$

- If $\mathbf{Y} = \mathbf{AX} + \mathbf{b}$, show that $C_{\mathbf{Y}} = AC_{\mathbf{X}}A^T$. (HW)
- Now recall how we obtained the pdf of $Y$ from pdf of $X$ when $Y = g(X)$

  Consider $Y = g(X)$ where $g$ is monotone, continuous, differentiable. Then $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$ where $h$ is the inverse function of $g$.

- How does this generalize to $\mathbf{Y} = G(\mathbf{X})$? How do we get $f_{\mathbf{Y}}$ from $f_{\mathbf{X}}$ ?

4 / 36
```

### pns/PnS_Lecture_19#p5  (found by: bge_small)

```
## Functions of random vectors

- Let $\mathbf{Y} = G(\mathbf{X})$ where $G : \mathbb{R}^n \to \mathbb{R}^n$, continuous invertible with continuous partial derivatives.
- Then one can write $\mathbf{Y} = \begin{bmatrix} Y_1 \\ Y_2 \\ \vdots \\ Y_n \end{bmatrix} = \begin{bmatrix} G_1(X_1, \ldots X_n) \\ G_2(X_1, \ldots X_n) \\ \vdots \\ G_n(X_1, \ldots, X_n) \end{bmatrix}$
- For example if $\begin{bmatrix} Y_1 \\ Y_2 \end{bmatrix} = \begin{bmatrix} 2X_1 \\ X_1 + X_2 \end{bmatrix}$ then $G_1(X_1, X_2) = 2X_1$ and $G_2(X_1, X_2) = X_1 + X_2$.
- What does continuity of $G$ mean? Continuity of components?

5 / 36
```

### pns/PnS_Lecture_8#p37  (found by: baseline)

```
## Function of continuous random variables

> Consider $Y = aX + b$ where $X$ is a continuous random variable. Then $f_Y(y) = \frac{1}{|a|} f_X(\frac{y-b}{a})$.

- What if $Y = g(X)$ where $g(\cdot)$ is continuous, differentiable and monotone. Any guess?

18 / 26
```

### pns/PnS_Lecture_8#p66  (found by: fixed_all)

```
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 2: $g(x)$ is non-increasing
- $F_Y(y) = P(g(X) \le y) = P(X > h(y)) = 1 - F_X(h(y))$.
- $f_Y(y) = -\frac{d}{dy}(F_X(h(y))) = -f_X(h(y))\frac{dh}{dy}(y)$ where $\frac{dh}{dy}(y) \le 0$ as $h$ is non-increasing as well.
- Rewritten therefore as $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$. $\square$

HW: What about the case when $g$ is not monotone ?

22 / 26
```

### pns/PnS_Lecture_8#p67  (found by: fixed_all)

```
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 2: $g(x)$ is non-increasing
- $F_Y(y) = P(g(X) \le y) = P(X > h(y)) = 1 - F_X(h(y))$.
- $f_Y(y) = -\frac{d}{dy}(F_X(h(y))) = -f_X(h(y))\frac{dh}{dy}(y)$ where $\frac{dh}{dy}(y) \le 0$ as $h$ is non-increasing as well.
- Rewritten therefore as $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$. $\square$

HW: What about the case when $g$ is not monotone ?

Q: Suppose $Y = X^2$, then what is $f_Y(y)$ in terms of $f_X(x)$?

Handwritten notes:
- An arrow points to the HW line; "$= X^2$", $f_Y(y)$ and $f_X(x)$ are underlined.
- $f_Y(y)$
- Other examples: $Y = \log(X)$, $Y = aX^2 + bX$
- [Handwritten sketch, top-right: a non-monotone curve cut by several vertical lines; below it, a single hump-shaped curve crossing an axis.]

22 / 26
```

## pns-007 · concept
**Question:** What is the difference between uncorrelated and independent random variables?

**Answer:** Uncorrelated means $Cov(X, Y) = E[XY] - E[X]E[Y] = 0$. Independent random variables
are always uncorrelated, but uncorrelated random variables need not be independent.

**Current sources:** pns/PnS_Lecture_10#p14, pns/PnS_Lecture_12#p3

### pns/PnS_Lecture_10#p1  (found by: baseline, bge_small, fixed_all)

```
## Independence

- Back with the running example of coin and dice.
- Write down $p_{XY}(x, y)$ and $F_{XY}(x, y)$.
- Notice that $p_{XY}(1, i) = p_X(1) p_Y(i)$ and $F_{XY}(1, i) = F_X(1) F_Y(i)$.
- In general, if $p_{XY}(x, y) = p_X(x) p_Y(y)$ and $F_{XY}(x, y) = F_X(x) F_Y(y)$ we say $X$ and $Y$ are independent.

Two random variables, $X$ and $Y$ are independent if the following is true:
$p_{XY}(x, y) = p_X(x) p_Y(y)$ and $F_{XY}(x, y) = F_X(x) F_Y(y)$

12 / 26
```

### pns/PnS_Lecture_10#p2  (found by: bge_small, fixed_all, rerank)

```
## Independence

Two random variables, $X$ and $Y$ are independent if the following is true:
$p_{XY}(x, y) = p_X(x) p_Y(y)$ and $F_{XY}(x, y) = F_X(x) F_Y(y)$

- How does this relate to $\mathbb{P}(A \cap B) = \mathbb{P}(A) \mathbb{P}(B)$?
- $A = \{\omega \in \Omega : X(\omega) \leq x\}$ and $B = \{\omega \in \Omega : Y(\omega) \leq y\}$.
- $F_{XY}(x, y) := \mathbb{P}\{\omega \in \Omega : X(w) \leq x \text{ and } Y(\omega) \leq y\} = \mathbb{P}(A \cap B)$.

13 / 26
```

### pns/PnS_Lecture_10#p3  (found by: bge_small)

```
## $E[XY]$

- $E[X] = \sum_x x p_X(x)$ and $E[Y] = \sum_y y p_Y(y)$
- $E[X] = \sum_x \sum_y x p_{XY}(x, y)$ and $E[Y] = \sum_x \sum_y y p_{XY}(x, y)$
- How do we define $E[XY]$?
- You want to search over all values $X \times Y$ can take $(\{1, 2, .., 6\})$ and weight it by the corresponding probabilities.
- $E[XY] = \sum_x \sum_y xy p_{XY}(x, y) = 1.75 = E[X]E[Y]$.

If $X$ and $Y$ are independent, $E[XY] = E[X]E[Y]$.

14 / 26
```

### pns/PnS_Lecture_19#p1  (found by: bge_small, rerank)

```
## Random Vectors

- We are now moving from a univariate random variable to multivariate random variables, also called as random vectors.
- An n-dimensional random vector is a column vector $\mathbf{X} = (X_1, \ldots X_n)^T$ whose components $X_i$ are scalar valued random variables defined on the same space $(\Omega, \mathcal{F}, P)$.
- Since the components are on the same space, they may be correlated with each other.
- Example:$\mathbf{X} = (X_1, X_2)^T$ where $X_1 = Z_1$ ans $X_2 = Z_1 + Z_2$ where $Z_1$ and $Z_2$ are independent standard normal.
- What is the pdf, cdf, marginals, mean, variance/covariance of $X$?

1 / 36
```

### pns/PnS_Lecture_3#p15  (found by: fixed_all)

```
Mutual and Pairwise Independence
▶ A collection of events{Ai, i∈ I} are said to be mutually
independent if the P(∩j∈JAj) = ∏ j∈J P(Aj) for any subset J
of I.
▶ A collection of events{Ai, i∈ I} are said to be pairwise
independent if any pair of events from the collection are
independent.
▶ Mutual independence implies pairwise independence but not
the other way around.
▶ HW: Find an example where pairwise independence does not
imply mutual independence.
50 / 73
```

### pns/PnS_Lecture_3#p16  (found by: fixed_all)

```
Independence - Example
▶ Pick a number randomly from the set{1,..., 10}.
▶ Event A says that the number is less than 7.
▶ Event B says that the number is less than 8.
▶ Event C says that the number is even.
▶ Are the events mutually independent?
▶ Which pair of event is independent?
51 / 73
```

## pns-008 · concept
**Question:** $X$ is exponential, but its rate is itself random: $\lambda_1$ with probability $p$ and $\lambda_2$ otherwise. What is $E[X]$?

**Answer:** By the law of iterated expectation,
$E[X] = E[E[X \mid Y]] = \frac{p}{\lambda_1} + \frac{1-p}{\lambda_2}$.

**Current sources:** pns/PnS_Lecture_12#p17

### pns/PnS_Lecture_7#p48  (found by: fixed_all)

```
## $U[a, b]$

[Figure: left, the CDF $F(x)$ of $U[a, b]$: 0 up to $a$, rising linearly to 1 at $b$, then constant at 1. Right, the pdf $f(x)$: constant at $\frac{1}{b-a}$ between $a$ and $b$, and 0 elsewhere.]

Handwritten notes:
- "$U[a, b]$" in the title is circled and "$U[0, 1]$" is written and circled next to it.
- $\{H: 1/2,\ T: 1/2\}$, with a sketch of $[0, 1]$ split into an "H" half and a "T" half.
- [Handwritten sketch: $[0, 1]$ split into six equal parts at $1/6, 2/6, \ldots, 1$, labelled 1 to 6 (a die), with the 4th and 6th parts shaded.]

8 / 26
```

### pns/PnS_Lecture_7#p49  (found by: baseline, fixed_all)

```
## Exponential random variable ($Exp(\lambda)$)

9 / 26
```

### pns/PnS_Lecture_7#p50  (found by: baseline, fixed_all)

```
## Exponential random variable ($Exp(\lambda)$)

- This is a non-negative r.v. with parameter $\lambda$.

Handwritten notes:
- "$X \geq 0$", "$\lambda$"

9 / 26
```

### pns/PnS_Lecture_7#p51  (found by: fixed_all)

```
## Exponential random variable ($Exp(\lambda)$)

- This is a non-negative r.v. with parameter $\lambda$.
- Its pdf $f_X(x) = \lambda e^{-\lambda x}$ for $x \geq 0$.

Handwritten notes:
- $f_X(x) = \lambda e^{-\lambda x}$ is boxed and $\lambda e^{-\lambda x}$ is circled.
- [Handwritten sketch: several decaying exponential pdf curves starting at different heights on the y-axis, with $\lambda$ marking the starting height.]

9 / 26
```

### pns/PnS_Lecture_7#p52  (found by: bge_small, fixed_all, rerank)

```
## Exponential random variable ($Exp(\lambda)$)

- This is a non-negative r.v. with parameter $\lambda$.
- Its pdf $f_X(x) = \lambda e^{-\lambda x}$ for $x \geq 0$.
- Its CDF is given by

Handwritten notes:
- $P(X > x)$
- [Handwritten sketch: a decaying curve labelled $F_X(x)$ and $e^{-\lambda x}$, starting at 1, with $\lambda > 0$ and a point $x_1$ marked.]
- $\lambda e^{-\lambda x}$ is circled and $x \geq 0$ is boxed.
- $F_X(x) = \int_{-\infty}^{x} f_X(u)\, du$
- $F_X(x) = \int_{-\infty}^{x} \lambda e^{-\lambda u}\, du = \lambda \int_0^x e^{-\lambda u}\, du = \lambda \left[\frac{e^{-\lambda u}}{-\lambda}\right]_0^x$
- $F_X(x) = 1 - e^{-\lambda x}$ (boxed)
- $\bar{F}_X(x) = e^{-\lambda x}$ (boxed), from $-e^{-\lambda x} + 1$

9 / 26
```

### pns/PnS_Lecture_7#p53  (found by: bge_small)

```
## Exponential random variable ($Exp(\lambda)$)

- This is a non-negative r.v. with parameter $\lambda$.
- Its pdf $f_X(x) = \lambda e^{-\lambda x}$ for $x \geq 0$.
- Its CDF is given by $F_X(x) = 1 - e^{-\lambda x}$ for $x \geq 0$.

Handwritten notes:
- $E[X] = \int_{-\infty}^{\infty} x f_X(x)\, dx$
- $E[X] = \lambda \int_0^\infty x e^{-\lambda x}\, dx = 1/\lambda$ (the integral is boxed)

9 / 26
```

### pns/PnS_Lecture_7#p54  (found by: bge_small, rerank)

```
## Exponential random variable ($Exp(\lambda)$)

- This is a non-negative r.v. with parameter $\lambda$.
- Its pdf $f_X(x) = \lambda e^{-\lambda x}$ for $x \geq 0$.
- Its CDF is given by $F_X(x) = 1 - e^{-\lambda x}$ for $x \geq 0$.
- $E[X] = \frac{1}{\lambda}$ and $Var(X) = \frac{1}{\lambda^2}$

Handwritten notes:
- $Y = aX + b$ with $X \sim \text{Exp}(\lambda)$; find $f_Y(y)$.
- $\frac{1}{\lambda^2}$ is double-underlined.

9 / 26
```

## pns-009 · definition
**Question:** What is a moment generating function and where is it always defined?

**Answer:** $M_X(t) = E[e^{tX}]$: $\sum_x e^{tx} p_X(x)$ for discrete $X$, $\int e^{tx} f_X(x)\,dx$
for continuous $X$. The set of $t$ where it is finite is the region of convergence, and $t = 0$
is always in it.

**Current sources:** pns/PnS_Lecture_14#p2

### pns/PnS_Lecture_13#p1  (found by: bge_small, rerank)

```
## Topics

We have seen

- Conditioning
- Law of Iterated Expectations

This class ..

- Sums of random variables & Convolutions
- Bayes Rule revisited
- Variance of sums of random variables
- Moment Generating functions

2 / 18
```

### pns/PnS_Lecture_13#p2  (found by: bge_small)

```
## Sums of independent random variable

- Consider $Z = X + Y$. What is the pdf of $Z$ when $X$ and $Y$?
- What is $p_Z(z)$ or $f_Z(z)$?
- $p_Z(z) = \sum_{\{(x,y) : x + y = z\}} p_{X,Y}(x, y)$
- $f_Z(z) = \int_{\{(x,y) : x + y = z\}} f_{X,Y}(x, y) dxdy$.
- If $X$ and $Y$ are independent $p_{X,Y}(x, y) = p_X(x) p_Y(y)$ and $f_{X,Y}(x, y) = f_X(x) f_Y(y)$. This gives us

Convolution formula
$$\begin{aligned}
p_Z(z) &= \sum_x p_X(x) p_Y(z - x) \\
f_Z(z) &= \int_{-\infty}^{\infty} f_X(x) f_Y(z - x) dx
\end{aligned}$$

HW: What if $X$ and $Y$ are not independent?

3 / 18
```

### pns/PnS_Lecture_14#p3  (found by: baseline, bge_small, fixed_all, rerank)

```
## MGF examples

- For $Exp(\lambda)$ variable, $M_X(t) = \frac{\lambda}{\lambda - t}$ for $t < \lambda$.
- For $Z \sim \mathcal{N}(\mu, \sigma^2)$, we have $M_Z(t) = e^{(\mu t + \frac{1}{2} \sigma^2 t^2)}$
- https://proofwiki.org/wiki/Moment_Generating_Function_of_Gaussian_Distribution
- HW: Find the MGF for a random variable $X$ that has the following distributions: Binomial(n,p), Normal $\mathcal{N}(0, 1)$, Poisson($\lambda$)

3 / 23
```

### pns/PnS_Lecture_14#p4  (found by: bge_small, fixed_all)

```
## MGF

- If $M_X(t)$ is finite for all $|t| \leq \epsilon$ and for some $\epsilon > 0$ then $M_X(t)$ is infinitely differentiable on $(-\epsilon, \epsilon)$. (Property without proof)
- Let $M_X^{(r)}(t) := \frac{d^r}{dt^r} M_X(t)$ ($r^{th}$-derivative of $M_X(t)$)
- Intuitively, one can see that $M_X^{(r)}(t) = E[e^{tX} X^r]$ for all $r$.
- $E[X^r] = M_X^{(r)}(0)$
- HW: Work out these things for $Exp(\lambda)$
- HW: Find MGF for all random variables studied till now

4 / 23
```

### pns/PnS_Lecture_7#p35  (found by: baseline)

```
## Mean, Variance, Moments

- $E[X] = \int_{-\infty}^{\infty} u f_X(u) du$
- $E[X^n] = \int_{-\infty}^{\infty} u^n f_X(u) du$
- $E[g(X)] = \int_{-\infty}^{\infty} g(u) f_X(u) du$

6 / 26
```

## pns-010 · concept
**Question:** How can I generate samples of a discrete random variable using only uniform $[0, 1]$ samples?

**Answer:** The inverse transform method: draw $u \sim U[0, 1]$ and output $x_j$ when
$\sum_{i=0}^{j-1} p_i \le u < \sum_{i=0}^{j} p_i$.

**Current sources:** pns/PnS_Lecture_14#p11

### pns/PnS_Lecture_14#p7  (found by: baseline)

```
## Generate samples using uniform distribution

7 / 23
```

### pns/PnS_Lecture_14#p8  (found by: baseline, bge_small, fixed_all, rerank)

```
## Our aim: Obtain samples from a discrete random variable

- Suppose you have access to samples from a uniform random variable $U$ over support $[0, 1]$.
- Code:

```python
import numpy as np
import matplotlib.pyplot as plt
uni_samples = np.random.uniform(0, 1, 5000)
plt.hist(uni_samples, bins = 10, density = True)
plt.show()
```

[Figure: Histogram of the 5000 uniform samples over $[0, 1]$ with 10 bins; all bars have height close to 1.0.]

- *uni_samples* is a vector of 5000 realizations of uniform random variable $U$.
- You can also see it as a realization of $U_1, U_2, \ldots U_{5000}$ i.i.d uniform variables.

8 / 23
```

### pns/PnS_Lecture_15#p1  (found by: baseline, bge_small, fixed_all, rerank)

```
## Our aim: Obtain samples from a continuous random variable

- Suppose you have access to samples from a uniform random variable $U$ over support $[0, 1]$.(We will not study how to generate such samples.)
- Consider a continuous random variable $X$ with support set $\mathcal{X}$ and let $F_X(x)$ denotes its cdf.
- Support set of $X$ could be arbitrary.
- Our aim: Create i.i.d. samples of r.v. $X$ using i.i.d. samples of $U$.
- We shall again see the inverse transform method to do this.

13 / 23
```

### pns/PnS_Lecture_15#p3  (found by: bge_small)

```
## Sampling from continuous random variables

Lemma

*Let $U$ be uniform random variable over $[0, 1]$. Consider continuous r.v. $X$ with cdf $F_X(.)$. Consider a random variable $\hat{X}$ defined as follows*

$$\hat{X} := F_X^{-1}(U)$$

*Then the cdf of $\hat{X}$ is $F_X(.)$.*

- Using this lemma, how to generate samples of a continuous random variable $X$ using samples $U$?
- **Answer:** Draw $u \sim U$ and obtain $F_X^{-1}(u)$. This is a sample from $\hat{X}$ which has same distribution as $X$.
- https://en.wikipedia.org/wiki/Inverse_transform_sampling
- Do you observe anything "special" about this lemma?

15 / 23
```

### pns/PnS_Lecture_15#p4  (found by: bge_small, fixed_all)

```
## Application in data analysis

- Lemma: $\hat{X} = F_X^{-1}(U)$ has distribution $F_X(.)$.
- What will be cdf of a random variable $Y = F_X(\hat{X})$? **Uniform!**
- A consequence of this lemma is that $F_X(X)$ is a uniform distribution.
- This property is known as "probability integral transform or universality of uniform".
- This property is used to test whether a set of observations can be modelled as arising from a specified distribution $G(.)$ or not.

16 / 23
```

### pns/PnS_Lecture_15#p5  (found by: fixed_all)

```
## Evaluating Integrals via Monte Carlo approach

- Suppose you want to compute $\theta = \int_0^1 g(x) dx$ using only samples from $U[0, 1]$. How will you do it ?
- $\theta = E[g(U)]$.
- Use iid samples of $U$ and invoke strong law of large numbers (SLLN).

Suppose $X_i$ are iid, and $S_n = \sum_{i=1}^{n} X_i$. Then $\frac{S_n}{n} \to E[X]$.

- as $n \to \infty$ we have

$$\sum_{i=1}^{n} \frac{g(U_i)}{n} \to E[g(U)] = \theta$$

- HW: How will you compute $\int_a^b g(x) dx$ or $\int_0^\infty g(x) dx$ ?

17 / 23
```

## pns-011 · concept
**Question:** Explain the steps of the accept-reject method for sampling.

**Answer:** To sample $X$ with pmf $p$ using $Y$ with pmf $q$, where $\frac{p(y)}{q(y)} \le c$ for all $y$:
draw $y \sim q$, draw $u \sim U(0, 1)$, accept $y$ if $u \le \frac{p(y)}{c\,q(y)}$, otherwise reject it and repeat.

**Current sources:** pns/PnS_Lecture_16#p2

### pns/PnS_Lecture_16#p3  (found by: bge_small, fixed_all, rerank)

```
## Accept Reject method

[Figure: Flowchart. "Start" leads to a box "Generate $Y \sim g$", then a box "Generate a random number $U$", then a decision box "Is $U \leq \frac{f(Y)}{cg(Y)}$?". "Yes" leads to "Set $X = Y$"; "No" loops back to "Generate $Y \sim g$".]

- Why does the method work ?
- What is $P(y/accept)$ ? is it $p(y)$ ?

4 / 30
```

### pns/PnS_Lecture_16#p4  (found by: baseline, bge_small, fixed_all, rerank)

```
## Proof of Accept-Reject Method

- To prove that the method produces samples from $p(\cdot)$, we will compute the probability of accepting a sample $y$ from $q(\cdot)$.
- The probability of accepting $y$ is given by:

$$P(\text{accept} \mid y) = P\left(u \leq \frac{p(y)}{cq(y)}\right) = \frac{p(y)}{cq(y)}$$

  since $u \sim \mathcal{U}(0, 1)$.
- Thus, the joint probability of sampling $y \sim q(\cdot)$ and accepting it is:

$$P(\text{sample } y \text{ and accept}) = q(y) \cdot \frac{p(y)}{cq(y)} = \frac{p(y)}{c}$$

5 / 30
```

### pns/PnS_Lecture_16#p5  (found by: bge_small, fixed_all)

```
## Proof (cont'd)

- The marginal probability of accepting any sample (i.e., normalizing constant) is:

$$P(\text{accept}) = \sum_y P(\text{sample } y \text{ and accept}) = \sum_y \frac{p(y)}{c} = \frac{1}{c}$$

- The conditional probability of accepting a particular sample $y$ given that the sample was accepted is:

$$P(y \mid \text{accept}) = \frac{P(\text{sample } y \text{ and accept})}{P(\text{accept})} = \frac{\frac{p(y)}{c}}{\frac{1}{c}} = p(y)$$

- Therefore, the accepted samples are distributed according to $p(\cdot)$, proving that the method works.

6 / 30
```

### pns/PnS_Lecture_16#p6  (found by: bge_small, fixed_all)

```
## Stochastic Simulation

- This was a brief introduction to this area of stochastic simulation.
- Refer the book Simulation by Sheldon Ross!
- Some popular techniques in simulation are:
  - The inverse transform method
  - Accept-Reject method (rejection sampling)
  - Importance sampling
  - Markov Chain Monte Carlo (MCMC) methods
    - Hasting-Metropolis algorithm
    - Gibbs sampling
    - Slice sampling

7 / 30
```

### pns/PnS_Lecture_3#p24  (found by: baseline)

```
Experiments with Sampling
▶ Sampling: Sampling from a set means choosing an element
from the set.
▶ Sampling uniformly at random: All items in the set have equal
probability of being chosen.
▶ Sampling can be with replacement or without replacement.
▶ Sampling can be ordered or unordered.
▶ In ordered sampling, (a, b, c)̸= (c, b, a).
▶ This leaves us with 4 combinations.
1. Ordered sampling with replacement
2. Ordered sampling without replacement
3. Unordered sampling with replacement
4. Unordered sampling without replacement
59 / 73
```

## pns-012 · definition
**Question:** State the central limit theorem.

**Answer:** For i.i.d. $X_i$ with mean $\mu$ and variance $0 < \sigma^2 < \infty$, with
$\hat{\mu}_n = \frac{1}{n}\sum_{i=1}^n X_i$, the standardized mean
$\frac{\hat{\mu}_n - \mu}{\sigma / \sqrt{n}}$ converges in distribution to $\mathcal{N}(0, 1)$,
whatever the distribution of the $X_i$.

**Current sources:** pns/PnS_Lecture_18#p8

### pns/PnS_Lecture_17#p5  (found by: fixed_all)

```
## Detour: Incremental formula for sample mean

- Now that we know $\frac{S_n}{n} \to \mu$ we can use $\hat{\mu_n} := \frac{S_n}{n}$ as an 'estimator' for the mean especially in cases when the underlying distribution is not known.
- Note that the estimator $\hat{\mu_n}$ is a random variable. What is its cdf? what is its mean & Variance?
- $\hat{\mu_n} = \frac{S_n}{n}$ is an 'unbiased estimator' since $E[\hat{\mu_n}] = \mu$.
- $Var(\hat{\mu_n}) = \frac{\sigma^2}{n}$
- We will soon see CLT that will tell the CDF of $\hat{\mu_n}$ without any information on the law of $X_i$.

15 / 30
```

### pns/PnS_Lecture_17#p6  (found by: fixed_all)

```
## Detour: Incremental formula for sample mean

- Now given $\hat{\mu_n}$, suppose you see an additional sample $X_{n+1}$.
- How will you compute $\hat{\mu}_{n+1}$?
- Naive way : $\hat{\mu}_{n+1} = \frac{\sum_{i=1}^{n+1} X_i}{n+1}$.
- There is an incremental formula that uses $\hat{\mu_n}$.

$$\hat{\mu}_{n+1} = \hat{\mu_n} + \frac{1}{n+1}\left[X_{n+1} - \hat{\mu_n}\right]$$

- Such averaging formulas are used extensively in Reinforcement learning.

16 / 30
```

### pns/PnS_Lecture_18#p11  (found by: baseline)

```
## Normal Approximation based on CLT

- Let $S_n = X_1 + \ldots X_n$ where $X_i$ are i.i.d. with mean $\mu$ and variance $\sigma^2$. If $n$ is large, CDF of $S_n$ can be approximated as follows.

$$P(S_n < c) \approx \Phi(z) \text{ where } z = \frac{c - n\mu}{\sigma\sqrt{n}}$$

https://www.youtube.com/watch?v=zeJD6dqJ5lo&t=111s

30 / 30
```

### pns/PnS_Lecture_18#p7  (found by: baseline)

```
## Towards CLT

- Recall $\hat{\mu}_n = \frac{S_n}{n}$ where $S_n = \sum_{i=1}^{n} X_i$
- $\{X_i\}$ is i.i.d. with mean $\mu$ amnd variance $\sigma^2$.
- $E[\hat{\mu}_n] = \mu$ and $var(\hat{\mu}_n) = \frac{\sigma^2}{n}$
- Now consider $Y_n = \frac{\hat{\mu}_n - \mu}{\frac{\sigma}{\sqrt{n}}}$. (centering and scaling). What is the mean and variance of $Y_n$?
- $E[Y_n] = 0$ and $Var(Y_n) = 1$. What is $F_{Y_n}(\cdot)$?
- What is $\lim_{n \to \infty} F_{Y_n}(\cdot)$ ? ANS: $\Phi(\cdot) = F_{N(0,1)}(\cdot)$
- In other words, $Y_n$ converges to $Y = N(0, 1)$ in distribution.

26 / 30
```

### pns/PnS_Lecture_8#p18  (found by: baseline, bge_small, fixed_all, rerank)

```
## Significance of Gaussian r.v.

- Key role in Central limit theorem.

Handwritten notes:
- $S_n \to E[X]$ ($S_n$ circled)
- $S_n = \frac{1}{n}\sum_{i=1}^{n} X_i \longrightarrow E[X]$ (the $\frac{1}{n}$ is circled, $E[X]$ is circled)
- $Z_n = \frac{1}{\sqrt{n}} \sum_{i=1}^{n} \left(\frac{X_i - \mu}{\sigma}\right)$ (written twice; $Z_n$ circled, $X_i$ circled in the second copy)
- $\mathcal{N}(0,1)$
- $n \to \infty$: $Z_n \sim \mathcal{N}(0,1)$ ($\mu, \sigma^2$ written above the $0, 1$)
- $\mathcal{N}(0,1)$ (double-underlined)

15 / 26
```

### pns/PnS_Lecture_8#p19  (found by: bge_small, fixed_all, rerank)

```
## Significance of Gaussian r.v.

- Key role in Central limit theorem.
- $\frac{1}{n}\sum_{i=1}^{n} X_i \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ where $X_i$ is any random variable with mean $\mu$ and variance $\sigma^2$.

Handwritten notes:
- $\frac{1}{n}\sum X_i$, $X_i$, $\mathcal{N}(\mu, \frac{\sigma^2}{n})$ and $\frac{\sigma^2}{n}$ are circled.
- $E\left[\frac{1}{n}\sum_{i=1}^{n} X_i\right] = \frac{1}{n}\sum_{i=1}^{n} E[X_i] = \frac{1}{n}\sum_{i=1}^{n} \mu = \mu$ ($E[X_i] = \mu$ noted above)
- $Var(X_1 + X_2) = Var(X_1) + Var(X_2)$
- $Var\left(\frac{1}{n}\sum_{i=1}^{n} X_i\right) = \sum_{i=1}^{n} \frac{1}{n^2}\sigma_i^2 = \frac{n\sigma_i^2}{n^2} = \frac{\sigma_i^2}{n}$ (last result circled)

15 / 26
```

### pns/PnS_Lecture_8#p20  (found by: bge_small)

```
## Significance of Gaussian r.v.

- Key role in Central limit theorem.
- $\frac{1}{n}\sum_{i=1}^{n} X_i \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ where $X_i$ is any random variable with mean $\mu$ and variance $\sigma^2$.
- Building block for multinomial Gaussian vector and Gaussian processes (GP).

Handwritten notes:
- $\frac{1}{n}\sum X_i$ is circled; $\mathcal{N}(\mu, \frac{\sigma^2}{n})$, "multinomial Gaussian vector", "Gaussian" and "processes" are underlined.
- $X \downarrow [\ \ ]_{m \times 1}$
- $\begin{bmatrix} X_1 \\ X_2 \\ \vdots \\ X_m \end{bmatrix}_{m \times 1}$
- [Handwritten sketch: a real line $\mathbb{R}$ with a point $t_1$; an arrow from $t_1$ points to $\mathcal{N}(\mu(t_1), \sigma^2(t_1))$, and another arrow points to an unfinished "$\mathcal{N}($".]

15 / 26
```

### pns/PnS_Lecture_8#p21  (found by: bge_small)

```
## Significance of Gaussian r.v.

- Key role in Central limit theorem.
- $\frac{1}{n}\sum_{i=1}^{n} X_i \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ where $X_i$ is any random variable with mean $\mu$ and variance $\sigma^2$.
- Building block for multinomial Gaussian vector and Gaussian processes (GP).
- Gaussian process are used in Bayesian Optimization (black-box optimization).

Handwritten notes:
- "Central limit theorem", "multinomial Gaussian vector" and "Gaussian" are underlined; "Bayesian Optimization" is boxed.
- $f(x)$ (circled)
- $x_{n+1} = x_n - \alpha \nabla f(x_n)$ (underlined)
- [Handwritten sketch: a curve with a peak, partly shaded, with the optimum $x^*$ marked on the axis.]

15 / 26
```

### pns/PnS_Lecture_8#p23  (found by: rerank)

```
## Significance of Gaussian r.v.

- Key role in Central limit theorem.
- $\frac{1}{n}\sum_{i=1}^{n} X_i \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ where $X_i$ is any random variable with mean $\mu$ and variance $\sigma^2$.
- Building block for multinomial Gaussian vector and Gaussian processes (GP).
- Gaussian process are used in Bayesian Optimization (black-box optimization).
- Brownian motion is a type of GP and is used in Finance.
- GP Regression, Gaussian mixture models, used widely in ML.

15 / 26
```

### pns/PnS_Lecture_9#p1  (found by: bge_small)

```
## This Lecture ..

- Right-continuity of CDF
- Mixed random variables
- Multiple random variables

2 / 26
```

### pns/PnS_Lecture_9#p2  (found by: bge_small)

```
## For a r.v. $X$, its CDF satisfies the following

- $F_X(\infty) = 1$ and $F_X(-\infty) = 0$ when $P(-\infty < X < \infty) = 1$.
- $F_X : \mathbb{R} \to [0, 1]$ is non-decreasing and right continuous.
- At point of discontinuity $x$ we have
  1. right hand limit $F_X(x+) := \lim_{\epsilon \downarrow 0} F_X(x + \epsilon)$
  2. left hand limit $F_X(x-) := \lim_{\epsilon \uparrow 0} F_X(x - \epsilon)$
  3. $F_X(x-) \neq F_X(x+)$.
  4. $F_X(x)$ could be set to either of the two. Which one?
- Right continuity mandates that at point of discontinuity, we have $F_X(x) = F_X(x+)$.
- By default, $F_X(x) = F_X(x+) = F_X(x-)$ if $F_X(x)$ is continuous at $x$.

3 / 26
```

## pns-013 · definition
**Question:** What does Markov's inequality say and when can it be used?

**Answer:** For a non-negative random variable $X$ and $a > 0$: $P(X \ge a) \le \frac{E[X]}{a}$.
It only applies to non-negative random variables and bounds tail probabilities.

**Current sources:** pns/PnS_Lecture_22#p2

### pns/PnS_Lecture_22#p3  (found by: baseline, fixed_all, rerank)

```
## Proof of Markov's Inequality

**Proof:**
Let $X$ be a positive continuous random variable. We start by writing the expectation $\mathbb{E}[X]$ as:

$$\mathbb{E}[X] = \int_{-\infty}^{\infty} x f_X(x)\, dx = \int_{0}^{\infty} x f_X(x)\, dx \quad (\text{since } X \geq 0).$$

For any $a > 0$, we can split the integral as follows:

$$\mathbb{E}[X] = \int_{0}^{a} x f_X(x)\, dx + \int_{a}^{\infty} x f_X(x)\, dx.$$

Thus,

$$\mathbb{E}[X] \geq \int_{a}^{\infty} x f_X(x)\, dx.$$

12 / 53
```

### pns/PnS_Lecture_22#p4  (found by: fixed_all, rerank)

```
## Proof of Markov's Inequality (cont'd)

Since $x \geq a$ for $x \in [a, \infty)$, we have

$$\int_{a}^{\infty} x f_X(x)\, dx \geq \int_{a}^{\infty} a f_X(x)\, dx = a \int_{a}^{\infty} f_X(x)\, dx.$$

Now, we recognize that $\int_{a}^{\infty} f_X(x)\, dx = \mathbb{P}(X \geq a)$, so:

$$\mathbb{E}[X] \geq a \cdot \mathbb{P}(X \geq a).$$

Dividing both sides by $a$ (for $a > 0$), we conclude:

$$\mathbb{P}(X \geq a) \leq \frac{\mathbb{E}[X]}{a}.$$

$\square$

13 / 53
```

### pns/PnS_Lecture_22#p5  (found by: bge_small)

```
## Consistency of estimators

Theorem
*Let $\hat{\Theta}_1, \hat{\Theta}_2, \ldots,$ be a sequence of point estimators of $\theta^*$. If*

$$\lim_{n \to \infty} MSE(\hat{\Theta}_n) = 0$$

*then $\hat{\Theta}_n$ is a consistent estimator of $\theta^*$*

$$\begin{aligned}
P(|\hat{\Theta}_n - \theta^*| \geq \epsilon) &= P(|\hat{\Theta}_n - \theta^*|^2 \geq \epsilon^2) \\
&\leq \frac{E[\hat{\Theta}_n - \theta^*]^2}{\epsilon^2} \quad \text{Markov Inequality} \\
&= \frac{MSE(\hat{\Theta}_n)}{\epsilon^2} \\
&\to 0 \text{ as } n \to \infty.
\end{aligned}$$

14 / 53
```

### pns/PnS_Lecture_22#p6  (found by: bge_small)

```
## Point Estimators for Mean and Variance

- We know by now that the sample mean ($\hat{\mu}_n$) is an unbiased estimator for the mean and its MSE is $\frac{\sigma^2}{n}$. It is also consistent.
- What about sample variance ? How can it be defined ?
- Since $\sigma^2 = E[(X - \mu)^2]$, we can define sample variance estimator as $\hat{\sigma}^2 = \frac{1}{n}\sum_{i=1}^{n}(X_i - \mu)^2$.
- Problem with this estimator is that it needs the true mean which will not be available!
- What if we replace true mean by sample mean in the above formula?

15 / 53
```

### pns/PnS_Lecture_7#p60  (found by: baseline, fixed_all)

```
## Significance of Exponential r.v.

- Building blocks for Continuous time Markov Chains.
- Demonstrate memory-less property.
- $P(X > a + h | X > a) =$

11 / 26
```

### pns/PnS_Lecture_7#p61  (found by: fixed_all)

```
## Significance of Exponential r.v.

- Building blocks for Continuous time Markov Chains.
- Demonstrate memory-less property.
- $P(X > a + h | X > a) = \frac{e^{-\lambda(a+h)}}{e^{-\lambda(a)}} = e^{-\lambda(h)} = P(X > h)$.

11 / 26
```

### pns/PnS_Lecture_7#p62  (found by: fixed_all)

```
## Significance of Exponential r.v.

- Building blocks for Continuous time Markov Chains.
- Demonstrate memory-less property.
- $P(X > a + h | X > a) = \frac{e^{-\lambda(a+h)}}{e^{-\lambda(a)}} = e^{-\lambda(h)} = P(X > h)$.
- Used extensively in Queueing theory to model inter-arrival time and service time of jobs.

Handwritten notes:
- $P(X > a)$
- $\int_{l}^{l+h} f_X(x)\, dx = P(X \in (l, l+h)) \approx f_X(l)h$
- $P(X > a + h \mid X > a)$ is circled, with both $a$'s circled; $e^{-\lambda(h)}$ is circled with an arrow: "ind of $a$".
- $\frac{1 - a - h}{1 - a}$ (circled, double-underlined)
- "B happens after A"
- $P(X = l_1) \neq 0$ if $l_1$ has point mass

11 / 26
```

## pns-014 · formula
**Question:** How does the mean squared error of an estimator split into bias and variance?

**Answer:** $MSE(\hat{\Theta}) = E[(\hat{\Theta} - \theta^*)^2] = Var(\hat{\Theta}) + Bias(\hat{\Theta})^2$,
so a slightly biased estimator can have lower MSE if its variance is much lower.

**Current sources:** pns/PnS_Lecture_21#p8

### pns/PnS_Lecture_22#p1  (found by: bge_small, rerank)

```
## RECAP

- A point estimator $\hat{\Theta}$ is a function of the random samples $\hat{\Theta} = h(X_1, \ldots X_n)$
- The Bias $B(\hat{\Theta})$ of an estimator $\hat{\Theta}$ is defined as

$$B(\hat{\Theta}) = E[\hat{\Theta}] - \theta^*$$

- The mean squared error of an estimator $\hat{\Theta}$ is defined as

$$MSE(\hat{\Theta}) = E[(\hat{\Theta} - \theta^*)^2]$$

- $MSE(\hat{\Theta}) = Var(\hat{\Theta}) + Bias(\hat{\Theta})^2$
- We say that $\hat{\Theta}_n$ is a **consistent estimator** of $\theta$, if

$$\lim_{n \to \infty} P(|\hat{\Theta}_n - \theta^*| \geq \epsilon) = 0, \quad \text{for all } \epsilon > 0$$

10 / 53
```

### pns/PnS_Lecture_22#p6  (found by: baseline)

```
## Point Estimators for Mean and Variance

- We know by now that the sample mean ($\hat{\mu}_n$) is an unbiased estimator for the mean and its MSE is $\frac{\sigma^2}{n}$. It is also consistent.
- What about sample variance ? How can it be defined ?
- Since $\sigma^2 = E[(X - \mu)^2]$, we can define sample variance estimator as $\hat{\sigma}^2 = \frac{1}{n}\sum_{i=1}^{n}(X_i - \mu)^2$.
- Problem with this estimator is that it needs the true mean which will not be available!
- What if we replace true mean by sample mean in the above formula?

15 / 53
```

### pns/PnS_Lecture_22#p7  (found by: baseline, bge_small, fixed_all)

```
## Point Estimators for Mean and Variance

- Let $S^2 = \frac{1}{n}\sum_{i=1}^{n}(X_i - \hat{\mu}_n)^2$ denote the sample variance (with divisor $n$).
- HW: Is $S^2$ an unbiased estimator of the true variance $\sigma^2$? If not, compute the bias.
- **Step 1:** Expand using total variance identity:

$$\begin{aligned}
\mathbb{E}[(X_i - \hat{\mu}_n)^2] &= \mathbb{E}[(X_i - \mu + \mu - \hat{\mu}_n)^2] \\
&= \mathbb{E}[(X_i - \mu)^2] + \mathbb{E}[(\hat{\mu}_n - \mu)^2] - 2\mathbb{E}[(X_i - \mu)(\hat{\mu}_n - \mu)]
\end{aligned}$$

16 / 53
```

### pns/PnS_Lecture_22#p8  (found by: baseline, fixed_all, rerank)

```
## Point Estimators for Mean and Variance

- Let $S^2 = \frac{1}{n}\sum_{i=1}^{n}(X_i - \hat{\mu}_n)^2$ denote the sample variance (with divisor $n$).
- HW: Is $S^2$ an unbiased estimator of the true variance $\sigma^2$? If not, compute the bias.
- **Step 1:** Expand using total variance identity:

$$\begin{aligned}
\mathbb{E}[(X_i - \hat{\mu}_n)^2] &= \mathbb{E}[(X_i - \mu + \mu - \hat{\mu}_n)^2] \\
&= \mathbb{E}[(X_i - \mu)^2] + \mathbb{E}[(\hat{\mu}_n - \mu)^2] - 2\mathbb{E}[(X_i - \mu)(\hat{\mu}_n - \mu)]
\end{aligned}$$

- Use known results:

$$\mathbb{E}[(X_i - \mu)^2] = \sigma^2, \quad \mathbb{E}[(\hat{\mu}_n - \mu)^2] = \frac{\sigma^2}{n}$$

$$\mathbb{E}[(X_i - \mu)(\hat{\mu}_n - \mu)] = \frac{\sigma^2}{n}$$

16 / 53
```

## pns-015 · concept
**Question:** Give an example of an estimator that is biased but still consistent.

**Answer:** For $X_i \sim \mathcal{N}(\mu, \sigma^2)$, $\hat{\mu}'_n = \frac{1}{n}\sum_{i=1}^n X_i + \frac{1}{n}$
has bias $\frac{1}{n}$, but $\hat{\mu}'_n \xrightarrow{p} \mu$ as $n \to \infty$.

**Current sources:** pns/PnS_Lecture_22#p12

### pns/PnS_Lecture_21#p5  (found by: baseline)

```
## Frequentist or Classical Inference

- Classical Inference models the unknown quantity as a constant and come up with estimators that are deterministic functions of the observed data.
- Given data, these estimators are deterministic functions of the data, but in reality are also random variables.
- For example sample mean as an estimator for the mean.

5 / 53
```

### pns/PnS_Lecture_21#p9  (found by: fixed_all, rerank)

```
## Consistency of estimators

- What happens to estimators as the size of the data set ($|\mathcal{D}| = n$) increases? Do all estimators converge to $\theta^*$?
- Not necessarily! For examples $\hat{\Theta}_1 = X_i$ where $X_i$ is picked random from $\mathcal{D}$ does not converge.
- What about $\hat{\mu}_n$. Using SLLN, we see that this does.
- Let $\hat{\Theta}_1, \hat{\Theta}_2, \ldots, \hat{\Theta}_n, \ldots,$ be a sequence of point estimators of $\theta^*$ (here $n$ denotes the size of the dataset) We say that $\hat{\Theta}_n$ is a **consistent estimator** of $\theta$, if

$$\lim_{n \to \infty} P(|\hat{\Theta}_n - \theta^*| \geq \epsilon) = 0, \quad \text{for all } \epsilon > 0$$

- This is convergence in probability. If almost sure convergence holds, it is called strongly consistent.
- Clearly, $\hat{\Theta}_n = \hat{\mu}_n$ is strongly consistent and hence consistent.

9 / 53
```

### pns/PnS_Lecture_22#p10  (found by: bge_small)

```
## Point Estimators for Mean and Variance

- To obtain an unbiased estimator, define:

$$\bar{S}^2 = \frac{n}{n-1}S^2 = \frac{1}{n-1}\sum_{i=1}^{n}(X_i - \hat{\mu}_n)^2$$

- Then $\mathbb{E}[\bar{S}^2] = \sigma^2$

The sample variance defined by $\bar{S}^2 = \frac{1}{n-1}\sum_{i=1}^{n}(X_i - \hat{\mu}_n)^2$ is an unbiased estimator of the variance.

- Is $\sqrt{\bar{S}^2}$ unbiased for $\sigma$?
  - Hint: Unbiasedness is not preserved under nonlinear transforms like square roots.

18 / 53
```

### pns/PnS_Lecture_22#p11  (found by: baseline, bge_small, rerank)

```
## Example: Estimating the Parameter of $\mathcal{U}(0, \theta)$

- Let $X_1, \ldots, X_n$ be i.i.d. samples from $\mathcal{U}(0, \theta)$. Consider the estimator:

$$\hat{\theta}_n = \max\{X_1, \ldots, X_n\}.$$

- **Bias:** $\hat{\theta}_n$ is a biased estimator of $\theta$.

$$\mathbb{E}[\hat{\theta}_n] = \frac{n}{n+1}\theta.$$

- **Unbiased Estimator:** Define

$$\tilde{\theta}_n = \frac{n+1}{n} \cdot \hat{\theta}_n.$$

  Then $\mathbb{E}[\tilde{\theta}_n] = \theta$, hence it is unbiased.

- **Consistency:** Since $\hat{\theta}_n \xrightarrow{a.s.} \theta$, both estimators are consistent.

19 / 53
```

## pns-016 · formula
**Question:** What is the maximum likelihood estimate of the rate of an exponential distribution?

**Answer:** $\hat{\lambda}_{ML} = \frac{n}{\sum_i x_i}$ (one over the sample mean), from setting
$\frac{d}{d\lambda}\left(n \ln \lambda - \lambda \sum_i x_i\right) = \frac{n}{\lambda} - \sum_i x_i = 0$.

**Current sources:** pns/PnS_Lecture_22#p17

### pns/PnS_Lecture_22#p13  (found by: bge_small, fixed_all, rerank)

```
## Maximum likelihood estimation

- We have seen point estimators for mean and variance. What if we want to estimate other parameter in general like shape, scale, rate?
- Let $X_1, \ldots, X_n$ be i.i.d samples from a distribution with a parameter $\theta^*$. Let $\mathcal{D} = \{X_1 = x_1, \ldots, X_n = x_n\}$.
- If $X_i$'s are discrete, then the likelihood function is defined

$$L(x_1, x_2, \ldots, x_n; \theta) = p_{X_1, X_2, \ldots, X_n}(x_1, x_2, \ldots, x_n; \theta)$$

- $L(x_1, \ldots, x_n; \theta) = f_{X_1, \ldots, X_n}(x_1, \ldots, x_n; \theta)$ ($X_i's$ continuous)
- When samples are i.i.d, this is just the product of the densities/pmf's with parameter $\theta$
- In such cases, it is easier to work with the log likelihood function given by $\ln L(x_1, x_2, \ldots, x_n; \theta)$
- Find the likelihood when $\mathcal{D}$ are samples from $exp(\theta)$, $\mathcal{N}(\theta, 1)$, $Binom(\theta, p)$, $Binom(n, \theta)$ etc.

21 / 53
```

### pns/PnS_Lecture_22#p14  (found by: bge_small, fixed_all, rerank)

```
## Maximum likelihood estimation

- $L(x_1, \ldots, x_n; \theta) = f_{X_1, \ldots, X_n}(x_1, \ldots, x_n; \theta)$
- You want to find the best $\theta$ that represents the data!

Given $\mathcal{D} = \{x_1, \ldots, x_n\}$, the estimate $\hat{\Theta}_{ML}$ is given by

$$\begin{aligned}
\hat{\Theta}_{ML} &= \arg\max_{\theta} L(x_1, \ldots, x_n; \theta) \\
&= \arg\max_{\theta} logL(x_1, \ldots, x_n; \theta)
\end{aligned}$$

- We can generalize this to setting where more than one parameters say $(\theta_1^*, \ldots, \theta_k^*)$ are unknown.
- Note that differentiating w.r.t $\theta$ and equating to zero may not help if the parameter we are estimating is known to be an integer.

22 / 53
```

### pns/PnS_Lecture_22#p19  (found by: baseline)

```
## Example: MLE for Uniform $[0, \theta]$

- Let $X_1, \ldots, X_n \sim \text{Uniform}(0, \theta)$ where $\theta$ is unknown
- PDF: $f_X(x; \theta) = \frac{1}{\theta}$ for $0 \leq x \leq \theta$, else 0
- Likelihood:

$$L(\theta) = \begin{cases} \theta^{-n}, & \text{if } \theta \geq \max x_i \\ 0, & \text{otherwise} \end{cases}$$

- So to maximize, choose the smallest such $\theta$:

$$\hat{\theta}_{ML} = \max(x_1, \ldots, x_n)$$

27 / 53
```

### pns/PnS_Lecture_22#p22  (found by: baseline, fixed_all)

```
## Example: MLE for Poisson Distribution

- $X_1, \ldots, X_n \sim \text{Poisson}(\lambda)$
- PMF: $P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}$
- Log-likelihood:

$$\ln L(\lambda) = \sum_{i=1}^{n} \left(x_i \ln \lambda - \lambda - \ln x_i!\right) = n\bar{x} \ln \lambda - n\lambda + C$$

- Maximize:

$$\frac{d}{d\lambda} \ln L = \frac{n\bar{x}}{\lambda} - n = 0 \Rightarrow \hat{\lambda}_{ML} = \bar{x}$$

30 / 53
```

### pns/PnS_Lecture_23#p15  (found by: bge_small)

```
## Problem Setup: Gamma Prior & Poisson Likelihood

- We observe a count $X \sim \text{Poisson}(\lambda)$, where $\lambda$ is the unknown rate parameter.
- The goal is to find the posterior distribution of $\Lambda$ (the rate parameter) based on the observed count $x$.
- Prior belief: $\Lambda \sim \text{Gamma}(\alpha, \beta)$,

$$f_\Lambda(\lambda) = \frac{\beta^\alpha}{\Gamma(\alpha)}\lambda^{\alpha - 1}e^{-\beta\lambda}, \quad \lambda > 0.$$

- Likelihood of observing $x$ given $\Lambda = \lambda$:

$$f_{X|\Lambda}(x|\lambda) = \frac{\lambda^x e^{-\lambda}}{x!}.$$

- Bayes' Theorem:

$$f_{\Lambda|X}(\lambda|x) = \frac{f_{X|\Lambda}(x|\lambda) f_\Lambda(\lambda)}{f_X(x)}.$$

45 / 53
```

## pns-017 · multi-slide
**Question:** What is a conjugate prior and why is it convenient?

**Answer:** A prior whose posterior is in the same family of distributions. You then only need to
track the distribution's parameters instead of the whole distribution.

**Current sources:** pns/PnS_Lecture_23#p20, pns/PnS_Lecture_24#p1

### osn/book/OSTEP_32_Concurrency_Bugs#p9  (found by: rerank)

```
COMMON CONCURRENCY PROBLEMS 9
By ﬁrst grabbing the lock prevention, this code guarantees that no
untimely thread switch can occur in the midst of lock acquisition and thus
deadlock can once again be avoided. Of course, it requires that any time
any thread grabs a lock, it ﬁrst acquires the global prevention lock. For
example, if another thread was trying to grab locks L1 and L2 in a dif-
ferent order, it would be OK, because it would be holding the prevention
lock while doing so.
Note that the solution is problematic for a number of reasons. As
before, encapsulation works against us: when calling a routine, this ap-
proach requires us to know exactly which locks must be held and to ac-
quire them ahead of time. This technique also is likely to decrease con-
currency as all locks must be acquired early on (at once) instead of when
they are truly needed.
No Preemption
Because we generally view locks as held until unlock is called, multiple
lock acquisition often gets us into trouble because when waiting for one
lock we are holding another. Many thread libraries provide a more ﬂex-
ible set of interfaces to help avoid this situation. Speciﬁcally, the routine
pthread_mutex_trylock() either grabs the lock (if it is available) and
returns success or returns an error code indicating the lock is held; in the
latter case, you can try again later if you want to grab that lock.
Such an interface could be used as follows to build a deadlock-free,
ordering-robust lock acquisition protocol [...]
```

### pns/PnS_Lecture_23#p1  (found by: baseline)

```
## Bayesian Inference with posterior distribution

- In Bayesian Inference we aim to extract information about unknown quantity $\theta^*$ based on observing a collection $X = (x_1, x_2, \ldots x_n)$ using Bayes rule.
- We model uncertainty about $\theta^*$ using a random variable $\Theta$.
- The nature of $\Theta$ changes as we collect more data, reducing the uncertainty in $\theta^*$
- Bayes rule: $\{\text{posterior on } \Theta\} \propto \{\text{liklihood of } X\} \times \{\text{prior on } \theta\}$
- $\Theta$ and $X$ each could be continuous or discrete variables, and vice versa case are analogously obtained.

31 / 53
```

## pns-018 · concept
**Question:** How is the MAP estimate different from the maximum likelihood estimate?

**Answer:** MLE maximizes the likelihood: $\hat{\theta}_{ML} = \arg\max_\theta f_{X|\Theta}(x \mid \theta)$.
MAP maximizes the posterior, which by Bayes rule means maximizing
$f_{X|\Theta}(x \mid \theta)\, f_\Theta(\theta)$, so the prior is included.

**Current sources:** pns/PnS_Lecture_24#p2

### pns/PnS_Lecture_22#p12  (found by: bge_small)

```
## Example: Consistent but Biased Estimator

- Let $X_1, \ldots, X_n \sim \mathcal{N}(\mu, \sigma^2)$. Consider

$$\hat{\mu}'_n = \frac{1}{n}\sum_{i=1}^{n} X_i + \frac{1}{n}.$$

- Then $\hat{\mu}'_n$ is biased:

$$\mathbb{E}[\hat{\mu}'_n] = \mu + \frac{1}{n} \Rightarrow \text{Bias} = \frac{1}{n}.$$

- But:

$$\hat{\mu}'_n \xrightarrow{p} \mu \quad \text{as } n \to \infty.$$

- Hence, **consistent but biased** estimator.

20 / 53
```

### pns/PnS_Lecture_22#p13  (found by: baseline, bge_small, rerank)

```
## Maximum likelihood estimation

- We have seen point estimators for mean and variance. What if we want to estimate other parameter in general like shape, scale, rate?
- Let $X_1, \ldots, X_n$ be i.i.d samples from a distribution with a parameter $\theta^*$. Let $\mathcal{D} = \{X_1 = x_1, \ldots, X_n = x_n\}$.
- If $X_i$'s are discrete, then the likelihood function is defined

$$L(x_1, x_2, \ldots, x_n; \theta) = p_{X_1, X_2, \ldots, X_n}(x_1, x_2, \ldots, x_n; \theta)$$

- $L(x_1, \ldots, x_n; \theta) = f_{X_1, \ldots, X_n}(x_1, \ldots, x_n; \theta)$ ($X_i's$ continuous)
- When samples are i.i.d, this is just the product of the densities/pmf's with parameter $\theta$
- In such cases, it is easier to work with the log likelihood function given by $\ln L(x_1, x_2, \ldots, x_n; \theta)$
- Find the likelihood when $\mathcal{D}$ are samples from $exp(\theta)$, $\mathcal{N}(\theta, 1)$, $Binom(\theta, p)$, $Binom(n, \theta)$ etc.

21 / 53
```

### pns/PnS_Lecture_22#p14  (found by: rerank)

```
## Maximum likelihood estimation

- $L(x_1, \ldots, x_n; \theta) = f_{X_1, \ldots, X_n}(x_1, \ldots, x_n; \theta)$
- You want to find the best $\theta$ that represents the data!

Given $\mathcal{D} = \{x_1, \ldots, x_n\}$, the estimate $\hat{\Theta}_{ML}$ is given by

$$\begin{aligned}
\hat{\Theta}_{ML} &= \arg\max_{\theta} L(x_1, \ldots, x_n; \theta) \\
&= \arg\max_{\theta} logL(x_1, \ldots, x_n; \theta)
\end{aligned}$$

- We can generalize this to setting where more than one parameters say $(\theta_1^*, \ldots, \theta_k^*)$ are unknown.
- Note that differentiating w.r.t $\theta$ and equating to zero may not help if the parameter we are estimating is known to be an integer.

22 / 53
```

### pns/PnS_Lecture_24#p3  (found by: baseline, fixed_all)

```
## MAP for Example 2

- Recall Example 2 where we saw that given Gaussian samples $(x_1, \ldots, x_n)$ but with unknown mean $\mu$, we model the unknwon mean as a random variable $\Theta$ with a Gaussian prior.
- We then get a Gaussian posterior $f_{\Theta|X}(\theta|x)$ with mean $\frac{\sum_{i=1}^{n} x_i. + \mu_0}{n}$ and variance $\frac{\sigma^2}{n+1}$.
- What is $\hat{\theta}_{MAP}$?
- Gaussian is a unimodal function and hence $\hat{\theta}_{MAP} = \frac{\sum_{i=1}^{n} x_i. + \mu_0}{n}$
- Is it same as MLE? HW!

52 / 53
```

### pns/PnS_Lecture_24#p4  (found by: fixed_all)

```
## Conditional Expectation Estimator

- Yet another estimator for the unknown $\theta^*$ is the conditional expectation estimator given by

$$\theta_{CE} = E[\Theta|X = x] = \int_\theta \theta f_{\Theta|X}(\theta|x) d\theta$$

- Find $\theta_{CE}$ for all the previous examples.

53 / 53
```

## osn-002 · concept
**Question:** In real MLFQ schedulers, how can a user influence a job's priority, and does the OS have to listen?

**Answer:** With the `nice` command, which raises or lowers a job's priority. It is only a hint the OS
need not obey. Real systems tune MLFQ differently: Solaris' time-sharing class uses 60 queues with
tunable tables and a priority boost about every second; FreeBSD uses a formula based on decayed CPU usage.

**Current sources:** osn/OSN_Lecture_06_-_MLFQ_Scheduling#p25, osn/book/OSTEP_08_Multi-level_Feedback#p9, osn/book/OSTEP_08_Multi-level_Feedback#p10

### osn/OSN_Lecture_06_-_MLFQ_Scheduling#p6  (found by: baseline, fixed_all)

```
The Key Idea: Watch and Adapt
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 6
HOW PRIORITY CHANGES
MLFQ does not assign a fixed priority — it varies priority based on observed behavior.
Relinquishes the CPU often (e.g. waiting on the keyboard)? priority stays high — looks interactive.
Uses the CPU intensively for long stretches? priority is lowered — looks batch-like.
In this way MLFQ learns about a process as it runs, and uses that history to predict its future behavior.
```

### osn/OSN_Lecture_06_-_MLFQ_Scheduling#p7  (found by: fixed_all)

```
The Allotment
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 7
A NEW CONCEPT
The allotment is the amount of time a job may spend at a given priority level before the scheduler 
demotes it.
For simplicity, we’ll start by assuming the allotment equals a single time slice.
The allotment is what makes the priority-adjustment rules (next slide) precise and enforceable.
```

### osn/book/OSTEP_08_Multi-level_Feedback#p2  (found by: baseline, bge_small, fixed_all, rerank)

```
2
SCHEDULING:
THE MULTI-LEVEL FEEDBACK QUEUE
TIP: LEARN FROM HISTORY
The multi-level feedback queue is an excellent example of a system that
learns from the past to predict the future. Such approaches are com-
mon in operating systems (and many other places in Computer Science,
including hardware branch predictors and caching algorithms). Such
approaches work when jobs have phases of behavior and are thus pre-
dictable; of course, one must be careful with such techniques, as they can
easily be wrong and drive a system to make worse decisions than they
would have with no knowledge at all.
8.1 MLFQ: Basic Rules
To build such a scheduler, in this chapter we will describe the basic
algorithms behind a multi-level feedback queue; although the speciﬁcs of
many implemented MLFQs differ [E95], most approaches are similar.
In our treatment, the MLFQ has a number of distinct queues, each
assigned a different priority level. At any given time, a job that is ready
to run is on a single queue. MLFQ uses priorities to decide which job
should run at a given time: a job with higher priority (i.e., a job on a
higher queue) is chosen to run.
Of course, more than one job may be on a given queue, and thus have
the same priority. In this case, we will just use round-robin scheduling
among those jobs.
Thus, we arrive at the ﬁrst two basic rules for MLFQ:
• Rule 1: If Priority(A) > Priority(B), A runs (B doesn’t).
• Rule 2: If Priority(A) = Priority(B), A & B run in RR.
The key to MLFQ scheduling t [...]
```

### osn/book/OSTEP_08_Multi-level_Feedback#p3  (found by: bge_small)

```
SCHEDULING:
THE MULTI-LEVEL FEEDBACK QUEUE 3
Q1
Q2
Q3
Q4
Q5
Q6
Q7
Q8
[Low Priority]
[High Priority]
D
C
A B
Figure 8.1: MLFQ Example
stand how job priority changes over time. And that, in a surprise only
to those who are reading a chapter from this book for the ﬁrst time, is
exactly what we will do next.
8.2 Attempt #1: How To Change Priority
We now must decide how MLFQ is going to change the priority level
of a job (and thus which queue it is on) over the lifetime of a job. To do
this, we must keep in mind our workload: a mix of interactive jobs that
are short-running (and may frequently relinquish the CPU), and some
longer-running “CPU-bound” jobs that need a lot of CPU time but where
response time isn’t important.
For this, we need a new concept, which we will call the job’s allotment.
The allotment is the amount of time a job can spend at a given priority
level before the scheduler reduces its priority. For simplicity, at ﬁrst, we
will assume the allotment is equal to a single time slice.
Here is our ﬁrst attempt at a priority-adjustment algorithm:
• Rule 3: When a job enters the system, it is placed at the highest
priority (the topmost queue).
• Rule 4a: If a job uses up its allotment while running, its priority is
reduced (i.e., it moves down one queue).
• Rule 4b: If a job gives up the CPU (for example, by performing
an I/O operation) before the allotment is up, it stays at the same
priority level (i.e., its allotment is reset).
© 2008–23, ARPACI-DUSSEAU THREE EASY
PIE [...]
```

## osn-003 · definition
**Question:** How does a process get a port number? Is it different for clients and servers?

**Answer:** A process is identified by (IP address, protocol, port); ports are 16-bit numbers. Servers
usually bind to well-known ports (0–1023, e.g. 80 for HTTP), while clients get ephemeral ports that the
OS assigns temporarily.

**Current sources:** osn/OSN_Lecture_09_-_Transport_Layer#p11, osn/OSN_Lecture_09_-_Transport_Layer#p12, osn/book/OSN_Textbook_-_Computer_Networking_A_Top-Down_Approach#p231

### osn/book/OSN_Textbook_-_Computer_Networking_A_Top-Down_Approach#p121  (found by: bge_small)

```
assigned specific port numbers. For example, a Web server is identified by port number 80. A mail
server process (using the SMTP protocol) is identified by port number 25. A list of well-known port
numbers for all Internet standard protocols can be found at www.iana.org. We’ll examine port numbers
in detail in Chapter 3.
2.1.3 Transport Services Available to Applications
Recall that a socket is the interface between the application process and the transport-layer protocol.
The application at the sending side pushes messages through the socket. At the other side of the
socket, the transport-layer protocol has the responsibility of getting the messages to the socket of the
receiving process.
Many networks, including the Internet, provide more than one transport-layer protocol. When you
develop an application, you must choose one of the available transport-layer protocols. How do you
make this choice? Most likely, you would study the services provided by the available transport-layer
protocols, and then pick the protocol with the services that best match your application’s needs. The
situation is similar to choosing either train or airplane transport for travel between two cities. You have to
choose one or the other, and each transportation mode offers different services. (For example, the train
offers downtown pickup and drop-off, whereas the plane offers shorter travel time.)
What are the services that a transport-layer protocol can offer to applications invoking it? We can
br [...]
```

### osn/book/OSN_Textbook_-_Computer_Networking_A_Top-Down_Approach#p132  (found by: fixed_all)

```
Let’s walk through the steps of transferring a Web page from server to client for the case of non-
persistent connections. Let’s suppose the page consists of a base HTML file and 10 JPEG images, and
that all 11 of these objects reside on the same server. Further suppose the URL for the base HTML file
is
http://www.someSchool.edu/someDepartment/home.index
Here is what happens:
1. The HTTP client process initiates a TCP connection to the server www.someSchool.edu  on
port number 80, which is the default port number for HTTP. Associated with the TCP connection,
there will be a socket at the client and a socket at the server.
2. The HTTP client sends an HTTP request message to the server via its socket. The request
message includes the path name /someDepartment/home .index . (We will discuss HTTP
messages in some detail below.)
3. The HTTP server process receives the request message via its socket, retrieves the object
/someDepartment/home.index  from its storage (RAM or disk), encapsulates the object in
an HTTP response message, and sends the response message to the client via its socket.
4. The HTTP server process tells TCP to close the TCP connection. (But TCP doesn’t actually
terminate the connection until it knows for sure that the client has received the response
message intact.)
5. The HTTP client receives the response message. The TCP connection terminates. The
message indicates that the encapsulated object is an HTML file. The client extracts the file from
the response m [...]
```

### osn/book/OSN_Textbook_-_Computer_Networking_A_Top-Down_Approach#p201  (found by: rerank)

```
number) and the server socket address (IP address and port number). With the TCP connection
established, when one side wants to send data to the other side, it just drops the data into the TCP
connection via its socket. This is different from UDP, for which the server must attach a destination
address to the packet before dropping it into the socket.
Now let’s take a closer look at the interaction of client and server programs in TCP. The client has the
job of initiating contact with the server. In order for the server to be able to react to the client’s initial
contact, the server has to be ready. This implies two things. First, as in the case of UDP, the TCP server
must be running as a process before the client attempts to initiate contact. Second, the server program
must have a special door—more precisely, a special socket—that welcomes some initial contact from a
client process running on an arbitrary host. Using our house/door analogy for a process/socket, we will
sometimes refer to the client’s initial contact as “knocking on the welcoming door.”
With the server process running, the client process can initiate a TCP connection to the server. This is
done in the client program by creating a TCP socket. When the client creates its TCP socket, it specifies
the address of the welcoming socket in the server, namely, the IP address of the server host and the
port number of the socket. After creating its socket, the client initiates a three-way handshake and
establishes a TCP  [...]
```

### osn/book/OSN_Textbook_-_Computer_Networking_A_Top-Down_Approach#p233  (found by: bge_small, rerank)

```
If the application developer writing the code were implementing the server side of a “well-known
protocol,” then the developer would have to assign the corresponding well-known port number.
Typically, the client side of the application lets the transport layer automatically (and transparently)
assign the port number, whereas the server side of the application assigns a specific port number.
With port numbers assigned to UDP sockets, we can now precisely describe UDP
multiplexing/demultiplexing. Suppose a process in Host A, with UDP port 19157, wants to send a chunk
of application data to a process with UDP port 46428 in Host B. The transport layer in Host A creates a
transport-layer segment that includes the application data, the source port number (19157), the
destination port number (46428), and two other values (which will be discussed later, but are
unimportant for the current discussion). The transport layer then passes the resulting segment to the
network layer. The network layer encapsulates the segment in an IP datagram and makes a best-effort
attempt to deliver the segment to the receiving host. If the segment arrives at the receiving Host B, the
transport layer at the receiving host examines the destination port number in the segment (46428) and
delivers the segment to its socket identified by port 46428. Note that Host B could be running multiple
processes, each with its own UDP socket and associated port number. As UDP segments arrive from
the network, Host B dire [...]
```

### osn/book/OSN_Textbook_-_Computer_Networking_A_Top-Down_Approach#p236  (found by: baseline, bge_small, fixed_all, rerank)

```
Internet. We’ll revisit nmap in Section 3.5.6, when we discuss TCP connection management.
Figure 3.5 Two clients, using the same destination port number (80) to communicate with the
same Web server application
The situation is illustrated in Figure 3.5, in which Host C initiates two HTTP sessions to server B, and
Host A initiates one HTTP session to B. Hosts A and C and server B each have their own unique IP
address—A, C, and B, respectively. Host C assigns two different source port numbers (26145 and 7532)
to its two HTTP connections. Because Host A is choosing source port numbers independently of C, it
might also assign a source port of 26145 to its HTTP connection. But this is not a problem—server B will
still be able to correctly demultiplex the two connections having the same source port number, since the
two connections have different source IP addresses.
Web Servers and TCP
Before closing this discussion, it’s instructive to say a few additional words about Web servers and how
they use port numbers. Consider a host running a Web server, such as an Apache Web server, on port
80. When clients (for example, browsers) send segments to the server, all segments will have
destination port 80. In particular, both the initial connection-establishment segments and the segments
carrying HTTP request messages will have destination port 80. As we have just described, the server
distinguishes the segments from the different clients using source IP addresses and source port
```

### osn/book/OSN_Textbook_-_Computer_Networking_A_Top-Down_Approach#p237  (found by: baseline, bge_small, fixed_all, rerank)

```
numbers.
Figure 3.5 shows a Web server that spawns a new process for each connection. As shown in Figure
3.5, each of these processes has its own connection socket through which HTTP requests arrive and
HTTP responses are sent. We mention, however, that there is not always a one-to-one correspondence
between connection sockets and processes. In fact, today’s high-performing Web servers often use only
one process, and create a new thread with a new connection socket for each new client connection. (A
thread can be viewed as a lightweight subprocess.) If you did the first programming assignment in
Chapter 2, you built a Web server that does just this. For such a server, at any given time there may be
many connection sockets (with different identifiers) attached to the same process.
If the client and server are using persistent HTTP, then throughout the duration of the persistent
connection the client and server exchange HTTP messages via the same server socket. However, if the
client and server use non-persistent HTTP, then a new TCP connection is created and closed for every
request/response, and hence a new socket is created and later closed for every request/response. This
frequent creating and closing of sockets can severely impact the performance of a busy Web server
(although a number of operating system tricks can be used to mitigate the problem). Readers interested
in the operating system issues surrounding persistent and non-persistent HTTP are encouraged to see
[Niels [...]
```

## osn-004 · comparison
**Question:** With segmentation, how does the hardware know which segment an address belongs to? Compare the two approaches.

**Answer:** Explicit: the top bits of the virtual address select the segment. Simple, fast hardware, but
it uses up address bits. Implicit: the hardware infers the segment from how the address was formed
(e.g. from the program counter means code, from the stack pointer means stack). No wasted bits, but
slightly more logic and the rules can get tricky.

**Current sources:** osn/OSN_Lecture_11_-_Address_Translation_and_Segmentation#p37, osn/OSN_Lecture_11_-_Address_Translation_and_Segmentation#p38

### osn/book/OSTEP_16_Segmentation#p4  (found by: baseline, bge_small, fixed_all, rerank)

```
4 SEGMENTATION
ASIDE: THE SEGMENTATION FAULT
The term segmentation fault or violation arises from a memory access
on a segmented machine to an illegal address. Humorously, the term
persists, even on machines with no support for segmentation at all. Or
not so humorously, if you can’t ﬁgure out why your code keeps faulting.
ence takes place (say, on an instruction fetch), the hardware will add the
base value to the offset into this segment (100 in this case) to arrive at the
desired physical address: 100 + 32KB, or 32868. It will then check that the
address is within bounds (100 is less than 2KB), ﬁnd that it is, and issue
the reference to physical memory address 32868.
Now let’s look at an address in the heap, virtual address 4200 (again
refer to Figure 16.1). If we just add the virtual address 4200 to the base
of the heap (34KB), we get a physical address of 39016, which is not the
correct physical address. What we need to ﬁrst do is extract the offset into
the heap, i.e., which byte(s) in this segment the address refers to. Because
the heap starts at virtual address 4KB (4096), the offset of 4200 is actually
4200 minus 4096, or 104. We then take this offset (104) and add it to the
base register physical address (34K) to get the desired result: 34920.
What if we tried to refer to an illegal address (i.e., a virtual address of
7KB or greater), which is beyond the end of the heap? You can imagine
what will happen: the hardware detects that the address is out of bounds,
traps in [...]
```

### osn/book/OSTEP_16_Segmentation#p5  (found by: baseline, bge_small, fixed_all, rerank)

```
SEGMENTATION 5
and thus uses the heap base and bounds. Let’s take our example heap
virtual address from above (4200) and translate it, just to make sure this
is clear. The virtual address 4200, in binary form, can be seen here:
13
0
12
1
11
0
10
0
9
0
8
0
7
0
6
1
5
1
4
0
3
1
2
0
1
0
0
0
Segment Offset
As you can see from the picture, the top two bits (01) tell the hardware
which segment we are referring to. The bottom 12 bits are the offset into
the segment: 0000 0110 1000, or hex 0x068, or 104 in decimal. Thus, the
hardware simply takes the ﬁrst two bits to determine which segment reg-
ister to use, and then takes the next 12 bits as the offset into the segment.
By adding the base register to the offset, the hardware arrives at the ﬁ-
nal physical address. Note the offset eases the bounds check too: we can
simply check if the offset is less than the bounds; if not, the address is ille-
gal. Thus, if base and bounds were arrays (with one entry per segment),
the hardware would be doing something like this to obtain the desired
physical address:
1 // get top 2 bits of 14-bit VA
2 Segment = (VirtualAddress & SEG_MASK) >> SEG_SHIFT
3 // now get offset
4 Offset = VirtualAddress & OFFSET_MASK
5 if (Offset >= Bounds[Segment])
6 RaiseException(PROTECTION_FAULT)
7 else
8 PhysAddr = Base[Segment] + Offset
9 Register = AccessMemory(PhysAddr)
In our running example, we can ﬁll in values for the constants above.
Speciﬁcally, SEG_MASK would be set to 0x3000, SEG_SHIFT to 12, and
OFFSET_MAS [...]
```

### osn/book/OSTEP_16_Segmentation#p6  (found by: baseline, bge_small, fixed_all, rerank)

```
6 SEGMENTATION
mines the segment by noticing how the address was formed. If, for ex-
ample, the address was generated from the program counter (i.e., it was
an instruction fetch), then the address is within the code segment; if the
address is based off of the stack or base pointer, it must be in the stack
segment; any other address must be in the heap.
16.3 What About The Stack?
Thus far, we’ve left out one important component of the address space:
the stack. The stack has been relocated to physical address 28KB in the
diagram above, but with one critical difference: it grows backwards (i.e.,
towards lower addresses). In physical memory, it “starts” at 28KB1 and
grows back to 26KB, corresponding to virtual addresses 16KB to 14KB;
translation must proceed differently.
The ﬁrst thing we need is a little extra hardware support. Instead of
just base and bounds values, the hardware also needs to know which way
the segment grows (a bit, for example, that is set to 1 when the segment
grows in the positive direction, and 0 for negative). Our updated view of
what the hardware tracks is seen in Figure 16.4:
Segment Base Size (max 4K) Grows Positive?
Code00 32K 2K 1
Heap01 34K 3K 1
Stack11 28K 2K 0
Figure 16.4: Segment Registers (With Negative-Growth Support)
With the hardware understanding that segments can grow in the neg-
ative direction, the hardware must now translate such virtual addresses
slightly differently. Let’s take an example stack virtual address and trans-
late it to unde [...]
```

### osn/book/OSTEP_16_Segmentation#p7  (found by: baseline, fixed_all)

```
SEGMENTATION 7
16.4 Support for Sharing
As support for segmentation grew, system designers soon realized that
they could realize new types of efﬁciencies with a little more hardware
support. Speciﬁcally, to save memory, sometimes it is useful to share
certain memory segments between address spaces. In particular, code
sharing is common and still in use in systems today.
To support sharing, we need a little extra support from the hardware,
in the form of protection bits. Basic support adds a few bits per segment,
indicating whether or not a program can read or write a segment, or per-
haps execute code that lies within the segment. By setting a code segment
to read-only, the same code can be shared across multiple processes, with-
out worry of harming isolation; while each process still thinks that it is ac-
cessing its own private memory, the OS is secretly sharing memory which
cannot be modiﬁed by the process, and thus the illusion is preserved.
An example of the additional information tracked by the hardware
(and OS) is shown in Figure 16.5. As you can see, the code segment is
set to read and execute, and thus the same physical segment in memory
could be mapped into multiple virtual address spaces.
Segment Base Size (max 4K) Grows Positive? Protection
Code00 32K 2K 1 Read-Execute
Heap01 34K 3K 1 Read-Write
Stack11 28K 2K 0 Read-Write
Figure 16.5: Segment Register Values (with Protection)
With protection bits, the hardware algorithm described earlier would
also have to chang [...]
```

### osn/book/OSTEP_16_Segmentation#p8  (found by: bge_small)

```
8 SEGMENTATION
64KB
56KB
48KB
40KB
32KB
24KB
16KB
8KB
0KB
Operating System
Not Compacted
(not in use)
(not in use)
(not in use)
Allocated
Allocated
Allocated
64KB
56KB
48KB
40KB
32KB
24KB
16KB
8KB
0KB
(not in use)
Allocated
Operating System
Compacted
Figure 16.6: Non-compacted and Compacted Memory
code and data into separate segments which the OS and hardware would
then support [RK68]. The thinking at the time was that by having ﬁne-
grained segments, the OS could better learn about which segments are in
use and which are not and thus utilize main memory more effectively.
16.6 OS Support
You now should have a basic idea as to how segmentation works.
Pieces of the address space are relocated into physical memory as the
system runs, and thus a huge savings of physical memory is achieved
relative to our simpler approach with just a single base/bounds pair for
the entire address space. Speciﬁcally, all the unused space between the
stack and the heap need not be allocated in physical memory, allowing
us to ﬁt more address spaces into physical memory and support a large
and sparse virtual address space per process.
However, segmentation raises a number of new issues for the operat-
ing system. The ﬁrst is an old one: what should the OS do on a context
switch? You should have a good guess by now: the segment registers
must be saved and restored. Clearly, each process has its own virtual ad-
dress space, and the OS must make sure to set up these registers correctly
before letting the [...]
```

## osn-005 · concept
**Question:** Why can't the OS just be a library that applications call directly? What are system calls for?

**Answer:** OS code must be treated specially: if any application could, say, read anywhere on the disk,
there would be no protection. System calls transfer control into the OS through special hardware
instructions while raising the privilege level. Applications run in user mode, where the hardware
restricts what they can do; the OS runs in kernel mode.

**Current sources:** osn/OSN_Lecture_01_-_Introduction_to_OS#p21, osn/OSN_Lecture_04_-_Limited_Direct_Execution#p6, osn/book/OSTEP_02_Introduction#p13, osn/book/OSTEP_06_Direct_Execution#p3, osn/book/OSTEP_06_Direct_Execution#p14

### osn/OSN_Lecture_01_-_Introduction_to_OS#p20  (found by: baseline)

```
Early Operating Systems: Just Libraries!
▪ Just a set of libraries of commonly used functions
▪ Example: To avoid each programmer write low-level i/o, OS would provide APIs to do it.
▪ One program ran at a time and a human operator decided what programs ran in what order.
▪ Not interactive
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 20
```

### osn/book/OSTEP_02_Introduction#p2  (found by: fixed_all, rerank)

```
2 INTRODUCTION TO OPERATING SYSTEMS
THE CRUX OF THE PROBLEM:
HOW TO VIRTUALIZE RESOURCES
One central question we will answer in this book is quite simple: how
does the operating system virtualize resources? This is the crux of our
problem. Why the OS does this is not the main question, as the answer
should be obvious: it makes the system easier to use. Thus, we focus on
the how: what mechanisms and policies are implemented by the OS to
attain virtualization? How does the OS do so efﬁciently? What hardware
support is needed?
We will use the “crux of the problem”, in shaded boxes such as this one,
as a way to call out speciﬁc problems we are trying to solve in building
an operating system. Thus, within a note on a particular topic, you may
ﬁnd one or more cruces (yes, this is the proper plural) which highlight the
problem. The details within the chapter, of course, present the solution,
or at least the basic parameters of a solution.
is called the operating system (OS)3, as it is in charge of making sure the
system operates correctly and efﬁciently in an easy-to-use manner.
The primary way the OS does this is through a general technique that
we call virtualization. That is, the OS takes a physical resource (such as
the processor, or memory, or a disk) and transforms it into a more gen-
eral, powerful, and easy-to-use virtual form of itself. Thus, we sometimes
refer to the operating system as a virtual machine.
Of course, in order to allow users to tell the OS what to do and thu [...]
```

## osn-006 · concept
**Question:** Walk me through what happens when a user process makes a system call, from the trap to returning.

**Answer:** The process executes a trap instruction, which saves its registers, jumps into the kernel and
raises the privilege level to kernel mode. The user code puts a system-call number in place, and the OS
uses the trap table (set up at boot) to find the handler. When done, the OS executes return-from-trap,
which restores the registers and returns to the user program while lowering the privilege level back
to user mode.

**Current sources:** osn/OSN_Lecture_04_-_Limited_Direct_Execution#p5, osn/OSN_Lecture_04_-_Limited_Direct_Execution#p10, osn/OSN_Lecture_01_-_Introduction_to_OS#p22, osn/book/OSTEP_06_Direct_Execution#p14

### osn/OSN_Lecture_04_-_Limited_Direct_Execution#p15  (found by: bge_small)

```
LDE Protocol (Timer Interrupt)
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 15
OS@run (Kernel mode) Hardware Program (User mode)
Handle the trap
Call switch() routine
Save regs(A) to proc-struct(A)
Restore regs(B) from proc-struct(B)
Switch to kernel stack (B)
Return-from-trap (into B)
….
Restore regs (B) from kernel stack (B)
move to user mode
jump to B’s PC
Process B
….
```

### osn/OSN_Lecture_04_-_Limited_Direct_Execution#p16  (found by: bge_small)

```
Multiple Interrupts
➢ Interrupt during trap handling - What happens if during a system call, a timer interrupt occurs?
➢ Interrupt during interrupt handling
➢ One simple solution – disable interrupts during interrupt processing → What happens if you 
disable for too long?
➢ Sophisticated locking mechanism to protect concurrent access to internal data structures
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 16
```

### osn/book/OSTEP_02_Introduction#p13  (found by: rerank)

```
INTRODUCTION TO OPERATING SYSTEMS 13
handling code, the “OS” would provide such APIs, and thus make life
easier for the developer.
Usually, on these old mainframe systems, one program ran at a time,
as controlled by a human operator. Much of what you think a modern
OS would do (e.g., deciding what order to run jobs in) was performed by
this operator. If you were a smart developer, you would be nice to this
operator, so that they might move your job to the front of the queue.
This mode of computing was known as batch processing, as a number
of jobs were set up and then run in a “batch” by the operator. Computers,
as of that point, were not used in an interactive manner, because of cost:
it was simply too expensive to let a user sit in front of the computer and
use it, as most of the time it would just sit idle then, costing the facility
hundreds of thousands of dollars per hour [BH00].
Beyond Libraries: Protection
In moving beyond being a simple library of commonly-used services, op-
erating systems took on a more central role in managing machines. One
important aspect of this was the realization that code run on behalf of the
OS was special; it had control of devices and thus should be treated dif-
ferently than normal application code. Why is this? Well, imagine if you
allowed any application to read from anywhere on the disk; the notion of
privacy goes out the window, as any program could read any ﬁle. Thus,
implementing a ﬁle system (to manage your ﬁles) as a library makes [...]
```

### osn/book/OSTEP_06_Direct_Execution#p4  (found by: rerank)

```
4 MECHANISM: LIMITED DIRECT EXECUTION
TIP: USE PROTECTED CONTROL TRANSFER
The hardware assists the OS by providing different modes of execution.
In user mode, applications do not have full access to hardware resources.
In kernel mode, the OS has access to the full resources of the machine.
Special instructions to trap into the kernel and return-from-trap back to
user-mode programs are also provided, as well as instructions that allow
the OS to tell the hardware where the trap table resides in memory.
memory. Most operating systems provide a few hundred calls (see the
POSIX standard for details [P10]); early Unix systems exposed a more
concise subset of around twenty calls.
To execute a system call, a program must execute a special trap instruc-
tion. This instruction simultaneously jumps into the kernel and raises the
privilege level to kernel mode; once in the kernel, the system can now per-
form whatever privileged operations are needed (if allowed), and thus do
the required work for the calling process. When ﬁnished, the OS calls a
special return-from-trap instruction, which, as you might expect, returns
into the calling user program while simultaneously reducing the privi-
lege level back to user mode.
The hardware needs to be a bit careful when executing a trap, in that it
must make sure to save enough of the caller’s registers in order to be able
to return correctly when the OS issues the return-from-trap instruction.
On x86, for example, the processor will push the pro [...]
```

### osn/book/OSTEP_06_Direct_Execution#p7  (found by: bge_small)

```
MECHANISM: LIMITED DIRECT EXECUTION 7
privileged instruction (all privileged instructions are highlighted in bold).
In the second (when running a process), the kernel sets up a few things
(e.g., allocating a node on the process list, allocating memory) before us-
ing a return-from-trap instruction to start the execution of the process;
this switches the CPU to user mode and begins running the process.
When the process wishes to issue a system call, it traps back into the OS,
which handles it and once again returns control via a return-from-trap
to the process. The process then completes its work, and returns from
main(); this usually will return into some stub code which will properly
exit the program (say, by calling the exit() system call, which traps into
the OS). At this point, the OS cleans up and we are done.
6.3 Problem #2: Switching Between Processes
The next problem with direct execution is achieving a switch between
processes. Switching between processes should be simple, right? The
OS should just decide to stop one process and start another. What’s the
big deal? But it actually is a little bit tricky: speciﬁcally, if a process is
running on the CPU, this by deﬁnition means the OS is not running. If
the OS is not running, how can it do anything at all? (hint: it can’t) While
this sounds almost philosophical, it is a real problem: there is clearly no
way for the OS to take an action if it is not running on the CPU. Thus we
arrive at the crux of the problem.
THE CRUX: [...]
```

### osn/book/OSTEP_06_Direct_Execution#p9  (found by: baseline, fixed_all)

```
MECHANISM: LIMITED DIRECT EXECUTION 9
sequence, the OS must start the timer, which is of course a privileged
operation. Once the timer has begun, the OS can thus feel safe in that
control will eventually be returned to it, and thus the OS is free to run
user programs. The timer can also be turned off (also a privileged opera-
tion), something we will discuss later when we understand concurrency
in more detail.
Note that the hardware has some responsibility when an interrupt oc-
curs, in particular to save enough of the state of the program that was
running when the interrupt occurred such that a subsequent return-from-
trap instruction will be able to resume the running program correctly.
This set of actions is quite similar to the behavior of the hardware during
an explicit system-call trap into the kernel, with various registers thus
getting saved (e.g., onto a kernel stack) and thus easily restored by the
return-from-trap instruction.
Saving and Restoring Context
Now that the OS has regained control, whether cooperatively via a sys-
tem call, or more forcefully via a timer interrupt, a decision has to be
made: whether to continue running the currently-running process, or
switch to a different one. This decision is made by a part of the operating
system known as the scheduler; we will discuss scheduling policies in
great detail in the next few chapters.
If the decision is made to switch, the OS then executes a low-level
piece of code which we refer to as a context switch. A [...]
```

### osn/book/OSTEP_A2_Virtual_Machines#p4  (found by: baseline, bge_small, fixed_all)

```
4 VIRTUAL MACHINE MONITORS
Process Hardware Operating System
1. Execute instructions
(add, load, etc.)
2. System call:
Trap to OS
3. Switch to kernel mode;
Jump to trap handler
4. In kernel mode;
Handle system call;
Return from trap
5. Switch to user mode;
Return to user code
6. Resume execution
(@PC after trap)
Figure B.1: Executing a System Call
a privileged operation) and thus upon subsequent traps, the hardware
knows where to start running code to handle the trap. At the same time
of the trap, the hardware also does one other crucial thing: it changes the
mode of the processor from user mode to kernel mode. In user mode, op-
erations are restricted, and attempts to perform privileged operations will
lead to a trap and likely the termination of the offending process; in ker-
nel mode, on the other hand, the full power of the machine is available,
and thus all privileged operations can be executed. Thus, in a traditional
setting (again, without virtualization), the ﬂow of control would be like
what you see in Figure B.1.
On a virtualized platform, things are a little more interesting. When an
application running on an OS wishes to perform a system call, it does the
exact same thing: executes a trap instruction with the arguments carefully
placed on the stack (or in registers). However, it is the VMM that controls
the machine, and thus the VMM who has installed a trap handler that
will ﬁrst get executed in kernel mode.
So what should the VMM do to handle this system call? Th [...]
```

### osn/book/OSTEP_A2_Virtual_Machines#p5  (found by: bge_small)

```
VIRTUAL MACHINE MONITORS 5
Process Operating System
1. System call:
Trap to OS
2. OS trap handler:
Decode trap and execute
appropriate syscall routine;
When done: return from trap
3. Resume execution
(@PC after trap)
Figure B.2: System Call Flow Without Virtualization
Process Operating System VMM
1. System call:
Trap to OS
2. Process trapped:
Call OS trap handler
(at reduced privilege)
3. OS trap handler:
Decode trap and
execute syscall;
When done: issue
return-from-trap
4. OS tried return from trap:
Do real return from trap
5. Resume execution
(@PC after trap)
Figure B.3: System Call Flow with Virtualization
returns control to the user and puts the machine back in user mode. The
entire process is depicted in Figures B.2 and B.3, both for the normal case
without virtualization and the case with virtualization (we leave out the
exact hardware operations from above to save space).
As you can see from the ﬁgures, a lot more has to take place when
virtualization is going on. Certainly, because of the extra jumping around,
virtualization might indeed slow down system calls and thus could hurt
performance.
You might also notice that we have one remaining question: what
mode should the OS run in? It can’t run in kernel mode, because then
it would have unrestricted access to the hardware. Thus, it must run in
some less privileged mode than before, be able to access its own data
structures, and simultaneously prevent access to its data structures from
user processes.
In the Disco work [...]
```

## osn-007 · definition
**Question:** What do the session, presentation and application layers of the OSI model do?

**Answer:** Session (L5): manages connections between devices: establishing, maintaining and terminating
them. Presentation (L6): makes sure data is in a format both sides understand, including encryption
and compression. Application (L7): provides network services to applications such as browsers and email.

**Current sources:** osn/OSN_Lecture_08_-_Networks_Introduction#p29, osn/book/OSN_Textbook_-_Computer_Networking_A_Top-Down_Approach#p80

### osn/OSN_Lecture_08_-_Networks_Introduction#p22  (found by: fixed_all)

```
Networking Layers
Layering reduces design complexity — a network is organized as a stack of layers, or levels.
The layering provides abstraction to and from other layers.
Communication, in some sense, happens between corresponding layers.
o Layer n on one machine communicates with layer n on another using a protocol.
o A protocol is just an agreement between communicating parties on practices.
A set of layers together with their protocols is called a Network Architecture.
Between each pair of adjacent layers there is an interface.
o It defines the primitive operations and services the lower layer makes available.
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 22
```

### osn/OSN_Lecture_08_-_Networks_Introduction#p23  (found by: baseline, fixed_all, rerank)

```
The OSI Model
Open Systems Interconnection (OSI).
A conceptual framework used to understand how communication works through 
different layers.
Divides the network communication process into seven layers.
Developed to facilitate interoperability between different technologies.
Each layer has a specific function — if they all do what they're supposed to, the 
result is successful sharing of data.
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 23
Application
Presentation
Session
Transport
Network
Data Link
Physical
```

### osn/OSN_Lecture_08_-_Networks_Introduction#p30  (found by: bge_small)

```
Putting It Together
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 30
Application
Presentation
Session
Transport
Network
Data Link
Physical
Application
Presentation
Session
Transport
Network
Data Link
Physical
Encapsulation Decapsulation
TCP | Data
Segment
IP | TCP | Data
Packet
MAC | IP | TCP | Data
Frame
1000100001000001000
Bits
```

### osn/OSN_Lecture_08_-_Networks_Introduction#p31  (found by: bge_small)

```
The 4-Layer Model
The OSI model is more for educational purposes.
The 4-layer model is what's actually used in reality.
Application layer — corresponds to OSI's Application, Presentation, and 
Session layers.
Transport layer — same as the Transport layer of OSI.
Internet layer — same as the Network layer of OSI.
Network/Link layer — corresponds to OSI's Physical and Data Link layers.
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 31
Internet Model, or TCP/IP Model
Application
Transport
Internet
Network/Link
```

## osn-008 · concept
**Question:** How does a file system reduce disk I/O with caching, and why is a unified page cache better than a fixed-size file cache?

**Answer:** Popular blocks are cached in DRAM with LRU-like replacement, so the first open costs many I/Os
and later opens are cache hits. A static partition (e.g. about 10% of RAM for files) is predictable but
wastes idle memory and can't grow; a unified page cache shares memory between process pages and file
pages, so the boundary moves with demand and memory is used better.

**Current sources:** osn/OSN_Lecture_19_-_File_System_Implementation#p24, osn/OSN_Lecture_19_-_File_System_Implementation#p29

### osn/book/OSTEP_23_Complete_VM_Systems#p12  (found by: baseline, fixed_all, rerank)

```
12 COMPLETE VIRTUAL MEMORY SYSTEMS
TIP: CONSIDER INCREMENTALISM
Many times in life, you are encouraged to be a revolutionary. “Think
big!”, they say. “Change the world!”, they scream. And you can see why
it is appealing; in some cases, big changes are needed, and thus pushing
hard for them makes a lot of sense. And, if you try it this way, at least
they might stop yelling at you.
However, in many cases, a slower, more incremental approach might be
the right thing to do. The Linux huge page example in this chapter is
an example of engineering incrementalism; instead of taking the stance
of a fundamentalist and insisting large pages were the way of the future,
developers took the measured approach of ﬁrst introducing specialized
support for it, learning more about its upsides and downsides, and, only
when there was real reason for it, adding more generic support for all
applications.
Incrementalism, while sometimes scorned, often leads to slow, thought-
ful, and sensible progress. When building systems, such an approach
might just be the thing you need. Indeed, this may be true in life as well.
serviced more quickly. In addition, allocation can be quite fast (in certain
scenarios), a small but sometimes important beneﬁt.
One interesting aspect of Linux support for huge pages is how it was
done incrementally. At ﬁrst, Linux developers knew such support was
only important for a few applications, such as large databases with strin-
gent performance demands. Thus, the decision was  [...]
```

### osn/book/OSTEP_23_Complete_VM_Systems#p13  (found by: baseline, fixed_all, rerank)

```
COMPLETE VIRTUAL MEMORY SYSTEMS 13
The Page Cache
To reduce costs of accessing persistent storage (the focus of the third part
of this book), most systems use aggressive caching subsystems to keep
popular data items in memory. Linux, in this regard, is no different than
traditional operating systems.
The Linux page cache is uniﬁed, keeping pages in memory from three
primary sources: memory-mapped ﬁles, ﬁle data and metadata from de-
vices (usually accessed by directing read() and write() calls to the ﬁle
system), and heap and stack pages that comprise each process (sometimes
called anonymous memory, because there is no named ﬁle underneath of
it, but rather swap space). These entities are kept in a page cache hash
table, allowing for quick lookup when said data is needed.
The page cache tracks if entries are clean (read but not updated) or
dirty (a.k.a., modiﬁed). Dirty data is periodically written to the back-
ing store (i.e., to a speciﬁc ﬁle for ﬁle data, or to swap space for anony-
mous regions) by background threads (called pdflush), thus ensuring
that modiﬁed data eventually is written back to persistent storage. This
background activity either takes place after a certain time period or if too
many pages are considered dirty (both conﬁgurable parameters).
In some cases, a system runs low on memory, and Linux has to decide
which pages to kick out of memory to free up space. To do so, Linux uses
a modiﬁed form of 2Q replacement [JS94], which we describe here.
The basic id [...]
```

### osn/book/OSTEP_40_File_System_Implementation#p14  (found by: baseline, bge_small, fixed_all)

```
14 FILE SYSTEM IMPLEMENTATION
Let’s look at a speciﬁc example, where the ﬁle /foo/bar is created,
and three blocks are written to it. Figure 40.4 (page 13) shows what hap-
pens during the open() (which creates the ﬁle) and during each of three
4KB writes.
In the ﬁgure, reads and writes to the disk are grouped under which
system call caused them to occur, and the rough ordering they might take
place in goes from top to bottom of the ﬁgure. You can see how much
work it is to create the ﬁle: 10 I/Os in this case, to walk the pathname and
then ﬁnally create the ﬁle2. You can also see that each allocating write
costs 5 I/Os: a pair to read and update the inode, another pair to read
and update the data bitmap, and then ﬁnally the write of the data itself.
How can a ﬁle system accomplish any of this with reasonable efﬁciency?
THE CRUX: HOW TO REDUCE FILE SYSTEM I/O COSTS
Even the simplest of operations like opening, reading, or writing a ﬁle
incurs a huge number of I/O operations, scattered over the disk. What
can a ﬁle system do to reduce the high costs of doing so many I/Os?
40.7 Caching and Buffering
As the examples above show, reading and writing ﬁles can be expen-
sive, incurring many I/Os to the (slow) disk. To remedy what would
clearly be a huge performance problem, most ﬁle systems aggressively
use system memory (DRAM) to cache important blocks.
Imagine the open example above: without caching, every ﬁle open
would require at least two reads for every level in the directory h [...]
```

### osn/book/OSTEP_40_File_System_Implementation#p15  (found by: bge_small, fixed_all, rerank)

```
FILE SYSTEM IMPLEMENTATION 15
TIP: UNDERSTAND STATIC VS. DYNAMIC PARTITIONING
When dividing a resource among different clients/users, you can use
either static partitioning or dynamic partitioning. The static approach
simply divides the resource into ﬁxed proportions once; for example, if
there are two possible users of memory, you can give some ﬁxed fraction
of memory to one user, and the rest to the other. The dynamic approach
is more ﬂexible, giving out differing amounts of the resource over time;
for example, one user may get a higher percentage of disk bandwidth for
a period of time, but then later, the system may switch and decide to give
a different user a larger fraction of available disk bandwidth.
Each approach has its advantages. Static partitioning ensures each user
receives some share of the resource, usually delivers more predictable
performance, and is often easier to implement. Dynamic partitioning can
achieve better utilization (by letting resource-hungry users consume oth-
erwise idle resources), but can be more complex to implement, and can
lead to worse performance for users whose idle resources get consumed
by others and then take a long time to reclaim when needed. As is of-
ten the case, there is no best method; rather, you should think about the
problem at hand and decide which approach is most suitable. Indeed,
shouldn’t you always be doing that?
memory can be allocated more ﬂexibly across virtual memory and ﬁle
system, depending on which needs more m [...]
```

## osn-009 · definition
**Question:** What does the test-and-set instruction do, and why is it useful for building locks?

**Answer:** It returns the old value at a memory location and stores a new value there, as one atomic
step: nobody can sneak in between the read and the write. That atomicity lets you build a working spin
lock: keep doing test-and-set(flag, 1) until it returns 0.

**Current sources:** osn/OSN_Lecture_15_-_Introduction_to_Locks#p15, osn/book/OSTEP_28_Locks#p6, osn/book/OSTEP_28_Locks#p7

### osn/book/OSTEP_28_Locks#p22  (found by: rerank)

```
22 LOCKS
Homework (Simulation)
This program, x86.py, allows you to see how different thread inter-
leavings either cause or avoid race conditions. See the README for de-
tails on how the program works and answer the questions below.
Questions
1. Examine flag.s. This code “implements” locking with a single memory
ﬂag. Can you understand the assembly?
2. When you run with the defaults, does flag.s work? Use the -M and -R
ﬂags to trace variables and registers (and turn on -c to see their values).
Can you predict what value will end up in flag?
3. Change the value of the register %bx with the -a ﬂag (e.g., -a bx=2,bx=2
if you are running just two threads). What does the code do? How does it
change your answer for the question above?
4. Set bx to a high value for each thread, and then use the -i ﬂag to generate
different interrupt frequencies; what values lead to a bad outcomes? Which
lead to good outcomes?
5. Now let’s look at the program test-and-set.s. First, try to understand
the code, which uses the xchg instruction to build a simple locking primi-
tive. How is the lock acquire written? How about lock release?
6. Now run the code, changing the value of the interrupt interval (-i) again,
and making sure to loop for a number of times. Does the code always work
as expected? Does it sometimes lead to an inefﬁcient use of the CPU? How
could you quantify that?
7. Use the -P ﬂag to generate speciﬁc tests of the locking code. For example,
run a schedule that grabs the lock in the ﬁrs [...]
```

### osn/book/OSTEP_28_Locks#p8  (found by: baseline, bge_small, fixed_all, rerank)

```
8 LOCKS
1 typedef struct __lock_t {
2 int flag;
3 } lock_t;
4
5 void init(lock_t *lock) {
6 // 0: lock is available, 1: lock is held
7 lock->flag = 0;
8 }
9
10 void lock(lock_t *lock) {
11 while (TestAndSet(&lock->flag, 1) == 1)
12 ; // spin-wait (do nothing)
13 }
14
15 void unlock(lock_t *lock) {
16 lock->flag = 0;
17 }
Figure 28.3: A Simple Spin Lock Using Test-and-set
What the test-and-set instruction does is as follows. It returns the old
value pointed to by the old_ptr, and simultaneously updates said value
to new. The key, of course, is that this sequence of operations is performed
atomically. The reason it is called “test and set” is that it enables you
to “test” the old value (which is what is returned) while simultaneously
“setting” the memory location to a new value; as it turns out, this slightly
more powerful instruction is enough to build a simple spin lock, as we
now examine in Figure 28.3. Or better yet: ﬁgure it out ﬁrst yourself!
Let’s make sure we understand why this lock works. Imagine ﬁrst the
case where a thread calls lock() and no other thread currently holds the
lock; thus, flag should be 0. When the thread calls TestAndSet(flag,
1), the routine will return the old value of flag, which is 0; thus, the call-
ing thread, which is testing the value of ﬂag, will not get caught spinning
in the while loop and will acquire the lock. The thread will also atomi-
cally set the value to 1, thus indicating that the lock is now held. When
the thread is ﬁnished with  [...]
```

## osn-010 · concept
**Question:** How can a program find out a file's size, owner or last modification time, and where is that information stored?

**Answer:** With `stat(path)` or `fstat(fd)`, which fill a `struct stat` (device, inode number, mode,
number of links, owner, size, blocks, access/modification/status-change times). This metadata lives in
the file's inode on disk; active inodes are cached in memory.

**Current sources:** osn/OSN_Lecture_18_-_Files_and_Directories#p16, osn/book/OSTEP_39_Files_and_Directories#p14, osn/book/OSTEP_39_Files_and_Directories#p15

### osn/book/OSTEP_39_Files_and_Directories#p4  (found by: baseline, fixed_all)

```
4 INTERLUDE: FILES AND DIRECTORIES
ASIDE: THE CREAT() SYSTEM CALL
The older way of creating a ﬁle is to call creat(), as follows:
// option: add second flag to set permissions
int fd = creat("foo");
You can think of creat() as open() with the following ﬂags: O CREAT
| O WRONLY | O TRUNC. Because open() can create a ﬁle, the usage
of creat() has somewhat fallen out of favor (indeed, it could just be
implemented as a library call to open()); however, it does hold a special
place in UNIX lore. Speciﬁcally, when Ken Thompson was asked what he
would do differently if he were redesigning UNIX, he replied: “I’d spell
creat with an e.”
The routine open() takes a number of different ﬂags. In this exam-
ple, the second parameter creates the ﬁle (O CREAT) if it does not exist,
ensures that the ﬁle can only be written to (O WRONLY), and, if the ﬁle
already exists, truncates it to a size of zero bytes thus removing any exist-
ing content (O TRUNC). The third parameter speciﬁes permissions, in this
case making the ﬁle readable and writable by the owner.
One important aspect of open() is what it returns: a ﬁle descriptor. A
ﬁle descriptor is just an integer, private per process, and is used in UNIX
systems to access ﬁles; thus, once a ﬁle is opened, you use the ﬁle de-
scriptor to read or write the ﬁle, assuming you have permission to do so.
In this way, a ﬁle descriptor is a capability [L84], i.e., an opaque handle
that gives you the power to perform certain operations. Another way to
thin [...]
```

### osn/book/OSTEP_39_Files_and_Directories#p5  (found by: baseline, fixed_all)

```
INTERLUDE: FILES AND DIRECTORIES 5
TIP: USE STRACE (AND SIMILAR TOOLS)
The strace tool provides an awesome way to see what programs are up
to. By running it, you can trace which system calls a program makes, see
the arguments and return codes, and generally get a very good idea of
what is going on.
The tool also takes some arguments which can be quite useful. For ex-
ample, -f follows any fork’d children too; -t reports the time of day
at each call; -e trace=open,close,read,write only traces calls to
those system calls and ignores all others. There are many other ﬂags; read
the man pages and ﬁnd out how to harness this wonderful tool.
39.4 Reading And Writing Files
Once we have some ﬁles, of course we might like to read or write them.
Let’s start by reading an existing ﬁle. If we were typing at a command
line, we might just use the program cat to dump the contents of the ﬁle
to the screen.
prompt> echo hello > foo
prompt> cat foo
hello
prompt>
In this code snippet, we redirect the output of the program echo to
the ﬁle foo, which then contains the word “hello” in it. We then use cat
to see the contents of the ﬁle. But how does the cat program access the
ﬁle foo?
To ﬁnd this out, we’ll use an incredibly useful tool to trace the sys-
tem calls made by a program. On Linux, the tool is called strace; other
systems have similar tools (see dtruss on a Mac, or truss on some older
UNIX variants). What strace does is trace every system call made by a
program while it runs, and dump the [...]
```

### osn/book/OSTEP_40_File_System_Implementation#p5  (found by: bge_small)

```
FILE SYSTEM IMPLEMENTATION 5
ASIDE: DATA STRUCTURE — THE INODE
The inode is the generic name that is used in many ﬁle systems to de-
scribe the structure that holds the metadata for a given ﬁle, such as its
length, permissions, and the location of its constituent blocks. The name
goes back at least as far as UNIX (and probably further back to Multics
if not earlier systems); it is short for index node, as the inode number is
used to index into an array of on-disk inodes in order to ﬁnd the inode
of that number. As we’ll see, design of the inode is one key part of ﬁle
system design. Most modern systems have some kind of structure like
this for every ﬁle they track, but perhaps call them different things (such
as dnodes, fnodes, etc.).
Each inode is implicitly referred to by a number (called the i-number),
which we’ve earlier called the low-level name of the ﬁle. In vsfs (and
other simple ﬁle systems), given an i-number, you should directly be able
to calculate where on the disk the corresponding inode is located. For ex-
ample, take the inode table of vsfs as above: 20KB in size (ﬁve 4KB blocks)
and thus consisting of 80 inodes (assuming each inode is 256 bytes); fur-
ther assume that the inode region starts at 12KB (i.e, the superblock starts
at 0KB, the inode bitmap is at address 4KB, the data bitmap at 8KB, and
thus the inode table comes right after). In vsfs, we thus have the following
layout for the beginning of the ﬁle system partition (in closeup view):
Super i-bmap d-b [...]
```

### osn/book/OSTEP_40_File_System_Implementation#p6  (found by: bge_small)

```
6 FILE SYSTEM IMPLEMENTATION
Size Name What is this inode ﬁeld for?
2 mode can this ﬁle be read/written/executed?
2 uid who owns this ﬁle?
4 size how many bytes are in this ﬁle?
4 time what time was this ﬁle last accessed?
4 ctime what time was this ﬁle’s inode changed?
4 mtime what time was this ﬁle last modiﬁed?
4 dtime what time was this inode deleted?
2 gid which group does this ﬁle belong to?
2 links count how many hard links are there to this ﬁle?
4 blocks how many blocks have been allocated to this ﬁle?
4 ﬂags how should ext2 use this inode?
4 osd1 an OS-dependent ﬁeld
60 block a set of disk pointers (15 total)
4 generation ﬁle version (used by NFS)
4 ﬁle acl a new permissions model beyond mode bits
4 dir acl called access control lists
Figure 40.1: Simpliﬁed Ext2 Inode
as who can access it), some time information, including when the ﬁle was
created, modiﬁed, or last accessed, as well as information about where its
data blocks reside on disk (e.g., pointers of some kind). We refer to all
such information about a ﬁle as metadata; in fact, any information inside
the ﬁle system that isn’t pure user data is often referred to as such. An
example inode from ext2 [P09] is shown in Figure 40.11.
One of the most important decisions in the design of the inode is how
it refers to where data blocks are. One simple approach would be to
have one or more direct pointers (disk addresses) inside the inode; each
pointer refers to one disk block that belongs to the ﬁle. Such an approach
 [...]
```

## osn-011 · definition
**Question:** What are the classic mistakes people make with `malloc` and `free`?

**Answer:** Forgetting to allocate memory; not allocating enough (overflow); forgetting to initialize
it; forgetting to free it (leak); freeing it before you're done (dangling pointer); freeing it twice
(double free); and calling `free()` incorrectly (invalid free). They often compile and even run without
complaint.

**Current sources:** osn/OSN_Lecture_10_-_Address_Space_and_Memory_API#p21, osn/OSN_Lecture_10_-_Address_Space_and_Memory_API#p24, osn/book/OSTEP_14_Memory_API#p6, osn/book/OSTEP_14_Memory_API#p7

### osn/OSN_Lecture_10_-_Address_Space_and_Memory_API#p20  (found by: baseline)

```
The free() Call
int *x = malloc(10 * sizeof(int)); ... free(x);
Takes exactly one argument: a pointer returned earlier by malloc()
Notice: you do NOT pass the size — the allocator tracks that itself
Knowing WHEN and WHETHER to free is the hard part of memory management
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 20
```

### osn/book/OSTEP_14_Memory_API#p4  (found by: baseline, bge_small, fixed_all, rerank)

```
4 INTERLUDE: MEMORY API
in order to make room for the end-of-string character. Using sizeof()
may lead to trouble here.
You might also notice that malloc() returns a pointer to type void.
Doing so is just the way in C to pass back an address and let the pro-
grammer decide what to do with it. The programmer further helps out
by using what is called a cast; in our example above, the programmer
casts the return type of malloc() to a pointer to a double. Casting
doesn’t really accomplish anything, other than tell the compiler and other
programmers who might be reading your code: “yeah, I know what I’m
doing.” By casting the result of malloc(), the programmer is just giving
some reassurance; the cast is not needed for the correctness.
14.3 The free() Call
As it turns out, allocating memory is the easy part of the equation;
knowing when, how, and even if to free memory is the hard part. To free
heap memory that is no longer in use, programmers simply call free():
int *x = malloc(10 * sizeof(int));
...
free(x);
The routine takes one argument, a pointer returned by malloc().
Thus, you might notice, the size of the allocated region is not passed in
by the user, and must be tracked by the memory-allocation library itself.
14.4 Common Errors
There are a number of common errors that arise in the use of malloc()
and free(). Here are some we’ve seen over and over again in teaching
the undergraduate operating systems course. All of these examples com-
pile and run with nary a peep from the [...]
```

### osn/book/OSTEP_17_Free_Space_Management#p17  (found by: baseline, fixed_all)

```
FREE-SPACE MANAGEMENT 17
References
[B+00] “Hoard: A Scalable Memory Allocator for Multithreaded Applications” by Emery D.
Berger, Kathryn S. McKinley, Robert D. Blumofe, Paul R. Wilson. ASPLOS-IX, November 2000.
Berger and company’s excellent allocator for multiprocessor systems. Beyond just being a fun paper, also
used in practice!
[B94] “The Slab Allocator: An Object-Caching Kernel Memory Allocator” by Jeff Bonwick.
USENIX ’94. A cool paper about how to build an allocator for an operating system kernel, and a great
example of how to specialize for particular common object sizes.
[E06] “A Scalable Concurrent malloc(3) Implementation for FreeBSD” by Jason Evans. April,
2006. http://people.freebsd.org/˜jasone/jemalloc/bsdcan2006/jemalloc.pdf. A detailed look at
how to build a real modern allocator for use in multiprocessors. The “jemalloc” allocator is in widespread
use today, within FreeBSD, NetBSD, Mozilla Firefox, and within Facebook.
[K65] “A Fast Storage Allocator” by Kenneth C. Knowlton. Communications of the ACM,
Volume 8:10, October 1965. The common reference for buddy allocation. Random strange fact: Knuth
gives credit for the idea not to Knowlton but to Harry Markowitz, a Nobel-prize winning economist.
Another strange fact: Knuth communicates all of his emails via a secretary; he doesn’t send email
himself, rather he tells his secretary what email to send and then the secretary does the work of emailing.
Last Knuth fact: he created TeX, the tool used to typeset this [...]
```

### osn/book/OSTEP_17_Free_Space_Management#p18  (found by: baseline, fixed_all)

```
18 FREE-SPACE MANAGEMENT
Homework (Simulation)
The program, malloc.py, lets you explore the behavior of a simple
free-space allocator as described in the chapter. See the README for
details of its basic operation.
Questions
1. First run with the ﬂags -n 10 -H 0 -p BEST -s 0 to gener-
ate a few random allocations and frees. Can you predict what al-
loc()/free() will return? Can you guess the state of the free list after
each request? What do you notice about the free list over time?
2. How are the results different when using a WORST ﬁt policy to
search the free list (-p WORST)? What changes?
3. What about when using FIRST ﬁt (-p FIRST)? What speeds up
when you use ﬁrst ﬁt?
4. For the above questions, how the list is kept ordered can affect the
time it takes to ﬁnd a free location for some of the policies. Use
the different free list orderings (-l ADDRSORT, -l SIZESORT+,
-l SIZESORT-) to see how the policies and the list orderings in-
teract.
5. Coalescing of a free list can be quite important. Increase the number
of random allocations (say to -n 1000). What happens to larger
allocation requests over time? Run with and without coalescing
(i.e., without and with the -C ﬂag). What differences in outcome do
you see? How big is the free list over time in each case? Does the
ordering of the list matter in this case?
6. What happens when you change the percent allocated fraction -P
to higher than 50? What happens to allocations as it nears 100?
What about as the percent nears 0?
7.  [...]
```

## osn-012 · concept
**Question:** Why might a process run slower if the scheduler keeps moving it between CPUs?

**Answer:** Cache affinity: while running on a CPU, a process builds up state in that CPU's caches and
TLB. Running it on the same CPU again is faster; on a different CPU it must reload that state (still
correct thanks to cache coherence, just slower). A multiprocessor scheduler should weigh affinity
against load balancing.

**Current sources:** osn/OSN_Lecture_07_-_CFS_and_Multiprocessor_Scheduling#p21

### osn/OSN_Lecture_07_-_CFS_and_Multiprocessor_Scheduling#p18  (found by: fixed_all)

```
CS3.301: Operating Systems and Networks —  Multiprocessor Scheduling 17
HARDWARE BACKGROUND
The Cache Coherence Problem — Timeline
This is the cache-coherence problem: without help, per-CPU caches break the illusion of a single shared memory.
1
CPU 1 reads A
Not in cache → fetched from 
memory. Value D cached on CPU 1.
2
CPU 1 writes A ← D′
Cache updated to D′. Write-back to 
memory is deferred (write-back 
cache).
3
OS migrates thread to CPU 2
The scheduler moves the process off 
CPU 1 and on to CPU 2.
4
CPU 2 reads A
Miss in CPU 2's cache → fetches 
from memory → gets stale D, not D′. 
Oops!
Result: CPU 2 silently computes with wrong data. Hardware must guarantee this cannot happen unnoticed.
```

### osn/OSN_Lecture_07_-_CFS_and_Multiprocessor_Scheduling#p19  (found by: fixed_all)

```
CS3.301: Operating Systems and Networks —  Multiprocessor Scheduling 18
HARDWARE BACKGROUND
Solving Coherence: Bus Snooping
● Hardware monitors memory accesses to preserve the view of a single 
shared memory
● Bus snooping (Goodman, 1983): each cache watches the shared bus for 
updates
● When a CPU sees an update to a value it holds, it reacts by either:
• Invalidating — removing the stale copy from its own cache
• Updating — installing the new value into its own cache
● Write-back caches complicate this, since the write to memory isn't visible 
until later
● A deep topic of its own — see a computer architecture course for full 
protocol families
CPU 1
Cache
CPU 2
Cache
shared bus
write to A broadcast on bus
CPU 1 sees the update on the bus and either:
• Invalidates its stale copy of A, or
• Updates its own cached copy of A
```

### osn/OSN_Lecture_07_-_CFS_and_Multiprocessor_Scheduling#p8  (found by: baseline)

```
CS3.301: Operating Systems and Networks —  Completely Fair Scheduler 7
WEIGHTING
Time Slice & vruntime with Weights
Time Slice Formula
time_sliceₖ = (weightₖ / Σ weightᵢ) × 
sched_latency
vruntime Update Formula
vruntimeᵢ += (weight₀ / weightᵢ) × runtimeᵢ
Worked Example — Job A (nice = −5) vs. Job B (nice = 0)
Job Nice Weight Time Slice (of 48ms) vruntime rate
A -5 3121 ≈ 36 ms (3/4) 1024/3121 ≈ 0.33×
B 0 1024 ≈ 12 ms (1/4) 1024/1024 = 1.00×
A gets 3× the time slice of B, and A's vruntime accumulates 3× slower — both effects reinforce each other, giving A a consistently larger CPU share.
```

### osn/book/OSTEP_07_CPU_Scheduling#p9  (found by: bge_small, rerank)

```
SCHEDULING: INTRODUCTION 9
TIP: OVERLAP ENABLES HIGHER UTILIZATION
When possible, overlap operations to maximize the utilization of sys-
tems. Overlap is useful in many different domains, including when per-
forming disk I/O or sending messages to remote machines; in either case,
starting the operation and then switching to other work is a good idea,
and improves the overall utilization and efﬁciency of the system.
response time is lowered, but at the cost of turnaround time. This type of
trade-off is common in systems; you can’t have your cake and eat it too4.
We have developed two types of schedulers. The ﬁrst type (SJF, STCF)
optimizes turnaround time, but is bad for response time. The second type
(RR) optimizes response time but is bad for turnaround. And we still
have two assumptions which need to be relaxed: assumption 4 (that jobs
do no I/O), and assumption 5 (that the run-time of each job is known).
Let’s tackle those assumptions next.
7.8 Incorporating I/O
First we will relax assumption 4 — of course all programs perform
I/O. Imagine a program that didn’t take any input: it would produce the
same output each time. Imagine one without output: it is the proverbial
tree falling in the forest, with no one to see it; it doesn’t matter that it ran.
A scheduler clearly has a decision to make when a job initiates an I/O
request, because the currently-running job won’t be using the CPU dur-
ing the I/O; it is blocked waiting for I/O completion. If the I/O is sent to
a hard di [...]
```

### osn/book/OSTEP_10_Multi-CPU_Scheduling#p5  (found by: baseline, rerank)

```
MULTIPROCESSOR SCHEDULING (ADVANCED) 5
1 typedef struct __Node_t {
2 int value;
3 struct __Node_t *next;
4 } Node_t;
5
6 int List_Pop() {
7 Node_t *tmp = head; // remember old head
8 int value = head->value; // ... and its value
9 head = head->next; // advance to next
10 free(tmp); // free old head
11 return value; // return value @head
12 }
Figure 10.3: Simple List Delete Code
Thread 1 executes the ﬁrst line, it will have the current value of head
stored in its tmp variable; if Thread 2 then executes the ﬁrst line as well,
it also will have the same value of head stored in its own private tmp
variable (tmp is allocated on the stack, and thus each thread will have
its own private storage for it). Thus, instead of each thread removing
an element from the head of the list, each thread will try to remove the
same head element, leading to all sorts of problems (such as an attempted
double free of the head element at Line 10, as well as potentially returning
the same data value twice).
The solution, of course, is to make such routines correct via lock-
ing. In this case, allocating a simple mutex (e.g., pthread_mutex_t
m;) and then adding a lock(&m) at the beginning of the routine and
an unlock(&m) at the end will solve the problem, ensuring that the code
will execute as desired. Unfortunately, as we will see, such an approach is
not without problems, in particular with regards to performance. Speciﬁ-
cally, as the number of CPUs grows, access to a synchronized shared data
structu [...]
```

### osn/book/OSTEP_10_Multi-CPU_Scheduling#p6  (found by: baseline, bge_small, fixed_all)

```
6 MULTIPROCESSOR SCHEDULING (ADVANCED)
10.4 Single-Queue Scheduling
With this background in place, we now discuss how to build a sched-
uler for a multiprocessor system. The most basic approach is to simply
reuse the basic framework for single processor scheduling, by putting all
jobs that need to be scheduled into a single queue; we call this single-
queue multiprocessor scheduling or SQMS for short. This approach
has the advantage of simplicity; it does not require much work to take an
existing policy that picks the best job to run next and adapt it to work on
more than one CPU (where it might pick the best two jobs to run, if there
are two CPUs, for example).
However, SQMS has obvious shortcomings. The ﬁrst problem is a lack
of scalability. To ensure the scheduler works correctly on multiple CPUs,
the developers will have inserted some form of locking into the code, as
described above. Locks ensure that when SQMS code accesses the single
queue (say, to ﬁnd the next job to run), the proper outcome arises.
Locks, unfortunately, can greatly reduce performance, particularly as
the number of CPUs in the systems grows [A90]. As contention for such
a single lock increases, the system spends more and more time in lock
overhead and less time doing the work the system should be doing (note:
it would be great to include a real measurement of this in here someday).
The second main problem with SQMS is cache afﬁnity. For example,
let us assume we have ﬁve jobs to run (A, B, C, D, E) an [...]
```

### osn/book/OSTEP_10_Multi-CPU_Scheduling#p7  (found by: baseline, bge_small, fixed_all)

```
MULTIPROCESSOR SCHEDULING (ADVANCED) 7
to run on the same CPU if possible. Speciﬁcally, one might provide afﬁn-
ity for some jobs, but move others around to balance load. For example,
imagine the same ﬁve jobs scheduled as follows:
CPU 3
CPU 2
CPU 1
CPU 0
D D D D E
C C C E C
B B E B B
A E A A A
 ... (repeat) ...
 ... (repeat) ...
 ... (repeat) ...
 ... (repeat) ...
In this arrangement, jobs A through D are not moved across proces-
sors, with only job E migrating from CPU to CPU, thus preserving afﬁn-
ity for most. You could then decide to migrate a different job the next
time through, thus achieving some kind of afﬁnity fairness as well. Im-
plementing such a scheme, however, can be complex.
Thus, we can see the SQMS approach has its strengths and weak-
nesses. It is straightforward to implement given an existing single-CPU
scheduler, which by deﬁnition has only a single queue. However, it does
not scale well (due to synchronization overheads), and it does not readily
preserve cache afﬁnity.
10.5 Multi-Queue Scheduling
Because of the problems caused in single-queue schedulers, some sys-
tems opt for multiple queues, e.g., one per CPU. We call this approach
multi-queue multiprocessor scheduling (or MQMS).
In MQMS, our basic scheduling framework consists of multiple schedul-
ing queues. Each queue will likely follow a particular scheduling disci-
pline, such as round robin, though of course any algorithm can be used.
When a job enters the system, it is placed on exactly one sch [...]
```

## osn-013 · concept
**Question:** In the dining philosophers problem, why does "grab the left fork, then the right fork" fail, and how is it fixed?

**Answer:** It can deadlock: if every philosopher grabs their left fork at the same time, each holds one
fork and waits forever for the other. The fix is to break the circular dependency: one philosopher
(e.g. the last) grabs the right fork first, then the left.

**Current sources:** osn/book/OSTEP_31_Semaphores#p15, osn/book/OSTEP_31_Semaphores#p16, osn/OSN_Lecture_17_-_Semaphores#p23, osn/OSN_Lecture_17_-_Semaphores#p29

### osn/book/OSTEP_31_Semaphores#p13  (found by: baseline, bge_small, fixed_all)

```
SEMAPHORES 13
TIP: SIMPLE AND DUMB CAN BE BETTER (HILL’S LAW)
You should never underestimate the notion that the simple and dumb
approach can be the best one. With locking, sometimes a simple spin lock
works best, because it is easy to implement and fast. Although something
like reader/writer locks sounds cool, they are complex, and complex can
mean slow. Thus, always try the simple and dumb approach ﬁrst.
This idea, of appealing to simplicity, is found in many places. One early
source is Mark Hill’s dissertation [H87], which studied how to design
caches for CPUs. Hill found that simple direct-mapped caches worked
better than fancy set-associative designs (one reason is that in caching,
simpler designs enable faster lookups). As Hill succinctly summarized
his work: “Big and dumb is better.” And thus we call this similar advice
Hill’s Law.
31.6 The Dining Philosophers
One of the most famous concurrency problems posed, and solved, by
Dijkstra, is known as the dining philosopher’s problem [D71]. The prob-
lem is famous because it is fun and somewhat intellectually interesting;
however, its practical utility is low. However, its fame forces its inclu-
sion here; indeed, you might be asked about it on some interview, and
you’d really hate your OS professor if you miss that question and don’t
get the job. Conversely, if you get the job, please feel free to send your OS
professor a nice note, or some stock options.
The basic setup for the problem is this (as shown in Figure 31.14):  [...]
```

### osn/book/OSTEP_31_Semaphores#p14  (found by: baseline, bge_small, fixed_all, rerank)

```
14 SEMAPHORES
P0
P1
P2
P3
P4
f0
f1
f2
f3
f4
Figure 31.14: The Dining Philosophers
never gets to eat, and concurrency is high (i.e., as many philosophers can
eat at the same time as possible).
Following Downey’s solutions [D08], we’ll use a few helper functions
to get us towards a solution. They are:
int left(int p) { return p; }
int right(int p) { return (p + 1) % 5; }
When philosopher p wishes to refer to the fork on their left, they sim-
ply call left(p). Similarly, the fork on the right of a philosopher p is
referred to by calling right(p); the modulo operator therein handles
the one case where the last philosopher (p=4) tries to grab the fork on
their right, which is fork 0.
We’ll also need some semaphores to solve this problem. Let us assume
we have ﬁve, one for each fork: sem_t forks[5].
Broken Solution
We attempt our ﬁrst solution to the problem. Assume we initialize
each semaphore (in the forks array) to a value of 1. Assume also that
each philosopher knows its own number (p). We can thus write the
get_forks() and put_forks() routine (Figure 31.15, page 15).
The intuition behind this (broken) solution is as follows. To acquire
the forks, we simply grab a “lock” on each one: ﬁrst the one on the left,
OPERATING
SYSTEMS
[VERSION 1.10]
WWW.OSTEP.ORG
```

## osn-014 · definition
**Question:** In the basic MLFQ scheduler, what happens to a job's priority when it arrives, when it uses up its time allotment, and when it gives up the CPU early?

**Answer:** Rule 3: a new job starts at the highest priority (top queue). Rule 4a: if it uses up its
allotment while running, its priority drops one level. Rule 4b: if it gives up the CPU (e.g. for I/O)
before the allotment is up, it stays at the same priority and its allotment is reset.

**Current sources:** osn/book/OSTEP_08_Multi-level_Feedback#p3, osn/book/OSTEP_08_Multi-level_Feedback#p4, osn/OSN_Lecture_06_-_MLFQ_Scheduling#p8

### osn/book/OSTEP_08_Multi-level_Feedback#p10  (found by: bge_small)

```
10
SCHEDULING:
THE MULTI-LEVEL FEEDBACK QUEUE
TIP: USE ADVICE WHERE POSSIBLE
As the operating system rarely knows what is best for each and every
process of the system, it is often useful to provide interfaces to allow users
or administrators to provide some hints to the OS. We often call such
hints advice, as the OS need not necessarily pay attention to it, but rather
might take the advice into account in order to make a better decision.
Such hints are useful in many parts of the OS, including the scheduler
(e.g., with nice), memory manager (e.g., madvise), and ﬁle system (e.g.,
informed prefetching and caching [P+95]).
8.6 MLFQ: Summary
We have described a scheduling approach known as the Multi-Level
Feedback Queue (MLFQ). Hopefully you can now see why it is called
that: it has multiple levels of queues, and uses feedback to determine the
priority of a given job. History is its guide: pay attention to how jobs
behave over time and treat them accordingly.
The reﬁned set of MLFQ rules, spread throughout the chapter, are re-
produced here for your viewing pleasure:
• Rule 1: If Priority(A) > Priority(B), A runs (B doesn’t).
• Rule 2: If Priority(A) = Priority(B), A & B run in round-robin fash-
ion using the time slice (quantum length) of the given queue.
• Rule 3: When a job enters the system, it is placed at the highest
priority (the topmost queue).
• Rule 4: Once a job uses up its time allotment at a given level (re-
gardless of how many times it has given up the CPU), its p [...]
```

### osn/book/OSTEP_08_Multi-level_Feedback#p2  (found by: baseline, fixed_all, rerank)

```
2
SCHEDULING:
THE MULTI-LEVEL FEEDBACK QUEUE
TIP: LEARN FROM HISTORY
The multi-level feedback queue is an excellent example of a system that
learns from the past to predict the future. Such approaches are com-
mon in operating systems (and many other places in Computer Science,
including hardware branch predictors and caching algorithms). Such
approaches work when jobs have phases of behavior and are thus pre-
dictable; of course, one must be careful with such techniques, as they can
easily be wrong and drive a system to make worse decisions than they
would have with no knowledge at all.
8.1 MLFQ: Basic Rules
To build such a scheduler, in this chapter we will describe the basic
algorithms behind a multi-level feedback queue; although the speciﬁcs of
many implemented MLFQs differ [E95], most approaches are similar.
In our treatment, the MLFQ has a number of distinct queues, each
assigned a different priority level. At any given time, a job that is ready
to run is on a single queue. MLFQ uses priorities to decide which job
should run at a given time: a job with higher priority (i.e., a job on a
higher queue) is chosen to run.
Of course, more than one job may be on a given queue, and thus have
the same priority. In this case, we will just use round-robin scheduling
among those jobs.
Thus, we arrive at the ﬁrst two basic rules for MLFQ:
• Rule 1: If Priority(A) > Priority(B), A runs (B doesn’t).
• Rule 2: If Priority(A) = Priority(B), A & B run in RR.
The key to MLFQ scheduling t [...]
```

## osn-015 · calculation
**Question:** Three jobs arrive at the same time: A needs 100 s, B and C need 10 s each. Under FIFO, with A first, what is the average turnaround time, and what is this problem called?

**Answer:** Turnaround times are 100, 110 and 120 s, so the average is $\frac{100 + 110 + 120}{3} = 110$ s.
Short jobs stuck behind a long one is the convoy effect; running the short jobs first (SJF) fixes it.

**Current sources:** osn/book/OSTEP_07_CPU_Scheduling#p3, osn/book/OSTEP_07_CPU_Scheduling#p4, osn/OSN_Lecture_05_-_Scheduling#p10

### osn/book/OSTEP_07_CPU_Scheduling#p5  (found by: rerank)

```
SCHEDULING: INTRODUCTION 5
ASIDE: PREEMPTIVE SCHEDULERS
In the old days of batch computing, a number of non-preemptive sched-
ulers were developed; such systems would run each job to completion
before considering whether to run a new job. Virtually all modern sched-
ulers are preemptive, and quite willing to stop one process from run-
ning in order to run another. This implies that the scheduler employs the
mechanisms we learned about previously; in particular, the scheduler can
perform a context switch, stopping one running process temporarily and
resuming (or starting) another.
In fact, given our assumptions about jobs all arriving at the same time,
we could prove that SJF is indeed an optimal scheduling algorithm. How-
ever, you are in a systems class, not theory or operations research; no
proofs are allowed.
Thus we arrive upon a good approach to scheduling with SJF, but our
assumptions are still fairly unrealistic. Let’s relax another. In particular,
we can target assumption 2, and now assume that jobs can arrive at any
time instead of all at once. What problems does this lead to?
(Another pause to think ... are you thinking? Come on, you can do it)
Here we can illustrate the problem again with an example. This time,
assume A arrives at t = 0 and needs to run for 100 seconds, whereas B
and C arrive at t = 10 and each need to run for 10 seconds. With pure
SJF, we’d get the schedule seen in Figure 7.4.
0 20 40 60 80 100 120
Time
A B C
[B,C arrive]
Figure 7.4: SJF With Late [...]
```

### osn/book/OSTEP_07_CPU_Scheduling#p7  (found by: rerank)

```
SCHEDULING: INTRODUCTION 7
0 5 10 15 20 25 30
Time
A B C
Figure 7.6: SJF Again (Bad for Response Time)
0 5 10 15 20 25 30
Time
ABCABCABCABCABC
Figure 7.7: Round Robin (Good For Response Time)
For example, if we had the schedule from Figure 7.5 (with A arriving
at time 0, and B and C at time 10), the response time of each job is as
follows: 0 for job A, 0 for B, and 10 for C (average: 3.33).
As you might be thinking, STCF and related disciplines are not par-
ticularly good for response time. If three jobs arrive at the same time,
for example, the third job has to wait for the previous two jobs to run in
their entirety before being scheduled just once. While great for turnaround
time, this approach is quite bad for response time and interactivity. In-
deed, imagine sitting at a terminal, typing, and having to wait 10 seconds
to see a response from the system just because some other job got sched-
uled in front of yours: not too pleasant.
Thus, we are left with another problem: how can we build a scheduler
that is sensitive to response time?
7.7 Round Robin
To solve this problem, we will introduce a new scheduling algorithm,
classically referred to as Round-Robin (RR) scheduling [K64]. The basic
idea is simple: instead of running jobs to completion, RR runs a job for a
time slice (sometimes called a scheduling quantum) and then switches
to the next job in the run queue. It repeatedly does so until the jobs are
ﬁnished. For this reason, RR is sometimes called time-slicing. Note t [...]
```

## osn-016 · concept
**Question:** Why do Unix file systems use a simple 9-bit permission scheme stored in the inode instead of general access control lists?

**Answer:** The inode is read anyway to do almost anything with a file, so if the ACL is embedded in
it there are no extra seeks or reads, and checking a few bits is simple logic instead of searching a
list of arbitrary length. The cost is that it can't express complex access modes or sharing; some
systems (e.g. Windows) allow more general ACLs as extensions.

**Current sources:** osn/book/OSTEP_55_Access_Control#p5, osn/book/OSTEP_55_Access_Control#p6, osn/book/OSTEP_55_Access_Control#p7

### osn/book/OSTEP_39_Files_and_Directories#p23  (found by: bge_small, rerank)

```
INTERLUDE: FILES AND DIRECTORIES 23
ASIDE: SUPERUSER FOR FILE SYSTEMS
Which user is allowed to do privileged operations to help administer the
ﬁle system? For example, if an inactive user’s ﬁles need to be deleted to
save space, who has the rights to do so?
On local ﬁle systems, the common default is for there to be some kind of
superuser (i.e., root) who can access all ﬁles regardless of privileges. In
a distributed ﬁle system such as AFS (which has access control lists), a
group called system:administrators contains users that are trusted
to do so. In both cases, these trusted users represent an inherent secu-
rity risk; if an attacker is able to somehow impersonate such a user, the
attacker can access all the information in the system, thus violating ex-
pected privacy and protection guarantees.
This command enables the readable bit (4) and writable bit (2) for the
owner (OR’ing them together yields the 6 above), but set the group and
other permission bits to 0 and 0, respectively, thus setting the permissions
to rw-------.
The execute bit is particularly interesting. For regular ﬁles, its presence
determines whether a program can be run or not. For example, if we have
a simple shell script called hello.csh, we may wish to run it by typing:
prompt> ./hello.csh
hello, from shell world.
However, if we don’t set the execute bit properly for this ﬁle, the fol-
lowing happens:
prompt> chmod 600 hello.csh
prompt> ./hello.csh
./hello.csh: Permission denied.
For directories, the e [...]
```

### osn/book/OSTEP_39_Files_and_Directories#p24  (found by: rerank)

```
24 INTERLUDE: FILES AND DIRECTORIES
For example, here are the access controls for a private directory in one
author’s AFS account, as shown by the fs listacl command:
prompt> fs listacl private
Access list for private is
Normal rights:
system:administrators rlidwka
remzi rlidwka
The listing shows that both the system administrators and the user
remzi can lookup, insert, delete, and administer ﬁles in this directory, as
well as read, write, and lock those ﬁles.
To allow someone (in this case, the other author) to access this direc-
tory, user remzi can just type the following command.
prompt> fs setacl private/ andrea rl
There goes remzi’s privacy! But now you have learned an even more
important lesson: there can be no secrets in a good marriage, even within
the ﬁle system3.
39.17 Making And Mounting A File System
We’ve now toured the basic interfaces to access ﬁles, directories, and
certain special types of links. But there is one more topic we should dis-
cuss: how to assemble a full directory tree from many underlying ﬁle
systems. This task is accomplished via ﬁrst making ﬁle systems, and then
mounting them to make their contents accessible.
To make a ﬁle system, most ﬁle systems provide a tool, usually re-
ferred to as mkfs (pronounced “make fs”), that performs exactly this task.
The idea is as follows: give the tool, as input, a device (such as a disk par-
tition, e.g., /dev/sda1) and a ﬁle system type (e.g., ext3), and it simply
writes an empty ﬁle system, starting with  [...]
```

### osn/book/OSTEP_40_File_System_Implementation#p5  (found by: baseline, fixed_all)

```
FILE SYSTEM IMPLEMENTATION 5
ASIDE: DATA STRUCTURE — THE INODE
The inode is the generic name that is used in many ﬁle systems to de-
scribe the structure that holds the metadata for a given ﬁle, such as its
length, permissions, and the location of its constituent blocks. The name
goes back at least as far as UNIX (and probably further back to Multics
if not earlier systems); it is short for index node, as the inode number is
used to index into an array of on-disk inodes in order to ﬁnd the inode
of that number. As we’ll see, design of the inode is one key part of ﬁle
system design. Most modern systems have some kind of structure like
this for every ﬁle they track, but perhaps call them different things (such
as dnodes, fnodes, etc.).
Each inode is implicitly referred to by a number (called the i-number),
which we’ve earlier called the low-level name of the ﬁle. In vsfs (and
other simple ﬁle systems), given an i-number, you should directly be able
to calculate where on the disk the corresponding inode is located. For ex-
ample, take the inode table of vsfs as above: 20KB in size (ﬁve 4KB blocks)
and thus consisting of 80 inodes (assuming each inode is 256 bytes); fur-
ther assume that the inode region starts at 12KB (i.e, the superblock starts
at 0KB, the inode bitmap is at address 4KB, the data bitmap at 8KB, and
thus the inode table comes right after). In vsfs, we thus have the following
layout for the beginning of the ﬁle system partition (in closeup view):
Super i-bmap d-b [...]
```

## osn-017 · calculation
**Question:** A process has a 64-byte address space with 16-byte pages, and its page table maps virtual page 1 to physical frame 7. What physical address does virtual address 21 translate to?

**Answer:** $21 = 010101_2$: the top 2 bits are the VPN ($01 = 1$) and the low 4 bits are the offset
($0101 = 5$). VPN 1 maps to PFN 7 ($111_2$), and the offset is not translated, so the physical address
is $1110101_2 = 117$.

**Current sources:** osn/book/OSTEP_18_Introduction_to_Paging#p4, osn/book/OSTEP_18_Introduction_to_Paging#p5, osn/OSN_Lecture_12_-_Paging_and_TLB#p11

### osn/OSN_Lecture_12_-_Paging_and_TLB#p6  (found by: bge_small)

```
A Simple Example: A 64-Byte Address Space
 A tiny address space of only 64 bytes, divided into four 16-byte 
pages
 Virtual pages 0, 1, 2 and 3
 Real address spaces are much larger: commonly 32 bits (4 GB) 
or 64 bits
 Tiny examples keep the arithmetic easy to follow
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 6
Page 3
(16 bytes)
Page 2
(16 bytes)
Page 1
(16 bytes)
Page 0
(16 bytes)
64
48
32
16
0
Virtual address space: 64 bytes
= 4 pages × 16 bytes
```

### osn/OSN_Lecture_12_-_Paging_and_TLB#p7  (found by: bge_small)

```
Physical Memory: Eight Page Frames
 Physical memory is also divided into 16-byte slots: eight page 
frames (128 bytes)
 Frame 0 is reserved for the OS
 VP 0 → frame 3, VP 1 → frame 7, VP 2 → frame 5, VP 3 → 
frame 2
 Frames 1, 4 and 6 are currently free
 Pages of the address space end up scattered around physical 
memory
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 7
Page 1 of AS frame 7
(unused) frame 6
Page 2 of AS frame 5
(unused) frame 4
Page 0 of AS frame 3
Page 3 of AS frame 2
(unused) frame 1
Reserved for OS frame 0
128-byte physical memory = 8 frames × 16 bytes
```

### osn/book/OSTEP_18_Introduction_to_Paging#p2  (found by: rerank)

```
2 PAGING: INTRODUCTION
64
48
32
16
0
(page 3)
(page 2)
(page 1)
(page 0 of the address space)
Figure 18.1: A Simple 64-byte Address Space
Physical memory, as shown in Figure 18.2, also consists of a number
of ﬁxed-sized slots, in this case eight page frames (making for a 128-byte
physical memory, also ridiculously small). As you can see in the diagram,
the pages of the virtual address space have been placed at different loca-
tions throughout physical memory; the diagram also shows the OS using
some of physical memory for itself.
Paging, as we will see, has a number of advantages over our previous
approaches. Probably the most important improvement will be ﬂexibil-
ity: with a fully-developed paging approach, the system will be able to
support the abstraction of an address space effectively, regardless of how
a process uses the address space; we won’t, for example, make assump-
tions about the direction the heap and stack grow and how they are used.
128
112
96
80
64
48
32
16
0
page frame 7
page frame 6
page frame 5
page frame 4
page frame 3
page frame 2
page frame 1
page frame 0 of physical memoryreserved for OS
(unused)
page 3 of AS
page 0 of AS
(unused)
page 2 of AS
(unused)
page 1 of AS
Figure 18.2: A 64-Byte Address Space In A 128-Byte Physical Memory
OPERATING
SYSTEMS
[VERSION 1.10]
WWW.OSTEP.ORG
```

### osn/book/OSTEP_18_Introduction_to_Paging#p3  (found by: baseline, bge_small, fixed_all, rerank)

```
PAGING: INTRODUCTION 3
Another advantage is the simplicity of free-space management that pag-
ing affords. For example, when the OS wishes to place our tiny 64-byte
address space into our eight-page physical memory, it simply ﬁnds four
free pages; perhaps the OS keeps a free list of all free pages for this, and
just grabs the ﬁrst four free pages off of this list. In the example, the OS
has placed virtual page 0 of the address space (AS) in physical frame 3,
virtual page 1 of the AS in physical frame 7, page 2 in frame 5, and page
3 in frame 2. Page frames 1, 4, and 6 are currently free.
To record where each virtual page of the address space is placed in
physical memory, the operating system usually keeps a per-process data
structure known as a page table. The major role of the page table is to
store address translations for each of the virtual pages of the address
space, thus letting us know where in physical memory each page resides.
For our simple example (Figure 18.2, page 2), the page table would thus
have the following four entries: (Virtual Page 0 → Physical Frame 3),
(VP 1 → PF 7), (VP 2 → PF 5), and (VP 3 → PF 2).
It is important to remember that this page table is a per-process data
structure (most page table structures we discuss are per-process struc-
tures; an exception we’ll touch on is the inverted page table). If another
process were to run in our example above, the OS would have to manage
a different page table for it, as its virtual pages obviously map to di [...]
```

## osn-018 · calculation
**Question:** With 32-bit virtual addresses, 4 KB pages and 4-byte page table entries, how big is a linear page table for one process? And for 100 processes?

**Answer:** 4 KB pages need a 12-bit offset, leaving a 20-bit VPN, so $2^{20} \approx 10^6$ entries.
At 4 bytes each that's $2^{20} \times 4 = 4$ MB per process, and 400 MB for 100 processes.

**Current sources:** osn/book/OSTEP_18_Introduction_to_Paging#p5, osn/book/OSTEP_18_Introduction_to_Paging#p6, osn/book/OSTEP_20_Advanced_Page_Tables#p1

### osn/OSN_Lecture_12_-_Paging_and_TLB#p12  (found by: baseline, fixed_all, rerank)

```
How Big Are Page Tables?
 Page tables can get terribly large — far bigger than a segment 
table or base/bounds pair
 Example: 32-bit address space with 4 KB pages → 20-bit VPN + 
12-bit offset
 2²⁰ (about a million) translations per process
 At 4 bytes per page-table entry: 4 MB for each page table
 With 100 running processes: 400 MB just for address 
translations
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 12
32-bit address, 4 KB pages
= 20-bit VPN + 12-bit offset
2²⁰ ≈ 1 million translations
per process
× 4 bytes per PTE
= 4 MB per page table
100 processes
= 400 MB just for page tables
```

### osn/OSN_Lecture_12_-_Paging_and_TLB#p13  (found by: fixed_all)

```
Where Do Page Tables Live?
 Too big for special on-chip storage in the MMU
 So each process's page table is stored in memory
 For now: assume it sits in physical memory managed by the OS
 Later, page tables can themselves be virtualized or even 
swapped to disk
 The hardware only needs to know where the current table 
starts
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 13
CPU / MMU
only a small page-table base register (PTBR)
RAM (OS memory)
holds the page table of the running process
Too big for on-chip storage
(~4 MB per process, 32-bit example)
```

### osn/OSN_Lecture_13_-_Smaller_Page_Tables_and_Beyond_Physical_Memory#p3  (found by: bge_small)

```
Recap: Where We Are
 Segmentation uses variable-sized pieces → external 
fragmentation
 Paging uses fixed-sized pages and page frames → no external 
fragmentation
 The TLB caches translations so most accesses skip the page 
table
 Two problems remain
◦ Page tables are too big and consume too much memory
◦ We assumed all pages of all processes fit in physical memory
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 3
Segmentation: variable-sized pieces
→ external fragmentation
Paging + TLB: fixed-sized pages,
fast common-case translation
Still open: page tables are too big,
and memory is too small for all pages
```

### osn/OSN_Lecture_13_-_Smaller_Page_Tables_and_Beyond_Physical_Memory#p4  (found by: baseline, bge_small, fixed_all, rerank)

```
The Problem: Linear Page Tables Are Big
 A linear page table is a simple array of PTEs indexed by VPN
 32-bit address space with 4 KB (2¹²) pages → about a million 
virtual pages
 With 4-byte PTEs the table is 4 MB in size
 There is usually one page table per process
 100 active processes → hundreds of MB just for page tables
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 4
32-bit address space, 4 KB pages
= 20-bit VPN + 12-bit offset
2²⁰ ≈ 1 million virtual pages
× 4-byte PTE = 4 MB per page table
× 100 processes = 400 MB
just for page tables
```

### osn/OSN_Lecture_13_-_Smaller_Page_Tables_and_Beyond_Physical_Memory#p5  (found by: bge_small, fixed_all)

```
The Crux: How to Make Page Tables Smaller?
 Simple array-based (linear) page tables take far too much 
memory
 How can we make page tables smaller? What are the key 
ideas?
 What inefficiencies arise from the new data structures?
 There are many techniques; we will look at five
 Each one trades something away: time, flexibility or 
complexity
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 5
1  Bigger pages
2  Hybrid: paging + segments
3  Multi-level page tables
4  Inverted page tables
5  Swap page tables to disk
```

## sci-001 · formula
**Question:** What are the fixed points of the logistic map, and for which values of $r$ is the nonzero one stable?

**Answer:** For $x_{n+1} = r x_n (1 - x_n)$ the fixed points are $x^* = 0$ and $x^* = 1 - \frac{1}{r}$.
Since $f'(x) = r - 2rx$, at the nonzero point $f'(x^*) = 2 - r$, and it's stable when $|2 - r| < 1$,
i.e. $1 < r < 3$. For $0 < r < 1$ the population goes extinct ($x_n \to 0$).

**Current sources:** science/Science_03_-_Logistic_map#p6, science/Science_03_-_Logistic_map#p9, science/Science_04_-_stability_analysis_of_logistic_maps#p1

### science/Science_03_-_Logistic_map#p10  (found by: baseline, rerank)

```
Mathematical Biology The Logistic Map
Hence
1 < r < 3.
Therefore,
1 < r < 3 (15)
is precisely the range in which the nonzero equilibrium is stable.
At
r = 3,
the equilibrium loses stability and a period-2 cycle appears.
10 Period Doubling as a Bifurcation
The transition from a stable equilibrium to a period-2 cycle is an example of a bifurca-
tion.
A bifurcation occurs when a small change in a parameter produces a qualitative change
in the behaviour of a dynamical system.
For the logistic map, the qualitative progression is approximately
stable equilibrium
↓
period 2
↓
period 4
↓
period 8
↓
period 16
↓
period-doubling cascade
10
```

### science/Science_03_-_Logistic_map#p13  (found by: bge_small, fixed_all)

```
Mathematical Biology The Logistic Map
period-doubling cascade (22)
↓
chaos. (23)
This progression is the central idea of the logistic map.
15 Why the Logistic Map Is Important
The logistic map demonstrates that
simple equations can produce complex behaviour. (24)
In particular, it teaches us that:
1. nonlinear feedback can create oscillations;
2. discrete-time dynamics can behave very differently from continuous-time dynamics;
3. equilibrium states can lose stability;
4. bifurcations can occur when parameters are changed;
5. repeated period doubling can lead to chaos;
6. deterministic systems can nevertheless be extremely sensitive to initial conditions.
Thus the logistic map is one of the simplest models through which the concept of
chaos can be introduced.
16 Key Mathematical Results
The logistic map is
xn+1 = rxn(1 − xn).
The fixed points satisfy
x∗ = rx∗(1 − x∗).
Hence
x∗ 1 = 0
and
x∗ 2 = 1 − 1 r.
The derivative is
13
```

### science/Science_03_-_Logistic_map#p14  (found by: bge_small, fixed_all, rerank)

```
Mathematical Biology The Logistic Map
f ′(x) = r(1 − 2x).
At the nonzero fixed point,
f ′(x∗) = 2 − r.
The fixed point is stable when
|2 − r| < 1,
which gives
1 < r < 3.
At approximately
r = 3
the first period-doubling bifurcation occurs.
As r increases further,
2 → 4 → 8 → 16 → ···
periods appear before the onset of chaos.
At
r = 4
the system exhibits chaotic dynamics for almost all initial conditions in the interval
0 < x0 < 1.
17 Learning Objectives
After studying the logistic map, an undergraduate student should be able to:
1. Explain the biological meaning of the logistic map.
2. Distinguish discrete-time models from continuous-time models.
3. Iterate a difference equation numerically.
4. Find fixed points.
5. Determine the stability of a fixed point.
6. Explain the condition |f ′(x∗)| < 1.
7. Describe period-2, period-4 and higher-period cycles.
8. Explain the idea of period-doubling bifurcation.
9. Explain qualitatively what is meant by deterministic chaos.
10. Compare the logistic map with the Lotka–Volterra model.
14
```

## sci-002 · derivation
**Question:** Show where the period-2 orbit of the logistic map comes from and why it only exists for $r > 3$.

**Answer:** The 2-cycle points are fixed points of $f(f(x)) = x$. Factoring out the known fixed points
$x = 0$ and $x = 1 - \frac{1}{r}$ leaves $r^2 x^2 - r(r+1)x + (r+1) = 0$, whose roots are
$x_{a,b} = \frac{r + 1 \pm \sqrt{(r-3)(r+1)}}{2r}$. The discriminant $(r-3)(r+1)$ is negative for $r < 3$
(no real orbit), zero at $r = 3$ (both roots merge into $x = \frac{2}{3}$), and positive for $r > 3$: a
period-doubling (flip) bifurcation.

**Current sources:** science/Science_04_-_stability_analysis_of_logistic_maps#p1, science/Science_04_-_stability_analysis_of_logistic_maps#p2, science/Science_04_-_stability_analysis_of_logistic_maps#p3

### science/Science_03_-_Logistic_map#p1  (found by: bge_small)

```
The Logistic Map
An Undergraduate Introduction to Discrete Population Dynamics
Contents
1 Introduction 3
2 Basic Idea of the Logistic Map 3
3 Why the Term xn(1 − xn)? 4
3.1 Population growth . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
3.2 Competition and crowding . . . . . . . . . . . . . . . . . . . . . . . . . . 4
4 Relation to the Continuous Logistic Equation 5
5 Iteration of the Logistic Map 5
6 Behaviour for Different Values of r 6
6.1 0 < r < 1: Extinction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
6.2 1 < r < 3: Stable Equilibrium . . . . . . . . . . . . . . . . . . . . . . . . 6
6.3 r ≈ 3: Oscillations Appear . . . . . . . . . . . . . . . . . . . . . . . . . . 7
6.4 Period Doubling . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
6.5 Chaos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
7 The Graph of the Logistic Map 8
8 Cobweb Diagram 8
9 Fixed-Point Stability 9
10 Period Doubling as a Bifurcation 10
11 A Special Case: r = 4 11
12 Logistic Map and Lotka–Volterra Model 11
13 Biological Interpretation 12
14 The Main Sequence to Remember 12
15 Why the Logistic Map Is Important 13
16 Key Mathematical Results 13
1
```

### science/Science_03_-_Logistic_map#p10  (found by: baseline, fixed_all)

```
Mathematical Biology The Logistic Map
Hence
1 < r < 3.
Therefore,
1 < r < 3 (15)
is precisely the range in which the nonzero equilibrium is stable.
At
r = 3,
the equilibrium loses stability and a period-2 cycle appears.
10 Period Doubling as a Bifurcation
The transition from a stable equilibrium to a period-2 cycle is an example of a bifurca-
tion.
A bifurcation occurs when a small change in a parameter produces a qualitative change
in the behaviour of a dynamical system.
For the logistic map, the qualitative progression is approximately
stable equilibrium
↓
period 2
↓
period 4
↓
period 8
↓
period 16
↓
period-doubling cascade
10
```

### science/Science_03_-_Logistic_map#p12  (found by: fixed_all)

```
Mathematical Biology The Logistic Map
13 Biological Interpretation
The logistic map teaches an important lesson in mathematical biology.
A population is affected by two competing processes:
population growth
and
density-dependent suppression.
At low population density, growth dominates.
At high population density, competition and crowding become important.
The mathematical feedback is
xn −→ rxn −→ rxn(1 − xn).
When the growth parameter r is small, this feedback is mild.
When r becomes sufficiently large, the feedback becomes strong enough to produce
oscillations.
With further increase of r, the oscillations undergo repeated period doubling and
eventually become chaotic.
14 The Main Sequence to Remember
As r increases, the qualitative behaviour is approximately
extinction (17)
↓
stable equilibrium (18)
↓
period 2 (19)
↓
period 4 (20)
↓
period 8 (21)
↓
12
```

### science/Science_03_-_Logistic_map#p13  (found by: baseline, fixed_all)

```
Mathematical Biology The Logistic Map
period-doubling cascade (22)
↓
chaos. (23)
This progression is the central idea of the logistic map.
15 Why the Logistic Map Is Important
The logistic map demonstrates that
simple equations can produce complex behaviour. (24)
In particular, it teaches us that:
1. nonlinear feedback can create oscillations;
2. discrete-time dynamics can behave very differently from continuous-time dynamics;
3. equilibrium states can lose stability;
4. bifurcations can occur when parameters are changed;
5. repeated period doubling can lead to chaos;
6. deterministic systems can nevertheless be extremely sensitive to initial conditions.
Thus the logistic map is one of the simplest models through which the concept of
chaos can be introduced.
16 Key Mathematical Results
The logistic map is
xn+1 = rxn(1 − xn).
The fixed points satisfy
x∗ = rx∗(1 − x∗).
Hence
x∗ 1 = 0
and
x∗ 2 = 1 − 1 r.
The derivative is
13
```

### science/Science_03_-_Logistic_map#p14  (found by: baseline)

```
Mathematical Biology The Logistic Map
f ′(x) = r(1 − 2x).
At the nonzero fixed point,
f ′(x∗) = 2 − r.
The fixed point is stable when
|2 − r| < 1,
which gives
1 < r < 3.
At approximately
r = 3
the first period-doubling bifurcation occurs.
As r increases further,
2 → 4 → 8 → 16 → ···
periods appear before the onset of chaos.
At
r = 4
the system exhibits chaotic dynamics for almost all initial conditions in the interval
0 < x0 < 1.
17 Learning Objectives
After studying the logistic map, an undergraduate student should be able to:
1. Explain the biological meaning of the logistic map.
2. Distinguish discrete-time models from continuous-time models.
3. Iterate a difference equation numerically.
4. Find fixed points.
5. Determine the stability of a fixed point.
6. Explain the condition |f ′(x∗)| < 1.
7. Describe period-2, period-4 and higher-period cycles.
8. Explain the idea of period-doubling bifurcation.
9. Explain qualitatively what is meant by deterministic chaos.
10. Compare the logistic map with the Lotka–Volterra model.
14
```

### science/Science_03_-_Logistic_map#p2  (found by: bge_small)

```
Mathematical Biology The Logistic Map
17 Learning Objectives 14
18 Final Conceptual Picture 15
2
```

### science/Science_03_-_Logistic_map#p3  (found by: bge_small)

```
Mathematical Biology The Logistic Map
1 Introduction
The logistic map is one of the simplest mathematical models that demonstrates how a
very simple population rule can produce surprisingly complicated dynamics.
It provides an elementary introduction to:
• discrete population dynamics,
• nonlinear difference equations,
• fixed points,
• stability,
• periodic oscillations,
• period doubling,
• bifurcations,
• and chaos.
The logistic map is especially useful in mathematical biology because it shows that
complicated population behaviour can arise even from a very simple deterministic model.
The basic equation is
xn+1 = rxn(1 − xn) (1)
where xn represents the population at generation n, after suitable normalisation, and
r is a dimensionless growth parameter.
2 Basic Idea of the Logistic Map
Suppose that
0 ≤ xn ≤ 1
represents the population of a species at generation n.
The logistic map is
xn+1 = rxn(1 − xn). (2)
Here:
• xn = population at generation n,
• xn+1 = population in the next generation,
• r = growth parameter.
3
```

### science/Science_03_-_Logistic_map#p7  (found by: rerank)

```
Mathematical Biology The Logistic Map
For example, if
r = 2,
then
x∗ = 1 2.
Therefore,
xn −→ 1 2.
6.3 r ≈ 3: Oscillations Appear
When r becomes larger than approximately 3, the stable equilibrium loses stability.
The population no longer settles to a single value.
Instead, it begins to oscillate between two values:
x1 → x2 → x1 → x2 → ···
This is called a
period-2 cycle. (8)
6.4 Period Doubling
As r is increased further, the system undergoes another transition.
The sequence of behaviours is approximately
period 2 → period 4 → period 8 → period 16 → ··· (9)
This phenomenon is called
period doubling.
Thus a small change in a parameter can change the qualitative behaviour of the
population.
6.5 Chaos
As r is increased further, the period-doubling sequence eventually leads to chaotic be-
haviour.
The population appears irregular:
x1, x2, x3, x4, . . .
with no obvious repeating pattern.
However, the evolution is completely deterministic because every value is obtained
from
xn+1 = rxn(1 − xn).
7
```

### science/Science_03_-_Logistic_map#p9  (found by: fixed_all)

```
Mathematical Biology The Logistic Map
This generates the successive iterates
x0, x1, x2, x3, . . .
and allows us to see whether the population:
• approaches a fixed point,
• oscillates,
• approaches a periodic cycle,
• or behaves chaotically.
9 Fixed-Point Stability
The stability of a fixed point can be studied mathematically.
Let
f(x) = rx(1 − x).
A fixed point satisfies
f(x∗) = x∗.
For a one-dimensional discrete map, a fixed point is locally stable if
|f ′(x∗)| < 1. (11)
For the logistic map,
f ′(x) = r(1 − 2x).
At the nonzero equilibrium,
x∗ = 1 − 1 r,
we obtain
f ′(x∗) = r
[
1 − 2
(
1 − 1 r )] (12)
= r
[
1 − 2 + 2 r ] (13)
= 2 − r. (14)
Therefore the stability condition is
|2 − r| < 1.
This gives
−1 < 2 − r < 1.
9
```

## sci-003 · concept
**Question:** How does a scanning tunnelling microscope use quantum tunnelling to image single atoms?

**Answer:** Electrons tunnel across the vacuum gap between a sharp tip and the sample. For a nearly
constant barrier the current goes as $I \propto T \propto e^{-2\kappa d}$, where $d$ is the gap width; this
exponential sensitivity to $d$ gives atomic-scale resolution.

**Current sources:** science/Science_13_-_Quantum_Mechanics_III#p11

### science/Science_13_-_Quantum_Mechanics_III#p10  (found by: baseline, rerank)

```
Chapter 4
Quantum Tunnelling
4.1 Physical meaning
Classically, a particle with energy E cannot enter a region with V (x) >E. Quantum mechanically,
its wave function penetrates into the classically forbidden region. If the barrier has finite width,
the wave function can emerge on the other side, giving nonzero transmission. Equation (3.5)
demonstrates this for a rectangular barrier.
4.2 Penetration into a semi-infinite barrier
For a step with V = 0 for x < 0 and V = V0 for x≥ 0, with E < V0, the equation in the
forbidden region is
ψ′′−κ2ψ = 0, κ =
√︁
2m(V0 −E)
ℏ .
The growing solution is unphysical at infinity, leaving
ψ(x) =De−κx, x≥ 0.
Hence|ψ|2 =|D|2e−2κx and the penetration length is
δ = 1 κ = ℏ√︁ 2m(V0 −E).
4.3 WKB approximation
For a smooth barrier with turning points x1,x2, the leading semiclassical estimate is
T≈ exp
[︄
−2
∫︂ x2
x1
√︁
2m[V (x)−E]
ℏ dx
]︄
. (4.1)
This approximation is useful when the action in the exponent is large compared with ℏ and the
potential varies sufficiently slowly.
6
```

### science/Science_13_-_Quantum_Mechanics_III#p19  (found by: rerank)

```
Chapter 8
Tutorial Problems
A. Infinite well
1. Derive the spectrum for a well extending from−L/2 to L/2.
2. Show that the stationary-state probability density is time independent.
3. Calculate E3/E1.
4. Find the ground-state probability between 0 and L/2.
B. Barrier and tunnelling
1. Explain why both exponentials are needed inside a finite barrier.
2. Derive R and T from the probability current.
3. Explain the exponential dependence of T on barrier width.
4. State the above-barrier resonance condition.
5. Explain the role of tunnelling in alpha decay.
C. Hydrogen atom
1. Explain why the azimuthal quantum number is an integer.
2. Use Rodrigues’ formula to obtain P0,P1,P2.
3. List the allowed l,m values for n = 4.
4. Explain the substitution u =rR.
5. Show how radial-series termination gives n =nr +l + 1.
6. Find the most probable radius of the ground state.
D. Harmonic oscillator
1. Derive the dimensionless oscillator equation.
15
```

### science/Science_13_-_Quantum_Mechanics_III#p22  (found by: baseline, fixed_all)

```
Concluding Remarks
The essential skill in solving quantum-mechanical problems is to formulate the appropriate
differential equation, choose coordinates suited to the potential, impose physical boundary
conditions, and interpret the solutions. The infinite well, barrier, hydrogen atom, and oscillator
form a foundation for more advanced applications of quantum mechanics.
18
```

### science/Science_13_-_Quantum_Mechanics_III#p3  (found by: bge_small)

```
Contents
1 The Schrödinger Equation: General Method 1
1.1 Time-dependent and time-independent equations . . . . . . . . . . . . . . . . . . 1
2 Particle in a One-Dimensional Infinite Potential Box 2
2.1 Potential and boundary conditions . . . . . . . . . . . . . . . . . . . . . . . . . . 2
2.2 Energy eigenvalues and eigenfunctions . . . . . . . . . . . . . . . . . . . . . . . . 2
2.3 Properties . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
3 Scattering by a Finite Rectangular Potential Barrier 4
3.1 The model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
3.2 Solutions in the three regions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
3.3 Matching conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
3.4 Probability current and transmission . . . . . . . . . . . . . . . . . . . . . . . . . 5
3.5 Above-barrier incidence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
4 Quantum Tunnelling 6
4.1 Physical meaning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
4.2 Penetration into a semi-infinite barrier . . . . . . . . . . . . . . . . . . . . . . . . 6
4.3 WKB approximation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
4.4 Applications . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
5 The Hydrogen Atom 8
5.1 Coulomb potential and reduced mass . . . . . . . . . . . . . .  [...]
```

## sci-004 · derivation
**Question:** Why is motion under a central force always confined to a plane?

**Answer:** For a central force $\mathbf{F} = F(r)\hat{\mathbf{r}}$, $\mathbf{F}$ is parallel to $\mathbf{r}$,
so the torque $\boldsymbol{\tau} = \mathbf{r} \times \mathbf{F} = 0$ and $\frac{d\mathbf{L}}{dt} = 0$.
So $\mathbf{L} = \mathbf{r} \times \mathbf{p}$ is constant; since $\mathbf{L}$ is perpendicular to both
$\mathbf{r}$ and $\mathbf{p}$, the motion stays in the fixed plane perpendicular to $\mathbf{L}$.

**Current sources:** science/Science_05_-_Central_Force_problem#p3, science/Science_05_-_Central_Force_problem#p15

### science/Science_01_-_Classical_mechanics1#p25  (found by: baseline)

```
Forces:
mg, N
Choose +x down the plane.
a = g sinθ =⇒ a = g sin 30◦≃ 4.9 m/s2
25
```

### science/Science_05_-_Central_Force_problem#p1  (found by: baseline, bge_small, fixed_all, rerank)

```
Central force problem
Based on Thornton Marion
September 15, 2026
1 Central-Force Motion
1.1 Introduction
Central-force motion is one of the most important applications of classical mechanics. It de-
scribes the motion of a particle under a force whose direction is always along the line joining
the particle to a fixed point, called the force centre. The magnitude of the force depends only
on the distance from the force centre.
A central force can therefore be written as
F = F (r)ˆr. (1)
If the force is conservative, there exists a potential energy function U(r) such that
F = −∇U(r) = −dU dr ˆr. (2)
Thus,
F (r) = −dU dr . (3)
Important examples of central forces include the gravitational force,
F = −GMm r2 ˆr, (4)
the Coulomb force,
F = 1 4πϵ0 q1q2 r2 ˆr, (5)
and the isotropic harmonic force,
F = −krˆr. (6)
The remarkable importance of central-force problems arises from the symmetries of the force.
In particular, central forces lead to conservation of angular momentum and restrict the motion
to a plane.
1.2 The Two-Body Problem and the Reduced Mass
Consider two particles of masses m1 and m2 with position vectors
r1, r2. (7)
Suppose that the interaction between them depends only on their separation
r = |r1 − r2|. (8)
1
```

### science/Science_06_-_Lagrangian_and_Hamiltonian_mechanics#p14  (found by: bge_small, rerank)

```
Lagrangian and Hamiltonian Mechanics Undergraduate Classical Mechanics
15. Spherical Coordinates
The spherical coordinates are
x = r sin θ cos ϕ, (106)
y = r sin θ sin ϕ, (107)
z = r cos θ. (108)
The kinetic energy is
T = 1 2m [︂ ˙r2 + r2 ˙θ2 + r2 sin2 θ ˙ϕ2 ]︂ . (109)
Therefore,
L = 1 2m [︂ ˙r2 + r2 ˙θ2 + r2 sin2 θ ˙ϕ2 ]︂ − V. (110)
The generalized momenta are
pr = m ˙r, (111)
pθ = mr2 ˙θ, (112)
pϕ = mr2 sin2 θ ˙ϕ. (113)
Notice that the canonical momenta need not have the form m ˙qi.
16. Central Force Motion
For a central potential,
V = V (r). (114)
Motion can be confined to a plane. Choosing
θ = π 2 , (115)
the Lagrangian becomes
L = 1 2m (︂ ˙r2 + r2 ˙ϕ2 )︂ − V (r). (116)
Since ϕ does not appear explicitly,
dL
d ˙ϕ = 0. (117)
Therefore,
mr2 ˙ϕ = ℓ = constant. (118)
This is conservation of angular momentum.
The radial equation is
m¨r = mr ˙ϕ2 − dV dr . (119)
14
```

## sci-005 · calculation
**Question:** Two particles of masses $m$ and $2m$ interact through $U(r) = \frac{1}{2}kr^2$. What is their reduced mass and the Lagrangian of the relative motion?

**Answer:** $\mu = \frac{m_1 m_2}{m_1 + m_2} = \frac{m \cdot 2m}{3m} = \frac{2m}{3}$, and
$L_{rel} = \frac{1}{2}\mu\dot{r}^2 - \frac{1}{2}kr^2 = \frac{m}{3}\dot{r}^2 - \frac{1}{2}kr^2$.

**Current sources:** science/Science_05_-_Central_Force_problem#p2, science/Science_05_-_Central_Force_problem#p3

### science/Science_01_-_Classical_mechanics1#p10  (found by: bge_small)

```
Momentum Conservation
For two interacting particles,
F12 =−F21.
Using Newton’s Second Law,
dp1
dt = F21,
dp2
dt = F12.
Adding,
dp1
dt + dp2 dt = F21 + F12 = 0.
10
```

### science/Science_01_-_Classical_mechanics1#p11  (found by: bge_small)

```
Inertial Mass and Gravitational Mass
Newton’s equations involve a quantity called mass. Two physically distinct meanings
of mass arise.
Inertial Mass
The mass that determines the ac-
celeration of a body under the ac-
tion of a given force.
F = mia
Gravitational Mass
The mass that determines the
gravitational force between a body
and other bodies.
Fg = mgg
Experimentally, inertial and gravitational mass are found to be equivalent: This is
the principle of equivalence.
11
```

### science/Science_01_-_Classical_mechanics1#p8  (found by: bge_small)

```
Momentum and Newton’s Second Law
Momentum is defined by
p = mv.
Newton’s Second Law is most generally written as
F = dp dt
For a particle of constant mass,
dp
dt = d(mv) dt = m dv dt .
Therefore, F = ma.
8
```

### science/Science_01_-_Classical_mechanics1#p9  (found by: bge_small)

```
Newton’s Third Law
Consider two interacting particles.
1 2
F21 F12
The interaction forces satisfy
F12 =−F21.
Therefore,
|F12| =|F21|.
The forces act on **different particles**.
Action and reaction are equal in magnitude and opposite in direction.
9
```

### science/Science_06_-_Lagrangian_and_Hamiltonian_mechanics#p15  (found by: baseline)

```
Lagrangian and Hamiltonian Mechanics Undergraduate Classical Mechanics
Using
˙ϕ = ℓ mr2 , (120)
we obtain
m¨r = ℓ2
mr3 − dV dr . (121)
17. Effective Potential
The total energy is
E = 1 2m ˙r2 + 1 2mr2 ˙ϕ2 + V (r). (122)
Using
˙ϕ = ℓ mr2 , (123)
we find
E = 1 2m ˙r2 + Veff(r), (124)
where
Veff(r) = V (r) + ℓ2 2mr2 . (125)
The second term is the centrifugal contribution.
18. Kepler Problem
For gravitational attraction,
V (r) = −k r . (126)
Thus
Veff = −k r + ℓ2 2mr2 . (127)
Circular orbits satisfy
dVeff
dr = 0. (128)
Therefore,
k
r2 − ℓ2 mr3 = 0. (129)
Hence
r0 = ℓ2 mk . (130)
15
```

### science/Science_06_-_Lagrangian_and_Hamiltonian_mechanics#p33  (found by: baseline, rerank)

```
Lagrangian and Hamiltonian Mechanics Undergraduate Classical Mechanics
28.3. Problem 3: Particle on a Vertical Circle
Solved Problem
A particle of mass m moves on a frictionless circular track of radius R in a vertical plane.
Obtain its equation of motion.
Solution.
Let θ be measured from the upward vertical.
The velocity is
v = R ˙θ. (278)
Thus
T = 1 2mR2 ˙θ2. (279)
The height is
y = R cos θ, (280)
so
V = mgR cos θ. (281)
Hence
L = 1 2mR2 ˙θ2 − mgR cos θ. (282)
The Euler–Lagrange equation gives
mR2¨θ + mgR sin θ = 0. (283)
Therefore
¨θ + g R sin θ = 0. (284)
The energy is
E = 1 2mR2 ˙θ2 + mgR cos θ. (285)
33
```

### science/Science_06_-_Lagrangian_and_Hamiltonian_mechanics#p41  (found by: rerank)

```
Lagrangian and Hamiltonian Mechanics Undergraduate Classical Mechanics
30. Solved Problem 11: Particle Constrained to a Circle
Solved Problem
A particle of mass m is constrained to move according to
x2 + y2 = R2. (349)
Use a Lagrange multiplier to obtain the equations of motion.
Solution.
The Lagrangian is
L = 1 2m( ˙x2 + ˙y2) − V (x, y). (350)
Introduce
L′ = L + λ(x2 + y2 − R2). (351)
For x,
m¨x = −∂V ∂x + 2λx. (352)
For y,
m¨y = −∂V ∂y + 2λy. (353)
Together with the constraint,
x2 + y2 = R2, (354)
these equations determine x(t), y(t) and λ(t).
31. Additional Practice Problems
Problem 12: Bead on an Inclined Wire
A bead of mass m slides without friction on a straight wire inclined at angle α to the horizontal.
Construct the Lagrangian and obtain the equation of motion.
Problem 13: Two-Dimensional Isotropic Oscillator
Show that
L = 1 2m( ˙x2 + ˙y2) − 1 2mω2(x2 + y2) (355)
gives two independent harmonic oscillators.
Problem 14: Charged Particle in a Magnetic Field
Consider
L = 1 2m˙r 2 + qA · ˙r − qϕ. (356)
Show that the Euler–Lagrange equations give
41
```

## sci-006 · calculation
**Question:** Using the uncertainty principle, estimate the minimum kinetic energy of an electron confined to a region of 0.1 nm.

**Answer:** $\Delta x = 10^{-10}$ m gives $\Delta p \gtrsim \frac{\hbar}{2\Delta x} = 5.3 \times 10^{-25}$ kg m/s,
so $T \gtrsim \frac{(\Delta p)^2}{2m_e} \approx 1.5 \times 10^{-19}$ J $\approx 0.95$ eV. It's an
order-of-magnitude estimate, not an exact energy.

**Current sources:** science/Science_12_-_Quantum_Theory_II#p35

### science/Science_12_-_Quantum_Theory_II#p24  (found by: baseline, rerank)

```
Chapter 9
Applications of the uncertainty prin-
ciple
9.1 Confinement of an electron to nuclear dimensions
Take a characteristic nuclear size
∆x∼ 1 fm = 10−15 m.
Then
∆p ≳ ℏ 2∆x.
Using ℏc≃ 197.3 MeV fm,
∆pc ≳ ℏc 2∆x ≃ 98.7 MeV.
Since the electron rest energy is only mec2 = 0.511 MeV, a relativistic treatment is essential.
The relativistic total energy is
E =
√︂
p2c2 +m2ec4,
and the kinetic energy is E−mec2, approximately 98 MeV at this scale.
Key idea
This estimate shows that an electron confined to a nuclear-sized region would have a very
large relativistic energy. It rules out treating an electron as a low-energy, permanently
confined constituent of an ordinary nucleus. It does not rule out electrons in transient
nuclear processes, which require a relativistic quantum-field description.
9.2 Why an electron does not collapse into a proton
For localization on a length scale r, use the estimate
p∼ ℏ r, T∼ ℏ2 2mer2 .
The Coulomb potential is
V (r) =− e2
4πϵ0r.
18
```

### science/Science_12_-_Quantum_Theory_II#p33  (found by: bge_small, fixed_all)

```
12.5. TWO-DIMENSIONAL RECTANGULAR INFINITE WELL 27
12.5 Two-dimensional rectangular infinite well
For 0<x<Lx, 0<y <Ly, with infinite walls, separation of variables gives
ψnx,ny(x,y) = 2√︁ LxLy sin (︃nxπx Lx )︃ sin (︄ nyπy Ly )︄
and
Enx,ny = π2ℏ2 2m (︄ n2 x L2x + n2 y L2y )︄ .
For a square, different pairs (nx,ny) can have the same energy; this is degeneracy.
12.6 Central potentials: mathematical outline
For a spherically symmetric potential V (r), the time-independent equation is
− ℏ2
2m∇2ψ +V (r)ψ =Eψ.
In spherical coordinates,
∇2 = 1 r2 ∂ ∂r (︃ r2 ∂ ∂r )︃ + 1 r2 sinθ ∂ ∂θ (︃ sinθ ∂ ∂θ )︃ + 1 r2 sin2 θ ∂2 ∂ϕ2 .
With ψ =R(r)Y (θ,ϕ), the angular functions are spherical harmonics. They satisfy
ˆL2Ym l =l(l + 1)ℏ2Ym l , ˆLzYm l =mℏYm l ,
where l = 0, 1, 2,... and m = −l,...,l. The radial equation then determines the energy spectrum.
```

### science/Science_12_-_Quantum_Theory_II#p34  (found by: baseline, bge_small, fixed_all, rerank)

```
Chapter 13
Solved problems and applications
13.1 Problem 1: Electron confined to nuclear dimensions
Worked example
Problem. Estimate the momentum and energy scale of an electron confined to a region of
width 1 fm. Explain why a non-relativistic estimate is inappropriate.
Take ∆x = 10−15 m. The uncertainty relation gives
∆p ≳ ℏ 2∆x.
Thus
∆p ≳ 5.275× 10−20 kg m s−1,
and
∆pc ≳ 98.7 MeV.
Since mec2 = 0.511 MeV, the relativistic energy relation
E =
√︂
p2c2 +m2ec4
must be used. The kinetic energy is of order 98 MeV, far above the electron rest-energy scale.
This is not a low-energy electron confined in a nucleus.
13.2 Problem 2: Localization on an atomic length scale
28
```

### science/Science_12_-_Quantum_Theory_II#p36  (found by: fixed_all)

```
13.5. PROBLEM 5: MEAN ENERGY OF A SUPERPOSITION 30
Thus P = 1/2 , independently of n.
13.5 Problem 5: Mean energy of a superposition
Worked example
Problem. A particle in an infinite well is prepared in
Ψ(x, 0) = 1√ 2ψ1(x) + 1√ 2ψ2(x).
Find its mean energy.
The energy eigenvalues are
En = n2π2ℏ2 2mL2 .
The probabilities are 1/2 for each of E1,E2. Hence
⟨H⟩ = 1 2E1 + 1 2E2 = 5 2E1.
Therefore
⟨H⟩ = 5π2ℏ2
4mL2 .
An individual energy measurement gives E1 or E2, each with probability 1/2.
13.6 Problem 6: Uncertainty estimate for atomic stability
Worked example
Problem. Use an uncertainty estimate to show that an electron in a Coulomb potential
cannot lower its energy indefinitely by approaching a proton.
Let
C = e2
4πϵ0
.
For localization scale r, estimate
E(r)∼ ℏ2
2mer2 − C r.
Differentiating,
dE
dr =− ℏ2 mer3 + C r2 .
The stationary point is
r = ℏ2
meC = 4πϵ0ℏ2 mee2 =a0.
The minimum energy estimate is
Emin =−meC2 2ℏ2 ≃−13.6 eV.
```

### science/Science_12_-_Quantum_Theory_II#p37  (found by: fixed_all)

```
13.6. PROBLEM 6: UNCERTAINTY ESTIMATE FOR ATOMIC STABILITY 31
As r→ 0, the positive 1/r2 term dominates the attractive 1/r term. The energy therefore
does not collapse to minus infinity.
Mathematical caution
This last calculation is a scaling/variational estimate based on the uncertainty principle.
It reproduces the Bohr-radius and hydrogen ground-state energy scales; the exact result is
obtained by solving the three-dimensional Coulomb Schrödinger equation.
```

### science/Science_12_-_Quantum_Theory_II#p40  (found by: bge_small)

```
Chapter 15
Tutorial and practice problems
A. Wave functions and normalization
1. Normalize Ψ(x) =Ae−α|x|.
2. Normalize Ψ(x) =Axe−αx2 .
3. For Ψ(x) =Ae−αx2 , calculate⟨x⟩, ⟨︁ x2⟩︁ , and ∆x.
4. For Ψ(x) =A sin2(πx/L) on 0<x<L, determine A and the probability in 0<x<L/4.
B. Operators and eigenvalue equations
5. Show that ˆp =−iℏ d/dx is Hermitian on a suitable periodic domain.
6. Find the eigenfunctions and eigenvalues of−d2/dx2 with ψ(0) =ψ(L) = 0.
7. Prove that the expectation value of a Hermitian operator is real.
8. Show that [ˆx, ˆp] = iℏ.
9. Calculate [ˆx, ˆp2].
10. Calculate [ˆp,V (x)].
C. Uncertainty principle
11. Show that the oscillator ground state satisfies the minimum uncertainty relation.
12. An electron is localized within 10−11 m. Estimate its momentum uncertainty and kinetic-
energy scale.
13. Explain why an electron confined to nuclear dimensions requires a relativistic treatment.
14. Calculate the minimum position uncertainty corresponding to momentum uncertainty
10−25 kg m s−1.
15. Demonstrate that a Gaussian wave function minimizes the position–momentum uncertainty
product.
34
```

### science/Science_12_-_Quantum_Theory_II#p41  (found by: bge_small)

```
35
D. Schrödinger equation
16. Solve the Schrödinger equation for a particle in a one-dimensional infinite well.
17. Calculate the first three energy eigenvalues of an electron in a well of width 1 nm.
18. Derive the energy eigenvalues of a particle in a two-dimensional square well.
19. Solve the time-independent Schrödinger equation for a free particle.
20. Derive the even- and odd-parity equations for a finite square well.
E. Quantum dynamics and probability conservation
21. Prove Ehrenfest’s theorem for position and momentum.
22. Use Ehrenfest’s theorem to show that the oscillator expectation value satisfies the classical
oscillator equation.
23. Derive the continuity equation from the time-dependent Schrödinger equation.
24. Show that total probability is conserved.
25. Show that the mean energy is conserved for a time-independent Hamiltonian.
```

### science/Science_12_-_Quantum_Theory_II#p5  (found by: bge_small)

```
CONTENTS iv
5.3 Hermiticity of momentum . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
5.4 Hermiticity of the Hamiltonian . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
5.5 Consequences . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
6 Eigenvalue equations, orthogonality, and completeness 11
6.1 Eigenvalue equations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
6.2 Orthogonality theorem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
6.3 Orthonormality . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
6.4 Expansion in a complete eigenbasis . . . . . . . . . . . . . . . . . . . . . . . . . . 12
7 Expectation values and statistical interpretation 13
7.1 Expectation value . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
7.2 Position and momentum . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
7.3 Energy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
7.4 Variance and standard deviation . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
8 The uncertainty principle 15
8.1 Commutators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
8.2 Position–momentum commutator . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
8.3 Robertson uncertainty relation . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
8.4 Heisenberg positi [...]
```

## sci-007 · calculation
**Question:** For the harmonic oscillator ground state, what are $\Delta x$ and $\Delta p$, and what is their product?

**Answer:** $\langle x \rangle = \langle p \rangle = 0$ by parity, $\langle x^2 \rangle = \frac{\hbar}{2m\omega}$ and
$\langle p^2 \rangle = \frac{m\hbar\omega}{2}$, so $\Delta x = \sqrt{\frac{\hbar}{2m\omega}}$,
$\Delta p = \sqrt{\frac{m\hbar\omega}{2}}$ and $\Delta x \Delta p = \frac{\hbar}{2}$: the minimum allowed.

**Current sources:** science/Science_12_-_Quantum_Theory_II#p35

### science/Science_06_-_Lagrangian_and_Hamiltonian_mechanics#p36  (found by: baseline, rerank)

```
Lagrangian and Hamiltonian Mechanics Undergraduate Classical Mechanics
28.6. Problem 6: Hamiltonian of the Harmonic Oscillator
Solved Problem
Find the Hamiltonian of a harmonic oscillator.
Solution.
The Lagrangian is
L = 1 2m ˙x2 − 1 2mω2x2. (303)
The canonical momentum is
p = m ˙x. (304)
Thus
˙x = p m. (305)
The Hamiltonian is
H = p ˙x − L (306)
= p2
m −
(︃ p2
2m − 1 2mω2x2
)︃
. (307)
Therefore
H = p2
2m + 1 2mω2x2. (308)
Hamilton’s equations are
˙x = ∂H ∂p = p m, (309)
and
˙p = −∂H ∂x = −mω2x. (310)
Since p = m ˙x,
¨x + ω2x = 0. (311)
36
```

### science/Science_11_-_Quantum_Mechanics#p15  (found by: baseline)

```
4.6. GAUSSIAN MINIMUM-UNCERTAINTY STATE 9
4.6 Gaussian minimum-uncertainty state
Consider
ψ(x) = 1 (2πσ2)1/4 exp
[︄
−(x−x0)2
4σ2
]︄
eip0x/ℏ. (4.19)
Direct evaluation gives
⟨x⟩ =x0, ∆x =σ, (4.20)
and
⟨p⟩ =p0, ∆p = ℏ 2σ. (4.21)
Thus,
∆x ∆p = ℏ 2. (4.22)
```

### science/Science_11_-_Quantum_Mechanics#p36  (found by: baseline)

```
30 Basic Quantum Mechanics
Since⟨p⟩ = 0 and ˆp2 =−ℏ2d2/dx2, use
ψ′′ = (4a2x2 − 2a)ψ. (13.7)
It follows that
⟨p2⟩ =−ℏ2[4a2⟨x2⟩− 2a] = ℏ2a. (13.8)
Thus
∆p = ℏ√a, ∆x∆p = ℏ 2. (13.9)
The state saturates the uncertainty relation.
Worked problem
For ψ(x) =Aeikx, apply the momentum operator.
Solution.
ˆpψ =−iℏ d dx(Aeikx) = ℏkψ. (13.10)
Therefore
p = ℏk. (13.11)
On the infinite line this plane wave is not square-integrable; it is a generalized eigenstate.
Worked problem
A particle is confined to 0 <x<L, with infinite potential outside. Find the normalized
stationary states and energies.
Solution. Inside the well, V = 0, and
− ℏ2
2mϕ′′ =Eϕ =⇒ ϕ′′ +k2ϕ = 0, k2 = 2mE ℏ2 . (13.12)
The general solution is ϕ = A sinkx + B coskx. The boundary condition ϕ(0) = 0 gives
B = 0. The condition ϕ(L) = 0 requires kL =nπ, with n = 1, 2,.... Therefore
En = ℏ2k2 n 2m = n2π2ℏ2 2mL2 . (13.13)
Normalization gives A =
√︁
2/L, so
ϕn(x) =
√︃
2
L sin
(︃nπx
L
)︃
, 0<x<L. (13.14)
The stationary states are
ψn(x,t) =ϕn(x)e−iEnt/ℏ. (13.15)
```

### science/Science_12_-_Quantum_Theory_II#p25  (found by: bge_small, fixed_all)

```
9.3. LOCALIZATION AND KINETIC-ENERGY COST 19
The energy scale is therefore
E(r)∼ ℏ2
2mer2 − e2 4πϵ0r.
As r→ 0, the positive kinetic term grows as 1/r2, faster than the attractive term grows as 1/r.
Hence the energy does not decrease without bound under localization.
9.3 Localization and kinetic-energy cost
For confinement to a region of characteristic width L,
∆p ≳ ℏ 2L, T∼ (∆p)2 2m ≳ ℏ2 8mL2 .
The kinetic-energy cost increases rapidly as the localization length decreases.
9.4 Zero-point energy of the harmonic oscillator
For
H = p2
2m + 1 2mω2x2
and a state with⟨x⟩ =⟨p⟩ = 0,
⟨H⟩ = (∆p)2
2m + 1 2mω2(∆x)2.
Using ∆p≥ ℏ/(2∆x),
⟨H⟩≥ ℏ2
8m(∆x)2 + 1 2mω2(∆x)2.
Minimization with respect to ∆x gives
(∆x)2 = ℏ 2mω, Emin = 1 2ℏω.
This is the zero-point energy.
```

### science/Science_12_-_Quantum_Theory_II#p26  (found by: bge_small, fixed_all)

```
Chapter 10
Ehrenfest theorem: statement and de-
tailed proof
10.1 General time derivative of an expectation value
For an observable ˆA,
⟨A⟩ =
∫︂
Ψ∗ ˆAΨ dx.
Differentiating,
d
dt⟨A⟩ =
∫︂ ∂Ψ∗
∂t
ˆAΨ dx +
∫︂
Ψ∗∂ ˆA ∂t Ψ dx + ∫︂ Ψ∗ ˆA∂Ψ ∂t dx.
The Schrödinger equation and its complex conjugate are
∂Ψ
∂t =− i ℏ ˆHΨ, ∂Ψ∗ ∂t = i ℏ( ˆHΨ)∗.
Substitution gives
d
dt⟨A⟩ = i ℏ ∫︂ ( ˆHΨ)∗ ˆAΨ dx + ⟨︄ ∂ ˆA ∂t ⟩︄
− i ℏ ∫︂ Ψ∗ ˆA ˆHΨ dx.
By Hermiticity of ˆH, with suitable domains and boundary conditions,
∫︂
( ˆHΨ)∗ ˆAΨ dx =
∫︂
Ψ∗ ˆH ˆAΨ dx.
Therefore
d
dt⟨A⟩ = i ℏ ⟨︂ ˆH ˆA− ˆA ˆH ⟩︂ + ⟨︄ ∂ ˆA ∂t ⟩︄ .
Since i( ˆH ˆA− ˆA ˆH)/ℏ = [ ˆA, ˆH]/(iℏ),
d
dt⟨A⟩ = 1 iℏ ⟨︂ [ ˆA, ˆH] ⟩︂ + ⟨︄ ∂ ˆA ∂t ⟩︄ .
This is the general Ehrenfest theorem.
20
```

### science/Science_12_-_Quantum_Theory_II#p6  (found by: rerank)

```
CONTENTS v
11.2 Three-dimensional continuity equation . . . . . . . . . . . . . . . . . . . . . . . . 23
12 Exactly solvable differential-equation problems 25
12.1 Infinite one-dimensional potential well . . . . . . . . . . . . . . . . . . . . . . . . 25
12.2 Finite square well . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
12.3 Free particle . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
12.4 Quantum harmonic oscillator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
12.5 Two-dimensional rectangular infinite well . . . . . . . . . . . . . . . . . . . . . . 27
12.6 Central potentials: mathematical outline . . . . . . . . . . . . . . . . . . . . . . . 27
13 Solved problems and applications 28
13.1 Problem 1: Electron confined to nuclear dimensions . . . . . . . . . . . . . . . . 28
13.2 Problem 2: Localization on an atomic length scale . . . . . . . . . . . . . . . . . 28
13.3 Problem 3: Uncertainties in the oscillator ground state . . . . . . . . . . . . . . . 29
13.4 Problem 4: Probability in the left half of an infinite well . . . . . . . . . . . . . . 29
13.5 Problem 5: Mean energy of a superposition . . . . . . . . . . . . . . . . . . . . . 30
13.6 Problem 6: Uncertainty estimate for atomic stability . . . . . . . . . . . . . . . . 30
14 Further mathematical results 32
14.1 Canonical commutation relations . . . . . . . . . . . . . . . . . . . . . . . . . . . 32
14.2 Conservation of mean energy . .  [...]
```

### science/Science_13_-_Quantum_Mechanics_III#p16  (found by: bge_small, fixed_all)

```
Solving the Schrödinger Equation Undergraduate Quantum Mechanics
6.3 General expression of Hermite polynomials
The Rodrigues formula is
Hn(ξ) = (−1)neξ2 dn dξne−ξ2 . (6.5)
An equivalent finite sum is
Hn(ξ) =n!
⌊n/2⌋∑︂
k=0
(−1)k(2ξ)n−2k
k!(n− 2k)! . (6.6)
The first five are
H0 = 1, H1 = 2ξ, H2 = 4ξ2 − 2,
H3 = 8ξ3 − 12ξ, H4 = 16ξ4 − 48ξ2 + 12.
Useful recurrence relations are
Hn+1 = 2ξHn− 2nHn−1, H′ n = 2nHn−1.
Their orthogonality relation is
∫︂ ∞
−∞
e−ξ2 Hn(ξ)Hm(ξ)dξ = √π 2nn!δnm.
6.4 Normalized eigenfunctions
The normalized wave functions are
ψn(x) =
(︃mω
πℏ
)︃1/4 Hn(ξ)√
2nn! e−ξ2/2, ξ = √︃mω ℏ x. (6.7)
For example,
ψ0 =
(︃mω
πℏ
)︃1/4
e−ξ2/2,
ψ1 =
(︃mω
πℏ
)︃1/4 √
2ξe−ξ2/2,
ψ2 =
(︃mω
πℏ
)︃1/4 1√
2(2ξ2 − 1)e−ξ2/2.
6.5 Ground state and uncertainty
The ground-state energy is E0 = ℏω/2. For this state,
⟨x⟩ =⟨p⟩ = 0, (∆x)2 = ℏ 2mω, (∆p)2 = mℏω 2 .
Hence
∆x ∆p = ℏ 2.
The ground state saturates the Heisenberg uncertainty relation.
12
```

### science/Science_13_-_Quantum_Mechanics_III#p17  (found by: bge_small, fixed_all)

```
Solving the Schrödinger Equation Undergraduate Quantum Mechanics
Worked example: first excited state
For n = 1, H1(ξ) = 2ξ, so
ψ1(x) =
(︃mω
πℏ
)︃1/4 √
2ξe−ξ2/2, E1 = 3 2ℏω.
The wave function is odd and has one node at the origin.
13
```

### science/Science_13_-_Quantum_Mechanics_III#p3  (found by: bge_small, fixed_all)

```
Contents
1 The Schrödinger Equation: General Method 1
1.1 Time-dependent and time-independent equations . . . . . . . . . . . . . . . . . . 1
2 Particle in a One-Dimensional Infinite Potential Box 2
2.1 Potential and boundary conditions . . . . . . . . . . . . . . . . . . . . . . . . . . 2
2.2 Energy eigenvalues and eigenfunctions . . . . . . . . . . . . . . . . . . . . . . . . 2
2.3 Properties . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
3 Scattering by a Finite Rectangular Potential Barrier 4
3.1 The model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
3.2 Solutions in the three regions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
3.3 Matching conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
3.4 Probability current and transmission . . . . . . . . . . . . . . . . . . . . . . . . . 5
3.5 Above-barrier incidence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
4 Quantum Tunnelling 6
4.1 Physical meaning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
4.2 Penetration into a semi-infinite barrier . . . . . . . . . . . . . . . . . . . . . . . . 6
4.3 WKB approximation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
4.4 Applications . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
5 The Hydrogen Atom 8
5.1 Coulomb potential and reduced mass . . . . . . . . . . . . . .  [...]
```

### science/Science_13_-_Quantum_Mechanics_III#p4  (found by: bge_small, fixed_all)

```
Solving the Schrödinger Equation Undergraduate Quantum Mechanics
6.2 Gaussian factor and Hermite equation . . . . . . . . . . . . . . . . . . . . . . . . 11
6.3 General expression of Hermite polynomials . . . . . . . . . . . . . . . . . . . . . 12
6.4 Normalized eigenfunctions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
6.5 Ground state and uncertainty . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
7 Comparison of the Five Problems 14
8 Tutorial Problems 15
A Useful Mathematical Identities 17
A.1 Gaussian integrals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
A.2 Trigonometric integrals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
A.3 Spherical volume element . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
iii
```

## sci-008 · definition
**Question:** What assumptions does the simple kinetic theory of gases make?

**Answer:** A very large number of molecules ($N \gg 1$); the molecules' own volume is negligible
compared to the container; they move randomly in all directions ($\langle v_x \rangle = \langle v_y \rangle = \langle v_z \rangle = 0$);
collisions are perfectly elastic; no intermolecular forces except during collisions; and they obey
classical mechanics.

**Current sources:** science/Science_08_-_Kinetic_Theory#p4

### science/Science_08_-_Kinetic_Theory#p1  (found by: baseline, bge_small, fixed_all)

```
Kinetic Theory of Gases
An Undergraduate Lecture Note
From Molecular Motion to Macroscopic Thermodynamics
Pressure, temperature, internal energy, molecular speeds, mean free path,
and transport phenomena.
Undergraduate Physics
Statistical Physics / Thermal Physics
```

### science/Science_08_-_Kinetic_Theory#p2  (found by: bge_small, fixed_all)

```
Kinetic Theory of Gases Undergraduate Lecture Notes
Contents
1 Introduction 3
2 Assumptions of the Kinetic Theory 3
3 Molecular Motion in a Cubical Container 4
4 Microscopic Derivation of Pressure 4
4.1 Momentum Before Collision . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
4.2 Time Between Two Collisions with the Same Wall . . . . . . . . . . . . . . . . . 5
4.3 Force Due to One Molecule . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
5 Force Due to All Molecules 6
6 Pressure and Mean-Square Speed 7
6.1 Isotropy of Molecular Motion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
7 Pressure and Molecular Kinetic Energy 8
8 Derivation of the Ideal-Gas Equation 8
9 Root-Mean-Square Speed 9
10 Microscopic Meaning of Temperature 10
11 Maxwell Distribution of Molecular Speeds 10
11.1 Most Probable Speed . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
11.2 Mean Speed . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
12 Characteristic Molecular Speeds 12
12.1 Maxwell Distribution of Molecular Speeds . . . . . . . . . . . . . . . . . . . . . . 13
12.2 The Three Characteristic Speeds . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
12.3 Most Probable Speed . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
12.4 Mean Velocity and Mean Speed . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
12.5 Mean Speed . . . . . . . . . . . . . . . . . . . . . . . . .  [...]
```

### science/Science_08_-_Kinetic_Theory#p31  (found by: rerank)

```
Kinetic Theory of Gases Undergraduate Lecture Notes
21 Diatomic Gases
At ordinary temperatures, a diatomic molecule has approximately
3
translational and
2
rotational degrees of freedom.
Thus,
f = 5.
Therefore,
U = 5 2NkBT. (217)
For one mole,
CV = 5 2R (218)
and
CP = 7 2R . (219)
Thus,
γ = CP
CV
(220)
= 7/2 5/2 (221)
= 7 5 . (222)
Common Pitfall
At sufficiently high temperatures, vibrational degrees of freedom may become thermally
active. Consequently, the simple f = 5 picture for diatomic gases is not universally valid.
22 Adiabatic Process
An adiabatic process satisfies
dQ = 0. (223)
The first law is
dQ = dU + P dV. (224)
Therefore,
30
```

### science/Science_08_-_Kinetic_Theory#p34  (found by: rerank)

```
Kinetic Theory of Gases Undergraduate Lecture Notes
24 Transport Phenomena
Kinetic theory also provides a microscopic interpretation of transport phenomena.
The three important examples are:
1. viscosity,
2. thermal conductivity,
3. diffusion.
The common physical mechanism is molecular motion.
Key Result
Molecules transport momentum, energy, and particles as they move between collisions.
24.1 Viscosity
Suppose different layers of a gas have different velocities.
Molecules moving between layers carry momentum with them.
The macroscopic relation is
τ = η du dy . (240)
Here,
τ = shear stress, η = viscosity.
Kinetic theory gives approximately
η ∼ 1 3ρvλ . (241)
24.2 Thermal Conductivity
If the temperature varies spatially, molecules transport energy from one region to another.
Fourier’s law is
JQ = −κdT dx . (242)
Kinetic theory gives approximately
κ ∼ 1 3nc(molecule) v vλ . (243)
24.3 Diffusion
If the molecular concentration varies spatially, molecules move from regions of high concentration
toward regions of low concentration.
Fick’s law is
J = −D dn dx . (244)
33
```

### science/Science_08_-_Kinetic_Theory#p35  (found by: baseline)

```
Kinetic Theory of Gases Undergraduate Lecture Notes
Kinetic theory gives approximately
D ∼ 1 3vλ . (245)
Thus, the microscopic quantities
v, λ, n
appear repeatedly in transport theory.
25 Conceptual Map of Kinetic Theory
The main logical structure can be represented as follows.
Microscopic
molecular motion
Momentum transfer
at walls
Macroscopic
pressure
Molecular
kinetic energy
Temperature
Internal energy
The central connections are
molecular collisions −→ pressure, (246)
molecular kinetic energy −→ temperature, (247)
total molecular energy −→ internal energy. (248)
26 Summary of Fundamental Results
For an ideal gas,
34
```

## sci-009 · concept
**Question:** What was wrong with Rutherford's atomic model, and what did Bohr propose to fix it?

**Answer:** It explained large-angle alpha scattering and the nucleus, but a classical electron in orbit
is accelerating, so it should radiate, lose energy and spiral into the nucleus, and the model can't
explain discrete spectra. Bohr postulated stationary orbits that don't radiate, quantized angular
momentum, and radiation only in transitions between states, with photon energy equal to the energy
difference.

**Current sources:** science/Science_10_-_Old_quantum_theory#p16

### science/Science_10_-_Old_quantum_theory#p1  (found by: rerank)

```
Lecture Notes on
Old Quantum Theory
Blackbody Radiation, Photoelectric Effect, Compton Effect,
Rutherford’s Atomic Model, Bohr Quantization, and de Broglie Waves
A derivation-oriented lecture note for undergraduate and introductory
postgraduate physics. The emphasis is on the physical assumptions,
step-by-step calculations, and the transition from classical physics to
quantum mechanics.
Physics
October 28, 2026
```

### science/Science_10_-_Old_quantum_theory#p15  (found by: baseline, fixed_all)

```
Old Quantum Theory Lecture Notes
Part IV
Rutherford’s Nuclear Model
14 The Gold-Foil Experiment
In the alpha-particle scattering experiments associated with Geiger, Marsden, and Rutherford,
most alpha particles passed through thin metal foil with little deflection, some were deflected
appreciably, and a very small fraction scattered through large angles. Rutherford interpreted
these observations as evidence that positive charge and most atomic mass are concentrated in a
tiny nucleus.
15 Coulomb Interaction
An alpha particle has charge +2e, and a nucleus has charge +Ze. Define
κ = 1 4πε0 .
The repulsive potential energy is
V (r) = 2κZe2
r .
The standard Rutherford formula assumes a fixed nucleus, classical alpha-particle motion, and
Coulomb interaction, with nuclear forces and significant recoil neglected.
16 Derivation of Rutherford’s Scattering Formula
Let an alpha particle approach the nucleus with kinetic energy E and impact parameter b. For
a repulsive Coulomb potential V (r) = K/r, where K = 2κZe2, the orbit equation for u = 1/r is
d2u
dφ2 +u =−mK L2 ,
where L = mvb is the angular momentum. The solution is a hyperbola. Matching the incoming
and outgoing asymptotes gives the classical scattering relation
cot θ 2 = 2Eb K .
Since K = 2κZe2,
b = κZe2
E cot θ 2.
For axially symmetric scattering, particles with impact parameters between b and b + db occupy
the annular area
dσ = 2πb|db|,
while the solid angle associated with scattering between θ and θ + dθ is
dΩ = 2π sinθ dθ.
1 [...]
```

### science/Science_10_-_Old_quantum_theory#p19  (found by: bge_small)

```
Old Quantum Theory Lecture Notes
21.1 Spectral series
Series Final level nf Main spectral region
Lyman 1 Ultraviolet
Balmer 2 Visible and near ultraviolet
Paschen 3 Infrared
Brackett 4 Infrared
Pfund 5 Infrared
For the Balmer series,
1
λ =RH
(︄
1
4 − 1 n2 i
)︄
, ni = 3, 4, 5,...
For the transition 3→ 2,
1
λ =RH
(︃1
4 − 1 9 )︃ = 5RH 36 ,
so
λ = 36 5RH ≈ 656.3 nm.
This is the red Hα line.
21.2 Ionization energy
The ionization energy from level n is the energy needed to reach E = 0:
Eion(n) = 0−En.
Hence,
Eion(n) = 13.6 eV n2 .
From the ground state, the ionization energy is 13.6 eV.
22 Limitations of Bohr’s Model
The model explains the gross hydrogen spectrum but is not a complete quantum theory. Its
limitations include:
• angular-momentum quantization is imposed rather than derived from a general quantum
framework;
• definite electron trajectories do not form part of modern quantum mechanics;
• multi-electron atoms are not adequately described;
• transition probabilities and spectral intensities are not fully explained;
• the simplest model omits fine structure, spin, and detailed Zeeman and Stark effects.
18
```

### science/Science_10_-_Old_quantum_theory#p23  (found by: baseline, rerank)

```
Old Quantum Theory Lecture Notes
Bohr model
rn =n2a0, mevr =nℏ, En =−13.6 eV n2 .
1
λ =RH
(︄
1
n2 f − 1 n2 i
)︄
.
de Broglie hypothesis
λ = h p, λ = h√2meeV , 2πr =nλ.
30 Concluding Remarks
Old quantum theory marked the transition from classical physics to modern quantum mechanics.
Planck’s quantization resolved the blackbody-radiation problem. Einstein’s photon hypothesis
explained the photoelectric effect, and Compton scattering demonstrated the importance of
photon momentum. Rutherford established the nuclear model of the atom, while Bohr’s
quantization rules explained the main features of the hydrogen spectrum. De Broglie’s matter-
wave hypothesis connected particle momentum with wavelength and supplied a wave-based
interpretation of Bohr’s quantization condition.
The old theory was not universally successful: it relied on special quantization rules and could not
consistently describe general atomic systems. Nevertheless, its discoveries laid the foundations
for Schrödinger wave mechanics, Heisenberg matrix mechanics, and modern quantum physics.
The central lesson is that microscopic systems cannot always be described by the continuous
energies and definite trajectories of classical physics. Quantization and wave–particle duality are
essential features of the microscopic world.
22
```

### science/Science_10_-_Old_quantum_theory#p3  (found by: bge_small, fixed_all)

```
Old Quantum Theory Lecture Notes
III Compton Effect 12
12 Physical Picture 12
13 Derivation of the Compton Shift 12
13.1 Energy conservation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
13.2 Momentum conservation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
13.3 Relativistic energy–momentum relation . . . . . . . . . . . . . . . . . . . . . . . 13
13.4 Special angles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
IV Rutherford’s Nuclear Model 14
14 The Gold-Foil Experiment 14
15 Coulomb Interaction 14
16 Derivation of Rutherford’s Scattering Formula 14
17 Successes and Limitations 15
V Bohr Quantization and the Hydrogen Atom 15
18 Bohr’s Postulates 15
19 Derivation of the Allowed Bohr Radii 16
19.1 Coulomb force as centripetal force . . . . . . . . . . . . . . . . . . . . . . . . . . 16
19.2 Angular-momentum quantization . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
19.3 Electron speed . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
20 Derivation of the Bohr Energy Levels 17
21 Hydrogen Spectrum and the Rydberg Formula 17
21.1 Spectral series . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
21.2 Ionization energy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
22 Limitations of Bohr’s Model 18
VI de Broglie’s Matter-Wave Hypothesis 19
23 The Matter-Wave Idea 19
24 Electron Accelerated Through a Potenti [...]
```

## sci-010 · definition
**Question:** What is the difference between open, closed and isolated thermodynamic systems?

**Answer:** Open: exchanges both matter and energy with the surroundings. Closed: exchanges energy but
not matter. Isolated: exchanges neither.

**Current sources:** science/Science_09_-_Thermodynamics#p15

### osn/OSN_Lecture_10_-_Address_Space_and_Memory_API#p15  (found by: rerank)

```
Isolation
Isolation: if two entities are properly separated, one can fail
◦ without affecting the other
OS uses memory isolation to protect processes from each other...and to protect itself from the processes it runs
Microkernels take this further — isolating pieces of the OS from each other
CS3.301: OPERATING SYSTEMS AND NETWORKS (MONSOON 2026) 15
```

### osn/book/OSTEP_13_Address_Spaces#p5  (found by: rerank)

```
THE ABSTRACTION: ADDRESS SPACES 5
THE CRUX: HOW TO VIRTUALIZE MEMORY
How can the OS build this abstraction of a private, potentially large
address space for multiple running processes (all sharing memory) on
top of a single, physical memory?
When the OS does this, we say the OS is virtualizing memory, because
the running program thinks it is loaded into memory at a particular ad-
dress (say 0) and has a potentially very large address space (say 32-bits or
64-bits); the reality is quite different.
When, for example, process A in Figure 13.2 tries to perform a load
at address 0 (which we will call a virtual address), somehow the OS, in
tandem with some hardware support, will have to make sure the load
doesn’t actually go to physical address 0 but rather to physical address
320KB (where A is loaded into memory). This is the key to virtualization
of memory, which underlies every modern computer system in the world.
13.4 Goals
Thus we arrive at the job of the OS in this set of notes: to virtualize
memory. The OS will not only virtualize memory, though; it will do so
with style. To make sure the OS does so, we need some goals to guide us.
We have seen these goals before (think of the Introduction), and we’ll see
them again, but they are certainly worth repeating.
One major goal of a virtual memory (VM) system is transparency2.
The OS should implement virtual memory in a way that is invisible to
the running program. Thus, the program shouldn’t be aware of the fact
that memory is vir [...]
```

### osn/book/OSTEP_13_Address_Spaces#p6  (found by: rerank)

```
6 THE ABSTRACTION: ADDRESS SPACES
TIP: THE PRINCIPLE OF ISOLATION
Isolation is a key principle in building reliable systems. If two entities are
properly isolated from one another, this implies that one can fail with-
out affecting the other. Operating systems strive to isolate processes from
each other and in this way prevent one from harming the other. By using
memory isolation, the OS further ensures that running programs cannot
affect the operation of the underlying OS. Some modern OS’s take iso-
lation even further, by walling off pieces of the OS from other pieces of
the OS. Such microkernels [BH70, R+89, S+03] thus may provide greater
reliability than typical monolithic kernel designs.
cesses. When one process performs a load, a store, or an instruction fetch,
it should not be able to access or affect in any way the memory contents
of any other process or the OS itself (that is, anything outside its address
space). Protection thus enables us to deliver the property of isolation
among processes; each process should be running in its own isolated co-
coon, safe from the ravages of other faulty or even malicious processes.
In the next chapters, we’ll focus our exploration on the basic mecha-
nisms needed to virtualize memory, including hardware and operating
systems support. We’ll also investigate some of the more relevant poli-
cies that you’ll encounter in operating systems, including how to manage
free space and which pages to kick out of memory when you run low on
spa [...]
```

### science/Science_09_-_Thermodynamics#p10  (found by: fixed_all)

```
Thermodynamics Undergraduate Lecture Notes
Proof
If M = Fx and N = Fy, then
My = Fxy, Nx = Fyx.
Equality of mixed partial derivatives implies My = Nx. On a simply connected domain,
with suitable smoothness, this condition is also sufficient.
Worked example: Testing an exact differential
Consider
ω = (2xy + 3)dx + (x2 + 4y)dy.
Here M = 2xy + 3 and N = x2 + 4y. We calculate
My = 2x, Nx = 2x.
The condition holds. Find F by integrating M with respect to x:
F =
∫
(2xy + 3)dx = x2y + 3x + g(y).
Differentiate with respect to y:
Fy = x2 + g′(y).
Match this with N = x2 + 4y, giving g′(y) = 4y, hence g(y) = 2y2 + C. Therefore
F (x, y) = x2y + 3x + 2y2 + C
and ω = dF .
Important distinction
The equality My = Nx is a local test. Global sufficiency requires appropriate domain
conditions (for example, a simply connected domain without holes). In thermodynamics,
U, S, H, F, G are state functions and have exact differentials; heat and work are path-
dependent transfers and are often written δQ and δW , not dQ and dW .
2.10 Thermodynamic equations of state as applications of partial differentia-
tion
For a simple compressible fluid of fixed composition, pressure P , volume V , and temperature T
are linked by an equation of state
F (P, V, T ) = 0.
Only two of these variables are independent. The held-fixed variable in a partial derivative is
therefore physically important. From the total differential of F ,
FP dP + FV dV + FT dT = 0,
we obtain, for example,
((∂P
∂T
))
V
= −FT
FP
,
((∂P
∂V
))
T [...]
```

### science/Science_09_-_Thermodynamics#p2  (found by: bge_small)

```
Thermodynamics Undergraduate Lecture Notes
Contents
1 Introduction and Scope 3
2 Mathematical Preliminaries: Partial Differentiation 3
2.1 Functions of several variables . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
2.2 Geometric interpretation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2.3 The total differential . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2.4 Chain rule for several variables . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
2.5 Implicit differentiation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
2.6 Second partial derivatives and equality of mixed derivatives . . . . . . . . . . . . 6
2.7 Changing variables and the cyclic chain rule . . . . . . . . . . . . . . . . . . . . . 7
2.8 Reciprocal derivative rule . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
2.9 Exact differentials and path independence . . . . . . . . . . . . . . . . . . . . . . 8
2.10 Thermodynamic equations of state as applications of partial differentiation . . . 9
2.10.1 Ideal-gas equation of state: derivative table . . . . . . . . . . . . . . . . . 10
2.10.2 Real gases: van der Waals and virial equations . . . . . . . . . . . . . . . 10
2.10.3 Volume expansion coefficient of a gas . . . . . . . . . . . . . . . . . . . . . 11
2.10.4 Isothermal compressibility and bulk modulus . . . . . . . . . . . . . . . . 11
2.11 The F LT description: solid metallic rods . . . . . . . . . . . . .  [...]
```

### science/Science_09_-_Thermodynamics#p26  (found by: baseline)

```
Thermodynamics Undergraduate Lecture Notes
End of Lecture Notes
25
```

### science/Science_09_-_Thermodynamics#p3  (found by: bge_small, fixed_all)

```
Thermodynamics Undergraduate Lecture Notes
9 Thermodynamic Potentials and Maxwell Relations 20
9.1 Internal energy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
9.2 Helmholtz free energy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
9.3 Enthalpy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
9.4 Gibbs free energy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
10 Worked Integrated Example: Ideal-Gas Isothermal Expansion 22
11 Common Misconceptions 23
12 Exercises with Solutions 23
13 Formula Sheet 24
14 Concluding Perspective 24
2
```

### science/Science_09_-_Thermodynamics#p4  (found by: baseline, bge_small, fixed_all)

```
Thermodynamics Undergraduate Lecture Notes
1 Introduction and Scope
Thermodynamics describes macroscopic systems through quantities such as pressure, volume,
temperature, energy, and entropy. It does not normally track every molecule. Instead, it identifies
relations among measurable state variables and establishes which changes are possible.
The central laws are:
• Zeroth law: thermal equilibrium defines temperature.
• First law: energy is conserved, with heat and work as modes of energy transfer.
• Second law: not every energy-conserving process is possible; entropy constrains spontaneous
change.
• Third law: for a suitable perfect crystal, entropy approaches a constant conventionally
taken as zero as T → 0.
A key distinction is between a state function, which depends only on the equilibrium state,
and a path-dependent transfer, such as heat or work.
Key result
Thermodynamics is built from two complementary ingredients:
experimental laws + mathematics of state variables.
The mathematical foundations below will be used explicitly in deriving thermodynamic
identities.
2 Mathematical Preliminaries: Partial Differentiation
2.1 Functions of several variables
Suppose a quantity z depends on two independent variables x and y:
z = f(x, y).
Changing x while holding y fixed generally changes z; changing y while holding x fixed may also
change z.
Definition: Partial derivative
The partial derivative of f(x, y) with respect to x, with y held fixed, is
(∂f
∂x
)
y
= lim
h→0
f(x + h, y) − [...]
```

## sci-011 · comparison
**Question:** What's the difference between intensive and extensive variables? Give examples.

**Answer:** Extensive variables scale with the size of the system ($V$, $U$, $S$, $N$); intensive ones
don't ($T$, $P$, $\rho$).

**Current sources:** science/Science_09_-_Thermodynamics#p15

### osn/book/OSTEP_55_Access_Control#p9  (found by: baseline, rerank)

```
ACCESS CONTROL 9
ity system? When the call is made, either your application would provide
a capability permitting your process to open the ﬁle in question as a pa-
rameter, or the operating system would ﬁnd the capability for you. In
either case, the operating system would check that the capability does or
does not allow you to perform a read/write open on ﬁle /tmp/foo. If
it does, the OS opens it for you. If not, back comes an error to your pro-
cess, chiding it for trying to open a ﬁle it does not have a capability for.
(Remember, we’re not talking about Linux here. Linux uses ACLs, not
capabilities, to determine if an open() call should be allowed.)
There are some obvious questions here. What, precisely, is a capabil-
ity? Clearly we’re not talking about metal keys or paper tickets. Also,
how does the OS check the validity of capability? And where do capa-
bilities come from, in the ﬁrst place? Just like all other information in
a computer, capabilities are bunches of bits. They are data. Given that
there are probably lots of resources to protect, and capabilities must be
speciﬁc to a resource, capabilities are likely to be fairly long, and perhaps
fairly complex. But, ultimately, they’re just bits. Anything composed of a
bunch of bits has certain properties we must bear in mind. For example,
anyone can create any bunch of bits they want. There are no proprietary
or reserved bit patterns that processes cannot create. Also, if a process
has one copy of a particular set of b [...]
```

### osn/book/OSTEP_B2_Monitors#p3  (found by: bge_small)

```
MONITORS (DEPRECATED) 3
monitor class BoundedBuffer {
private:
int buffer[MAX];
int fill, use;
int fullEntries = 0;
cond_t empty;
cond_t full;
public:
void produce(int element) {
if (fullEntries == MAX) // line P0
wait(&empty); // line P1
buffer[fill] = element; // line P2
fill = (fill + 1) % MAX; // line P3
fullEntries++; // line P4
signal(&full); // line P5
}
int consume() {
if (fullEntries == 0) // line C0
wait(&full); // line C1
int tmp = buffer[use]; // line C2
use = (use + 1) % MAX; // line C3
fullEntries--; // line C4
signal(&empty); // line C5
return tmp; // line C6
}
}
Figure D.3: Producer/Consumer with Monitors and Hoare Semantics
Back to business. As we know from our discussion of semaphores,
just having locks is not quite enough; for example, to implement the pro-
ducer/consumer solution, we previously used semaphores to both put
threads to sleep when waiting for a condition to change (e.g., a producer
waiting for a buffer to be emptied), as well as to wake up a thread when
a particular condition has changed (e.g., a consumer signaling that it has
indeed emptied a buffer).
Monitors support such functionality through an explicit construct known
as a condition variable. Let’s take a look at the producer/consumer so-
lution, here written with monitors and condition variables.
In this monitor class, we have two routines, produce() and consume().
A producer thread would repeatedly call produce() to put data into the
bounded buffer, while a consumer() would repeatedly c [...]
```

### osn/book/OSTEP_B2_Monitors#p4  (found by: bge_small)

```
4 MONITORS (DEPRECATED)
tion variables must be used in concert with an explicit state variable; in
this case, the integer fullEntries determines whether a producer or
consumer must wait, depending on its state. Semaphores, in contrast,
have an internal numeric value which serves this same purpose. Thus,
condition variables must be paired with some kind of external state value
in order to achieve the same end.
The most important aspect of this code, however, is the use of the
two condition variables, empty and full, and the respective wait() and
signal() calls that employ them. These operations do exactly what
you might think: wait() blocks the calling thread on a given condition;
signal() wakes one waiting thread that is waiting on the condition.
However, there are some subtleties in how these calls operate; under-
standing the semantics of these calls is critically important to understand-
ing why this code works. In what researchers in operating systems call
Hoare semantics (yes, a somewhat unfortunate name), the signal()
immediately wakes one waiting thread and runs it; thus, the monitor
lock, which is implicitly held by the running thread, immediately is trans-
ferred to the woken thread which then runs until it either blocks or ex-
its the monitor. Note that there may be more than one thread waiting;
signal() only wakes one waiting thread and runs it, while the others
must wait for a subsequent signal.
A simple example will help us understand this code better. Imagine
th [...]
```

### science/Science_02_-_Prey-predator#p1  (found by: fixed_all)

```
Lotka–Volterra Equation and
Predator–Prey Models
An Undergraduate Lecture Note
Contents
1 Why Do We Need Predator–Prey Models? 3
1.1 Populations do not live independently . . . . . . . . . . . . . . . . . . . . 3
1.2 Types of biological interaction . . . . . . . . . . . . . . . . . . . . . . . . 3
1.3 What should a mathematical model contain? . . . . . . . . . . . . . . . . 3
2 The Classical Lotka–Volterra Model 4
2.1 The basic equations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2.2 Understanding the prey equation . . . . . . . . . . . . . . . . . . . . . . 4
2.3 Understanding the predator equation . . . . . . . . . . . . . . . . . . . . 5
3 Nondimensionalisation 5
3.1 Why nondimensionalise? . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
3.2 Biological meaning of the dimensionless variables . . . . . . . . . . . . . 6
4 Equilibria and Phase Plane 6
4.1 Finding the steady states . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
4.2 Nullclines . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
4.3 Direction of motion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
5 Closed Orbits of the Lotka–Volterra Model 8
5.1 Eliminating time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
5.2 Interpretation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
5.3 Why does the predator peak occur after the prey peak? . . . . . . . . . . 9
6 Stability of the Lotka–Volterra Equilibria 9
6.1 Li [...]
```

### science/Science_09_-_Thermodynamics#p12  (found by: baseline)

```
Thermodynamics Undergraduate Lecture Notes
Keeping only the second virial coefficient gives P = (RT/v)[1 + B(T )/v]. Thus
((∂P
∂v
))
T
= −RT v2 − 2RT B(T ) v3 ,
((∂P
∂T
))
v
= R v [ 1 + B(T ) v + T B′(T ) v ] .
The B′(T ) term must be retained because the virial coefficient generally depends on temperature.
Another useful quantity is the compressibility factor Z = P v/(RT ): Z = 1 for an ideal gas and
deviates from unity for a real gas. If Z = Z(P, T ), differentiating P v = ZRT at fixed pressure
gives (( ∂v
∂T
))
P
= R P [ Z + T ((∂Z ∂T )) P ] .
2.10.3 Volume expansion coefficient of a gas
The isobaric volume expansion coefficient is defined by
αV = 1 V ((∂V ∂T )) P ,
with units K−1. Along an isobar, dV/V = αV dT . For an ideal gas, V = nRT/P , so
αV = 1 T .
For a general equation P = P (V, T ), take its total differential and set dP = 0:
0 =
((∂P
∂V
))
T
dV +
((∂P
∂T
))
V
dT.
Therefore
αV = − 1 V (∂P/∂T )V (∂P/∂V )T .
This formula lets us compute expansion directly from an equation of state, including a real-gas
equation.
2.10.4 Isothermal compressibility and bulk modulus
The isothermal compressibility measures fractional volume response to pressure:
κT = − 1 V ((∂V ∂P )) T .
Its unit is Pa−1; the minus sign makes it positive for a stable material that contracts under
increased pressure. The isothermal bulk modulus is its reciprocal:
BT = 1 κT = −V ((∂P ∂V )) T .
A large bulk modulus means the material strongly resists compression. For an ideal gas,
((∂V
∂P
))
T
= −V P =⇒ κ [...]
```

### science/Science_09_-_Thermodynamics#p2  (found by: bge_small, rerank)

```
Thermodynamics Undergraduate Lecture Notes
Contents
1 Introduction and Scope 3
2 Mathematical Preliminaries: Partial Differentiation 3
2.1 Functions of several variables . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
2.2 Geometric interpretation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2.3 The total differential . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2.4 Chain rule for several variables . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
2.5 Implicit differentiation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
2.6 Second partial derivatives and equality of mixed derivatives . . . . . . . . . . . . 6
2.7 Changing variables and the cyclic chain rule . . . . . . . . . . . . . . . . . . . . . 7
2.8 Reciprocal derivative rule . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
2.9 Exact differentials and path independence . . . . . . . . . . . . . . . . . . . . . . 8
2.10 Thermodynamic equations of state as applications of partial differentiation . . . 9
2.10.1 Ideal-gas equation of state: derivative table . . . . . . . . . . . . . . . . . 10
2.10.2 Real gases: van der Waals and virial equations . . . . . . . . . . . . . . . 10
2.10.3 Volume expansion coefficient of a gas . . . . . . . . . . . . . . . . . . . . . 11
2.10.4 Isothermal compressibility and bulk modulus . . . . . . . . . . . . . . . . 11
2.11 The F LT description: solid metallic rods . . . . . . . . . . . . .  [...]
```

## sci-012 · formula
**Question:** What are the canonical commutation relation and the position-momentum uncertainty relation?

**Answer:** $[\hat{x}, \hat{p}] = i\hbar$, with $\hat{p} = -i\hbar\nabla$, and $\Delta x \, \Delta p \ge \frac{\hbar}{2}$.

**Current sources:** science/Science_11_-_Quantum_Mechanics#p43, science/Science_11_-_Quantum_Mechanics#p13, science/Science_12_-_Quantum_Theory_II#p21, science/Science_12_-_Quantum_Theory_II#p43

### science/Science_12_-_Quantum_Theory_II#p22  (found by: baseline, bge_small, fixed_all, rerank)

```
8.4. HEISENBERG POSITION–MOMENTUM RELATION 16
Since the modulus of a complex number is at least the absolute value of its imaginary part,
∆A ∆B≥ 1 2 ⃓⃓⃓ ⟨︂ [ ˆA, ˆB] ⟩︂⃓⃓⃓.
This is the Robertson uncertainty relation. The stronger Schrödinger–Robertson relation also
contains a covariance term.
8.4 Heisenberg position–momentum relation
Putting ˆA = ˆx and ˆB = ˆp,
∆x ∆p≥ 1 2|⟨iℏ⟩|.
Hence
∆x ∆p≥ ℏ 2.
8.5 Angular momentum uncertainty
The angular momentum commutator is
[ˆLx, ˆLy] = iℏˆLz.
Therefore
∆Lx ∆Ly ≥ ℏ 2|⟨Lz⟩|.
Cyclic permutations give the corresponding relations for the other pairs of components.
8.6 A Gaussian minimum-uncertainty state
Consider
Ψ(x) =A exp
(︄
− x2
4σ2
)︄
.
Normalization gives
A = (2πσ2)−1/4.
The probability density is an even Gaussian, so
⟨x⟩ = 0,
⟨︂
x2
⟩︂
=σ2, ∆x =σ.
Also⟨p⟩ = 0. Differentiating twice,
d2Ψ
dx2 =
(︄
x2
4σ4 − 1 2σ2
)︄
Ψ.
Thus ⟨︂
p2
⟩︂
=−ℏ2
∫︂
Ψ∗Ψ′′ dx = ℏ2
4σ2 ,
and
∆p = ℏ 2σ.
```

### science/Science_12_-_Quantum_Theory_II#p38  (found by: bge_small, rerank)

```
Chapter 14
Further mathematical results
14.1 Canonical commutation relations
In three dimensions,
[ˆxi, ˆpj] = iℏδij, [ˆxi, ˆxj] = 0, [ˆpi, ˆpj] = 0.
These relations encode the non-commuting structure of position and momentum.
14.2 Conservation of mean energy
For a time-independent Hamiltonian,
d
dt⟨H⟩ = 1 iℏ ⟨︂ [ ˆH, ˆH] ⟩︂ = 0.
Therefore
d
dt⟨H⟩ = 0.
14.3 Time evolution of a superposition
If
Ψ(x, 0) =
∑︂
n
cnψn(x), ˆHψn =Enψn,
then
Ψ(x,t) =
∑︂
n
cnψn(x)e−iEnt/ℏ.
Its probability density contains interference terms:
|Ψ(x,t)|2 = ∑︂
m,n
c∗ mcnψ∗ mψnei(Em−En)t/ℏ.
A single energy eigenstate has a stationary probability density; a superposition of different
energies generally does not.
32
```

### science/Science_12_-_Quantum_Theory_II#p5  (found by: fixed_all)

```
CONTENTS iv
5.3 Hermiticity of momentum . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
5.4 Hermiticity of the Hamiltonian . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
5.5 Consequences . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
6 Eigenvalue equations, orthogonality, and completeness 11
6.1 Eigenvalue equations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
6.2 Orthogonality theorem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
6.3 Orthonormality . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
6.4 Expansion in a complete eigenbasis . . . . . . . . . . . . . . . . . . . . . . . . . . 12
7 Expectation values and statistical interpretation 13
7.1 Expectation value . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
7.2 Position and momentum . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
7.3 Energy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
7.4 Variance and standard deviation . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
8 The uncertainty principle 15
8.1 Commutators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
8.2 Position–momentum commutator . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
8.3 Robertson uncertainty relation . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
8.4 Heisenberg positi [...]
```

## sci-013 · concept
**Question:** Why do we need coupled equations to model predators and prey instead of separate growth equations?

**Answer:** Populations don't live independently: prey are affected by predators and predators by the
availability of prey, so both must be described together, $\frac{dN}{dt} = f(N, P)$,
$\frac{dP}{dt} = g(N, P)$. The model should have prey grow without predators, predators decline without
prey, predators grow when prey are abundant and prey decline through predation, which leads to coupled
nonlinear ODEs (Lotka–Volterra).

**Current sources:** science/Science_02_-_Prey-predator#p3, science/Science_02_-_Prey-predator#p4

### science/Science_02_-_Prey-predator#p1  (found by: bge_small, rerank)

```
Lotka–Volterra Equation and
Predator–Prey Models
An Undergraduate Lecture Note
Contents
1 Why Do We Need Predator–Prey Models? 3
1.1 Populations do not live independently . . . . . . . . . . . . . . . . . . . . 3
1.2 Types of biological interaction . . . . . . . . . . . . . . . . . . . . . . . . 3
1.3 What should a mathematical model contain? . . . . . . . . . . . . . . . . 3
2 The Classical Lotka–Volterra Model 4
2.1 The basic equations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2.2 Understanding the prey equation . . . . . . . . . . . . . . . . . . . . . . 4
2.3 Understanding the predator equation . . . . . . . . . . . . . . . . . . . . 5
3 Nondimensionalisation 5
3.1 Why nondimensionalise? . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
3.2 Biological meaning of the dimensionless variables . . . . . . . . . . . . . 6
4 Equilibria and Phase Plane 6
4.1 Finding the steady states . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
4.2 Nullclines . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
4.3 Direction of motion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
5 Closed Orbits of the Lotka–Volterra Model 8
5.1 Eliminating time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
5.2 Interpretation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
5.3 Why does the predator peak occur after the prey peak? . . . . . . . . . . 9
6 Stability of the Lotka–Volterra Equilibria 9
6.1 Li [...]
```

### science/Science_02_-_Prey-predator#p16  (found by: bge_small)

```
Mathematical Biology Lotka–Volterra Predator–Prey Model
10.4 Phase plane
The phase plane is one of the most useful tools in mathematical biology.
Instead of plotting N(t) and P (t) separately, plot P against N.
This allows us to see:
• equilibria,
• nullclines,
• direction of motion,
• stable and unstable states,
• closed trajectories,
• limit cycles.
10.5 Why nondimensionalisation is important
A complicated model may contain many dimensional parameters.
Nondimensionalisation reduces these to combinations such as
a = k hr, b = s r, d = D K .
Dimensionless parameters tell us the strength of one biological process relative to
another.
For example,
b = s r
compares predator and prey growth rates.
10.6 Why the classical model should not be taken literally
The Lotka–Volterra equations are not necessarily quantitatively accurate descriptions of
real ecosystems.
Their value is that they provide a simple framework for asking:
• Why can predator and prey populations oscillate?
• Why does the predator peak lag behind the prey peak?
• How does changing the growth rate affect the period?
• What happens when predation saturates?
• What happens when prey have a carrying capacity?
• When does a steady population become unstable?
• When can stable oscillations emerge?
The biological mechanism is as important as the mathematical result.
16
```

### science/Science_02_-_Prey-predator#p20  (found by: baseline)

```
Mathematical Biology Lotka–Volterra Predator–Prey Model
14 The Single Most Important Picture
The basic predator–prey feedback can be remembered as
Prey increases −→ Predators increase −→ Prey decreases
↓
Predators decrease ←− Prey recovers ←− Predators consume prey
The Lotka–Volterra equations are the simplest mathematical expression of this feed-
back loop.
The subsequent development of predator–prey theory asks how this simple picture
changes when biological assumptions are made more realistic.
20
```

### science/Science_02_-_Prey-predator#p5  (found by: baseline, fixed_all, rerank)

```
Mathematical Biology Lotka–Volterra Predator–Prey Model
2.3 Understanding the predator equation
The predator equation is
dP
dt = P (cN − d). (10)
The predator’s per-capita growth rate is
cN − d.
If prey are absent, N = 0, and
dP
dt = −dP. (11)
Hence
P (t) = P (0)e−dt. (12)
Thus predators die out in the absence of prey.
If prey are sufficiently abundant,
cN > d,
then dP
dt > 0,
and the predator population increases.
The basic biological feedback can therefore be summarized as
more prey → more predators → fewer prey → fewer predators → more prey. (13)
3 Nondimensionalisation
A useful mathematical technique is nondimensionalisation.
Introduce
u(τ) = cN(t) d , (14)
v(τ) = bP (t) a , (15)
and
τ = at, α = d a. (16)
The equations become
du
dτ = u(1 − v) (17)
and
dv
dτ = αv(u − 1). (18)
5
```

### science/Science_02_-_Prey-predator#p6  (found by: fixed_all)

```
Mathematical Biology Lotka–Volterra Predator–Prey Model
3.1 Why nondimensionalise?
The original equations contain four dimensional parameters:
a, b, c, d.
Nondimensionalisation removes unnecessary units and reduces the number of inde-
pendent parameters.
The dynamics now depend essentially on the single dimensionless quantity
α = d a,
which compares the predator death rate with the prey growth rate.
3.2 Biological meaning of the dimensionless variables
The variable
u = cN d
measures prey population relative to the level needed to balance predator death.
Similarly,
v = bP a
measures predator population relative to the level at which predation balances prey
growth.
Therefore, the special values
u = 1, v = 1
have direct biological significance.
4 Equilibria and Phase Plane
4.1 Finding the steady states
A steady state satisfies
du
dτ = 0, dv dτ = 0.
From du
dτ = u(1 − v),
we obtain
u = 0 or v = 1.
From dv
dτ = αv(u − 1),
we obtain
v = 0 or u = 1.
6
```

## sci-014 · derivation
**Question:** Derive the relativistic energy–momentum relation.

**Answer:** From $E = \gamma mc^2$ and $p = \gamma mv$: $E^2 - p^2c^2 = \gamma^2 m^2 c^4\left(1 - \frac{v^2}{c^2}\right) = m^2c^4$,
since $\gamma^2 = \frac{1}{1 - v^2/c^2}$. So $E^2 = p^2c^2 + m^2c^4$.

**Current sources:** science/Science_07_-_STR-lecture#p22, science/Science_07_-_STR-lecture#p30

### science/Science_07_-_STR-lecture#p20  (found by: baseline, bge_small, fixed_all, rerank)

```
p ≈ mv. (164)
Thus the Newtonian expression is recovered.
24 Relativistic Energy
The total relativistic energy is
E = γmc2 . (165)
For a particle at rest,
v = 0, (166)
so
γ = 1. (167)
Therefore,
E0 = mc2 . (168)
This is the rest-energy relation.
25 Relativistic Kinetic Energy
The relativistic force is
F = dp dt . (169)
The infinitesimal work is
dW = F · dx. (170)
Since
v = dx dt , (171)
we obtain
dW = v · dp. (172)
For one-dimensional motion,
dK = v dp. (173)
Using
p = γmv, (174)
and integrating from v = 0 to the final velocity gives
20
```

### science/Science_07_-_STR-lecture#p21  (found by: bge_small, fixed_all)

```
K = (γ − 1)mc2. (175)
Therefore,
Important Result
K = (γ − 1)mc2 . (176)
Since
E = γmc2 (177)
and
E0 = mc2, (178)
we have
K = E − E0 . (179)
26 Classical Limit of Kinetic Energy
For
v ≪ c, (180)
we can use the expansion
(1 − x)−1/2 ≈ 1 + x 2 (181)
for x ≪ 1.
Taking
x = v2
c2 , (182)
we obtain
γ ≈ 1 + 1 2 v2 c2 . (183)
Therefore,
K = (γ − 1)mc2 (184)
≈ 1 2 v2 c2 mc2. (185)
Thus,
K ≈ 1 2mv2 . (186)
Newtonian kinetic energy is therefore the low-speed limit of relativistic kinetic energy.
21
```

### science/Science_07_-_STR-lecture#p26  (found by: baseline)

```
γ = 1√ 1 − 0.62 = 1.25. (222)
Therefore,
L = L0
γ . (223)
Hence,
L = 200 1.25 = 160 m. (224)
Therefore,
L = 160 m . (225)
31.3 Problem 3: Relativistic Velocity Addition
A spacecraft moves at
v = 0.7c. (226)
It launches a projectile forward at
u′ = 0.8c (227)
relative to the spacecraft.
The Earth observer measures
u = u′ + v 1 + u′v/c2 . (228)
Therefore,
u = 0.8c + 0.7c 1 + (0.8)(0.7). (229)
Thus,
u = 1.5c 1.56. (230)
Hence,
u ≈ 0.962c . (231)
31.4 Problem 4: Relativistic Energy
An electron travels at
v = 0.9c. (232)
Find its total energy in terms of its rest energy.
We have
26
```

### science/Science_07_-_STR-lecture#p29  (found by: baseline)

```
33 Important Formula Sheet
Define
β = v c (254)
and
γ = 1√
1 − β2
. (255)
Lorentz Transformation
x′ = γ(x − vt) , (256)
t′ = γ ( t − vx c2 ) . (257)
Inverse Lorentz Transformation
x = γ(x′ + vt′) , (258)
t = γ
(
t′ + vx′
c2
)
. (259)
Time Dilation
∆t = γ∆τ . (260)
Length Contraction
L = L0
γ . (261)
Velocity Transformation
u′ = u − v 1 − uv/c2 . (262)
Velocity Addition
u = u′ + v 1 + u′v/c2 . (263)
Relativistic Momentum
p = γmv . (264)
29
```

### science/Science_10_-_Old_quantum_theory#p14  (found by: rerank)

```
Old Quantum Theory Lecture Notes
13.3 Relativistic energy–momentum relation
For the recoil electron,
E2 e =p2 ec2 +m2 ec4.
Equivalently,
E2 e −m2 ec4 = (Ee−mec2)(Ee +mec2).
Substitute the expression for Ee:
E2 e −m2 ec4 =hc
(︃ 1
λ − 1 λ′
)︃
×
[︃
2mec2 +hc
(︃ 1
λ − 1 λ′
)︃]︃
.
Equating this with p2 ec2 and dividing by hc yields
(︃ 1
λ − 1 λ′
)︃[︃
2mec2 +hc
(︃ 1
λ − 1 λ′
)︃]︃
=hc
[︃ 1
λ2 + 1 λ′2 − 2 cosθ λλ′
]︃
.
Expanding and canceling the common 1/λ2 and 1/λ′2 terms gives
2mec2
(︃ 1
λ − 1 λ′
)︃
= 2hc λλ′ (1− cosθ).
After simplification,
mec(λ′−λ) =h(1− cosθ).
Therefore,
∆λ =λ′−λ = h mec(1− cosθ).
The electron Compton wavelength is
λC = h mec ≈ 2.426× 10−12 m,
so ∆λ =λC(1− cosθ).
13.4 Special angles
• Forward scattering, θ = 0: ∆λ = 0.
• Right-angle scattering, θ =π/2: ∆λ =λC.
• Backward scattering, θ =π: ∆λ = 2λC.
Thus the maximum shift for an initially stationary free electron is
∆λmax = 2h mec.
The derivation assumes a free electron initially at rest and neglects binding and nuclear effects.
Bound-electron motion and binding energies can modify real spectra.
13
```

### science/Science_12_-_Quantum_Theory_II#p34  (found by: rerank)

```
Chapter 13
Solved problems and applications
13.1 Problem 1: Electron confined to nuclear dimensions
Worked example
Problem. Estimate the momentum and energy scale of an electron confined to a region of
width 1 fm. Explain why a non-relativistic estimate is inappropriate.
Take ∆x = 10−15 m. The uncertainty relation gives
∆p ≳ ℏ 2∆x.
Thus
∆p ≳ 5.275× 10−20 kg m s−1,
and
∆pc ≳ 98.7 MeV.
Since mec2 = 0.511 MeV, the relativistic energy relation
E =
√︂
p2c2 +m2ec4
must be used. The kinetic energy is of order 98 MeV, far above the electron rest-energy scale.
This is not a low-energy electron confined in a nucleus.
13.2 Problem 2: Localization on an atomic length scale
28
```

## sci-015 · formula
**Question:** How are a photon's energy and momentum related?

**Answer:** A photon is massless, so $E^2 = p^2c^2 + m^2c^4$ becomes $E = pc$.

**Current sources:** science/Science_07_-_STR-lecture#p22

### science/Science_07_-_STR-lecture#p30  (found by: fixed_all)

```
Total Energy
E = γmc2 . (265)
Rest Energy
E0 = mc2 . (266)
Kinetic Energy
K = (γ − 1)mc2 . (267)
Energy-Momentum Relation
E2 = p2c2 + m2c4 . (268)
Spacetime Interval
ds2 = c2dt2 − dx2 − dy2 − dz2 . (269)
34 Suggested Six-Lecture Teaching Sequence
Lecture Topics
1 Newtonian relativity, Galilean transformation, Maxwell theory, light, ether, Michelson–Morley experiment
2 Einstein’s postulates, inertial frames, Lorentz transformation, inverse transformation
3 Relativity of simultaneity, proper time, time dilation, length contraction
4 Velocity transformation, spacetime interval, Minkowski diagrams, light cones
5 Relativistic momentum, energy, kinetic energy, mass-energy equivalence
6 Energy-momentum relation, photons, Doppler effect, aberration, applications
35 Conceptual Summary
The central logical structure of special relativity can be summarized as
Maxwell’s theory −→ constant speed of light −→ Einstein’s postulates −→ Lorentz transformation .
(270)
The Lorentz transformation then leads to
Lorentz transformation −→



relativity of simultaneity,
time dilation,
length contraction,
relativistic velocity addition,
invariant spacetime interval.
(271)
30
```

### science/Science_10_-_Old_quantum_theory#p13  (found by: baseline, bge_small, rerank)

```
Old Quantum Theory Lecture Notes
11.4 Worked example
Suppose ν = 8.0× 1014 Hz and ϕ = 2.0 eV. The photon energy is
Eγ =hν = (6.626× 10−34)(8.0× 1014) J≈ 3.31 eV.
Thus,
Kmax = 3.31− 2.0 = 1.31 eV, Vs≈ 1.31 V.
The simple equation describes the maximum kinetic energy in an idealized model; real photoe-
mission also depends on electronic structure, surface conditions, optical absorption, and electron
transport.
Part III
Compton Effect
12 Physical Picture
In Compton scattering, an incident photon collides with an electron and emerges with a different
wavelength. The electron recoils, and energy and momentum are conserved. For a free electron
initially at rest, the process is
photon +electron−→ scattered photon +recoil electron.
13 Derivation of the Compton Shift
Let the incident photon have wavelength λ and energy hc/λ. After scattering through angle
θ, its wavelength is λ′ and energy hc/λ′. The electron has rest mass me, final energy Ee, and
momentum magnitude pe.
13.1 Energy conservation
Initially the electron is at rest, with energy mec2. Conservation of energy gives
hc
λ +mec2 = hc λ′ +Ee.
Thus,
Ee =mec2 +hc
(︃ 1
λ − 1 λ′
)︃
.
13.2 Momentum conservation
The photon momentum magnitudes are h/λ and h/λ′. Vector momentum conservation gives
pe = pγ− p′ γ.
Taking the squared magnitude,
p2 e =h2
[︃ 1
λ2 + 1 λ′2 − 2 cosθ λλ′
]︃
.
12
```

### science/Science_10_-_Old_quantum_theory#p14  (found by: bge_small)

```
Old Quantum Theory Lecture Notes
13.3 Relativistic energy–momentum relation
For the recoil electron,
E2 e =p2 ec2 +m2 ec4.
Equivalently,
E2 e −m2 ec4 = (Ee−mec2)(Ee +mec2).
Substitute the expression for Ee:
E2 e −m2 ec4 =hc
(︃ 1
λ − 1 λ′
)︃
×
[︃
2mec2 +hc
(︃ 1
λ − 1 λ′
)︃]︃
.
Equating this with p2 ec2 and dividing by hc yields
(︃ 1
λ − 1 λ′
)︃[︃
2mec2 +hc
(︃ 1
λ − 1 λ′
)︃]︃
=hc
[︃ 1
λ2 + 1 λ′2 − 2 cosθ λλ′
]︃
.
Expanding and canceling the common 1/λ2 and 1/λ′2 terms gives
2mec2
(︃ 1
λ − 1 λ′
)︃
= 2hc λλ′ (1− cosθ).
After simplification,
mec(λ′−λ) =h(1− cosθ).
Therefore,
∆λ =λ′−λ = h mec(1− cosθ).
The electron Compton wavelength is
λC = h mec ≈ 2.426× 10−12 m,
so ∆λ =λC(1− cosθ).
13.4 Special angles
• Forward scattering, θ = 0: ∆λ = 0.
• Right-angle scattering, θ =π/2: ∆λ =λC.
• Backward scattering, θ =π: ∆λ = 2λC.
Thus the maximum shift for an initially stationary free electron is
∆λmax = 2h mec.
The derivation assumes a free electron initially at rest and neglects binding and nuclear effects.
Bound-electron motion and binding energies can modify real spectra.
13
```

### science/Science_10_-_Old_quantum_theory#p20  (found by: fixed_all)

```
Old Quantum Theory Lecture Notes
Modern quantum mechanics replaces classical orbits with wavefunctions and quantized states.
Part VI
de Broglie’s Matter-Wave Hypothesis
23 The Matter-Wave Idea
In 1924, Louis de Broglie proposed that material particles also have wave-like properties. The
associated wavelength is
λ = h p.
For a nonrelativistic particle, p =mv, so
λ = h mv.
For photons, E = hν and p = E/c = h/λ. De Broglie extended the momentum–wavelength
relation to material particles. For a massive relativistic particle,
E2 =p2c2 +m2c4,
while the proposed wave relations are λ =h/p and ν =E/h.
24 Electron Accelerated Through a Potential Difference
An electron initially at rest accelerated through a potential difference V gains kinetic energy eV,
neglecting losses. In the nonrelativistic limit,
eV = p2
2me
.
Thus,
p =
√︁
2meeV.
Using λ =h/p,
λ = h√2meeV .
Numerically,
λ≈ 1.227√
V
nm,
when V is in volts. This approximation is nonrelativistic.
For V = 150 V,
λ = 1.227√ 150 nm≈ 0.100 nm.
This is comparable to interatomic spacings, making crystal diffraction possible. At high acceler-
ating voltages, relativistic corrections are needed.
19
```

### science/Science_10_-_Old_quantum_theory#p22  (found by: bge_small, fixed_all)

```
Old Quantum Theory Lecture Notes
27 How the Developments Fit Together
Classical physics
Maxwell’s electrodynamics and Newtonian mechanicsPlanck
Quantized energy exchange explains blackbody radiation
Einstein and Compton
Photon energy and momentum ex-
plain photoemission and scattering
Rutherford and Bohr
Nuclear atom and quantized hydrogen energy levels
de Broglie
Matter waves connect momentum to wavelength
Modern quantum mechanics
Wavefunctions, operators, probabilities, and quantized spectra
28 Comparison of the Major Phenomena
Phenomenon Classical difficulty Quantum idea / result
Blackbody radiation Ultraviolet catastrophe Planck law: uν = 8πhν3 c3 1 ehν/(kBT ) − 1
Photoelectric effect Threshold frequency and electron en-
ergy
Kmax =hν−ϕ
Compton effect Scattered wavelength shift ∆λ = h mec(1− cosθ)
Rutherford scattering Plum-pudding model fails Nuclear charge and Rutherford cross-
section
Hydrogen spectrum Discrete lines unexplained En =−13.6 eV/n2
Electron diffraction Particle-only description fails λ =h/p
29 Important Formulae
Blackbody radiation
uν(T ) = 8πhν3 c3 1 ehν/(kBT ) − 1, uλ(T ) = 8πhc λ5 1 ehc/(λkBT ) − 1.
λmaxT = 2.898× 10−3 m K, M =σT 4.
Photoelectric effect
Kmax =hν−ϕ, eVs =Kmax, ϕ =hν0.
Compton effect
∆λ = h mec(1− cosθ).
Rutherford scattering
dσ
dΩ =
(︄
κZe2
4E
)︄2
1
sin4(θ/2).
21
```

### science/Science_11_-_Quantum_Mechanics#p9  (found by: baseline, bge_small, rerank)

```
Chapter 2
ThedeBroglieHypothesisandMatter
Waves
2.1 Historical motivation
Einstein’s explanation of the photoelectric effect established that electromagnetic radiation
transfers energy in quanta. A photon of frequency ν has energy
E =hν = ℏω, (2.1)
where ω = 2πν and ℏ =h/(2π). Since a photon has momentum p =E/c and λ =c/ν,
p = h λ. (2.2)
Louis de Broglie proposed that material particles should also possess wave-like properties.
2.2 Statement of the de Broglie hypothesis
Every material particle with momentum p is associated with a wavelength
λ = h p. (2.3)
For a non-relativistic particle, p =mv, so
λ = h mv. (2.4)
The associated frequency is connected with energy by
E = ℏω. (2.5)
For a free non-relativistic particle, E =p2/(2m), and hence
ω = p2
2mℏ. (2.6)
3
```

## sci-016 · formula
**Question:** What are the equations of motion for a projectile with air resistance proportional to its velocity?

**Answer:** With $\mathbf{F}_r = -km\mathbf{v}$: $m\ddot{x} = -km\dot{x}$ and $m\ddot{y} = -km\dot{y} - mg$, i.e.
$\ddot{x} + k\dot{x} = 0$ and $\ddot{y} + k\dot{y} = -g$, with $\dot{x}(0) = v_0\cos\theta$,
$\dot{y}(0) = v_0\sin\theta$. Air resistance reduces both the flight time and the range.

**Current sources:** science/Science_01_-_Classical_mechanics1#p68, science/Science_01_-_Classical_mechanics1#p70, science/Science_01_-_Classical_mechanics1#p79, science/Science_01_-_Classical_mechanics1#p84

### science/Science_01_-_Classical_mechanics1#p54  (found by: baseline, bge_small, fixed_all, rerank)

```
Example 2.6 — Projectile Motion
v0
θ
x
y
mg
Problem
A projectile is launched with
speed v0 at angle θ.
Neglect air resistance.
Initial conditions:
x(0) = 0, y(0) = 0,
˙x(0) = v0 cosθ,
˙y(0) = v0 sinθ.
54
```

### science/Science_01_-_Classical_mechanics1#p55  (found by: bge_small, fixed_all)

```
Example 2.6 — Equations of Motion
The only force is gravity:
F =−mg ˆy.
Newton’s equation gives
m¨x = 0,
m¨y =−mg.
Therefore,
¨x = 0, ¨y =−g.
55
```

### science/Science_01_-_Classical_mechanics1#p56  (found by: bge_small, fixed_all)

```
Using the initial conditions,
˙x(0) = v0 cosθ,
˙y(0) = v0 sinθ,
we obtain
˙x = v0 cosθ
and
˙y = v0 sinθ− gt.
Integrating,
x = v0t cosθ
and y = v0t sinθ− 1 2gt2.
56
```

### science/Science_01_-_Classical_mechanics1#p57  (found by: bge_small, fixed_all)

```
Example 2.6 — Velocity and Speed
The velocity components are
vx = v0 cosθ
and
vy = v0 sinθ− gt.
Hence,
v = v0 cosθ ˆx + (v0 sinθ− gt) ˆy.
The speed is
v =
√
v 2x + v 2y .
57
```

### science/Science_01_-_Classical_mechanics1#p76  (found by: rerank)

```
Example 2.7 — Perturbation Method
The perturbation method is appropriate when the air-resistance constant k is
sufficiently small.
When
k = 0,
there is no air resistance and the problem reduces to ordinary projectile motion.
The expansion parameter is therefore
k .
76
```

## sci-017 · formula
**Question:** For a particle hitting a finite rectangular barrier with energy below the barrier height, what does the wavefunction look like in each region?

**Answer:** Left ($x < 0$): $\psi_I = Ae^{ikx} + Be^{-ikx}$ (incident + reflected), $k = \frac{\sqrt{2mE}}{\hbar}$.
Inside ($0 \le x \le a$): $\psi_{II} = Ce^{\kappa x} + De^{-\kappa x}$, $\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}$.
Right ($x > a$): $\psi_{III} = Fe^{ikx}$ (transmitted). Matching $\psi$ and $\psi'$ at $x = 0$ and $x = a$
gives four equations for the amplitude ratios.

**Current sources:** science/Science_13_-_Quantum_Mechanics_III#p8

### science/Science_13_-_Quantum_Mechanics_III#p10  (found by: baseline, bge_small, fixed_all, rerank)

```
Chapter 4
Quantum Tunnelling
4.1 Physical meaning
Classically, a particle with energy E cannot enter a region with V (x) >E. Quantum mechanically,
its wave function penetrates into the classically forbidden region. If the barrier has finite width,
the wave function can emerge on the other side, giving nonzero transmission. Equation (3.5)
demonstrates this for a rectangular barrier.
4.2 Penetration into a semi-infinite barrier
For a step with V = 0 for x < 0 and V = V0 for x≥ 0, with E < V0, the equation in the
forbidden region is
ψ′′−κ2ψ = 0, κ =
√︁
2m(V0 −E)
ℏ .
The growing solution is unphysical at infinity, leaving
ψ(x) =De−κx, x≥ 0.
Hence|ψ|2 =|D|2e−2κx and the penetration length is
δ = 1 κ = ℏ√︁ 2m(V0 −E).
4.3 WKB approximation
For a smooth barrier with turning points x1,x2, the leading semiclassical estimate is
T≈ exp
[︄
−2
∫︂ x2
x1
√︁
2m[V (x)−E]
ℏ dx
]︄
. (4.1)
This approximation is useful when the action in the exponent is large compared with ℏ and the
potential varies sufficiently slowly.
6
```

### science/Science_13_-_Quantum_Mechanics_III#p2  (found by: baseline)

```
Preface
These notes develop the solution of the Schrödinger equation for five standard models: a particle
in an infinite one-dimensional box, scattering by a finite rectangular barrier, quantum tunnelling,
the hydrogen atom, and the quantum harmonic oscillator. The emphasis is on the differential
equation method: formulate the equation in suitable coordinates, solve it in each region, impose
physical boundary conditions, and normalize bound states. Legendre, associated Legendre,
Laguerre, and Hermite functions are introduced as they arise.
i
```

### science/Science_13_-_Quantum_Mechanics_III#p3  (found by: baseline, bge_small, rerank)

```
Contents
1 The Schrödinger Equation: General Method 1
1.1 Time-dependent and time-independent equations . . . . . . . . . . . . . . . . . . 1
2 Particle in a One-Dimensional Infinite Potential Box 2
2.1 Potential and boundary conditions . . . . . . . . . . . . . . . . . . . . . . . . . . 2
2.2 Energy eigenvalues and eigenfunctions . . . . . . . . . . . . . . . . . . . . . . . . 2
2.3 Properties . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
3 Scattering by a Finite Rectangular Potential Barrier 4
3.1 The model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
3.2 Solutions in the three regions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
3.3 Matching conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
3.4 Probability current and transmission . . . . . . . . . . . . . . . . . . . . . . . . . 5
3.5 Above-barrier incidence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
4 Quantum Tunnelling 6
4.1 Physical meaning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
4.2 Penetration into a semi-infinite barrier . . . . . . . . . . . . . . . . . . . . . . . . 6
4.3 WKB approximation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
4.4 Applications . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
5 The Hydrogen Atom 8
5.1 Coulomb potential and reduced mass . . . . . . . . . . . . . .  [...]
```

### science/Science_13_-_Quantum_Mechanics_III#p9  (found by: bge_small, fixed_all)

```
Solving the Schrödinger Equation Undergraduate Quantum Mechanics
3.4 Probability current and transmission
The one-dimensional probability current is
j = ℏ 2mi (︁ ψ∗ψ′−ψψ′∗)︁ .
Thus, for equal wave numbers on the two sides,
R = |B|2
|A|2 , T = |F|2 |A|2 , R +T = 1.
For E <V0, solving the matching equations gives
T =
[︄
1 + V 2 0 sinh2(κa) 4E(V0 −E) ]︄−1 . (3.5)
For κa≫ 1,
T≃ 16E(V0 −E) V 2 0 e−2κa. (3.6)
3.5 Above-barrier incidence
For E >V0, define q =
√︁
2m(E−V0)/ℏ. Region II is oscillatory: ψII = Ceiqx + De−iqx. The
transmission coefficient is
T =
[︄
1 + V 2 0 sin2(qa) 4E(E−V0) ]︄−1 .
At qa =nπ for positive integer n, T = 1: resonant transmission.
5
```

## sci-018 · derivation
**Question:** Show that the rms speed of gas molecules is $\sqrt{3k_BT/m}$.

**Answer:** The average kinetic energy is $\bar{K} = \frac{1}{2}m\overline{v^2} = \frac{1}{2}mv_{rms}^2$, and for an
ideal gas $\bar{K} = \frac{3}{2}k_BT$. So $v_{rms}^2 = \frac{3k_BT}{m}$ and $v_{rms} = \sqrt{\frac{3k_BT}{m}}$.

**Current sources:** science/Science_08_-_Kinetic_Theory#p23, science/Science_08_-_Kinetic_Theory#p10, science/Science_08_-_Kinetic_Theory#p19, science/Science_08_-_Kinetic_Theory#p20

### science/Science_08_-_Kinetic_Theory#p18  (found by: baseline)

```
Kinetic Theory of Gases Undergraduate Lecture Notes
Using the standard integral
∫ ∞
0
ue−u du = 1, (109)
we obtain
I = 1 2a2 . (110)
Since
a = m 2kBT ,
we have
a2 = m2
4k2 BT 2 . (111)
Therefore,
1
2a2 = 2k2 BT 2 m2 . (112)
Substituting into the expression for v,
v = 4π
( m
2πkBT
)3/2 2k2 BT 2
m2 . (113)
Simplifying the powers of m, kB, and T ,
v =
√
8kBT
πm . (114)
Thus,
Key Result
v =
√
8kBT
πm . (115)
12.6 Root-Mean-Square Speed
The RMS speed is
vrms =
√
v2. (116)
The mean-square speed is
v2 =
∫ ∞
0
v2f(v) dv. (117)
Substituting the Maxwell distribution,
v2 = 4π
( m
2πkBT
)3/2 ∫ ∞
0
v4e−mv2/(2kBT ) dv. (118)
17
```

### science/Science_08_-_Kinetic_Theory#p21  (found by: bge_small, fixed_all)

```
Kinetic Theory of Gases Undergraduate Lecture Notes
The numerical coefficients are
√
2 ≈ 1.414, (136)
√
8
π ≈ 1.596, (137) √
3 ≈ 1.732. (138)
Therefore,
1.414 < 1.596 < 1.732. (139)
Hence,
Key Result
vmp < v < vrms . (140)
12.10 Exact Ratios
The exact ratios between the three speeds are particularly useful.
12.10.1 Mean Speed to Most Probable Speed
We have
v
vmp
=
√
8kBT/(πm)√
2kBT/m
(141)
=
√
8kBT
πm
m
2kBT (142)
=
√
4
π . (143)
Therefore,
v
vmp
= 2√π ≈ 1.128 . (144)
Thus,
v ≈ 1.128 vmp . (145)
12.10.2 RMS Speed to Most Probable Speed
Similarly,
vrms
vmp
=
√
3kBT/m
2kBT/m (146)
=
√
3
2. (147)
20
```

### science/Science_08_-_Kinetic_Theory#p22  (found by: bge_small, fixed_all)

```
Kinetic Theory of Gases Undergraduate Lecture Notes
Therefore,
vrms
vmp
=
√
3
2 ≈ 1.225 . (148)
Thus,
vrms ≈ 1.225 vmp . (149)
12.10.3 RMS Speed to Mean Speed
Finally,
vrms
v =
√
3kBT/m
8kBT/(πm) (150)
=
√
3π
8 . (151)
Therefore,
vrms
v =
√
3π
8 ≈ 1.085 . (152)
Thus,
vrms ≈ 1.085 v . (153)
12.11 Complete Relation Between the Three Speeds
Collecting the results,
vmp =
√
2kBT
m , (154)
v =
√
8kBT
πm , (155)
vrms =
√
3kBT
m . (156)
Therefore,
Key Result
vmp : v : vrms =
√
2 :
√
8
π :
√
3 . (157)
Dividing by vmp,
vmp : v : vrms = 1 : 2√π :
√
3
2 . (158)
Numerically,
vmp : v : vrms ≈ 1 : 1.128 : 1.225 . (159)
21
```

### science/Science_08_-_Kinetic_Theory#p24  (found by: baseline, rerank)

```
Kinetic Theory of Gases Undergraduate Lecture Notes
Important Physical Interpretation
The RMS speed is particularly important in kinetic theory because molecular kinetic
energy is proportional to v2. This is why vrms, rather than the ordinary mean speed,
appears naturally in the relation between temperature and molecular kinetic energy.
12.14 Molar-Mass Form
Using
m = M NA (168)
and
kB = R NA , (169)
we obtain
kB
m = R M . (170)
Therefore, the three characteristic speeds can also be written in terms of molar mass M:
vmp =
√
2RT
M , (171)
v =
√
8RT
πM , (172)
vrms =
√
3RT
M . (173)
Thus, for a fixed temperature,
v ∝ 1√
M
. (174)
Therefore, lighter molecules have larger characteristic speeds at the same temperature.
12.15 Summary Table
The final ordering is
Key Result
vmp < v < vrms (175)
with
vmp : v : vrms ≈ 1 : 1.128 : 1.225 . (176)
23
```

### science/Science_08_-_Kinetic_Theory#p26  (found by: rerank)

```
Kinetic Theory of Gases Undergraduate Lecture Notes
13 Worked Numerical Example
Example: Nitrogen Molecules at Room Temperature
Consider nitrogen gas at
T = 300 K.
The molar mass is approximately
M = 28 × 10−3 kg mol−1.
Calculate the RMS speed.
Solution
We use
vrms =
√
3RT
M .
Substituting,
vrms =
√
3(8.314)(300)
0.028 . (181)
First,
3(8.314)(300) = 7482.6.
Therefore,
7482.6
0.028 ≈ 267236.
Hence,
vrms ≈
√
267236.
Thus,
vrms ≈ 517 m s−1 . (182)
14 Mean Free Path
Molecules do not travel indefinitely without collisions.
The average distance travelled between two successive collisions is called the mean free
path and is denoted by λ.
For hard-sphere molecules of diameter d,
λ = 1√ 2πd2n . (183)
Here,
25
```
