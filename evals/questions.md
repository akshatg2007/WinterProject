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

**Sources:** pns/PnS_Lecture_6#p11, pns/PnS_Lecture_18#p4

## pns-002 · multi-slide
**Question:** Which distributions in the course have the memoryless property, and what does that property say?

**Answer:** The geometric (discrete) and the exponential (continuous) distributions.
Geometric: $P(N > k + m \mid N > k) = P(N > m)$.
Exponential: $P(X > a + h \mid X > a) = \frac{e^{-\lambda(a+h)}}{e^{-\lambda a}} = e^{-\lambda h} = P(X > h)$.
How long you have already waited doesn't change the distribution of the remaining wait.

**Sources:** pns/PnS_Lecture_6#p10, pns/PnS_Lecture_7#p59, pns/PnS_Lecture_7#p61, pns/PnS_Lecture_7#p62, pns/PnS_Lecture_7#p60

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

**Sources:** pns/PnS_Lecture_8#p39, pns/PnS_Lecture_8#p40, pns/PnS_Lecture_8#p41, pns/PnS_Lecture_8#p42, pns/PnS_Lecture_8#p43, pns/PnS_Lecture_8#p44, pns/PnS_Lecture_8#p45, pns/PnS_Lecture_8#p46, pns/PnS_Lecture_8#p37, pns/PnS_Lecture_8#p66, pns/PnS_Lecture_8#p67, pns/PnS_Lecture_19#p4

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

**Sources:** pns/PnS_Lecture_16#p2, pns/PnS_Lecture_16#p3

## pns-012 · definition
**Question:** State the central limit theorem.

**Answer:** For i.i.d. $X_i$ with mean $\mu$ and variance $0 < \sigma^2 < \infty$, with
$\hat{\mu}_n = \frac{1}{n}\sum_{i=1}^n X_i$, the standardized mean
$\frac{\hat{\mu}_n - \mu}{\sigma / \sqrt{n}}$ converges in distribution to $\mathcal{N}(0, 1)$,
whatever the distribution of the $X_i$.

**Sources:** pns/PnS_Lecture_18#p8, pns/PnS_Lecture_18#p7, pns/PnS_Lecture_8#p18, pns/PnS_Lecture_8#p19, pns/PnS_Lecture_8#p20, pns/PnS_Lecture_8#p21, pns/PnS_Lecture_8#p23

## pns-013 · definition
**Question:** What does Markov's inequality say and when can it be used?

**Answer:** For a non-negative random variable $X$ and $a > 0$: $P(X \ge a) \le \frac{E[X]}{a}$.
It only applies to non-negative random variables and bounds tail probabilities.

**Sources:** pns/PnS_Lecture_22#p2, pns/PnS_Lecture_22#p4

## pns-014 · formula
**Question:** How does the mean squared error of an estimator split into bias and variance?

**Answer:** $MSE(\hat{\Theta}) = E[(\hat{\Theta} - \theta^*)^2] = Var(\hat{\Theta}) + Bias(\hat{\Theta})^2$,
so a slightly biased estimator can have lower MSE if its variance is much lower.

**Sources:** pns/PnS_Lecture_21#p8, pns/PnS_Lecture_22#p1

## pns-015 · concept
**Question:** Give an example of an estimator that is biased but still consistent.

**Answer:** For $X_i \sim \mathcal{N}(\mu, \sigma^2)$, $\hat{\mu}'_n = \frac{1}{n}\sum_{i=1}^n X_i + \frac{1}{n}$
has bias $\frac{1}{n}$, but $\hat{\mu}'_n \xrightarrow{p} \mu$ as $n \to \infty$.

**Sources:** pns/PnS_Lecture_22#p12, pns/PnS_Lecture_22#p11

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

Drafts written from sampled chunks of the lecture slides and OSTEP (`sample_chunks.py`, seed 1),
with extra sources found by `find_sources.py`. Network questions also cite the networking
textbook (`osn/book/OSN_Textbook_-_...`).

## osn-001 · definition
**Question:** What is a page fault, and why is it called a "fault" when the memory access is perfectly legal?

