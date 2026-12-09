# PnS Lecture 8

Note: this PDF has a text layer, but the lecturer's handwritten ink is only in the page images. This file transcribes both. Each page gives the printed slide text first, then the ink under "Handwritten notes:". Many pages are build-up steps of the same slide, so the printed text repeats from page to page.

[page 1]
## Gaussian random variable ($\mathcal{N}(\mu, \sigma^2)$)

Handwritten notes:
- $X \quad F_X(x) \quad f_X(x)$
- $P(X \in [a,b]) = \int_a^b f_X(x)\,dx = F_X(b) - F_X(a)$
- $\frac{d}{dx} F_X(x) = f_X(x)$
- $Y = g(X)$; below it, circled: $f_Y(y) \leftrightarrow f_X(x)$ (a symbol between them is scribbled out)

12 / 26

[page 2]
## Gaussian random variable ($\mathcal{N}(\mu, \sigma^2)$)

- This is a real valued r.v. with two parameters, $\mu$ and $\sigma$.

Handwritten notes:
- $\mu$ and $\sigma$ are circled in the bullet.
- $\frac{1}{\lambda}$ written in the top-right corner.
- $X \in \mathbb{R}$
- $E[X] = \mu$, $Var(X) = \sigma^2$
- [Handwritten sketch: a bell curve over the real line labelled "pdf of $\mathcal{N}(\mu, \sigma^2)$", peak above $\mu$; the origin $0$ is marked to the left of $\mu$; a vertical band around the peak is shaded with a zigzag; the left tail region is scribbled over and labelled $\mathbb{R}$.]

12 / 26

[page 3]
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

[page 4]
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

[page 5]
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

Handwritten notes:
- "Standard Normal" is underlined, and the $0$ and $1$ in $\mathcal{N}(0,1)$ are double-underlined.

13 / 26

[page 6]
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.

13 / 26

[page 7]
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.

Handwritten notes:
- "standard normal" is underlined; $\frac{1}{\sqrt{2\pi}}$ and the exponent are double-underlined.
- $\int_{-\infty}^{\infty} f_X(x)\,dx = 1$
- $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}}\,dx = \sqrt{2\pi}$ (the integral is circled; $\sqrt{2\pi}$ is double-underlined)
- "C" written below.

13 / 26

[page 8]
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ?

13 / 26

[page 9]
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ? How do you even solve this?

13 / 26

[page 10]
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ? How do you even solve this? ($= \sqrt{2\pi}$)

13 / 26

[page 11]
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ? How do you even solve this? ($= \sqrt{2\pi}$)
- The CDF of standard normal, denoted by $\Phi(x)$ is given by

Handwritten notes:
- $\Phi(x)$ is boxed and underlined.

13 / 26

[page 12]
## Standard Normal random variable ($\mathcal{N}(0, 1)$)

- When $\mu = 0$ and $\sigma = 1$, it is called as a standard normal.
- In this case $f_X(x) = \frac{1}{\sqrt{2\pi}} e^{\frac{-x^2}{2}}$.
- What is $\int_{-\infty}^{\infty} e^{\frac{-x^2}{2}} dx$ ? How do you even solve this? ($= \sqrt{2\pi}$)
- The CDF of standard normal, denoted by $\Phi(x)$ is given by

$$\Phi(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-\frac{t^2}{2}} dt$$

Handwritten notes:
- $\Phi(x)$ on the left of the formula is underlined.

13 / 26

[page 13]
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

[page 14]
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

[page 15]
## Normality preserved under Linear Transformations

Handwritten notes:
- $Y = aX + b$ ($Y$ and $X$ circled, $aX + b$ underlined)
- $E[X] = \mu$, $Var(X) = \sigma^2$
- $E[Y] = aE[X] + b = a\mu + b$
- $Var(Y) = a^2 Var(X) + b = a^2\sigma^2$ (the "$+b$" at the end is crossed out)
- $X\ (\mu, \sigma^2) \xrightarrow{\ aX + b\ } Y\ (a\mu + b, a^2\sigma^2)$
- $U[0,1]$
- Boxed: "If $X$ is $\exp(\lambda)$, $Y = aX + b$ is also exp"
- [Handwritten sketch: two decaying exponential-pdf curves on axes; in the second the curve is shifted right to start at $b$.]

