# Eval questions

The eval set. Edit this file, then build `evals/questions.jsonl` from it and check it:

    uv run python evals/build_questions.py

Open the Markdown preview (VS Code: Ctrl+Shift+V) to see the math rendered.

Format of each question (the type after "·" is optional):

- `## <id> · <type>`: ids are `pns-001`, `osn-001`, `sci-001`, ...
  Types (any label works; these are the usual ones):
  - definition: "What is a moment generating function?"
  - concept: an explanation or a "why" question.
  - comparison: two topics at once, e.g. MAP vs. MLE.
  - formula: asks for a formula or a result.
  - derivation: "Show why ..." / "Derive ...". Sources: every page the derivation spans.
    Answer: the key steps, not the full working, so the judge can check them.
  - calculation: a numeric problem, e.g. "$P(X > 3)$ for $X \sim Exp(0.5)$?". No slide has the
    number, so Sources are the slides with the needed formula, and the answer is the number
    (with the formula used). These also test the model's arithmetic, so keep them labelled.
  - worked-example: a specific example from the slides.
  - multi-slide: the answer is spread across slides or lectures.
  - handwritten: the answer is only in the handwritten notes.
  - unanswerable: not in the notes (Sources: none). Include a "derive X" where X isn't derived
    in the notes, to check the assistant says so instead of using a textbook proof.
- `**Question:**` in your own words, the way you'd really ask it.
- `**Answer:**` the answer you'd accept. It can span several lines.
- `**Sources:**` the pages that contain the answer, as `<source>#p<page>` (e.g.
  `pns/PnS_Lecture_8#p16`), comma-separated, or `none` if the notes don't cover it.
  With the baseline config these are the slide chunk ids in `data/processed/chunks.jsonl`.
  For book chapters (fixed windows) use the page number too: any chunk covering that page counts.

Goal: about 20 questions per course, with a mix of types and lectures. A rough mix: 4 definition,
4 concept/comparison, 3 formula, 3 derivation, 2 calculation, 1-2 worked-example/handwritten,
2-3 unanswerable.

# PnS

Drafts written from the transcriptions of lectures 6-24: reword, fix or delete as needed,
and add a few for lectures 1-4.

## pns-001 · definition
**Question:** When can a Poisson distribution be used as an approximation of a binomial one?

**Answer:** When $n$ is large and $p$ is small, with $np \to \lambda$: the Poisson PMF
$p_X(k) = e^{-\lambda} \frac{\lambda^k}{k!}$ is the limit of $\text{Binomial}(n, p)$.

**Sources:** pns/PnS_Lecture_6#p11

## pns-002 · multi-slide
**Question:** Which distributions in the course have the memoryless property, and what does that property say?

**Answer:** The geometric (discrete) and the exponential (continuous) distributions.
Geometric: $P(N > k + m \mid N > k) = P(N > m)$.
Exponential: $P(X > a + h \mid X > a) = \frac{e^{-\lambda(a+h)}}{e^{-\lambda a}} = e^{-\lambda h} = P(X > h)$.
How long you have already waited doesn't change the distribution of the remaining wait.

**Sources:** pns/PnS_Lecture_6#p10, pns/PnS_Lecture_7#p59, pns/PnS_Lecture_7#p61, pns/PnS_Lecture_7#p62

## pns-003 · handwritten
**Question:** If I subtract the mean from a normal random variable and divide by its standard deviation, what mean and variance does the result have?

**Answer:** $Y = \frac{X - \mu}{\sigma}$ has $E[Y] = 0$ and $Var(Y) = \frac{1}{\sigma^2} Var(X - \mu) = 1$.

**Sources:** pns/PnS_Lecture_8#p3

## pns-004 · formula
**Question:** If $X$ is normal with mean $\mu$ and variance $\sigma^2$, what is the distribution of $aX + b$?

**Answer:** Also normal: $aX + b \sim \mathcal{N}(a\mu + b, a^2\sigma^2)$.

**Sources:** pns/PnS_Lecture_8#p15, pns/PnS_Lecture_8#p16

## pns-005 · formula
**Question:** What does the integral of $e^{-x^2/2}$ over the whole real line come out to?

**Answer:** $\int_{-\infty}^{\infty} e^{-x^2/2}\,dx = \sqrt{2\pi}$, which is why the standard normal
pdf has the constant $\frac{1}{\sqrt{2\pi}}$.

**Sources:** pns/PnS_Lecture_8#p7, pns/PnS_Lecture_8#p10, pns/PnS_Lecture_8#p11, pns/PnS_Lecture_8#p12, pns/PnS_Lecture_8#p13, pns/PnS_Lecture_8#p14

## pns-006 · formula
**Question:** How do you get the pdf of $Y = g(X)$ when $g$ is monotone and differentiable?

**Answer:** $f_Y(y) = f_X(h(y)) \left|\frac{dh}{dy}(y)\right|$, where $h$ is the inverse of $g$.
For $Y = aX + b$ this gives $f_Y(y) = \frac{1}{|a|} f_X\left(\frac{y-b}{a}\right)$.

**Sources:** pns/PnS_Lecture_8#p39, pns/PnS_Lecture_8#p40, pns/PnS_Lecture_8#p41, pns/PnS_Lecture_8#p42, pns/PnS_Lecture_8#p43, pns/PnS_Lecture_8#p44, pns/PnS_Lecture_8#p45, pns/PnS_Lecture_8#p46

## pns-007 · concept
**Question:** What is the difference between uncorrelated and independent random variables?