**Answer:** A page fault happens when a process accesses a legal page that is not currently in physical
memory; the OS's page-fault handler then services it (brings the page in). It is really a "page miss",
but the hardware can't handle it itself and raises an exception, the same mechanism used for illegal
accesses, which is probably why it's called a fault.

**Sources:** osn/OSN_Lecture_13_-_Smaller_Page_Tables_and_Beyond_Physical_Memory#p35, osn/OSN_Lecture_13_-_Smaller_Page_Tables_and_Beyond_Physical_Memory#p40, osn/book/OSTEP_21_Swapping_Mechanisms#p4

## osn-002 · concept
**Question:** In real MLFQ schedulers, how can a user influence a job's priority, and does the OS have to listen?

**Answer:** With the `nice` command, which raises or lowers a job's priority. It is only a hint the OS
need not obey. Real systems tune MLFQ differently: Solaris' time-sharing class uses 60 queues with
tunable tables and a priority boost about every second; FreeBSD uses a formula based on decayed CPU usage.

**Sources:** osn/OSN_Lecture_06_-_MLFQ_Scheduling#p25, osn/book/OSTEP_08_Multi-level_Feedback#p9, osn/book/OSTEP_08_Multi-level_Feedback#p10

## osn-003 · definition
**Question:** How does a process get a port number? Is it different for clients and servers?

**Answer:** A process is identified by (IP address, protocol, port); ports are 16-bit numbers. Servers
usually bind to well-known ports (0–1023, e.g. 80 for HTTP), while clients get ephemeral ports that the
OS assigns temporarily.

**Sources:** osn/OSN_Lecture_09_-_Transport_Layer#p11, osn/OSN_Lecture_09_-_Transport_Layer#p12, osn/book/OSN_Textbook_-_Computer_Networking_A_Top-Down_Approach#p231, osn/book/OSN_Textbook_-_Computer_Networking_A_Top-Down_Approach#p233

## osn-004 · comparison
**Question:** With segmentation, how does the hardware know which segment an address belongs to? Compare the two approaches.

**Answer:** Explicit: the top bits of the virtual address select the segment. Simple, fast hardware, but
it uses up address bits. Implicit: the hardware infers the segment from how the address was formed
(e.g. from the program counter means code, from the stack pointer means stack). No wasted bits, but
slightly more logic and the rules can get tricky.

**Sources:** osn/OSN_Lecture_11_-_Address_Translation_and_Segmentation#p37, osn/OSN_Lecture_11_-_Address_Translation_and_Segmentation#p38, osn/book/OSTEP_16_Segmentation#p5, osn/book/OSTEP_16_Segmentation#p6

## osn-005 · concept
**Question:** Why can't the OS just be a library that applications call directly? What are system calls for?

**Answer:** OS code must be treated specially: if any application could, say, read anywhere on the disk,
there would be no protection. System calls transfer control into the OS through special hardware
instructions while raising the privilege level. Applications run in user mode, where the hardware
restricts what they can do; the OS runs in kernel mode.

**Sources:** osn/OSN_Lecture_01_-_Introduction_to_OS#p21, osn/OSN_Lecture_04_-_Limited_Direct_Execution#p6, osn/book/OSTEP_02_Introduction#p13, osn/book/OSTEP_06_Direct_Execution#p3, osn/book/OSTEP_06_Direct_Execution#p14

## osn-006 · concept
**Question:** Walk me through what happens when a user process makes a system call, from the trap to returning.

**Answer:** The process executes a trap instruction, which saves its registers, jumps into the kernel and
raises the privilege level to kernel mode. The user code puts a system-call number in place, and the OS
uses the trap table (set up at boot) to find the handler. When done, the OS executes return-from-trap,
which restores the registers and returns to the user program while lowering the privilege level back
to user mode.

**Sources:** osn/OSN_Lecture_04_-_Limited_Direct_Execution#p5, osn/OSN_Lecture_04_-_Limited_Direct_Execution#p10, osn/OSN_Lecture_01_-_Introduction_to_OS#p22, osn/book/OSTEP_06_Direct_Execution#p14, osn/book/OSTEP_06_Direct_Execution#p4, osn/book/OSTEP_A2_Virtual_Machines#p4