14 / 26

[page 16]
## Normality preserved under Linear Transformations

> If $X \sim \mathcal{N}(\mu, \sigma^2)$, then $Y = aX + b$ is also a normal variable with $E[Y] = a\mu + b$ and variance $a^2\sigma^2$. (To be proved later)

Handwritten notes:
- $X \sim \mathcal{N}(\mu, \sigma^2)$, $a\mu + b$, $a^2\sigma^2$ and "To be proved later" are underlined.
- $U[0,1]$ (written over a crossed-out $[a, b]$)
- $E[Y] = a\mu + b$, $Var(Y) = a^2\sigma^2$
- "HW" (double-underlined)
- $Y \sim \mathcal{N}(a\mu + b, a^2\sigma^2)$, with $a\mu + b$ labelled $\mu_1$ and $a^2\sigma^2$ labelled $\sigma_1^2$
- $f_Y(y)$

14 / 26

[page 17]
## Significance of Gaussian r.v.

15 / 26

[page 18]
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

[page 19]
## Significance of Gaussian r.v.

- Key role in Central limit theorem.
- $\frac{1}{n}\sum_{i=1}^{n} X_i \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ where $X_i$ is any random variable with mean $\mu$ and variance $\sigma^2$.

Handwritten notes:
- $\frac{1}{n}\sum X_i$, $X_i$, $\mathcal{N}(\mu, \frac{\sigma^2}{n})$ and $\frac{\sigma^2}{n}$ are circled.
- $E\left[\frac{1}{n}\sum_{i=1}^{n} X_i\right] = \frac{1}{n}\sum_{i=1}^{n} E[X_i] = \frac{1}{n}\sum_{i=1}^{n} \mu = \mu$ ($E[X_i] = \mu$ noted above)
- $Var(X_1 + X_2) = Var(X_1) + Var(X_2)$
- $Var\left(\frac{1}{n}\sum_{i=1}^{n} X_i\right) = \sum_{i=1}^{n} \frac{1}{n^2}\sigma_i^2 = \frac{n\sigma_i^2}{n^2} = \frac{\sigma_i^2}{n}$ (last result circled)

15 / 26

[page 20]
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

[page 21]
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

[page 22]
## Significance of Gaussian r.v.

- Key role in Central limit theorem.
- $\frac{1}{n}\sum_{i=1}^{n} X_i \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ where $X_i$ is any random variable with mean $\mu$ and variance $\sigma^2$.
- Building block for multinomial Gaussian vector and Gaussian processes (GP).
- Gaussian process are used in Bayesian Optimization (black-box optimization).
- Brownian motion is a type of GP and is used in Finance.

Handwritten notes:
- "in Finance" is underlined.

15 / 26

[page 23]
## Significance of Gaussian r.v.

- Key role in Central limit theorem.
- $\frac{1}{n}\sum_{i=1}^{n} X_i \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ where $X_i$ is any random variable with mean $\mu$ and variance $\sigma^2$.
- Building block for multinomial Gaussian vector and Gaussian processes (GP).
- Gaussian process are used in Bayesian Optimization (black-box optimization).
- Brownian motion is a type of GP and is used in Finance.
- GP Regression, Gaussian mixture models, used widely in ML.

15 / 26

[page 24]
## List of Probability distributions ...

16 / 26

[page 25]
## List of Probability distributions ...

https://en.wikipedia.org/wiki/List_of_probability_distributions

16 / 26

[page 26]
## List of Probability distributions ...

https://en.wikipedia.org/wiki/List_of_probability_distributions

Important ones are Beta, Gamma, Erlang, Logistic, Weibull ....

Handwritten notes:
- Beta, Gamma, Erlang, Logistic and Weibull are each underlined; Beta, Gamma and Erlang also have a tick mark above them.

16 / 26

[page 27]
## Function of continuous random variables

17 / 26

[page 28]
## Function of continuous random variables

