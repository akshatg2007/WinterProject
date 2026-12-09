# PnS Lecture 23

[page 1]
## Bayesian Inference with posterior distribution

- In Bayesian Inference we aim to extract information about unknown quantity $\theta^*$ based on observing a collection $X = (x_1, x_2, \ldots x_n)$ using Bayes rule.
- We model uncertainty about $\theta^*$ using a random variable $\Theta$.
- The nature of $\Theta$ changes as we collect more data, reducing the uncertainty in $\theta^*$
- Bayes rule: $\{\text{posterior on } \Theta\} \propto \{\text{liklihood of } X\} \times \{\text{prior on } \theta\}$
- $\Theta$ and $X$ each could be continuous or discrete variables, and vice versa case are analogously obtained.

31 / 53

[page 2]
## Bayes rule revisited .... revisited

$$f_{\Theta|X}(\theta|x) = \frac{f_{X|\Theta}(x|\theta) f_\Theta(\theta)}{f_X(x)} \quad (X, \Theta \text{ continuous})$$

$$p_{\Theta|X}(\theta|x) = \frac{p_{X|\Theta}(x|\theta) p_\Theta(\theta)}{p_X(x)} \quad (X, \Theta \text{ discrete})$$

$$p_{\Theta|X}(\theta|x) = \frac{f_{X|\Theta}(x|\theta) p_\Theta(\theta)}{f_X(x)} \quad (X \text{ cont}, \Theta \text{ discrete})$$

$$f_{\Theta|X}(\theta|x) = \frac{p_{X|\Theta}(x|\theta) f_\Theta(\theta)}{p_X(x)} \quad \Theta \text{ cont}, X \text{ discrete})$$

32 / 53

[page 3]
## Example 1: Beta prior & Posterior, Binomial likelihood

- Suppose I toss a biased coin with $\theta^*$ as the true probability of head which you want to estimate based on data $\mathcal{D}_n$ from $n$ tosses.
- Let $X$ denote the number of heads in $\mathcal{D}_n$.
- Suppose we assume a $Beta(\alpha, \beta)$ prior on $\theta^*$,
- Then show that the posterior distribution $f_{\Theta|X}(\theta|k)$ has Beta distribution with parameters $\alpha' = \alpha + k$ and $\beta' = n - k + \beta$.

33 / 53

[page 4]
## Beta distribution

- This is a continuous probability distribution on support $(0, 1)$ with two parameter $(\alpha, \beta)$.
- $\Theta \sim \text{Beta}(\alpha, \beta)$ implies

$$f_\Theta(\theta) = \frac{1}{B(\alpha, \beta)}\theta^{\alpha - 1}(1 - \theta)^{\beta - 1}, \quad 0 < \theta < 1.$$

- Here $B(\alpha, \beta) = \frac{\Gamma(\alpha)\Gamma(\beta)}{\Gamma(\alpha + \beta)}$
- $\Gamma(\alpha) = \int_0^\infty e^{-t} t^{\alpha - 1} dt$. Note $\Gamma(n) = (n - 1)!$
- https://en.wikipedia.org/wiki/Beta_distribution

34 / 53

[page 5]
[Figure: plot of Beta PDFs on $[0, 1]$, y-axis "PDF" from 0 to 2.5. Legend: $\alpha = \beta = 0.5$ (red, U-shaped), $\alpha = 5, \beta = 1$ (blue, rising steeply toward 1), $\alpha = 1, \beta = 3$ (green, decreasing from the left), $\alpha = 2, \beta = 2$ (purple, symmetric hump peaking at 1.5 at 0.5), $\alpha = 2, \beta = 5$ (orange, peaking near 2.45 at about 0.2).]

35 / 53

[page 6]
## Example 1: Beta prior & Posterior, Binomial likelihood

- First note that the mean and variance for $Beta(\alpha, \beta)$ is given by $\frac{\alpha}{\alpha + \beta}$ and $\frac{\alpha\beta}{(\alpha + \beta)^2(\alpha + \beta + 1)}$.
- Also verify that when $\alpha = \beta = 1$, it corresponds top a uniform distribution.
- Now note that if we start with a uniform prior (or $Beta(1, 1)$), then the mean of the posterior distribution is given by $\frac{k+1}{n+2}$ and $\frac{(k+1)(n+1)}{(k+n+2)^2(k+n+2)}$.
- What happens as $n \to \infty$? The mean goes to $\theta^*$ almost surely using SLLN and the variance goes to zero.
- The posterior distribution therefore becomes a dirac-delta at $\theta^*$.

36 / 53

[page 7]
## Problem Setup: Beta Prior & Binomial Likelihood

- We observe $n$ coin tosses with $k$ heads. The goal is to find the posterior distribution of $\Theta$, the probability of heads.
- Prior belief: $\Theta \sim \text{Beta}(\alpha, \beta)$,

