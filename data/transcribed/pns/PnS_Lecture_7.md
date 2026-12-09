# PnS Lecture 7

Note: this PDF has a text layer, but the lecturer's handwritten ink is only in the page images. This file transcribes both. Each page gives the printed slide text first, then the ink under "Handwritten notes:". Many pages are build-up steps of the same slide, so the printed text repeats from page to page.

[page 1]
## MA 6.101 Probability and Statistics

Tejas Bodas

Assistant Professor, IIIT Hyderabad

1 / 26

[page 2]
## Induced measure $P_X$ and CDF

2 / 26

[page 3]
## Induced measure $P_X$ and CDF

- Consider a random variable $X$ that maps $(\Omega, \mathcal{F}, \mathbb{P})$ to $(\mathbb{R}, \mathcal{B}(\mathbb{R}), P_X)$

Handwritten notes:
- A tick over $\mathcal{F}$ and an underline under $\mathcal{B}(\mathbb{R})$.
- $F_X(x_1) = \sum_{x \leq x_1} P_X(x_1)$
- An arrow from $F_X(x_1)$ down to $P_X((-\infty, x_1])$, and from there down to $\mathbb{P}(\{\omega \in \Omega : X(\omega) \in [-\infty, x_1]\})$.
- $(-\infty, x_1] \in \mathcal{B}(\mathbb{R})$

2 / 26

[page 4]
## Induced measure $P_X$ and CDF

- Consider a random variable $X$ that maps $(\Omega, \mathcal{F}, \mathbb{P})$ to $(\mathbb{R}, \mathcal{B}(\mathbb{R}), P_X)$
- We define the cumulative distribution function (CDF) by $F_X(x) = \mathbb{P}\{\omega \in \Omega : X(\omega) \leq x\}$.

Handwritten notes:
- The CDF definition $F_X(x) = \mathbb{P}\{\omega \in \Omega : X(\omega) \leq x\}$ is circled.

2 / 26

[page 5]
## Induced measure $P_X$ and CDF

- Consider a random variable $X$ that maps $(\Omega, \mathcal{F}, \mathbb{P})$ to $(\mathbb{R}, \mathcal{B}(\mathbb{R}), P_X)$
- We define the cumulative distribution function (CDF) by $F_X(x) = \mathbb{P}\{\omega \in \Omega : X(\omega) \leq x\}$.
- $F_X(x)$ can also be expressed using induced measure $P_X$.

2 / 26

[page 6]
## Induced measure $P_X$ and CDF

- Consider a random variable $X$ that maps $(\Omega, \mathcal{F}, \mathbb{P})$ to $(\mathbb{R}, \mathcal{B}(\mathbb{R}), P_X)$
- We define the cumulative distribution function (CDF) by $F_X(x) = \mathbb{P}\{\omega \in \Omega : X(\omega) \leq x\}$.
- $F_X(x)$ can also be expressed using induced measure $P_X$.
- Since the domain of $P_X$ is $\mathcal{B}(\mathbb{R})$,

2 / 26

[page 7]
## Induced measure $P_X$ and CDF

- Consider a random variable $X$ that maps $(\Omega, \mathcal{F}, \mathbb{P})$ to $(\mathbb{R}, \mathcal{B}(\mathbb{R}), P_X)$
- We define the cumulative distribution function (CDF) by $F_X(x) = \mathbb{P}\{\omega \in \Omega : X(\omega) \leq x\}$.
- $F_X(x)$ can also be expressed using induced measure $P_X$.
- Since the domain of $P_X$ is $\mathcal{B}(\mathbb{R})$, $\mathcal{B}(\mathbb{R})$ is made up of sets of the form $(-\infty, a]$ for $a \in \mathbb{R}$.

2 / 26

[page 8]
## Induced measure $P_X$ and CDF

