# Topic 22 — Virtual Environments and Dependencies Exercises

Use the [setup and install walkthrough](01-environments-dependencies-lecture.md) for the commands you will run in each practice folder.

## Exercise 1 — Identify the interpreter

Run [the diagnostic example](02-environments-dependencies-examples.py) before and after creating and activating a virtual environment. Record the executable, environment prefix, and base prefix. Explain which path changes and why the running interpreter matters for imports.

## Exercise 2 — Compare two environments

Create a fresh environment in each of two practice folders. Install `colorama==0.4.6` in the first and run the diagnostic example with each environment's Python. The first should report a module path and the second should report `unavailable`. Run `python -m pip show colorama` in each environment and compare the results.

## Exercise 3 — Recreate a dependency setup

Declare `colorama==0.4.6` in `requirements.txt`. Install it in another fresh environment using `python -m pip install -r requirements.txt`. Verify `python -m pip check` reports a consistent environment and that importing `colorama` reports version `0.4.6`.

## Exercise 4 — Explain what a version constraint permits

For `colorama==0.4.6` and `colorama>=0.4.6,<1`, say whether `0.4.5`, `0.4.6`, `0.5.0`, and `1.0.0` would satisfy each constraint. Treat these as example versions. Then compare the information in your pinned declaration with the output of `python -m pip freeze`.

## Challenge — Make a project reproducible for another learner

In a new folder, place a short script that imports `colorama` and prints its version. Write setup and run instructions for a second learner, include the requirements file, and recreate the environment from those instructions in a separate folder. Compare your script's output before and after the recreation.