$$f_\Theta(\theta) = \frac{1}{B(\alpha, \beta)}\theta^{\alpha - 1}(1 - \theta)^{\beta - 1}, \quad 0 < \theta < 1.$$

- Likelihood of observing $k$ heads given $\Theta = \theta$:

$$f_{X|\Theta}(k|\theta) = \binom{n}{k}\theta^k(1 - \theta)^{n-k}.$$

- Bayes' Theorem:

$$f_{\Theta|X}(\theta|k) = \frac{f_{X|\Theta}(k|\theta) f_\Theta(\theta)}{f_X(k)}.$$

37 / 53

[page 8]
## Substituting Likelihood and Prior

- Substitute the likelihood and prior into Bayes' formula:

$$f_{\Theta|X}(\theta|k) = \frac{\binom{n}{k}\theta^k(1 - \theta)^{n-k} \cdot \frac{1}{B(\alpha, \beta)}\theta^{\alpha - 1}(1 - \theta)^{\beta - 1}}{f_X(k)}.$$

- Combine terms in the numerator:

$$f_{\Theta|X}(\theta|k) = \frac{\binom{n}{k}}{B(\alpha, \beta)} \cdot \frac{\theta^{k + \alpha - 1}(1 - \theta)^{n - k + \beta - 1}}{f_X(k)}.$$

- Marginal likelihood ($f_X(k)$) ensures the posterior integrates to 1:

$$f_X(k) = \int_0^1 \binom{n}{k} \cdot \frac{1}{B(\alpha, \beta)} \cdot \theta^{k + \alpha - 1}(1 - \theta)^{n - k + \beta - 1} d\theta.$$

38 / 53

[page 9]
## Simplifying the Marginal Likelihood

- Factor out constants from the integral:

$$f_X(k) = \binom{n}{k} \cdot \frac{1}{B(\alpha, \beta)} \int_0^1 \theta^{k + \alpha - 1}(1 - \theta)^{n - k + \beta - 1} d\theta.$$

- Recognize the integral as the Beta function:

$$\int_0^1 \theta^{k + \alpha - 1}(1 - \theta)^{n - k + \beta - 1} d\theta = B(k + \alpha, n - k + \beta).$$

- Substitute back:

$$f_X(k) = \binom{n}{k} \cdot \frac{B(k + \alpha, n - k + \beta)}{B(\alpha, \beta)}.$$

39 / 53

[page 10]
## Deriving the Posterior

- Substitute the marginal likelihood $f_X(k)$ into the posterior formula:

$$f_{\Theta|X}(\theta|k) = \frac{\frac{\binom{n}{k}}{B(\alpha, \beta)} \cdot \theta^{k + \alpha - 1}(1 - \theta)^{n - k + \beta - 1}}{\binom{n}{k} \cdot \frac{B(k + \alpha, n - k + \beta)}{B(\alpha, \beta)}}.$$

- Cancel $\binom{n}{k}$ and $\frac{1}{B(\alpha, \beta)}$:

$$f_{\Theta|X}(\theta|k) = \frac{\theta^{k + \alpha - 1}(1 - \theta)^{n - k + \beta - 1}}{B(k + \alpha, n - k + \beta)}.$$

- Recognize this as the Beta distribution:

$$f_{\Theta|X}(\theta|k) \sim \text{Beta}(k + \alpha, n - k + \beta).$$

https://mathlets.org/mathlets/beta-distribution/

40 / 53

[page 11]
## Example 2: Gaussain Pior, Likelihood & Posterior

- Suppose we observe realisation $x = (x_1, \ldots, x_n)$ of $X = (X_1, \ldots, X_n)$ where $X_i$ are i.i.d with true mean $\theta^*$ and true variance $\sigma^2$. Suppose we know $\sigma^2$ but not $\theta^*$ and also know that $X_i$ is Gaussian. How do we infer $\theta^*$?
- Lets model $\theta*$ by a Gaussian random variable $\Theta \sim \mathcal{N}(\mu_0, \sigma^2)$.
- Since $X_i$ are i.i.d, the likelihood are given by

$$f_{X|\Theta}(x|\theta) = \prod_{i=1}^{n} f_{X_i|\Theta}(x_i|\theta)$$

- Now show that $f_{\Theta|X}(\theta|x)$ is Gaussian with mean $\frac{\sum_{i=1}^{n} x_i. + \mu_0}{n}$ and variance $\frac{\sigma^2}{n+1}$.
- What happens as $n \to \infty$?

41 / 53

[page 12]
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

[page 13]
## The Posterior Distribution

- After lots of simplification (HW) the posterior simplifies to:

$$f_{\Theta|X}(\theta|x) \propto \exp\left(-\frac{(n+1)}{2\sigma^2}\left(\theta - \frac{\sum_{i=1}^{n} x_i + \mu_0}{n+1}\right)^2\right).$$