- Consider $Y = aX + b$ where $X$ is a continuous random variable.

17 / 26

[page 29]
## Function of continuous random variables

- Consider $Y = aX + b$ where $X$ is a continuous random variable.
- What is $F_Y(y)$ and $f_Y(y)$?

17 / 26

[page 30]
## Function of continuous random variables

- Consider $Y = aX + b$ where $X$ is a continuous random variable.
- What is $F_Y(y)$ and $f_Y(y)$?
- $F_Y(y) = P(Y \le y) = P(aX + b \le y)$.

Handwritten notes:
- Arrows in $P(aX + b \le y)$ show $a$ and $b$ being moved to the right-hand side.
- $P\left(X \le \frac{y-b}{a}\right)$ when $a > 0$ (the $a$ in the denominator is circled)
- $P\left(X \ge \frac{y-b}{a}\right)$ when $a < 0$ (the $\ge$ is circled)
- $= 1 - P\left(X \le \frac{y-b}{a}\right)$ (the $\le$ is circled)

17 / 26

[page 31]
## Function of continuous random variables

- Consider $Y = aX + b$ where $X$ is a continuous random variable.
- What is $F_Y(y)$ and $f_Y(y)$?
- $F_Y(y) = P(Y \le y) = P(aX + b \le y)$.
- $F_Y(y) = F_X(\frac{y-b}{a})$ if $a > 0$

17 / 26

[page 32]
## Function of continuous random variables

- Consider $Y = aX + b$ where $X$ is a continuous random variable.
- What is $F_Y(y)$ and $f_Y(y)$?
- $F_Y(y) = P(Y \le y) = P(aX + b \le y)$.
- $F_Y(y) = F_X(\frac{y-b}{a})$ if $a > 0$
- $f_Y(y) = \frac{dF_Y(y)}{dy} = \frac{1}{a} f_X(\frac{y-b}{a})$ when $a > 0$

Handwritten notes:
- $F_X$ and $\frac{y-b}{a}$ are underlined in the fourth bullet; $\frac{1}{a}$ is circled in the fifth.
- $u = \frac{y-b}{a}$ (circled)
- $\frac{d}{dy} F_X\left(\frac{y-b}{a}\right) = \frac{d}{du} F_X(u) \, \frac{d}{dy}\left(\frac{y-b}{a}\right) = f_X\left(\frac{y-b}{a}\right)\frac{1}{a}$

17 / 26

[page 33]
## Function of continuous random variables

- Consider $Y = aX + b$ where $X$ is a continuous random variable.
- What is $F_Y(y)$ and $f_Y(y)$?
- $F_Y(y) = P(Y \le y) = P(aX + b \le y)$.
- $F_Y(y) = F_X(\frac{y-b}{a})$ if $a > 0$
- $f_Y(y) = \frac{dF_Y(y)}{dy} = \frac{1}{a} f_X(\frac{y-b}{a})$ when $a > 0$
- $F_Y(y) = 1 - F_X(\frac{y-b}{a})$ if $a < 0$

17 / 26

[page 34]
## Function of continuous random variables

- Consider $Y = aX + b$ where $X$ is a continuous random variable.
- What is $F_Y(y)$ and $f_Y(y)$?
- $F_Y(y) = P(Y \le y) = P(aX + b \le y)$.
- $F_Y(y) = F_X(\frac{y-b}{a})$ if $a > 0$
- $f_Y(y) = \frac{dF_Y(y)}{dy} = \frac{1}{a} f_X(\frac{y-b}{a})$ when $a > 0$
- $F_Y(y) = 1 - F_X(\frac{y-b}{a})$ if $a < 0$
- $f_Y(y) = \frac{dF_Y(y)}{dy} = \frac{-1}{a} f_X(\frac{y-b}{a})$ when $a < 0$

17 / 26

[page 35]
## Function of continuous random variables

