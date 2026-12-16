# Min-Entropy at Fixed Block Probabilities and Shannon Rate

*Prompted by Javier Blanco-Romero* · [PDF](main.pdf) · [LaTeX](main.tex)

Two binary Markov sources assign the same probability to every byte and have
the same Shannon rate of 0.99 bits per symbol. The most likely 128-bit word
is all zeros in both cases. The two block min-entropies are
9.2 and 104 bits.

The note determines the full range of min-entropy rates at a fixed block law
and Shannon rate for stationary sources of arbitrary finite Markov order
with full support on a strongly connected graph.

## Reproduction

Build the note with LaTeX and run the checks with Python 3.10 or later.
Both scripts use only the standard library.

```sh
latexmk -pdf -halt-on-error -outdir=build main.tex
python3 checks/example.py
python3 checks/markers.py
```

[The numerical example](checks/example.py) checks both sources and evaluates
the NIST SP 800-90B Markov estimate using their exact bit and pair probabilities.
[The marker checks](checks/markers.py) verify synchronization, block laws and
return paths in two finite examples.
