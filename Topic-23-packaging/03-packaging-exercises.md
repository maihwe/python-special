# Topic 23 — Packaging and Publishing Exercises

## Exercise 1 — Trace a command to its callable

Read the [example project's pyproject.toml](example-project/pyproject.toml) and identify the distribution name, package name, and installed command. Locate the callable that runs the command and the function it uses to compute a total.

## Exercise 2 — Build and install a wheel

Follow [the lecture's build and install steps](01-packaging-lecture.md) in a practice copy. Write down the names of the wheel and source distribution. Use `python -m zipfile -l` to locate `study_minutes/cli.py` in the wheel. From outside the source tree, verify that `study-minutes 5 10 20` prints `Total: 35 minutes`.

## Exercise 3 — Change the shell command name

In your copy, replace the `study-minutes` key under `[project.scripts]` with `session-total` and bump the version to `0.2.0`. Build the new wheel and install that version in a fresh environment. Invoke its `session-total` executable by path, following the [installation check](01-packaging-lecture.md#verify-the-installation-from-outside-the-source-tree), with `5 10 20` as arguments. Expect `Total: 35 minutes`. Confirm that `import study_minutes` still works.

## Exercise 4 — Verify user-facing errors

Run the installed package with a negative duration, an argument such as `oops`, and no arguments. Read the exit status (`$?` in Bash or Zsh, `$LASTEXITCODE` in PowerShell) after each run. Compare the three messages and verify that each error exits with status `2`. Passing the valid duration `0` prints `Total: 0 minutes` and exits with status `0`.

## Challenge — Package a tested CSV report

Build a command that accepts a path to a CSV file with `topic,minutes` headers. Put CSV reading and calculation in importable functions. The command should print the number of sessions and total minutes. For a header and rows with `15` and `35` minutes, expect two sessions and `50` minutes. Accept quoted topic names containing commas. For a header-only file, report zero sessions and zero minutes. Report a row number for an invalid duration and exit with a nonzero status.

Use [File I/O](../Topic-17-file-io/01-file-io-lecture.md) for parsing, [Error Handling](../Topic-18-error-handling/01-error-handling-lecture.md) for invalid rows, and [Debugging and Testing](../Topic-21-debugging-testing/01-debugging-testing-lecture.md) to cover all three fixtures. Build a wheel, install it in a clean environment, and run the installed command against the same fixtures. The deliverables are the source package, its tests, and a README with a short usage example.
