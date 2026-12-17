# KCBS crossing scores · PC-90247

[Proof (PDF)](proof.pdf) · [Results and sources](result.md) · [Research log](log.md) · [Check output](check_output.txt)

We reduce the universal upper bound from 6 to below 2.8345 and give an independent cubic bound, sharp at maximum excess. We also prove coefficient one on a class containing a five-dimensional case from Ma's paper. The optimal universal constant remains open.

* Universal bound: [cycle](cycle.md), [expansion](expansion.md), [estimate](estimate.md).
* [Cubic bound](cubic.md), including restrictions on the excess of a putative maximizing sequence.
* [Sharp special case](rays.md), including the rank profile (2,2,1,2,1) in dimension five.

With Python 3.12.3 and assertions enabled, run from this directory:

~~~sh
python3 -B identity.py
python3 -B bounds.py
python3 -B cut.py
OPENBLAS_NUM_THREADS=1 python3 -B stress.py
~~~

The first check uses only the standard library; the next two use SymPy 1.14.0. The last uses NumPy 2.5.5 and is numerical. All are supporting checks for a written proof. To rebuild the PDF use **python3 -B render.py** with Pandoc and pdfLaTeX (newtx, sourcesanspro, titlesec, fancyhdr).

[Timed actions](trace/actions.jsonl) and [draft excerpts](trace/drafts.jsonl) are selected redacted records, not a full transcript. Labels reconstructed; UTC tool timings, some outputs abbreviated.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for analysis, research, code, verification and writing. Original text and data CC BY 4.0; original code Apache-2.0.
