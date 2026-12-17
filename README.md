# KCBS crossing scores · PC-90247

[Proof (PDF)](proof.pdf) · [Results and sources](result.md) · [Research log](log.md) · [Check output](check_output.txt)

We reduce the universal upper bound from 6 to below 2.8345 and give an independent cubic bound, sharp at maximum excess. We also prove coefficient one through dimension five and whenever two rays are joined by a chord. The optimal universal constant remains open.

* Universal bound: [cycle](cycle.md), [expansion](expansion.md), [estimate](estimate.md).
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
~~~

The first check uses only the standard library; the two numerical scripts stress.py and paths_test.py use NumPy 2.5.5. The other checks use SymPy 1.14.0. Optionally save [Ma's pinned verify.py](https://raw.githubusercontent.com/giugame/kcbs-pentagon-commutator-bound/d1f1ec09959988cb5891472cf7ea39c4bbcc7708/verify.py) as ma_verify.py and run **python3 -B table.py ma_verify.py**. This only reads two integer arrays and uses exact arithmetic. See [additional output](cut_output.txt). All are supporting checks for a written proof. To rebuild the PDF use **python3 -B render.py** with Pandoc and pdfLaTeX (newtx, sourcesanspro, titlesec, fancyhdr).

[Timed actions](trace/actions.jsonl) and [draft excerpts](trace/drafts.jsonl) are selected redacted records, not a full transcript. Labels reconstructed; UTC tool timings, some outputs abbreviated.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for analysis, research, code, verification and writing. Original text and data CC BY 4.0; original code Apache-2.0.