- Consider a random variable $X$ that maps $(\Omega, \mathcal{F}, \mathbb{P})$ to $(\mathbb{R}, \mathcal{B}(\mathbb{R}), P_X)$
- We define the cumulative distribution function (CDF) by $F_X(x) = \mathbb{P}\{\omega \in \Omega : X(\omega) \leq x\}$.
- $F_X(x)$ can also be expressed using induced measure $P_X$.
- Since the domain of $P_X$ is $\mathcal{B}(\mathbb{R})$, $\mathcal{B}(\mathbb{R})$ is made up of sets of the form $(-\infty, a]$ for $a \in \mathbb{R}$.
- $F_X(x) = P_X((-\infty, x]) = \mathbb{P}\{\omega \in \Omega : X(\omega) \leq x\}$.

Handwritten notes:
- "$F_X(x)$" and "$\mathbb{P}$" written next to the title.
- The last bullet is boxed and $(-\infty$ is circled.
- Two arrows from $F_X(x)$: one labelled "Discrete r.v: $F_X(\cdot)$ is discontinuous", the other labelled "Conti r.v".

2 / 26

[page 9]
## Induced measure $P_X$ and CDF

- Consider a random variable $X$ that maps $(\Omega, \mathcal{F}, \mathbb{P})$ to $(\mathbb{R}, \mathcal{B}(\mathbb{R}), P_X)$
- We define the cumulative distribution function (CDF) by $F_X(x) = \mathbb{P}\{\omega \in \Omega : X(\omega) \leq x\}$.
- $F_X(x)$ can also be expressed using induced measure $P_X$.
- Since the domain of $P_X$ is $\mathcal{B}(\mathbb{R})$, $\mathcal{B}(\mathbb{R})$ is made up of sets of the form $(-\infty, a]$ for $a \in \mathbb{R}$.
- $F_X(x) = P_X((-\infty, x]) = \mathbb{P}\{\omega \in \Omega : X(\omega) \leq x\}$.
- This is a general definition of CDF (applicable for both continuous or discrete).

2 / 26

[page 10]
## Continuous random variables

(Section-divider slide, title in red.)

Handwritten notes:
- "$F_X(\cdot)$ is continuous $f^n$"
- [Handwritten sketch: a staircase CDF with jumps at 1, 2, 3, 4. Each jump is circled and labelled "discont.". A smooth S-shaped curve is drawn through the steps. An arrow along the x-axis points to the right.]

2 / 26

[page 11]
## Continuous random variables

3 / 26

[page 12]
## Continuous random variables

- A random variable defined on $\mathbb{R}$ is discrete, if $F_X(\cdot)$ is piecewise constant.

3 / 26

[page 13]
## Continuous random variables

- A random variable defined on $\mathbb{R}$ is discrete, if $F_X(\cdot)$ is piecewise constant.
- A random variable defined on $\mathbb{R}$ is continuous, if $F_X(\cdot)$ is a continuous function.

3 / 26

[page 14]
## Continuous random variables

- A random variable defined on $\mathbb{R}$ is discrete, if $F_X(\cdot)$ is piecewise constant.
- A random variable defined on $\mathbb{R}$ is continuous, if $F_X(\cdot)$ is a continuous function.
- Note that in general, a continuous function say $F_X(\cdot)$ need not be differentiable.

3 / 26

[page 15]
## Continuous random variables

- A random variable defined on $\mathbb{R}$ is discrete, if $F_X(\cdot)$ is piecewise constant.
- A random variable defined on $\mathbb{R}$ is continuous, if $F_X(\cdot)$ is a continuous function.
- Note that in general, a continuous function say $F_X(\cdot)$ need not be differentiable.
- But in this course, we will only consider continuous random variables for which $F_X(\cdot)$ is continuous as well as differentiable.

Handwritten notes:
- "$F_X(\cdot)$ is continuous" and "differentiable" are underlined.

3 / 26

[page 16]
## Continuous random variables

- A random variable defined on $\mathbb{R}$ is discrete, if $F_X(\cdot)$ is piecewise constant.
- A random variable defined on $\mathbb{R}$ is continuous, if $F_X(\cdot)$ is a continuous function.
- Note that in general, a continuous function say $F_X(\cdot)$ need not be differentiable.
- But in this course, we will only consider continuous random variables for which $F_X(\cdot)$ is continuous as well as differentiable.
- Examples of Continuous random variables

Handwritten notes:
- $F_X(x) = x$ (circled)
- $\frac{d}{dx}F_X(x) = \lim_{h \to 0} \ldots$ (left unfinished)
- $F_X(x_1) = P_X((-\infty, x_1]) = x_1$
- [Handwritten sketch: the interval from 0 to 1 on a number line with a point $x_1$ marked; the part from 0 to $x_1$ is shaded.] Next to it: $\frac{x_1}{1}$.

3 / 26

[page 17]
## Continuous random variables

- A random variable defined on $\mathbb{R}$ is discrete, if $F_X(\cdot)$ is piecewise constant.
- A random variable defined on $\mathbb{R}$ is continuous, if $F_X(\cdot)$ is a continuous function.
- Note that in general, a continuous function say $F_X(\cdot)$ need not be differentiable.
- But in this course, we will only consider continuous random variables for which $F_X(\cdot)$ is continuous as well as differentiable.
- Examples of Continuous random variables
  1. Pick a number uniformly from $[a, b]$.

Handwritten notes:
- $\frac{d}{dx}F_X(x) = \lim_{h \to 0} \frac{F(x+h) - F(x)}{h} = 1$
- "prob density function" $\leftarrow f_X(x) = \frac{d}{dx}F_X(x)$
- $\frac{P_X((-\infty, x+h]) - P_X((-\infty, x])}{h}$, with the two sets labelled $A$ and $B$.
- $P(A) - P(B) = P(B \cap A^c)$
- [Handwritten sketch: a number line with the small interval from $x$ to $x+h$ circled.]

3 / 26

[page 18]
## Continuous random variables

- A random variable defined on $\mathbb{R}$ is discrete, if $F_X(\cdot)$ is piecewise constant.
- A random variable defined on $\mathbb{R}$ is continuous, if $F_X(\cdot)$ is a continuous function.
- Note that in general, a continuous function say $F_X(\cdot)$ need not be differentiable.
- But in this course, we will only consider continuous random variables for which $F_X(\cdot)$ is continuous as well as differentiable.
- Examples of Continuous random variables
  1. Pick a number uniformly from $[a, b]$.
  2. Level of water in a dam or pending workload on a server.

Handwritten notes:
- $P(X \in (x, x+h]) = \int_x^{x+h} 1\, dx = h$
- [Handwritten sketch: the uniform pdf $f_X(x)$, of height 1 on $[0, 1]$, with a thin strip from $x$ to $x+h$ marked.]

3 / 26

[page 19]
## Continuous random variables

4 / 26

[page 20]
## Continuous random variables

- Associated with a continuous random variable is a probability density function (pdf) $f_X(x)$ for all $x \in \mathbb{R}$.

4 / 26

[page 21]
## Continuous random variables

- Associated with a continuous random variable is a probability density function (pdf) $f_X(x)$ for all $x \in \mathbb{R}$. Its unit is probability per unit length and is defined as

$$f_X(x) := \lim_{\Delta \to 0^+} \frac{P(x < X \leq x + \Delta)}{\Delta}$$

Handwritten notes:
- The numerator $P(x < X \leq x + \Delta)$ is overlined and set equal to $F(x + \Delta) - F(x)$.

4 / 26

[page 22]
## Continuous random variables

- Associated with a continuous random variable is a probability density function (pdf) $f_X(x)$ for all $x \in \mathbb{R}$. Its unit is probability per unit length and is defined as

$$\begin{aligned}
f_X(x) &:= \lim_{\Delta \to 0^+} \frac{P(x < X \leq x + \Delta)}{\Delta} \\
&= \lim_{\Delta \to 0^+} \frac{F_X(x + \Delta) - F_X(x)}{\Delta}
\end{aligned}$$

4 / 26

[page 23]
## Continuous random variables

- Associated with a continuous random variable is a probability density function (pdf) $f_X(x)$ for all $x \in \mathbb{R}$. Its unit is probability per unit length and is defined as

$$\begin{aligned}
f_X(x) &:= \lim_{\Delta \to 0^+} \frac{P(x < X \leq x + \Delta)}{\Delta} \\
&= \lim_{\Delta \to 0^+} \frac{F_X(x + \Delta) - F_X(x)}{\Delta} \\
&= \frac{dF_X(x)}{dx} (\text{ if derivative exists}).
\end{aligned}$$

- Equivalently we have $F_X(x) = \int_{u=-\infty}^{x} f_X(u) du$.

Handwritten notes:
- [Handwritten sketch: the uniform pdf $f_X(x)$, a box of height 1 from 0 to 1.]
- "$x \in \mathbb{R}$", "$f_X(x)$"
- $f_X(x) = 1$ for $x \in [0, 1]$, $= 0$ for $x \notin [0, 1]$
- Next to the last bullet: $= \int_0^x f_X(u)\, du$ for $x \leq 1$.
- $f_X(x)$, $F_X(x)$, $u = -\infty$ and $f_X(u)$ are underlined.

4 / 26

[page 24]
## Continuous random variables

- Associated with a continuous random variable is a probability density function (pdf) $f_X(x)$ for all $x \in \mathbb{R}$. Its unit is probability per unit length and is defined as

$$\begin{aligned}
f_X(x) &:= \lim_{\Delta \to 0^+} \frac{P(x < X \leq x + \Delta)}{\Delta} \\
&= \lim_{\Delta \to 0^+} \frac{F_X(x + \Delta) - F_X(x)}{\Delta} \\
&= \frac{dF_X(x)}{dx} (\text{ if derivative exists}).
\end{aligned}$$

- Equivalently we have $F_X(x) = \int_{u=-\infty}^{x} f_X(u) du$.

4 / 26

[page 25]
## Properties of pdf

Handwritten notes:
- "Can pdf value at any $x$ exceed 1?"
- $f_X(x_1) \geq 1$; $X \in [0, 1/2]$ uniformly.
- [Handwritten sketch: the pdf $f_X(x)$ of height 2 on $[0, 1/2]$, with the part from 0 to $1/4$ hatched.]
- $P(X \in [0, 1/4]) = 1/2$
- $= P(X \in [-\infty, 1/4])$
- $= \int_0^{1/4} f_X(x)\, dx$
- $= \int_0^{1/4} c\, dx = 1/2$

5 / 26

[page 26]
## Properties of pdf

- $P_X(\mathbb{R}) = \int_{u=-\infty}^{\infty} f_X(u) du = 1$.

Handwritten notes:
- $f_X(u)$ is double-underlined.

5 / 26

[page 27]
## Properties of pdf

- $P_X(\mathbb{R}) = \int_{u=-\infty}^{\infty} f_X(u) du = 1$.
- $P_X([a, b]) = F_X(b) - F_X(a) = \int_a^b f_X(u) du$.

Handwritten notes:
- $P_X([a, b])$ and $F_X(b) - F_X(a)$ are boxed.
- [Handwritten sketch: a number line with the interval from $a$ to $b$ bracketed and an arrow pointing to it.]
- $F_X(b) - F_X(a) = \int_{-\infty}^{b} f_X(u)\, du - \int_{-\infty}^{a} f_X(u)\, du = \int_a^b f_X(u)\, du$
- $A := X \in [0, b]$, $B := X \in [0, a)$
- $P(A \cap B^c) = P[X \in [a, b]]$

5 / 26

[page 28]
## Properties of pdf

- $P_X(\mathbb{R}) = \int_{u=-\infty}^{\infty} f_X(u) du = 1$.
- $P_X([a, b]) = F_X(b) - F_X(a) = \int_a^b f_X(u) du$. (Area under the curve)

Handwritten notes:
- [Handwritten sketch: a number line with the small interval from $x$ to $x + \Delta$ circled.]
- $\frac{d}{dx}F_X(x) = \lim_{\Delta \to 0} \frac{F(x + \Delta) - F(x)}{\Delta}$
- $P(X \in [a_1, a_2]) = \int_{a_1}^{a_2} f_X(x)\, dx$
- [Handwritten sketch: an irregular pdf curve $f_X(x)$ over the real line with a tall narrow peak, points $a_1$ and $a_2$ marked on the axis, small intervals $\Delta$ marked with arrows, and an arrow from $X$ to the axis.]

5 / 26

[page 29]
## Properties of pdf

- $P_X(\mathbb{R}) = \int_{u=-\infty}^{\infty} f_X(u) du = 1$.
- $P_X([a, b]) = F_X(b) - F_X(a) = \int_a^b f_X(u) du$. (Area under the curve)
- In general, for any $B \subseteq \mathbb{R}$, $P_X(B) = \int_{u \in B} f_X(u) du$.

Handwritten notes:
- "$\in \mathcal{B}(\mathbb{R})$" written above $B$, with an arrow to the $B$ in $P_X(B)$.
- $B \subseteq \mathbb{R}$, $P_X(B)$, $u \in B$ and $f_X(u)$ are underlined.

5 / 26

[page 30]
## Properties of pdf

- $P_X(\mathbb{R}) = \int_{u=-\infty}^{\infty} f_X(u) du = 1$.
- $P_X([a, b]) = F_X(b) - F_X(a) = \int_a^b f_X(u) du$. (Area under the curve)
- In general, for any $B \subseteq \mathbb{R}$, $P_X(B) = \int_{u \in B} f_X(u) du$.
- $P_X(\{a\}) = 0$. (no mass at any point)

Handwritten notes:
- $f_X(x)\Delta \approx P(x)$, with a sketch of a thin strip of width $\Delta$ at the point $x$ on a number line.

5 / 26

[page 31]
## Properties of pdf

- $P_X(\mathbb{R}) = \int_{u=-\infty}^{\infty} f_X(u) du = 1$.
- $P_X([a, b]) = F_X(b) - F_X(a) = \int_a^b f_X(u) du$. (Area under the curve)
- In general, for any $B \subseteq \mathbb{R}$, $P_X(B) = \int_{u \in B} f_X(u) du$.
- $P_X(\{a\}) = 0$. (no mass at any point)
- $P_X([a, b]) = P_X((a, b)) = P_X([a, b)) = P_X((a, b])$

Handwritten notes:
- "pmf" and "pdf" written next to the title.
- A cross mark next to the last bullet; each of its four terms is underlined.

5 / 26

[page 32]
## Mean, Variance, Moments

6 / 26

[page 33]
## Mean, Variance, Moments

- $E[X] = \int_{-\infty}^{\infty} u f_X(u) du$

6 / 26

[page 34]
## Mean, Variance, Moments

- $E[X] = \int_{-\infty}^{\infty} u f_X(u) du$
- $E[X^n] = \int_{-\infty}^{\infty} u^n f_X(u) du$

6 / 26

[page 35]
## Mean, Variance, Moments

- $E[X] = \int_{-\infty}^{\infty} u f_X(u) du$
- $E[X^n] = \int_{-\infty}^{\infty} u^n f_X(u) du$
- $E[g(X)] = \int_{-\infty}^{\infty} g(u) f_X(u) du$

6 / 26

[page 36]
## Mean, Variance, Moments

- $E[X] = \int_{-\infty}^{\infty} u f_X(u) du$
- $E[X^n] = \int_{-\infty}^{\infty} u^n f_X(u) du$
- $E[g(X)] = \int_{-\infty}^{\infty} g(u) f_X(u) du$
- $Var[X] = E[g(X)]$ where $g(x) = (x - E[X])^2$.

Handwritten notes:
- An arrow from $\sum x P_X(x)$ (the discrete version) to the $E[X]$ formula.
- $u^n$, $g(X)$ and $Var[X]$ are underlined.
- $Var(X) = E[X^2] - (E[X])^2$

6 / 26

[page 37]
## Mean, Variance, Moments

- $E[X] = \int_{-\infty}^{\infty} u f_X(u) du$
- $E[X^n] = \int_{-\infty}^{\infty} u^n f_X(u) du$
- $E[g(X)] = \int_{-\infty}^{\infty} g(u) f_X(u) du$
- $Var[X] = E[g(X)]$ where $g(x) = (x - E[X])^2$.
- For $Y = aX + b$, $E[Y] = aE[X] + b$.

Handwritten notes:
- $Y = aX + b$ is boxed, with $a$ and $b$ circled and an arrow to "$U[0, 1]$".
- $f_X(x)$, $f_Y(y)$; $Y = aX + b$ with $X$ circled; $X \sim U[0, 1]$.
- [Handwritten sketches: the $U[0, 1]$ pdf (a box of height 1 from 0 to 1), and below it its CDF $F_X(x) = x$, rising from 0 to 1 on $[0, 1]$ and flat after.]
- $f_Y(y) = \frac{dF_Y(y)}{dy}$
- $F_Y(y) = P(Y \leq y) = P(aX + b \leq y) = P\left(X \leq \frac{y - b}{a}\right) = F_X\left(\frac{y - b}{a}\right)$ for $a \geq 0$
- If $a < 0$: $P\left(X > \frac{y - b}{a}\right) = 1 - P\left(X \leq \frac{y - b}{a}\right)$

6 / 26

[page 38]
## Mean, Variance, Moments

- $E[X] = \int_{-\infty}^{\infty} u f_X(u) du$
- $E[X^n] = \int_{-\infty}^{\infty} u^n f_X(u) du$
- $E[g(X)] = \int_{-\infty}^{\infty} g(u) f_X(u) du$
- $Var[X] = E[g(X)]$ where $g(x) = (x - E[X])^2$.
- For $Y = aX + b$, $E[Y] = aE[X] + b$.
- For $Y = aX + b$, $F_Y(y) = F_X(\frac{y - b}{a})$

6 / 26

[page 39]
## Mean, Variance, Moments

- $E[X] = \int_{-\infty}^{\infty} u f_X(u) du$
- $E[X^n] = \int_{-\infty}^{\infty} u^n f_X(u) du$
- $E[g(X)] = \int_{-\infty}^{\infty} g(u) f_X(u) du$
- $Var[X] = E[g(X)]$ where $g(x) = (x - E[X])^2$.
- For $Y = aX + b$, $E[Y] = aE[X] + b$.
- For $Y = aX + b$, $F_Y(y) = F_X(\frac{y - b}{a})$ when $a \geq 0$.

6 / 26

[page 40]
## Mean, Variance, Moments

- $E[X] = \int_{-\infty}^{\infty} u f_X(u) du$
- $E[X^n] = \int_{-\infty}^{\infty} u^n f_X(u) du$
- $E[g(X)] = \int_{-\infty}^{\infty} g(u) f_X(u) du$
- $Var[X] = E[g(X)]$ where $g(x) = (x - E[X])^2$.
- For $Y = aX + b$, $E[Y] = aE[X] + b$.
- For $Y = aX + b$, $F_Y(y) = F_X(\frac{y - b}{a})$ when $a \geq 0$.
- For $Y = aX + b$ and $a < 0$, $F_Y(y) = 1 - F_X(\frac{y - b}{a})$.

Handwritten notes:
- "$a < 0$" circled: $\frac{d}{dy}\left(1 - F_X\left(\frac{y - b}{a}\right)\right) = -\frac{dF_X(u)}{du}\frac{du}{dy} = \left(\frac{-1}{a}\right) f_X\left(\frac{y - b}{a}\right)$ (the result is circled, with $\frac{-1}{a}$ circled again).
- [Handwritten sketch: a generic CDF $F_X(\cdot)$ rising from 0 to 1.]
- $\frac{d}{dy}\left(\frac{y - b}{a}\right)$
- $f_Y(y) = \frac{d}{dy}F_X\left(\frac{y - b}{a}\right) = \frac{dF_X(u)}{du}\frac{du}{dy} = f_X\left(\frac{y - b}{a}\right)\frac{1}{a}$
- A $\frac{d}{dy}$ is written in front of $F_Y(y)$ in the $a \geq 0$ bullet; $F_X(\frac{y - b}{a})$ and $1 - F_X(\frac{y - b}{a})$ are circled; $a < 0$ and $F_Y(y)$ are underlined.
- $a > 0$: $f_Y(y) = f_X\left(\frac{y - b}{a}\right)\frac{1}{a}$

6 / 26

[page 41]
## Standard Examples

(Section-divider slide, title in red.)

6 / 26

[page 42]
## Uniform random variable ($U[a, b]$)

Handwritten notes:
- "$(U[a, b])$" in the title is boxed.

7 / 26

[page 43]
## Uniform random variable ($U[a, b]$)

- This is a real valued r.v.

7 / 26

[page 44]
## Uniform random variable ($U[a, b]$)

- This is a real valued r.v.
- Its pdf $f_X(x) = \frac{1}{b-a}$ for all $x \in [a, b]$.

Handwritten notes:
- [Handwritten sketch: a pdf of height 2 on $[0, 1/2]$, hatched.] $f_X(x) = 2$.
- $\frac{1}{b-a}$ is circled, with "1/2" and "$= 0$" written below it.
- [Handwritten sketch: the $U[a, b]$ pdf, a box of height $\frac{1}{b-a}$ from $a$ to $b$, with the width marked "$b - a$".]

7 / 26

[page 45]
## Uniform random variable ($U[a, b]$)

- This is a real valued r.v.
- Its pdf $f_X(x) = \frac{1}{b-a}$ for all $x \in [a, b]$.
- Its CDF is given by

7 / 26

[page 46]
## Uniform random variable ($U[a, b]$)

- This is a real valued r.v.
- Its pdf $f_X(x) = \frac{1}{b-a}$ for all $x \in [a, b]$.
- Its CDF is given by $F_X(x) = \begin{cases} 0 \text{ for } x < a \\ \frac{x-a}{b-a} \text{ for } x \in [a, b] \\ 1 \text{ otherwise.} \end{cases}$

Handwritten notes:
- "$x < a$" is underlined and $\frac{x-a}{b-a}$ is circled.
- [Handwritten sketch: the CDF $F_X$, flat at 0 before $a$, rising linearly from $a$ to $b$, then flat.]

7 / 26

[page 47]
## Uniform random variable ($U[a, b]$)

- This is a real valued r.v.
- Its pdf $f_X(x) = \frac{1}{b-a}$ for all $x \in [a, b]$.
- Its CDF is given by $F_X(x) = \begin{cases} 0 \text{ for } x < a. \\ \frac{x-a}{b-a} \text{ for } x \in [a, b] \\ 1 \text{ otherwise.} \end{cases}$
- HW: Verify $E[X] = \frac{a+b}{2}$ and $Var(X) = \frac{(b-a)^2}{12}$

Handwritten notes:
- $\int_a^b u f_U(u)\, du = \int_a^b u^2\, du$
- $\frac{a+b}{2}$ and the 12 in $\frac{(b-a)^2}{12}$ are circled; the variance is underlined.

7 / 26

[page 48]
## $U[a, b]$

[Figure: left, the CDF $F(x)$ of $U[a, b]$: 0 up to $a$, rising linearly to 1 at $b$, then constant at 1. Right, the pdf $f(x)$: constant at $\frac{1}{b-a}$ between $a$ and $b$, and 0 elsewhere.]

Handwritten notes:
- "$U[a, b]$" in the title is circled and "$U[0, 1]$" is written and circled next to it.
- $\{H: 1/2,\ T: 1/2\}$, with a sketch of $[0, 1]$ split into an "H" half and a "T" half.
- [Handwritten sketch: $[0, 1]$ split into six equal parts at $1/6, 2/6, \ldots, 1$, labelled 1 to 6 (a die), with the 4th and 6th parts shaded.]

8 / 26

[page 49]
## Exponential random variable ($Exp(\lambda)$)

9 / 26

[page 50]
## Exponential random variable ($Exp(\lambda)$)

- This is a non-negative r.v. with parameter $\lambda$.

Handwritten notes:
- "$X \geq 0$", "$\lambda$"

9 / 26

[page 51]
## Exponential random variable ($Exp(\lambda)$)

- This is a non-negative r.v. with parameter $\lambda$.
- Its pdf $f_X(x) = \lambda e^{-\lambda x}$ for $x \geq 0$.

Handwritten notes:
- $f_X(x) = \lambda e^{-\lambda x}$ is boxed and $\lambda e^{-\lambda x}$ is circled.
- [Handwritten sketch: several decaying exponential pdf curves starting at different heights on the y-axis, with $\lambda$ marking the starting height.]

9 / 26

[page 52]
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

[page 53]
## Exponential random variable ($Exp(\lambda)$)

- This is a non-negative r.v. with parameter $\lambda$.
- Its pdf $f_X(x) = \lambda e^{-\lambda x}$ for $x \geq 0$.
- Its CDF is given by $F_X(x) = 1 - e^{-\lambda x}$ for $x \geq 0$.

Handwritten notes:
- $E[X] = \int_{-\infty}^{\infty} x f_X(x)\, dx$
- $E[X] = \lambda \int_0^\infty x e^{-\lambda x}\, dx = 1/\lambda$ (the integral is boxed)

9 / 26

[page 54]
## Exponential random variable ($Exp(\lambda)$)

- This is a non-negative r.v. with parameter $\lambda$.
- Its pdf $f_X(x) = \lambda e^{-\lambda x}$ for $x \geq 0$.
- Its CDF is given by $F_X(x) = 1 - e^{-\lambda x}$ for $x \geq 0$.
- $E[X] = \frac{1}{\lambda}$ and $Var(X) = \frac{1}{\lambda^2}$

Handwritten notes:
- $Y = aX + b$ with $X \sim \text{Exp}(\lambda)$; find $f_Y(y)$.
- $\frac{1}{\lambda^2}$ is double-underlined.

9 / 26

[page 55]
## Exponential random variable ($Exp(\lambda)$)

- This is a non-negative r.v. with parameter $\lambda$.
- Its pdf $f_X(x) = \lambda e^{-\lambda x}$ for $x \geq 0$.
- Its CDF is given by $F_X(x) = 1 - e^{-\lambda x}$ for $x \geq 0$.
- $E[X] = \frac{1}{\lambda}$ and $Var(X) = \frac{1}{\lambda^2}$
- $E[X^n] = \frac{n!}{\lambda^n}$

9 / 26

[page 56]
## $Exp(\lambda)$

[Figure: left, CDF curves $P(X \leq x)$ for $\lambda = 0.5, 1, 1.5$ on $x \in [0, 5]$, all rising from 0 toward 1, faster for larger $\lambda$. Right, pdf curves $P(x)$ for the same $\lambda$ values, starting at $0.5$, $1.0$ and $1.5$ at $x = 0$ and decaying.]

Handwritten notes:
- "cdf" over the left plot and "pdf" over the right plot.
- Tick marks at 0.5, 1.00 and 1.50 on the pdf y-axis, where the curves start.

10 / 26

[page 57]
## Significance of Exponential r.v.

11 / 26

[page 58]
## Significance of Exponential r.v.

- Building blocks for Continuous time Markov Chains.

11 / 26

[page 59]
## Significance of Exponential r.v.

- Building blocks for Continuous time Markov Chains.
- Demonstrate memory-less property.

Handwritten notes:
- $P(X > t_1 + t_2 \mid X > t_1) = P(X > t_2)$, with $P(X > t_2) \to e^{-\lambda t_2}$
- $A = \{X > t_1 + t_2\}$, $B = \{X > t_1\}$
- $P(X > t_2) = e^{-\lambda t_2}$ (circled)
- $A \Rightarrow B$, $A \subseteq B$
- $P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{P(X > t_1 + t_2)}{P(X > t_1)} = \frac{e^{-(t_1 + t_2)\lambda}}{e^{-t_1\lambda}} = e^{-\lambda t_2}$
- [Handwritten sketch: a timeline with a person waiting at a point, with arrival marks before and after, labelled "Exp($\lambda$)".]

11 / 26

[page 60]
## Significance of Exponential r.v.

- Building blocks for Continuous time Markov Chains.
- Demonstrate memory-less property.
- $P(X > a + h | X > a) =$

11 / 26

[page 61]
## Significance of Exponential r.v.

- Building blocks for Continuous time Markov Chains.
- Demonstrate memory-less property.
- $P(X > a + h | X > a) = \frac{e^{-\lambda(a+h)}}{e^{-\lambda(a)}} = e^{-\lambda(h)} = P(X > h)$.

11 / 26

[page 62]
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