## osn-007 · definition
**Question:** What do the session, presentation and application layers of the OSI model do?

**Answer:** Session (L5): manages connections between devices: establishing, maintaining and terminating
them. Presentation (L6): makes sure data is in a format both sides understand, including encryption
and compression. Application (L7): provides network services to applications such as browsers and email.

**Sources:** osn/OSN_Lecture_08_-_Networks_Introduction#p29, osn/book/OSN_Textbook_-_Computer_Networking_A_Top-Down_Approach#p80

## osn-008 · concept
**Question:** How does a file system reduce disk I/O with caching, and why is a unified page cache better than a fixed-size file cache?

**Answer:** Popular blocks are cached in DRAM with LRU-like replacement, so the first open costs many I/Os
and later opens are cache hits. A static partition (e.g. about 10% of RAM for files) is predictable but
wastes idle memory and can't grow; a unified page cache shares memory between process pages and file
pages, so the boundary moves with demand and memory is used better.

**Sources:** osn/OSN_Lecture_19_-_File_System_Implementation#p24, osn/OSN_Lecture_19_-_File_System_Implementation#p29, osn/book/OSTEP_40_File_System_Implementation#p14, osn/book/OSTEP_40_File_System_Implementation#p15

## osn-009 · definition
**Question:** What does the test-and-set instruction do, and why is it useful for building locks?

**Answer:** It returns the old value at a memory location and stores a new value there, as one atomic
step: nobody can sneak in between the read and the write. That atomicity lets you build a working spin
lock: keep doing test-and-set(flag, 1) until it returns 0.

**Sources:** osn/OSN_Lecture_15_-_Introduction_to_Locks#p15, osn/book/OSTEP_28_Locks#p6, osn/book/OSTEP_28_Locks#p7, osn/book/OSTEP_28_Locks#p8

## osn-010 · concept
**Question:** How can a program find out a file's size, owner or last modification time, and where is that information stored?

**Answer:** With `stat(path)` or `fstat(fd)`, which fill a `struct stat` (device, inode number, mode,
number of links, owner, size, blocks, access/modification/status-change times). This metadata lives in
the file's inode on disk; active inodes are cached in memory.

**Sources:** osn/OSN_Lecture_18_-_Files_and_Directories#p16, osn/book/OSTEP_39_Files_and_Directories#p14, osn/book/OSTEP_39_Files_and_Directories#p15, osn/book/OSTEP_40_File_System_Implementation#p6

## osn-011 · definition
**Question:** What are the classic mistakes people make with `malloc` and `free`?

**Answer:** Forgetting to allocate memory; not allocating enough (overflow); forgetting to initialize
it; forgetting to free it (leak); freeing it before you're done (dangling pointer); freeing it twice
(double free); and calling `free()` incorrectly (invalid free). They often compile and even run without
complaint.

**Sources:** osn/OSN_Lecture_10_-_Address_Space_and_Memory_API#p21, osn/OSN_Lecture_10_-_Address_Space_and_Memory_API#p24, osn/book/OSTEP_14_Memory_API#p6, osn/book/OSTEP_14_Memory_API#p7

## osn-012 · concept
**Question:** Why might a process run slower if the scheduler keeps moving it between CPUs?

**Answer:** Cache affinity: while running on a CPU, a process builds up state in that CPU's caches and
TLB. Running it on the same CPU again is faster; on a different CPU it must reload that state (still
correct thanks to cache coherence, just slower). A multiprocessor scheduler should weigh affinity
against load balancing.

**Sources:** osn/OSN_Lecture_07_-_CFS_and_Multiprocessor_Scheduling#p21, osn/book/OSTEP_10_Multi-CPU_Scheduling#p6

## osn-013 · concept
**Question:** In the dining philosophers problem, why does "grab the left fork, then the right fork" fail, and how is it fixed?

**Answer:** It can deadlock: if every philosopher grabs their left fork at the same time, each holds one
fork and waits forever for the other. The fix is to break the circular dependency: one philosopher
(e.g. the last) grabs the right fork first, then the left.

