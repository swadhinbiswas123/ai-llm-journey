# Week 1 — Python Core (test-driven exercises)

Each `dayN_*.py` file contains function/class stubs with a docstring that describes
the expected behaviour. Each matching `test_dayN_*.py` file checks your work.
All tests fail at the start — your job is to make them pass.

| Day | File | Topics | Tracker |
|---|---|---|---|
| 1 | `day1_basics.py` | variables, f-strings, string methods, numbers, truthiness | #1 |
| 2 | `day2_collections.py` | lists, dicts, sets, tuples, comprehensions, sorting | #1 |
| 3 | `day3_oop.py` | `*args`, closures, classes, properties, custom exceptions, dataclasses | #1 |
| 4 | `day4_files_errors.py` | exceptions, `pathlib`, files, JSON, parsing LLM output | #1 |
| 5 | `day5_generators.py` | generators, iterator protocol, CSV streaming, type hints | #1 |
| 6 | `day6_async.py` | `asyncio`: gather, timeouts, retry with backoff, semaphores | #1 |
| 7 | — | review: redo 2 exercises from memory, write the weekly log | |

## How to work

Run from the `exercises/` folder:

```bash
uv run pytest week1/test_day1_basics.py -v      # one day
uv run pytest week1/test_day1_basics.py -x      # stop at the first failure
uv run pytest week1/test_day1_basics.py -k palindrome   # only matching tests
uv run pytest week1                              # the whole week
uv run ruff check week1                          # style/lint
```

1. Learn the topic from the resources in [ROADMAP.md](../../ROADMAP.md) (Stage 1 → Python Core).
2. Read the docstring, write the code, run the tests, repeat.
3. Read failing test output carefully — it tells you what was expected vs what you returned.
4. When a day is green, commit: `git commit -m "Week 1 day 2: collections #1"`.
5. Write 3–4 lines in `notes/` about what you learned.

## Rules

- Docs, the resources in the roadmap and the Python REPL are allowed. Copying full solutions is not.
- Do **not** edit the test files to make them pass.
- Stuck for more than 20 minutes? Ask for a hint, not the answer.
- Bonus: after the tests pass, run `uv run ruff check week1` and clean up any warnings.