**Answer:** Uncorrelated means $Cov(X, Y) = E[XY] - E[X]E[Y] = 0$. Independent random variables
are always uncorrelated, but uncorrelated random variables need not be independent.

**Sources:** pns/PnS_Lecture_10#p14, pns/PnS_Lecture_12#p3

## pns-008 · concept
**Question:** $X$ is exponential, but its rate is itself random: $\lambda_1$ with probability $p$ and $\lambda_2$ otherwise. What is $E[X]$?

**Answer:** By the law of iterated expectation,
$E[X] = E[E[X \mid Y]] = \frac{p}{\lambda_1} + \frac{1-p}{\lambda_2}$.

**Sources:** pns/PnS_Lecture_12#p17

## pns-009 · definition
**Question:** What is a moment generating function and where is it always defined?

**Answer:** $M_X(t) = E[e^{tX}]$: $\sum_x e^{tx} p_X(x)$ for discrete $X$, $\int e^{tx} f_X(x)\,dx$
for continuous $X$. The set of $t$ where it is finite is the region of convergence, and $t = 0$
is always in it.

**Sources:** pns/PnS_Lecture_14#p2

## pns-010 · concept
**Question:** How can I generate samples of a discrete random variable using only uniform $[0, 1]$ samples?

**Answer:** The inverse transform method: draw $u \sim U[0, 1]$ and output $x_j$ when
$\sum_{i=0}^{j-1} p_i \le u < \sum_{i=0}^{j} p_i$.

**Sources:** pns/PnS_Lecture_14#p11

## pns-011 · concept
**Question:** Explain the steps of the accept-reject method for sampling.

**Answer:** To sample $X$ with pmf $p$ using $Y$ with pmf $q$, where $\frac{p(y)}{q(y)} \le c$ for all $y$:
draw $y \sim q$, draw $u \sim U(0, 1)$, accept $y$ if $u \le \frac{p(y)}{c\,q(y)}$, otherwise reject it and repeat.

**Sources:** pns/PnS_Lecture_16#p2

## pns-012 · definition
**Question:** State the central limit theorem.

**Answer:** For i.i.d. $X_i$ with mean $\mu$ and variance $0 < \sigma^2 < \infty$, with
$\hat{\mu}_n = \frac{1}{n}\sum_{i=1}^n X_i$, the standardized mean
$\frac{\hat{\mu}_n - \mu}{\sigma / \sqrt{n}}$ converges in distribution to $\mathcal{N}(0, 1)$,
whatever the distribution of the $X_i$.

**Sources:** pns/PnS_Lecture_18#p8

## pns-013 · definition
**Question:** What does Markov's inequality say and when can it be used?

**Answer:** For a non-negative random variable $X$ and $a > 0$: $P(X \ge a) \le \frac{E[X]}{a}$.
It only applies to non-negative random variables and bounds tail probabilities.

**Sources:** pns/PnS_Lecture_22#p2

## pns-014 · formula
**Question:** How does the mean squared error of an estimator split into bias and variance?

**Answer:** $MSE(\hat{\Theta}) = E[(\hat{\Theta} - \theta^*)^2] = Var(\hat{\Theta}) + Bias(\hat{\Theta})^2$,
so a slightly biased estimator can have lower MSE if its variance is much lower.

**Sources:** pns/PnS_Lecture_21#p8

## pns-015 · concept
**Question:** Give an example of an estimator that is biased but still consistent.

**Answer:** For $X_i \sim \mathcal{N}(\mu, \sigma^2)$, $\hat{\mu}'_n = \frac{1}{n}\sum_{i=1}^n X_i + \frac{1}{n}$
has bias $\frac{1}{n}$, but $\hat{\mu}'_n \xrightarrow{p} \mu$ as $n \to \infty$.

**Sources:** pns/PnS_Lecture_22#p12

## pns-016 · formula
**Question:** What is the maximum likelihood estimate of the rate of an exponential distribution?

**Answer:** $\hat{\lambda}_{ML} = \frac{n}{\sum_i x_i}$ (one over the sample mean), from setting
$\frac{d}{d\lambda}\left(n \ln \lambda - \lambda \sum_i x_i\right) = \frac{n}{\lambda} - \sum_i x_i = 0$.

**Sources:** pns/PnS_Lecture_22#p17

## pns-017 · multi-slide
**Question:** What is a conjugate prior and why is it convenient?

**Answer:** A prior whose posterior is in the same family of distributions. You then only need to
track the distribution's parameters instead of the whole distribution.

**Sources:** pns/PnS_Lecture_23#p20, pns/PnS_Lecture_24#p1

## pns-018 · concept
**Question:** How is the MAP estimate different from the maximum likelihood estimate?

**Answer:** MLE maximizes the likelihood: $\hat{\theta}_{ML} = \arg\max_\theta f_{X|\Theta}(x \mid \theta)$.
MAP maximizes the posterior, which by Bayes rule means maximizing
$f_{X|\Theta}(x \mid \theta)\, f_\Theta(\theta)$, so the prior is included.

**Sources:** pns/PnS_Lecture_24#p2

## pns-019 · unanswerable
**Question:** How do I carry out a chi-squared goodness-of-fit test?

**Answer:** Not covered in the notes: the assistant should say so instead of answering from general knowledge.

**Sources:** none

## pns-020 · unanswerable
**Question:** What is the Kolmogorov-Smirnov statistic used for?

**Answer:** Not covered in the notes: the assistant should say so instead of answering from general knowledge.

**Sources:** none

# OSN

## osn-001 · definition
**Question:**

**Answer:**

**Sources:**

# Science

## sci-001 · definition
**Question:**

**Answer:**

**Sources:**