- Consider $Y = aX + b$ where $X$ is a continuous random variable.
- What is $F_Y(y)$ and $f_Y(y)$?
- $F_Y(y) = P(Y \le y) = P(aX + b \le y)$.
- $F_Y(y) = F_X(\frac{y-b}{a})$ if $a > 0$
- $f_Y(y) = \frac{dF_Y(y)}{dy} = \frac{1}{a} f_X(\frac{y-b}{a})$ when $a > 0$
- $F_Y(y) = 1 - F_X(\frac{y-b}{a})$ if $a < 0$
- $f_Y(y) = \frac{dF_Y(y)}{dy} = \frac{-1}{a} f_X(\frac{y-b}{a})$ when $a < 0$
- In general, $f_Y(y) = \frac{1}{|a|} f_X(\frac{y-b}{a})$

17 / 26

[page 36]
## Function of continuous random variables

> Consider $Y = aX + b$ where $X$ is a continuous random variable. Then $f_Y(y) = \frac{1}{|a|} f_X(\frac{y-b}{a})$.

Handwritten notes:
- In the box, $f_Y(y)$ and the formula are boxed and underlined; $\frac{1}{|a|}$ and $\frac{y-b}{a}$ are circled.
- $Y = aX + b = g(X)$
- $X = \frac{Y-b}{a}$, $X = h(Y)$
- "q" written at the left margin.
- $Y = g(X)$ (boxed)
- egs: $Y = X^2$, $Y = \log X$, $Y = aX^2 + bX + c$
- $f_Y(y) = |h'(y)| \, f_X(h(y))$ (boxed, with parts underlined)
- $|h'(y)| = \left|\frac{1}{a}\right|$, i.e. $\frac{1}{|a|}$
- $X = \frac{y-b}{a} = h(y)$ ($h(y)$ circled)

18 / 26

[page 37]
## Function of continuous random variables

> Consider $Y = aX + b$ where $X$ is a continuous random variable. Then $f_Y(y) = \frac{1}{|a|} f_X(\frac{y-b}{a})$.

- What if $Y = g(X)$ where $g(\cdot)$ is continuous, differentiable and monotone. Any guess?

18 / 26

[page 38]
## Function of continuous random variables

> Consider $Y = aX + b$ where $X$ is a continuous random variable. Then $f_Y(y) = \frac{1}{|a|} f_X(\frac{y-b}{a})$.

- What if $Y = g(X)$ where $g(\cdot)$ is continuous, differentiable and monotone. Any guess?
- Since $g(.)$ is monotone and continuous it is invertible. Let $h(.)$ denote the inverse function.

Handwritten notes:
- "is continuous", "differentiable", "monotone" and "Any guess?" are underlined.
- $|h'(y)|$

18 / 26

[page 39]
## Function of continuous random variables

> Consider $Y = aX + b$ where $X$ is a continuous random variable. Then $f_Y(y) = \frac{1}{|a|} f_X(\frac{y-b}{a})$.

- What if $Y = g(X)$ where $g(\cdot)$ is continuous, differentiable and monotone. Any guess?
- Since $g(.)$ is monotone and continuous it is invertible. Let $h(.)$ denote the inverse function. Then $h(Y) = X$.

> Consider $Y = g(X)$ where $g$ is monotone, continuous, differentiable. Then $f_Y(y) = |\frac{dh}{dy}(y)| f_X(h(y))$ where $h$ is the inverse function of $g$.

Handwritten notes:
- In the first box, $f_Y(y)$ is underlined and $\frac{1}{|a|}$ is circled; an arrow links it to the formula in the second box, which is circled with $f_Y(y)$, $\frac{dh}{dy}$ and $h(y)$ underlined.
- $g(\cdot)$, "continuous", "differentiable" and "monotone" are underlined.
- $h(y) = \frac{y-b}{a}$
- [Handwritten sketch, top-right: a non-monotone curve crossed by a horizontal line at several points, next to a separate hump-shaped curve.]

18 / 26

[page 40]
## Function of continuous random variables

> Consider $Y = g(X)$ where $g$ is monotone, continuous, differentiable. Then $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$ where $h$ is the inverse function of $g$.

Proof:

