# Math Problem Logger

A CLI tool for logging math problems with structured notes on your reasoning process — what you knew going in, how your first attempt went, where you got stuck, and what the key insight was.

Built for building a personal, annotated problem database that can later be analyzed for patterns in how you think and where you consistently go wrong.

---

## Setup

1. Clone the repo and place `log_problem.py` inside `~/learning_log/`:

```bash
git clone https://github.com/yourusername/math-problem-logger.git
mv math-problem-logger/log_problem.py ~/learning_log/
```

2. Add an alias to your `~/.zshrc` or `~/.bashrc`:

```bash
# Math Logger CLI Tool
alias logmath="python3 ~/learning_log/log_problem.py"
```

3. Reload your shell:

```bash
source ~/.zshrc   # or ~/.bashrc
```

4. Run from anywhere:

```bash
logmath
```

No dependencies beyond the Python standard library.

---

## Usage

Each session prompts you for the following fields:

| Field | Description |
|---|---|
| `Category` | Topic area (e.g. Real Analysis, Probability) |
| `Problem Source` | Textbook and problem number (e.g. S&S ch2 ex6a) |
| `Problem Statement` | Full problem text — LaTeX recommended |
| `Problem Type` | Exercise, Theorem, Corollary, Computation, etc.|
| `What I knew` | Relevant theorems, techniques, or intuitions you had going in |
| `First attempt` | How you approached it — correct or not |
| `First try` | Whether you solved it without getting stuck |
| `Stuck on` | Where the attempt broke down (only if not first try) |
| `Insight` | The key idea that unlocked the problem |

Multi-part problems (a, b, c) should be logged as separate entries using the source field to distinguish them, e.g. `S&S ch2 ex1a`, `S&S ch2 ex1b`.

LaTeX is stored as plain text and can be rendered downstream. Example:

```
Problem Statement: "Let $f$ be holomorphic on $\Omega \setminus \{z_0\}$ where
$z_0$ is an interior point of $T$. Show that if $f$ is bounded near $z_0$,
then $\int_T f(z)\,dz = 0$."
```

At the end of each entry you will be asked whether you want to log another problem. All entries are appended to a single JSON file at:

```
~/learning_log/math_problems_db.json
```

---

## Data

Problems are stored as a JSON array. Each entry looks like:

```json
{
  "Category": "Complex Analysis",
  "Problem Source": "S&S ch2 ex6",
  "Problem": "Let $f$ be holomorphic on $\\Omega \\setminus \\{z_0\\}$...",
  "What I knew": "holomorphic, bounded near singularity, Cauchy's theorem",
  "First attempt": "keyhole contour, let radius go to 0, ML estimate on small circle",
  "First try": true,
  "Insight": "boundedness of f kills the integral over the shrinking circle"
}
```

The JSON file is gitignored — it is personal data and not tracked in version history.

---

## Roadmap

- LLM tagging pass to extract concept tags (e.g. `[[keyhole contour]]`, `[[ML estimate]]`) from each entry
- Obsidian graph export — problems and concepts as linked markdown nodes
- Misconception extraction from `First attempt` and `What I knew` fields
- Study app with LLM-generated problems and distractors sourced from your own past mistakes
# problem-log
