# Topic 23 — Packaging and Publishing

Build a distribution, install it in a clean environment, and verify that its library and command work. This topic builds on [Modules](../Topic-20-modules/01-modules-lecture.md) and [Virtual Environments and Dependencies](../Topic-22-environments-dependencies/01-environments-dependencies-lecture.md).

## Identify what gets built, installed, and imported

The [example project](example-project/) exposes a function that totals study minutes and a command that calls it. The name depends on how you use it.

| What you use | Example |
| --- | --- |
| Distribution name used by `pip` and package indexes | `study-minutes-demo` |
| Package name used by `import` and `python -m` | `study_minutes` |
| Shell command created by installation | `study-minutes` |

An installer reads distribution metadata, installs the Python package, and creates the configured command. The source tree uses a `src/` layout. The package sits under `src/study_minutes`, so opening Python in the project root does not add the package directory to the import path by itself. Installing the wheel lets you verify what another user actually receives.

```text
example-project/
├── README.md
├── pyproject.toml
└── src/
    └── study_minutes/
        ├── __init__.py
        ├── __main__.py
        └── cli.py
```

`__init__.py` defines the importable `total_minutes` function. `cli.py` parses the command-line arguments and displays a total. `__main__.py` calls that same command handler when you run `python -m study_minutes`.

## Read the project metadata

Open the sample [pyproject.toml](example-project/pyproject.toml). The build-system table tells a frontend such as `build` which backend to call and which packages it must make available during the build. The project tables describe the distribution an installer sees.

```toml
[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"

[project]
name = "study-minutes-demo"
version = "0.1.0"
description = "Total study session durations from Python or the command line."
readme = "README.md"
requires-python = ">=3.11"

[project.scripts]
study-minutes = "study_minutes.cli:main"

[tool.setuptools.packages.find]
where = ["src"]
```

- `requires-python` records which Python versions the distribution supports. Test on the versions you claim to support.
- `[project.scripts]` maps an installed command to a module and callable. The callable returns `0` after printing a result. `argparse` reports invalid input and exits with status `2`.
- The `where` setting tells setuptools to look under `src/` for import packages.
- Runtime dependencies, if needed, belong in `[project]` as a `dependencies` list. Build tools belong in `[build-system]`. This example uses only `argparse` from the standard library at runtime.

## Build and inspect the artifacts

Copy `example-project` to a practice location. Open a terminal in the copied folder, then create and activate a build environment using [the environment setup](../Topic-22-environments-dependencies/01-environments-dependencies-lecture.md#create-a-project-environment). These commands download the build tools into that environment and create two artifacts under `dist/`.

```sh
python -m pip install build twine
python -m build
python -m twine check "dist/*"
```

The `.tar.gz` file is a **source distribution**, containing the files needed to build the package. The `.whl` file is a **wheel**, ready for installation. `twine check` checks metadata and whether the long description can be rendered. Use the next step to test the installed behavior.

## Verify the installation from outside the source tree

Create a separate environment for the installed wheel. Run these commands from the copied example project on macOS or Linux.

```sh
python -m venv ../study-minutes-smoke
../study-minutes-smoke/bin/python -m pip install --no-deps dist/study_minutes_demo-0.1.0-py3-none-any.whl
cd ..
./study-minutes-smoke/bin/python -m study_minutes 15 30
./study-minutes-smoke/bin/study-minutes 15 30
./study-minutes-smoke/bin/python -c "from study_minutes import total_minutes; print(total_minutes([15, 30]))"
```

On Windows PowerShell, use the scripts inside the new environment.

```powershell
python -m venv ..\study-minutes-smoke
..\study-minutes-smoke\Scripts\python.exe -m pip install --no-deps dist\study_minutes_demo-0.1.0-py3-none-any.whl
cd ..
.\study-minutes-smoke\Scripts\python.exe -m study_minutes 15 30
.\study-minutes-smoke\Scripts\study-minutes.exe 15 30
.\study-minutes-smoke\Scripts\python.exe -c "from study_minutes import total_minutes; print(total_minutes([15, 30]))"
```

Both commands with `15 30` print `Total: 45 minutes`. The last command prints `45`. The local install uses `--no-deps` because this sample declares no runtime dependencies. Try the command with `-5` as an argument. It should report `durations must be nonnegative` and exit with status `2`.

If the import or command fails after installation, check the project name and import name, verify which Python executable performed the install, and confirm the wheel contains the expected package files. A wheel is a ZIP archive, so `python -m zipfile -l path/to/file.whl` lists its contents.

## Practice publishing on TestPyPI

Give your practice distribution a unique name in `pyproject.toml`. Run the following from a fresh project copy with a build environment activated so `dist/` contains only the intended release. Use an account and API token for TestPyPI. When Twine prompts for credentials, enter `__token__` as the username and the token as the password.

```sh
python -m build
python -m twine check "dist/*"
python -m twine upload --repository testpypi "dist/*"
```

TestPyPI and PyPI have separate accounts, packages, and tokens. Use a fresh environment to verify the named release from TestPyPI. Substitute your own distribution name in the command. `--no-deps` is appropriate for this example and keeps the test install from looking up dependencies on TestPyPI.

```sh
python -m pip install --index-url https://test.pypi.org/simple/ --no-deps your-distribution-name==0.1.0
```

For a public release, choose a name you can publish on PyPI, set the intended version, and verify the exact artifacts before uploading to the production index. When you change a published distribution, build under a new version. Uploaded filenames cannot be reused. The Python Packaging User Guide describes the account setup, API token handling, and the publishing workflow. [Packaging Python Projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/)

**Check your understanding.** If you rename `[project].name`, what stays the same? Your import still uses `study_minutes` while the directory is called that, and the command stays `study-minutes` while `[project.scripts]` keeps that key. Apply this distinction in [the packaging exercises](03-packaging-exercises.md).
