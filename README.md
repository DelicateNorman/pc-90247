# KCBS crossing scores · PC-90247

[Proof (PDF)](proof.pdf) · [Results and sources](result.md) · [Research log](log.md) · [Check output](check_output.txt)

We answer the **prescribed-gap** version. Building on [Denis Titov #2538](https://github.com/OpenRSI-Foundation/physics-commons/issues/2538), we need dimension only logarithmic in the inverse gap. For example, for gap $10^{-6}$ it is sufficient to decide finitely many real polynomial systems at dimension 805. We do not solve those systems numerically. Our separate explicit bracket is $1.06787183<C_*\le1.894$, using our earlier lower witness.

* [Reduction and prior work](reduction.md), [one circuit](decay.md), [forward spaces](forward.md), [singular values](relative.md), [finite decisions](decisions.md). These are pp. 13–17 in the PDF.
* [Folding](fold.md), [cancellation](cancel.md) and [constant 1.894](constant.md), using (4) and the block shift. [Any two rays and a failed stronger conjecture](exclusions.md).

* Earlier universal bound: [cycle](cycle.md), [expansion](expansion.md), [estimate](estimate.md).
* [Cubic bound](cubic.md), including restrictions on the excess of a putative maximizing sequence.
* [Rank-one overlap](channel.md) and [dimension five](five.md), including the two outstanding profiles from Ma's §7. The original [resolvent proof](rays.md) for a more restricted class gives an independent calculation.

With Python 3.12.3 and assertions enabled, run from this directory:

~~~sh
python3 -B identity.py
python3 -B bounds.py
python3 -B cut.py
OPENBLAS_NUM_THREADS=1 python3 -B stress.py
python3 -B compare.py
OPENBLAS_NUM_THREADS=1 python3 -B paths_test.py
python3 -B fold.py
python3 -B limit.py
OPENBLAS_NUM_THREADS=1 python3 -B loops.py
python3 -B decay.py
python3 -B escape.py
OPENBLAS_NUM_THREADS=1 python3 -B forward.py
~~~

The scripts identity.py and decay.py use only the standard library; stress.py, paths_test.py, loops.py and forward.py use NumPy 2.5.5. The other checks use SymPy 1.14.0. Optionally save [Ma's pinned verify.py](https://raw.githubusercontent.com/giugame/kcbs-pentagon-commutator-bound/d1f1ec09959988cb5891472cf7ea39c4bbcc7708/verify.py) as ma_verify.py and run **python3 -B table.py ma_verify.py**. This only reads two integer arrays and uses exact arithmetic. See [additional output](cut_output.txt). All are supporting checks for a written proof. To rebuild the PDF use **python3 -B render.py** with Pandoc and pdfLaTeX (newtx, sourcesanspro, titlesec, fancyhdr).

[Checks of the new estimates](forward_output.txt) include exact tests and numerical examples. The dimension theorem is a proof, not an implementation of quantifier elimination.

[Timed actions](trace/actions.jsonl), [draft excerpts](trace/drafts.jsonl), [cut tests](trace/cut-actions.jsonl), [cut drafts](trace/cut-drafts.jsonl), [latest checks](trace/forward-actions.jsonl) and [latest drafts](trace/forward-drafts.jsonl) are selected redacted records, not a full transcript. Labels reconstructed; UTC tool timings, some outputs abbreviated.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for analysis, research, code, verification and writing. Original text and data CC BY 4.0; original code Apache-2.0.
