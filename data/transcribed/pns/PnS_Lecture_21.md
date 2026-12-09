# PnS Lecture 21

[page 1]
## MA 6.101 Probability and Statistics

Tejas Bodas

Assistant Professor, IIIT Hyderabad

1 / 53

[page 2]
## Statistics

[Figure: a blue box "Probabilistic Model" and a green circle "Data". A top arrow labelled "generate" goes from model to data under the heading PROBABILITY. A bottom arrow labelled "infer" goes from data back to model above the heading STATISTICS.]

2 / 53

[page 3]
## Statistical Inference

- Statistical Inference methods deal with drawing inference about an unknown model/**random variable**/random process from observations/data.
- There is an unknown quantity $\theta^*$ that we would like to estimate using data $\mathcal{D}$. eg: ML, communication systems.
- For the purpose of this course $\mathcal{D}$ will contain samples of a random variable and $\theta^*$ could be mean, variance, moments or parameters of the underlying random variable.
- Broadly, you can give 3 types of estimates for $\theta^*$.
  1. Point Estimation: Here you want to give a point estimate which is a single numerical value that is your best guess for $\theta^*$.
  2. Interval Estimation: here you give an interval on say $\mathbb{R}$ where $\theta^*$ is bound to lie with some certainty.
  3. Hypothesis testing: In binary hypothesis testing, you have two hypothesis ($H_0 : \theta = \alpha_1$ and $H_1 : \theta = \alpha_2$) and you use data $\mathcal{D}$ to decide which is true.

3 / 53

[page 4]
## Statistical Inference

- There are two approaches to Statistical Inference: 1) Bayesian 2) Frequentist (or classical)
- In Bayesian Inference, the unknown quantity is modelled as a random variable with a distribution that keeps changing as more and more data becomes available.
- Bayesian inference assumes a prior distribution $p_\Theta(\theta)$ on the unknown parameter $\theta^*$ and uses the likelihood $p_{X|\Theta}(x|\theta)$ for observing data $x$ to obtain the posterior $p_{\Theta|X}(\theta|x)$
- In Bayesian inference, prior and posterior distribution reflect our state of knowledge.

4 / 53

[page 5]
## Frequentist or Classical Inference

- Classical Inference models the unknown quantity as a constant and come up with estimators that are deterministic functions of the observed data.
- Given data, these estimators are deterministic functions of the data, but in reality are also random variables.
- For example sample mean as an estimator for the mean.

5 / 53

[page 6]
## Classical Inference: Point Estimation

- Let $\theta^*$ denote the unknown parameter of a random variable $X$ (typically mean, variance, scale, shape etc) and suppose we observe i.i.d samples of $X$ which are recorded in the dataset $\mathcal{D} = \{x_1, x_2, \ldots, x_n\}$.
- In frequentist approach, we estimate $\theta^*$, by defining a point estimator $\hat{\Theta}$ as a function of the random samples $X_1, \ldots X_n$ as $\hat{\Theta} = h(X_1, \ldots X_n)$.
- While $\hat{\Theta}$ is a random variable, given $\mathcal{D}$ the estimator takes the value $\hat{\Theta} = h(x_1, \ldots x_n)$.
- Example : Sample mean $\hat{\mu}_n = \frac{\sum_{i=1}^{n} X_i}{n}$.

6 / 53

[page 7]
## Point Estimators: Properties

- The Bias $B(\hat{\Theta})$ of an estimator $\hat{\Theta}$ is defined as

$$B(\hat{\Theta}) = E[\hat{\Theta}] - \theta^*$$

- Unbiased estimators are estimators with zero bias, i.e., $B(\hat{\Theta}) = 0$ and hence $E[\hat{\Theta}] = \theta^*$
- Are all unbiased estimators good ? Let $\hat{\Theta}_1 = X_1$ and $\hat{\Theta}_2 = \frac{\sum_{i=1}^{n} X_i}{n}$. Which estimator is better?
- $Var(\hat{\Theta}_1) = \sigma^2$ while $Var(\hat{\Theta}_2) = \frac{\sigma^2}{n}$.
- We need other measures to determine how good an estimator is, something that looks at the variance of these estimators.

7 / 53

[page 8]
## Mean square error of Point Estimators

- The mean squared error of an estimator $\hat{\Theta}$ is defined as

$$MSE(\hat{\Theta}) = E[(\hat{\Theta} - \theta^*)^2]$$

- Note that

$$\begin{aligned}
MSE(\hat{\Theta}) &= E[(\hat{\Theta} - \theta^*)^2] \\
&= Var(\hat{\Theta} - \theta^*) + E[\hat{\Theta} - \theta^*]^2 \\
&= Var(\hat{\Theta}) + Bias(\hat{\Theta})^2
\end{aligned}$$

- This means that biased estimators could possibly have lower MSE error if they have extremely low variance!
- Find MSE of $\hat{\Theta}_1 = X_1$ and $\hat{\Theta}_2 = \hat{\mu}_n + 1$.
- Bias-Variance tradeoff talks a lot in machine learning!

8 / 53

[page 9]
## Consistency of estimators

- What happens to estimators as the size of the data set ($|\mathcal{D}| = n$) increases? Do all estimators converge to $\theta^*$?
- Not necessarily! For examples $\hat{\Theta}_1 = X_i$ where $X_i$ is picked random from $\mathcal{D}$ does not converge.
- What about $\hat{\mu}_n$. Using SLLN, we see that this does.
- Let $\hat{\Theta}_1, \hat{\Theta}_2, \ldots, \hat{\Theta}_n, \ldots,$ be a sequence of point estimators of $\theta^*$ (here $n$ denotes the size of the dataset) We say that $\hat{\Theta}_n$ is a **consistent estimator** of $\theta$, if

$$\lim_{n \to \infty} P(|\hat{\Theta}_n - \theta^*| \geq \epsilon) = 0, \quad \text{for all } \epsilon > 0$$

- This is convergence in probability. If almost sure convergence holds, it is called strongly consistent.
- Clearly, $\hat{\Theta}_n = \hat{\mu}_n$ is strongly consistent and hence consistent.

9 / 53
