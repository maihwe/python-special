# Topic 22 — Virtual Environments and Dependencies

Create a project environment, install a declared dependency into it, then recreate the setup from a requirements file. Start after [Modules](../Topic-20-modules/01-modules-lecture.md).

## Match the program, interpreter, and installer

Two projects can need different versions of the same library. A virtual environment holds a Python executable and its own directory for installed packages. It uses the base Python installation's standard library. Installing a package into one project environment makes it available to that environment's interpreter.

`python -m pip` runs the `pip` module using the `python` at the start of the command. That lets you use the same interpreter to install a dependency and run a script. Activating an environment puts its executable directory first on the shell's `PATH`. The environment's Python also works when you invoke it by its full path.

### Create a project environment

Create a practice folder and open the terminal there. On macOS or Linux, run the following in a Bash or Zsh shell.

```sh
python3 -m venv .venv
source .venv/bin/activate
```

In Windows PowerShell, use the Python launcher if available.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

For commands below, `python` refers to the activated interpreter. You can instead substitute `./.venv/bin/python` on macOS or Linux, or `.\.venv\Scripts\python.exe` in PowerShell. This works even in a shell where activation is unavailable.

```sh
python -c "import sys; print(sys.executable)"
python -m pip --version
```

Look for `.venv` in the paths. If the first command points outside it, select the environment's interpreter in your editor or invoke it directly. The [diagnostic example](02-environments-dependencies-examples.py) prints both the active interpreter and its base prefix, and reports whether Python can locate `colorama`.

## Declare and install a dependency

Create `requirements.txt` in the practice folder with the following line.

```text
colorama==0.4.6
```

```sh
python -m pip install -r requirements.txt
python -m pip check
python -c "import colorama; print(colorama.__version__)"
```

The install command obtains the declared version and installs any of its dependencies. `pip check` reports incompatible or missing dependencies among the installed distributions. The last command verifies the import through the interpreter that will run your program and should print `0.4.6`.

| Entry | What it asks of the installer |
| --- | --- |
| `colorama==0.4.6` | Install this exact release |
| `colorama>=0.4.6,<1` | Find a compatible release in this range |
| `colorama` | Find a release using the interpreter and the resolver's other constraints |

A pinned requirement is useful for recreating this exercise. Projects with multiple or transitive dependencies may also need a lock file to fix the entire resolution. `python -m pip freeze` lists the versions installed in the current environment, including indirect dependencies and unrelated packages installed there. Use it to inspect the environment. A reusable library declares direct project dependencies in `pyproject.toml` so installers can read them from its metadata. The [packaging lecture](../Topic-23-packaging/01-packaging-lecture.md) shows that file.

## Recreate the environment and diagnose common failures

Leave the activated environment with `deactivate`. In a second practice folder, copy `requirements.txt`, create a fresh `.venv`, and repeat the install and import checks. Save the source and dependency declarations with the project. A local `.venv/` is generated for a specific Python installation and usually belongs in `.gitignore`.

| Symptom | First check |
| --- | --- |
| Import works in a terminal and fails in your editor | Compare `sys.executable` in the two places |
| `pip` lists the distribution and `import` fails | Confirm the import name in the library's documentation and check the interpreter |
| An installed library has the wrong version | Read the declaration and run `python -m pip show colorama` in the environment |
| `No matching distribution found` | Read the package name, the version constraint, interpreter version, and index shown by the install command |

**Check your understanding.** A project imports `json` and `colorama`. Declare `colorama` as an external dependency. `json` is part of the standard library. Verify this setup from scratch in [the environment exercises](03-environments-dependencies-exercises.md).