**Sources:** osn/book/OSTEP_31_Semaphores#p15, osn/book/OSTEP_31_Semaphores#p16, osn/OSN_Lecture_17_-_Semaphores#p23, osn/OSN_Lecture_17_-_Semaphores#p29

## osn-014 · definition
**Question:** In the basic MLFQ scheduler, what happens to a job's priority when it arrives, when it uses up its time allotment, and when it gives up the CPU early?

**Answer:** Rule 3: a new job starts at the highest priority (top queue). Rule 4a: if it uses up its
allotment while running, its priority drops one level. Rule 4b: if it gives up the CPU (e.g. for I/O)
before the allotment is up, it stays at the same priority and its allotment is reset.

**Sources:** osn/book/OSTEP_08_Multi-level_Feedback#p3, osn/book/OSTEP_08_Multi-level_Feedback#p4, osn/OSN_Lecture_06_-_MLFQ_Scheduling#p8

## osn-015 · calculation
**Question:** Three jobs arrive at the same time: A needs 100 s, B and C need 10 s each. Under FIFO, with A first, what is the average turnaround time, and what is this problem called?

**Answer:** Turnaround times are 100, 110 and 120 s, so the average is $\frac{100 + 110 + 120}{3} = 110$ s.
Short jobs stuck behind a long one is the convoy effect; running the short jobs first (SJF) fixes it.

**Sources:** osn/book/OSTEP_07_CPU_Scheduling#p3, osn/book/OSTEP_07_CPU_Scheduling#p4, osn/OSN_Lecture_05_-_Scheduling#p10

## osn-016 · concept
**Question:** Why do Unix file systems use a simple 9-bit permission scheme stored in the inode instead of general access control lists?

**Answer:** The inode is read anyway to do almost anything with a file, so if the ACL is embedded in
it there are no extra seeks or reads, and checking a few bits is simple logic instead of searching a
list of arbitrary length. The cost is that it can't express complex access modes or sharing; some
systems (e.g. Windows) allow more general ACLs as extensions.

**Sources:** osn/book/OSTEP_55_Access_Control#p5, osn/book/OSTEP_55_Access_Control#p6, osn/book/OSTEP_55_Access_Control#p7

## osn-017 · calculation
**Question:** A process has a 64-byte address space with 16-byte pages, and its page table maps virtual page 1 to physical frame 7. What physical address does virtual address 21 translate to?

**Answer:** $21 = 010101_2$: the top 2 bits are the VPN ($01 = 1$) and the low 4 bits are the offset
($0101 = 5$). VPN 1 maps to PFN 7 ($111_2$), and the offset is not translated, so the physical address
is $1110101_2 = 117$.

**Sources:** osn/book/OSTEP_18_Introduction_to_Paging#p4, osn/book/OSTEP_18_Introduction_to_Paging#p5, osn/OSN_Lecture_12_-_Paging_and_TLB#p11

## osn-018 · calculation
**Question:** With 32-bit virtual addresses, 4 KB pages and 4-byte page table entries, how big is a linear page table for one process? And for 100 processes?

**Answer:** 4 KB pages need a 12-bit offset, leaving a 20-bit VPN, so $2^{20} \approx 10^6$ entries.
At 4 bytes each that's $2^{20} \times 4 = 4$ MB per process, and 400 MB for 100 processes.

**Sources:** osn/book/OSTEP_18_Introduction_to_Paging#p5, osn/book/OSTEP_18_Introduction_to_Paging#p6, osn/book/OSTEP_20_Advanced_Page_Tables#p1, osn/OSN_Lecture_12_-_Paging_and_TLB#p12, osn/OSN_Lecture_13_-_Smaller_Page_Tables_and_Beyond_Physical_Memory#p4

## osn-019 · unanswerable
**Question:** How does Linux's io_uring interface make asynchronous I/O faster?

**Answer:** Not covered in the notes: the assistant should say so instead of answering from general knowledge.

**Sources:** none

## osn-020 · unanswerable
**Question:** How does the BBR congestion control algorithm decide its sending rate?

**Answer:** Not covered in the notes: the assistant should say so instead of answering from general knowledge.