Handwritten notes:
- Arrows point to $Y$ and $X$ in the box; "monotone", "continuous" and "differentiable" are marked; $y$ in $f_Y(y)$ is circled; $f_X(h(y))$ and $|\frac{dh}{dy}(y)|$ are underlined.
- $y = g(x)$, $x = h(y)$
- [Handwritten sketch: a two-humped pdf curve above; below it, axes with $Y$ vertical and $x$ horizontal, showing increasing and decreasing monotone curves through the origin.]

19 / 26

[page 41]
## Function of continuous random variables

> Consider $Y = g(X)$ where $g$ is monotone, continuous, differentiable. Then $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$ where $h$ is the inverse function of $g$.

Proof:

- Since $g(.)$ is monotone and continuous it is invertible. Let $h(.)$ denote the inverse function.

19 / 26

[page 42]
## Function of continuous random variables

> Consider $Y = g(X)$ where $g$ is monotone, continuous, differentiable. Then $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$ where $h$ is the inverse function of $g$.

Proof:

- Since $g(.)$ is monotone and continuous it is invertible. Let $h(.)$ denote the inverse function. Then $X = h(Y)$.

19 / 26

[page 43]
## Function of continuous random variables

> Consider $Y = g(X)$ where $g$ is monotone, continuous, differentiable. Then $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$ where $h$ is the inverse function of $g$.

Proof:

- Since $g(.)$ is monotone and continuous it is invertible. Let $h(.)$ denote the inverse function. Then $X = h(Y)$.
- $F_Y(y) = P(g(X) \le y)$.

Handwritten notes:
- Next to the title: $A \Leftrightarrow B$, $P(A) = P(B)$ (an earlier $P(A) \le P(B)$ is scribbled out).
- $F_Y(y)$ is underlined.
- $P(Y \le y) = P(\underbrace{g(X) \le y}_{A}) = P(\underbrace{X \le h(y)}_{B})$ ($h(y)$ circled)
- $A = \{\omega \in \Omega : g(X(\omega)) \le y\}$
- $\Updownarrow$
- $B = \{\omega \in \Omega : X(\omega) \le h(y)\}$
- Arrows point from $A$ and $B$ to the corresponding probabilities.

19 / 26

[page 44]
## Function of continuous random variables

> Consider $Y = g(X)$ where $g$ is monotone, continuous, differentiable. Then $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$ where $h$ is the inverse function of $g$.

Proof:

- Since $g(.)$ is monotone and continuous it is invertible. Let $h(.)$ denote the inverse function. Then $X = h(Y)$.
- $F_Y(y) = P(g(X) \le y)$.
- Is $P(g(X) \le y) = P(X \le h(y))$ always?

Handwritten notes:
- $P(g(X) \le y)$ is underlined in the third bullet.
- In the fourth bullet, an arrow links the $\le$ in $P(g(X) \le y)$ to the $\le$ in $P(X \le h(y))$, and $X \le h(y)$ is underlined.

19 / 26

[page 45]
## Function of continuous random variables

> Consider $Y = g(X)$ where $g$ is monotone, continuous, differentiable. Then $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$ where $h$ is the inverse function of $g$.

Proof:

- Since $g(.)$ is monotone and continuous it is invertible. Let $h(.)$ denote the inverse function. Then $X = h(Y)$.
- $F_Y(y) = P(g(X) \le y)$.
- Is $P(g(X) \le y) = P(X \le h(y))$ always?
- Are the two events $\{g(X) \le y\}$ and $X \le h(y)$ same?