- This is a Gaussian distribution:

$$\Theta|X = x \sim \mathcal{N}\left(\frac{\sum_{i=1}^{n} x_i + \mu_0}{n+1}, \frac{\sigma^2}{n+1}\right).$$

43 / 53

[page 14]
## Behavior as $n \to \infty$

- As $n \to \infty$:
  - Posterior mean: $\frac{\sum_{i=1}^{n} x_i + \mu_0}{n+1} \to \frac{1}{n}\sum_{i=1}^{n} x_i$, the sample mean.
  - Posterior variance: $\frac{\sigma^2}{n+1} \to 0$.
- Interpretation:
  - With more data ($n \to \infty$), the posterior concentrates around the sample mean.
  - The influence of prior $\mu_0$ becomes negligible as $n$ increases.

44 / 53

[page 15]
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

[page 16]
## Substituting Likelihood and Prior

- Substitute the likelihood and prior into Bayes' formula:

$$f_{\Lambda|X}(\lambda|x) = \frac{\frac{\lambda^x e^{-\lambda}}{x!} \cdot \frac{\beta^\alpha}{\Gamma(\alpha)}\lambda^{\alpha - 1}e^{-\beta\lambda}}{f_X(x)}.$$

- Combine terms in the numerator:

$$f_{\Lambda|X}(\lambda|x) = \frac{\beta^\alpha}{\Gamma(\alpha)x!}\lambda^{x + \alpha - 1}e^{-(\lambda + \beta\lambda)}.$$

- Marginal likelihood ($f_X(x)$) ensures the posterior integrates to 1:

$$f_X(x) = \int_0^\infty \frac{\beta^\alpha}{\Gamma(\alpha)x!}\lambda^{x + \alpha - 1}e^{-(1 + \beta)\lambda} d\lambda.$$

46 / 53

[page 17]
## Simplifying the Marginal Likelihood

- Factor out constants from the integral:

$$f_X(x) = \frac{\beta^\alpha}{\Gamma(\alpha)x!}\int_0^\infty \lambda^{x + \alpha - 1}e^{-(1 + \beta)\lambda} d\lambda.$$

- Recognize the integral as the Gamma function:

$$\int_0^\infty \lambda^{x + \alpha - 1}e^{-(1 + \beta)\lambda} d\lambda = \frac{\Gamma(x + \alpha)}{(1 + \beta)^{x + \alpha}}.$$

- Substitute back:

$$f_X(x) = \frac{\beta^\alpha \Gamma(x + \alpha)}{\Gamma(\alpha)x!(1 + \beta)^{x + \alpha}}.$$

47 / 53

[page 18]
## Deriving the Posterior

- Substitute the marginal likelihood $f_X(x)$ into the posterior formula:

$$f_{\Lambda|X}(\lambda|x) = \frac{\frac{\beta^\alpha}{\Gamma(\alpha)x!}\lambda^{x + \alpha - 1}e^{-(1 + \beta)\lambda}}{\frac{\beta^\alpha\Gamma(x + \alpha)}{\Gamma(\alpha)x!(1 + \beta)^{x + \alpha}}}.$$

- Cancel constants:

$$f_{\Lambda|X}(\lambda|x) = \frac{(1 + \beta)^{x + \alpha}}{\Gamma(x + \alpha)}\lambda^{x + \alpha - 1}e^{-(1 + \beta)\lambda}.$$

- Recognize this as the Gamma distribution:

$$f_{\Lambda|X}(\lambda|x) \sim \text{Gamma}(\alpha' = x + \alpha, \beta' = 1 + \beta).$$

48 / 53

[page 19]
## Summary: Gamma Prior & Poisson Likelihood

- \*\*Prior:\*\* $\Lambda \sim \text{Gamma}(\alpha, \beta)$.
- \*\*Likelihood:\*\* $X \sim \text{Poisson}(\lambda)$.
- \*\*Posterior:\*\* $\Lambda|X \sim \text{Gamma}(\alpha' = x + \alpha, \beta' = 1 + \beta)$.
- Interpretation:
  - Posterior mean: $\mathbb{E}[\Lambda|X] = \frac{\alpha'}{\beta'} = \frac{x + \alpha}{1 + \beta}$.
  - Posterior variance: $\text{Var}(\Lambda|X) = \frac{\alpha'}{\beta'^2} = \frac{x + \alpha}{(1 + \beta)^2}$.

49 / 53

[page 20]
## Conjugate Priors

- Clearly, there are occasions where the prior and posterior are of the same family of distributions.
- The prior and posterior are called conjugate distributions and the prior is called conjugate prior.
- This makes it very convenient as now you only need to keep track of the parameters of the distribution than the distribution itself.
- https://en.wikipedia.org/wiki/Conjugate_prior

50 / 53
