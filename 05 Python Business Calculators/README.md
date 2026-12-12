# Python Business Calculators

Four command-line Python tools for common business math.

![PERT analyzer run with example input](images/pert_sample_run.png)
*PERT analyzer run with example input*

| File | What it does |
|---|---|
| `Statistical Calculator.py` | Mean, median, mode, range, variance, standard deviation, coefficient of variation, Z-scores, outlier check and distribution shape |
| `Least-Squares Calculator.py` | Simple regression coefficients (b0, b1) and a prediction from user-entered X and Y data |
| `PERT Critical Path Analyzer & Activity Time Estimate Calculator.py` | PERT expected times, all paths through a project network and the critical path |
| `Linear Programming Model Solver.py` | Maximize or minimize an LP model with named variables and ≤, ≥, = constraints (SciPy `linprog`). Marked unfinished in the code; planned additions are listed at the top. |

**Tools:** Python, NumPy, SciPy

**Open first:** `PERT Critical Path Analyzer & Activity Time Estimate Calculator.py`.

**Run:** `python "Statistical Calculator.py"` (needs `numpy` and `scipy`).