Handwritten notes:
- $\le y) = P(X \le$ is underlined in the fourth bullet.
- $\{g(X) \le y\}$ is labelled $A$ and $X \le h(y)$ is labelled $B$ (with curly underbraces).

19 / 26

[page 46]
## Function of continuous random variables

> Consider $Y = g(X)$ where $g$ is monotone, continuous, differentiable. Then $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$ where $h$ is the inverse function of $g$.

Proof:

- Since $g(.)$ is monotone and continuous it is invertible. Let $h(.)$ denote the inverse function. Then $X = h(Y)$.
- $F_Y(y) = P(g(X) \le y)$.
- Is $P(g(X) \le y) = P(X \le h(y))$ always?
- Are the two events $\{g(X) \le y\}$ and $X \le h(y)$ same?
- If they are same, then the two probabilities are equal.

Handwritten notes:
- $\{g(X) \le y\}$ and $X \le h(y)$ are circled.
- "$g$ is $\uparrow$: two events are same. If $g(x) \downarrow$ they are not same."

19 / 26

[page 47]
## Function of continuous random variables

20 / 26

[page 48]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?

[Figure: two plots. Left: an increasing curve $y = g(x)$; a dotted line at height $y$ meets the curve above $h(y)$ on the $x$-axis; caption "Event $\{X \le h(y)\}$". Right: a decreasing curve $y = g(x)$ with the same construction; caption "Event $\{X \ge h(y)\}$".]

Handwritten notes:
- $g(X) \le y$ is underlined and $\{X \le h(y)\}$ is circled; arrows connect them to the plots.
- Left plot: the axis is labelled $g(x)$ with an upward arrow (increasing); the part of the $x$-axis left of $h(y)$ is shaded, and an arrow points from it to $\{x : g(x) \le y\}$.
- Right plot: $X \le h(y)$ is written near the left part of the $x$-axis and marked with crosses (wrong region); the region right of $h(y)$ is marked, with an arrow to $g(x) \le y$ (circled).
- $X < h(y)$ written in the top-right corner.

20 / 26

[page 49]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?

[Figure: two plots. Left: an increasing curve $y = g(x)$; a dotted line at height $y$ meets the curve above $h(y)$ on the $x$-axis; caption "Event $\{X \le h(y)\}$". Right: a decreasing curve $y = g(x)$ with the same construction; caption "Event $\{X \ge h(y)\}$".]

- Same when $g$ is increasing and compliments when $g$ is decreasing.

Handwritten notes:
- $\{g(X) \le y\}$ and the caption "Event $\{X \le h(y)\}$" under the left plot are circled.

20 / 26

[page 50]
## Function of continuous random variables

21 / 26

[page 51]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?

21 / 26

[page 52]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.

21 / 26

[page 53]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 1: $g(x)$ is non-decreasing

21 / 26

[page 54]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 1: $g(x)$ is non-decreasing
- $F_Y(y) = P(g(X) \le y) = P(X \le h(y)) = F_X(h(y))$.

Handwritten notes:
- $F_Y(y)$ and $F_X(h(y))$ are underlined; an arrow links the two $\le$ signs.
- $f_Y(y) = \frac{d}{dy} F_X(h(y)) = f_X(h(y))\,(h'(y))$

21 / 26

[page 55]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 1: $g(x)$ is non-decreasing
- $F_Y(y) = P(g(X) \le y) = P(X \le h(y)) = F_X(h(y))$.
- $f_Y(y) = \frac{d}{dy}(F_X(h(y))) =$

21 / 26

[page 56]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 1: $g(x)$ is non-decreasing
- $F_Y(y) = P(g(X) \le y) = P(X \le h(y)) = F_X(h(y))$.
- $f_Y(y) = \frac{d}{dy}(F_X(h(y))) = f_X(h(y))\frac{dh}{dy}(y)$ where $\frac{dh}{dy}(y) \ge 0$ as $h$ is also non-decreasing.

Handwritten notes:
- "$g(x)$ is non-decreasing" is underlined; $f_X(h(y))\frac{dh}{dy}(y)$ is boxed; $\frac{dh}{dy}(y)$ in "where $\frac{dh}{dy}(y) \ge 0$" is double-underlined.

21 / 26

[page 57]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 1: $g(x)$ is non-decreasing
- $F_Y(y) = P(g(X) \le y) = P(X \le h(y)) = F_X(h(y))$.
- $f_Y(y) = \frac{d}{dy}(F_X(h(y))) = f_X(h(y))\frac{dh}{dy}(y)$ where $\frac{dh}{dy}(y) \ge 0$ as $h$ is also non-decreasing.
- Rewritten therefore as $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$

Handwritten notes:
- $\frac{dh}{dy}$ in the fifth bullet is underlined; $|\frac{dh}{dy}(y)|$ in the last bullet is double-underlined.

21 / 26

[page 58]
## Function of continuous random variables

22 / 26

[page 59]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?

22 / 26

[page 60]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.

22 / 26

[page 61]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 2: $g(x)$ is non-increasing

22 / 26

[page 62]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 2: $g(x)$ is non-increasing
- $F_Y(y) = P(g(X) \le y) = P(X > h(y)) = 1 - F_X(h(y))$.

Handwritten notes:
- $\{g(X) \le y\}$ is labelled $A$ and $\{X \le h(y)\}$ is labelled $B$; $B = A^c$ written next to the title.
- $X > h(y)$ is underlined.
- $f_Y(y) = f_X(h(y))\,|h'(y)|$
- $P(A) = P(B^c) = 1 - P(B)$
- $F_Y(y) = 1 - F_X(h(y))$
- $f_Y(y) = -f_X(h(y))\,h'(y)$ (the minus sign is circled)

22 / 26

[page 63]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 2: $g(x)$ is non-increasing
- $F_Y(y) = P(g(X) \le y) = P(X > h(y)) = 1 - F_X(h(y))$.
- $f_Y(y) = -\frac{d}{dy}(F_X(h(y))) =$

22 / 26

[page 64]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 2: $g(x)$ is non-increasing
- $F_Y(y) = P(g(X) \le y) = P(X > h(y)) = 1 - F_X(h(y))$.
- $f_Y(y) = -\frac{d}{dy}(F_X(h(y))) = -f_X(h(y))\frac{dh}{dy}(y)$ where $\frac{dh}{dy}(y) \le 0$ as $h$ is non-increasing as well.

Handwritten notes:
- "non-increasing" is underlined; the minus sign and $\frac{dh}{dy}(y)$ in $-f_X(h(y))\frac{dh}{dy}(y)$ are circled; "$\frac{dh}{dy}(y) \le 0$" is circled and underlined.
- $= f_X(h(y))\left|\frac{dh(y)}{dy}\right|$

22 / 26

[page 65]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 2: $g(x)$ is non-increasing
- $F_Y(y) = P(g(X) \le y) = P(X > h(y)) = 1 - F_X(h(y))$.
- $f_Y(y) = -\frac{d}{dy}(F_X(h(y))) = -f_X(h(y))\frac{dh}{dy}(y)$ where $\frac{dh}{dy}(y) \le 0$ as $h$ is non-increasing as well.
- Rewritten therefore as $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$. $\square$

Handwritten notes:
- $|\frac{dh}{dy}(y)|$ in the last bullet is double-underlined.

22 / 26

[page 66]
## Function of continuous random variables

- Are the two events $\{g(X) \le y\}$ and $\{X \le h(y)\}$ same ?
- Same when $g$ is increasing and compliments when $g$ is decreasing.
- CASE 2: $g(x)$ is non-increasing
- $F_Y(y) = P(g(X) \le y) = P(X > h(y)) = 1 - F_X(h(y))$.
- $f_Y(y) = -\frac{d}{dy}(F_X(h(y))) = -f_X(h(y))\frac{dh}{dy}(y)$ where $\frac{dh}{dy}(y) \le 0$ as $h$ is non-increasing as well.
- Rewritten therefore as $f_Y(y) = f_X(h(y))|\frac{dh}{dy}(y)|$. $\square$

HW: What about the case when $g$ is not monotone ?

22 / 26

[page 67]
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

[page 68]
## Induced measure $P_X$ and CDF

Handwritten notes:
- $X : \Omega \to \Omega'$
- option 1: $\Omega' = \{a_1, a_2, a_3\}$
- op 2: $\Omega' \in \mathbb{R}$
- [Handwritten sketch, left: axes labelled $F_X(x)$ with points $a_3$, $a_1$, $a_2$ on the horizontal axis; jumps labelled $p_3$, then [unclear: possibly $p_3 + p_1$], then $1$.]
- $P(X \le a_3)$ [unclear: the subscript is overwritten]
- [Handwritten sketch, right: a staircase CDF with steps at heights $p_3$, [unclear: possibly $p_3 + p_1$] and $1$.]

23 / 26