**Sources:** none

# Science

Drafts written from sampled chunks (`sample_chunks.py`, seed 1), with extra sources found by
`find_sources.py`. Note: the text layer of these PDFs flattens math (e.g. $x^* = 1 - \frac{1}{r}$ comes out
as "x∗ = 1 − 1 r"), so search for words rather than formulas.

## sci-001 · formula
**Question:** What are the fixed points of the logistic map, and for which values of $r$ is the nonzero one stable?

**Answer:** For $x_{n+1} = r x_n (1 - x_n)$ the fixed points are $x^* = 0$ and $x^* = 1 - \frac{1}{r}$.
Since $f'(x) = r - 2rx$, at the nonzero point $f'(x^*) = 2 - r$, and it's stable when $|2 - r| < 1$,
i.e. $1 < r < 3$. For $0 < r < 1$ the population goes extinct ($x_n \to 0$).

**Sources:** science/Science_03_-_Logistic_map#p6, science/Science_03_-_Logistic_map#p9, science/Science_04_-_stability_analysis_of_logistic_maps#p1, science/Science_03_-_Logistic_map#p10, science/Science_03_-_Logistic_map#p13, science/Science_03_-_Logistic_map#p14

## sci-002 · derivation
**Question:** Show where the period-2 orbit of the logistic map comes from and why it only exists for $r > 3$.

**Answer:** The 2-cycle points are fixed points of $f(f(x)) = x$. Factoring out the known fixed points
$x = 0$ and $x = 1 - \frac{1}{r}$ leaves $r^2 x^2 - r(r+1)x + (r+1) = 0$, whose roots are
$x_{a,b} = \frac{r + 1 \pm \sqrt{(r-3)(r+1)}}{2r}$. The discriminant $(r-3)(r+1)$ is negative for $r < 3$
(no real orbit), zero at $r = 3$ (both roots merge into $x = \frac{2}{3}$), and positive for $r > 3$: a
period-doubling (flip) bifurcation.

**Sources:** science/Science_04_-_stability_analysis_of_logistic_maps#p1, science/Science_04_-_stability_analysis_of_logistic_maps#p2, science/Science_04_-_stability_analysis_of_logistic_maps#p3

## sci-003 · concept
**Question:** How does a scanning tunnelling microscope use quantum tunnelling to image single atoms?

**Answer:** Electrons tunnel across the vacuum gap between a sharp tip and the sample. For a nearly
constant barrier the current goes as $I \propto T \propto e^{-2\kappa d}$, where $d$ is the gap width; this
exponential sensitivity to $d$ gives atomic-scale resolution.

**Sources:** science/Science_13_-_Quantum_Mechanics_III#p11

## sci-004 · derivation
**Question:** Why is motion under a central force always confined to a plane?

**Answer:** For a central force $\mathbf{F} = F(r)\hat{\mathbf{r}}$, $\mathbf{F}$ is parallel to $\mathbf{r}$,
so the torque $\boldsymbol{\tau} = \mathbf{r} \times \mathbf{F} = 0$ and $\frac{d\mathbf{L}}{dt} = 0$.
So $\mathbf{L} = \mathbf{r} \times \mathbf{p}$ is constant; since $\mathbf{L}$ is perpendicular to both
$\mathbf{r}$ and $\mathbf{p}$, the motion stays in the fixed plane perpendicular to $\mathbf{L}$.

**Sources:** science/Science_05_-_Central_Force_problem#p3, science/Science_05_-_Central_Force_problem#p15

## sci-005 · calculation
**Question:** Two particles of masses $m$ and $2m$ interact through $U(r) = \frac{1}{2}kr^2$. What is their reduced mass and the Lagrangian of the relative motion?

**Answer:** $\mu = \frac{m_1 m_2}{m_1 + m_2} = \frac{m \cdot 2m}{3m} = \frac{2m}{3}$, and
$L_{rel} = \frac{1}{2}\mu\dot{r}^2 - \frac{1}{2}kr^2 = \frac{m}{3}\dot{r}^2 - \frac{1}{2}kr^2$.

