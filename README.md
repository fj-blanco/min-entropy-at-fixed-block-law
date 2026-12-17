# Min-Entropy at Fixed Block Probabilities and Shannon Rate

*Prompted by Javier Blanco-Romero*

[Hexagon 2612.02918v1](https://hexagonmath.org/2612.02918v1) · [Revised PDF](main.pdf) · [LaTeX](main.tex)

Two stationary binary sources assign the same probability to every byte
and have the same Shannon rate of 0.99 bits per symbol. Given the last eight bits,
the next bit is harder to predict in the first source. Without seeing the
past, a guess of 128 zeros is $2^{94.8}$ times as likely to succeed in the
first source as in the second.

The note characterizes the possible rates for stationary sources of finite
Markov order with full support on a strongly connected graph of allowed
blocks.

1. For a fixed distribution of blocks of length $k$, the unique source of
   maximum Shannon rate uses only the last $k-1$ letters. At each positive
   Shannon rate below this maximum, the attainable min-entropy rates fill
   the open interval from zero to that Shannon rate.
2. For uniform binary blocks of length $k$, fix a min-entropy rate
   $0<b<1$ and write $1-\delta$ for the Shannon rate. As $\delta$ tends to
   zero, the minimum memory is $\max\{k,\log_2(1/\delta)\}+O_b(1)$.
   The logarithmic lower bound also holds without uniform blocks.

The construction also gives a sequence of sources whose Shannon rates tend
to one while their min-entropy rates stay fixed below one. For each fixed
length, the block distribution eventually becomes exactly uniform.

## Reproduction

Build the note with LaTeX and run the checks with Python 3.10 or later.
Both scripts use only the standard library.

```sh
latexmk -pdf -halt-on-error -outdir=build main.tex
python3 checks/example.py
python3 checks/markers.py
```

[The numerical example](checks/example.py) checks both sources, their
next-bit predictability and the NIST SP 800-90B Markov estimate evaluated at
their exact bit and pair probabilities.
[The marker checks](checks/markers.py) verify synchronization,
block probabilities and return paths in two finite examples.
