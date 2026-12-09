# PnS Lecture 24

[page 1]
## Conjugate Priors

- Clearly, there are occasions where the prior and posterior are of the same family of distributions.
- The prior and posterior are called conjugate distributions and the prior is called conjugate prior.
- This makes it very convenient as now you only need to keep track of the parameters of the distribution than the distribution itself.
- https://en.wikipedia.org/wiki/Conjugate_prior

50 / 53

[page 2]
## Maximum aposteriori probability (MAP)

The MAP estimate $\hat{\theta}_{MAP}$ of $\theta^*$ given observation $X = x$ is the value of $\theta$ that maximizes $f_{\Theta|X}(\theta|x)$ (resp. $p_{\Theta|X}(\theta|x)$) when $X$ is continuous (resp. discrete) random variable.

- From Bayes rule this is same as maximizing $f_{X|\Theta}(x|\theta) f_\Theta(\theta)$ (ignoring the dinominator since it is independent of $\theta$).
- How do you optimize this to obtain $\hat{\theta}_{MAP}$?
- $\hat{\theta}_{MAP} \in \left\{\theta : \frac{d}{d\theta}\left(f_{X|\Theta}(x|\theta) f_\Theta(\theta)\right) = 0\right\}$
- Compare this with MLE

$$\hat{\theta}_{ML} = argmax_\theta f_{X|\Theta}(x|\theta)$$

51 / 53

[page 3]
## MAP for Example 2

- Recall Example 2 where we saw that given Gaussian samples $(x_1, \ldots, x_n)$ but with unknown mean $\mu$, we model the unknwon mean as a random variable $\Theta$ with a Gaussian prior.
- We then get a Gaussian posterior $f_{\Theta|X}(\theta|x)$ with mean $\frac{\sum_{i=1}^{n} x_i. + \mu_0}{n}$ and variance $\frac{\sigma^2}{n+1}$.
- What is $\hat{\theta}_{MAP}$?
- Gaussian is a unimodal function and hence $\hat{\theta}_{MAP} = \frac{\sum_{i=1}^{n} x_i. + \mu_0}{n}$
- Is it same as MLE? HW!

52 / 53

[page 4]
## Conditional Expectation Estimator

- Yet another estimator for the unknown $\theta^*$ is the conditional expectation estimator given by

$$\theta_{CE} = E[\Theta|X = x] = \int_\theta \theta f_{\Theta|X}(\theta|x) d\theta$$

- Find $\theta_{CE}$ for all the previous examples.

53 / 53