**Sources:** science/Science_05_-_Central_Force_problem#p2, science/Science_05_-_Central_Force_problem#p3

## sci-006 · calculation
**Question:** Using the uncertainty principle, estimate the minimum kinetic energy of an electron confined to a region of 0.1 nm.

**Answer:** $\Delta x = 10^{-10}$ m gives $\Delta p \gtrsim \frac{\hbar}{2\Delta x} = 5.3 \times 10^{-25}$ kg m/s,
so $T \gtrsim \frac{(\Delta p)^2}{2m_e} \approx 1.5 \times 10^{-19}$ J $\approx 0.95$ eV. It's an
order-of-magnitude estimate, not an exact energy.

**Sources:** science/Science_12_-_Quantum_Theory_II#p35

## sci-007 · calculation
**Question:** For the harmonic oscillator ground state, what are $\Delta x$ and $\Delta p$, and what is their product?

**Answer:** $\langle x \rangle = \langle p \rangle = 0$ by parity, $\langle x^2 \rangle = \frac{\hbar}{2m\omega}$ and
$\langle p^2 \rangle = \frac{m\hbar\omega}{2}$, so $\Delta x = \sqrt{\frac{\hbar}{2m\omega}}$,
$\Delta p = \sqrt{\frac{m\hbar\omega}{2}}$ and $\Delta x \Delta p = \frac{\hbar}{2}$: the minimum allowed.

**Sources:** science/Science_12_-_Quantum_Theory_II#p35, science/Science_13_-_Quantum_Mechanics_III#p16

## sci-008 · definition
**Question:** What assumptions does the simple kinetic theory of gases make?

**Answer:** A very large number of molecules ($N \gg 1$); the molecules' own volume is negligible
compared to the container; they move randomly in all directions ($\langle v_x \rangle = \langle v_y \rangle = \langle v_z \rangle = 0$);
collisions are perfectly elastic; no intermolecular forces except during collisions; and they obey
classical mechanics.

**Sources:** science/Science_08_-_Kinetic_Theory#p4

## sci-009 · concept
**Question:** What was wrong with Rutherford's atomic model, and what did Bohr propose to fix it?

**Answer:** It explained large-angle alpha scattering and the nucleus, but a classical electron in orbit
is accelerating, so it should radiate, lose energy and spiral into the nucleus, and the model can't
explain discrete spectra. Bohr postulated stationary orbits that don't radiate, quantized angular
momentum, and radiation only in transitions between states, with photon energy equal to the energy
difference.

**Sources:** science/Science_10_-_Old_quantum_theory#p16

## sci-010 · definition
**Question:** What is the difference between open, closed and isolated thermodynamic systems?

**Answer:** Open: exchanges both matter and energy with the surroundings. Closed: exchanges energy but
not matter. Isolated: exchanges neither.

**Sources:** science/Science_09_-_Thermodynamics#p15

## sci-011 · comparison
**Question:** What's the difference between intensive and extensive variables? Give examples.

**Answer:** Extensive variables scale with the size of the system ($V$, $U$, $S$, $N$); intensive ones
don't ($T$, $P$, $\rho$).

**Sources:** science/Science_09_-_Thermodynamics#p15

## sci-012 · formula
**Question:** What are the canonical commutation relation and the position-momentum uncertainty relation?

**Answer:** $[\hat{x}, \hat{p}] = i\hbar$, with $\hat{p} = -i\hbar\nabla$, and $\Delta x \, \Delta p \ge \frac{\hbar}{2}$.

**Sources:** science/Science_11_-_Quantum_Mechanics#p43, science/Science_11_-_Quantum_Mechanics#p13, science/Science_12_-_Quantum_Theory_II#p21, science/Science_12_-_Quantum_Theory_II#p43, science/Science_12_-_Quantum_Theory_II#p22, science/Science_12_-_Quantum_Theory_II#p38

## sci-013 · concept
**Question:** Why do we need coupled equations to model predators and prey instead of separate growth equations?

**Answer:** Populations don't live independently: prey are affected by predators and predators by the
availability of prey, so both must be described together, $\frac{dN}{dt} = f(N, P)$,
$\frac{dP}{dt} = g(N, P)$. The model should have prey grow without predators, predators decline without
prey, predators grow when prey are abundant and prey decline through predation, which leads to coupled
nonlinear ODEs (Lotka–Volterra).

**Sources:** science/Science_02_-_Prey-predator#p3, science/Science_02_-_Prey-predator#p4, science/Science_02_-_Prey-predator#p5

## sci-014 · derivation
**Question:** Derive the relativistic energy–momentum relation.

**Answer:** From $E = \gamma mc^2$ and $p = \gamma mv$: $E^2 - p^2c^2 = \gamma^2 m^2 c^4\left(1 - \frac{v^2}{c^2}\right) = m^2c^4$,
since $\gamma^2 = \frac{1}{1 - v^2/c^2}$. So $E^2 = p^2c^2 + m^2c^4$.

**Sources:** science/Science_07_-_STR-lecture#p22, science/Science_07_-_STR-lecture#p30

## sci-015 · formula
**Question:** How are a photon's energy and momentum related?

**Answer:** A photon is massless, so $E^2 = p^2c^2 + m^2c^4$ becomes $E = pc$.

**Sources:** science/Science_07_-_STR-lecture#p22, science/Science_10_-_Old_quantum_theory#p20, science/Science_11_-_Quantum_Mechanics#p9

## sci-016 · formula
**Question:** What are the equations of motion for a projectile with air resistance proportional to its velocity?

**Answer:** With $\mathbf{F}_r = -km\mathbf{v}$: $m\ddot{x} = -km\dot{x}$ and $m\ddot{y} = -km\dot{y} - mg$, i.e.
$\ddot{x} + k\dot{x} = 0$ and $\ddot{y} + k\dot{y} = -g$, with $\dot{x}(0) = v_0\cos\theta$,
$\dot{y}(0) = v_0\sin\theta$. Air resistance reduces both the flight time and the range.

**Sources:** science/Science_01_-_Classical_mechanics1#p68, science/Science_01_-_Classical_mechanics1#p70, science/Science_01_-_Classical_mechanics1#p79, science/Science_01_-_Classical_mechanics1#p84

## sci-017 · formula
**Question:** For a particle hitting a finite rectangular barrier with energy below the barrier height, what does the wavefunction look like in each region?

**Answer:** Left ($x < 0$): $\psi_I = Ae^{ikx} + Be^{-ikx}$ (incident + reflected), $k = \frac{\sqrt{2mE}}{\hbar}$.
Inside ($0 \le x \le a$): $\psi_{II} = Ce^{\kappa x} + De^{-\kappa x}$, $\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}$.
Right ($x > a$): $\psi_{III} = Fe^{ikx}$ (transmitted). Matching $\psi$ and $\psi'$ at $x = 0$ and $x = a$
gives four equations for the amplitude ratios.

**Sources:** science/Science_13_-_Quantum_Mechanics_III#p8

## sci-018 · derivation
**Question:** Show that the rms speed of gas molecules is $\sqrt{3k_BT/m}$.

**Answer:** The average kinetic energy is $\bar{K} = \frac{1}{2}m\overline{v^2} = \frac{1}{2}mv_{rms}^2$, and for an
ideal gas $\bar{K} = \frac{3}{2}k_BT$. So $v_{rms}^2 = \frac{3k_BT}{m}$ and $v_{rms} = \sqrt{\frac{3k_BT}{m}}$.

**Sources:** science/Science_08_-_Kinetic_Theory#p23, science/Science_08_-_Kinetic_Theory#p10, science/Science_08_-_Kinetic_Theory#p19, science/Science_08_-_Kinetic_Theory#p20, science/Science_08_-_Kinetic_Theory#p18

## sci-019 · unanswerable
**Question:** What does the Navier–Stokes equation describe?

**Answer:** Not covered in the notes: the assistant should say so instead of answering from general knowledge.

**Sources:** none

## sci-020 · unanswerable
**Question:** How is the Schwarzschild radius of a black hole calculated?

**Answer:** Not covered in the notes: the assistant should say so instead of answering from general knowledge.

**Sources:** none
