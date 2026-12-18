# User Guide

This is the user guide
for the [SSB PyPI Template],
a Python template based on the [Hypermodern Python] article series.
It is a fork of [Hypermodern Python Cookiecutter] and adopted for use in
[Statistics Norway].

If you're in a hurry, check out the [quickstart guide](quickstart.md)
and the [tutorials](#tutorials).

## Introduction

### About this project

The _SSB PyPI Template_ is a general-purpose template for Python libraries and applications,
released under the [MIT license]
and hosted on [GitHub][hypermodern python cookiecutter].

The main objective of this project template is to
enable current best practices
through modern Python tooling.
Our goals are to:

- focus on simplicity and minimalism,
- promote code quality through automation, and
- provide reliable and repeatable processes,

all the way from local testing to publishing releases.

Projects are created from the template using [Cookiecutter],
a project scaffolding tool built on top of the [Jinja] template engine.

The project template is centered around the following tools:

- [Poetry] for packaging and dependency management
- [Nox] for automation of checks and other development tasks
- [GitHub Actions] for continuous integration and delivery

### Features {#features}

Here is a detailed list of features for this Python template:

--8<-- "README.md:features"

### Version policy

The _SSB PyPI Template_ uses [Calendar Versioning] with a `YYYY.MM.DD` versioning scheme.

The current stable release is [2026.11.11].

## Installation {#installation}

### System requirements

You need a recent Windows, Linux, Unix, or Mac system with [git] installed.

!!! note

    When working with this template on Windows,
    configure your text editor or IDE
    to use only [UNIX-style line endings] (line feeds).

    The project template contains a [.gitattributes] file
    which enables end-of-line normalization for your entire working tree.
    Additionally, the [Prettier] code formatter converts line endings to line feeds.
    Windows-style line endings (`CRLF`) should therefore never make it into your Git repository.

    Nonetheless, configuring your editor for line feeds is recommended
    to avoid complaints from the [pre-commit] hook for Prettier.

### Getting Python (Windows)

If you're on Windows,
download the recommended installer for the latest stable release of Python
from the official [Python website].
Before clicking **Install now**,
enable the option to add Python to your `PATH` environment variable.

Verify your installation by checking the output of the following commands in a new terminal window:

```
python -VV
py -VV
```

Both of these commands should display the latest Python version, 3.14.

For local testing with multiple Python versions,
repeat these steps for the latest bugfix releases of Python 3.12+,
with the following changes:

- Do _not_ enable the option to add Python to the `PATH` environment variable.
- `py -VV` and `python -VV` should still display the version of the latest stable release.
- `py -X.Y -VV` (e.g. `py -3.13 -VV`) should display the exact version you just installed.

Note that binary installers are not provided for security releases.

### Getting Python (Mac, Linux, Unix)

If you're on a Mac, Linux, or Unix system,
use [pyenv] for installing and managing Python versions.
Please refer to the documentation of this project
for detailed installation and usage instructions.
(The following instructions assume that
your system already has bash and [curl] installed.)

Install [pyenv] like this:

```console
curl https://pyenv.run | bash
```

Add the following lines to your `~/.bashrc`:

```sh
export PATH="$HOME/.pyenv/bin:$PATH"
eval "$(pyenv init -)"
eval "$(pyenv virtualenv-init -)"
```

Install the Python build dependencies for your platform,
using one of the commands listed in the [official instructions][pyenv wiki].

Install the latest point release of every supported Python version.
This project template supports Python 3.12, 3.13 and 3.14.

```console
pyenv install 3.12.12
pyenv install 3.13.12
pyenv install 3.14.3
```

After creating your project (see [below](#creating-a-project)),
you can make these Python versions accessible in the project directory,
using the following command:

```console
pyenv local 3.12.12 3.13.12 3.14.3
```

The first version listed is the one used when you type plain `python`.
Every version can be used by invoking `python<major.minor>`.
For example, use `python3.12` to invoke Python 3.12.

### Requirements

!!! note

    It is recommended to use [pipx] to install Python tools
    which are not specific to a single project.
    Please refer to the official documentation
    for detailed installation and usage instructions.
    If you decide to skip `pipx` installation,
    use [pip install] with the `--user` option instead.

You need four tools to use this template:

- [Cruft] to create projects from the template,
- [Poetry] or [uv] to manage packaging and dependencies
- [Nox] to automate checks and other tasks
- [nox-poetry] for using Poetry in Nox sessions

When you create a project you are asked if you want to use `poetry` or `uv` as
a dependency manager tool. You only need one of these. There is no need to install
`uv` if you only use `poetry`, and no need to install `poetry` and `nox-poetry`
if you only use `uv`.

Install [Cruft] using pipx:

```console
pipx install cruft[pyproject]
```

Install [Poetry] or [uv] using pipx:

```console
pipx install poetry  # If selecting poetry as a dependency manager
pipx install uv      # If selecting uv as a dependency manager
```

Install [Nox] and [nox-poetry] using pipx:

```console
pipx install nox
pipx inject nox nox-poetry  # Only if you use poetry as a dependency manager tool
```

Remember to upgrade these tools regularly:

```console
pipx upgrade cruft
pipx upgrade --include-injected nox
pipx upgrade poetry
pipx upgrade uv
```

## Project creation

### Creating a project {#creating-a-project}

Create a project from this template
by pointing Cruft to its [GitHub repository][ssb pypi template].
Use the `--checkout` option with the [current stable release][2026.11.11]:

```console
cruft create https://github.com/statisticsnorway/ssb-pypitemplate.git --checkout=2026.11.11
```

Cruft downloads the template,
and asks you a series of questions about project variables,
for example, how you wish your project to be named.
When you have answered these questions,
your project is generated in the current directory,
using a subdirectory with the same name as your project.

Here is a complete list of the project variables defined by this template:

**Project variables**

| Variable                  | Description                                                                                 | Example                          |
| ------------------------- | ------------------------------------------------------------------------------------------- | -------------------------------- |
| `project_name`            | Project name on PyPI and GitHub repo name                                                   | `ssb-library`                    |
| `package_name`            | Import name of the package                                                                  | `ssb_library`                    |
| `friendly_name`           | Friendly project name                                                                       | `SSB Library`                    |
| `copyright_owner`         | Copyright owner                                                                             | `Statistics Norway`              |
| `copyright_year`          | The project copyright year                                                                  | `2023`                           |
| `author`                  | Name of the contact person                                                                  | `Ola Nordmann`                   |
| `email`                   | E-mail address of the contact person                                                        | `ola.nordmann@ssb.no`            |
| `github_organization`     | GitHub organization or GitHub username of the author                                        | `statisticsnorway`               |
| `version`                 | Initial project version                                                                     | `0.0.0`                          |
| `license`                 | The project license                                                                         | `MIT`                            |
| `development_status`      | Development status of the project                                                           | `Development Status :: 4 - Beta` |
| `code_quality_level`      | Requirements for code quality level                                                         | `Medium`                         |
| `dependency_manager_tool` | Select between `poetry` and `uv`                                                            | `poetry`                         |
| `department_number`       | Statistics Norway only: Department/"seksjon" number responsible for maintaining the library | `703`                            |

!!! note

    The initial project version should be the latest release on [PyPI],
    or `0.0.0` for an unreleased package.
    See [The Release workflow](#the-release-workflow) for details.

Your choices are recorded in the file `.cookiecutter.json` in the generated project,
together with the URL of this Cookiecutter template.
Having this [JSON] file in the project makes it possible later on
to update your project with changes from the Cookiecutter template,
using tools such as [cruft].

In the remainder of this guide,
`<project>` and `<package>` are used
to refer to the project and package names, respectively.
By default, their only difference is that
the project name uses hyphens (_kebab case_),
whereas the package name uses underscores (_snake case_).

### Uploading to GitHub

This project template is designed for use with [GitHub].
After generating the project,
your next steps are to create a Git repository and upload it to GitHub.

Change to the root directory of your new project,
initialize a Git repository, and
create a commit for the initial project structure.
In the commands below,
replace `<project>` by the name of your project.

```console
cd <project>
```

```console
git init
git add .
git commit
```

Use the following command to ensure your default branch is called `main`,
which is the [default branch name for GitHub repositories][github renaming].

```console
git branch --move --force main
```

Create an empty repository on [GitHub],
using the project name you chose when you generated the project.

!!! note

    Do not include a `README.md`, `LICENSE`, or `.gitignore`.
    These files are provided by the project template.

Finally, upload your repository to GitHub.
In the commands below, replace `<username>` by your GitHub username,
and `<project>` by the name of your project.

```console
git remote add origin git@github.com:<username>/<project>.git
git push --set-upstream origin main
```

Now may be a good time to set up Continuous Integration for your repository.
Refer to the section [External services](#external-services)
for detailed instructions.

## Project overview

### Files and directories

This section provides an overview of all the files generated for your project.

Let's start with the directory layout:

**Directories**

|                     |                          |
| ------------------- | ------------------------ |
| `src/<package>`     | Python package           |
| `tests`             | Test suite               |
| `docs`              | Documentation            |
| `.github/workflows` | GitHub Actions workflows |

The Python package is located in the `src/<package>` directory.
For more details on these files, refer to the section [The initial package](#the-initial-package).

**Python package**

|                              |                                    |
| ---------------------------- | ---------------------------------- |
| `src/<project>/py.typed`     | Marker file for [PEP 561][pep 561] |
| `src/<project>/__init__.py`  | Package initialization             |
| `src/<project>/__main__.py`  | Command-line interface             |
| `src/<project>/functions.py` | Library functions example          |

The test suite is located in the `tests` directory.
For more details on these files, refer to the section [The test suite](#the-test-suite).

**Test suite**

|                           |                               |
| ------------------------- | ----------------------------- |
| `tests/__init__.py`       | Test package initialization   |
| `tests/test_main.py`      | Test cases for `__main__`     |
| `tests/test_functions.py` | Test cases for `functions.py` |

The project documentation is written in [Markdown].
The documentation files in the top-level directory are rendered on [GitHub]:

**Documentation files (top-level)**

|                      |                                         |
| -------------------- | --------------------------------------- |
| `README.md`          | Project description for GitHub and PyPI |
| `CONTRIBUTING.md`    | Contributor Guide                       |
| `CODE_OF_CONDUCT.md` | Code of Conduct                         |
| `LICENSE`            | License                                 |

The files in the `docs` directory are
built using [Zensical](#documentation)
and hosted on [GitHub Pages](#github-pages-integration):

**Documentation files (Zensical)**

|                          |                                                |
| ------------------------ | ---------------------------------------------- |
| `index.md`               | Main document (includes `README.md`)           |
| `.nav.yml`               | Site navigation                                |
| `tutorials/`             | Tutorials                                      |
| `how-to/contributing.md` | Contributor Guide (includes `CONTRIBUTING.md`) |
| `explanation/`           | Explanations                                   |
| `reference/api/index.md` | API reference                                  |
| `reference/glossary.md`  | Glossary                                       |
| `adr/`                   | Architecture decision records                  |
| `assets/extra.css`       | Site styling                                   |

The `.github/workflows` directory contains the [GitHub Actions workflows](#github-actions-workflows):

**GitHub Actions workflows**

|               |                                                           |
| ------------- | --------------------------------------------------------- |
| `release.yml` | [The Release workflow](#the-release-workflow)             |
| `tests.yml`   | [The Tests workflow](#the-tests-workflow)                 |
| `labeler.yml` | [The Labeler workflow](#the-labeler-workflow)             |
| `docs.yml`    | [The Documentation workflow](#the-documentation-workflow) |

The project contains many configuration files for developer tools.
Most of these are located in the top-level directory.
The table below lists these files,
and links each file to a section with more details.

**Configuration files**

|                               |                                                                                                                                                 |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `.cookiecutter.json`          | [Project variables](#creating-a-project)                                                                                                        |
| `.github/dependabot.yml`      | Configuration for [Dependabot](#dependabot-integration)                                                                                         |
| `.gitattributes`              | [Git attributes][.gitattributes]                                                                                                                |
| `.gitignore`                  | [Git ignore file][.gitignore]                                                                                                                   |
| `.github/release-drafter.yml` | Configuration for [Release Drafter](#the-release-workflow)                                                                                      |
| `.github/labels.yml`          | Configuration for [GitHub Labeler](#the-labeler-workflow)                                                                                       |
| `.pre-commit-config.yaml`     | Configuration for [pre-commit](#linting-with-pre-commit)                                                                                        |
| `noxfile.py`                  | Configuration for [Nox](#using-nox)                                                                                                             |
| `zensical.toml`               | Configuration for [Zensical](#documentation)                                                                                                    |
| `pyproject.toml`              | Configuration for [Poetry](#using-poetry), [Coverage.py](#the-coverage-session), [isort](#the-isort-hook), and [mypy](#type-checking-with-mypy) |
| `sonar-project.properties`    | Configuration for [SonarCloud]                                                                                                                  |

The `pyproject.toml` file is described in more detail [below](#the-pyproject-toml-file).

[Dependencies](#managing-dependencies) are managed by [Poetry]
and declared in the [pyproject.toml](#the-pyproject-toml-file) file.
The table below lists some additional files with pinned dependencies.
Follow the links for more details on these.

**Dependency files**

|                                     |                                                                        |
| ----------------------------------- | ---------------------------------------------------------------------- |
| `poetry.lock`                       | [Poetry lock file](#the-lock-file)                                     |
| `.github/workflows/constraints.txt` | Constraints file for [GitHub Actions workflows](#workflow-constraints) |

### The initial package {#the-initial-package}

You can find the initial Python package in your generated project
under the `src` directory:

```
src
└── <package>
    ├── __init__.py
    ├── __main__.py
    ├── functions.py
    └── py.typed
```

<!-- prettier-ignore-start -->

`__init__.py`

: This file declares the directory as a [Python package],
  and contains any package initialization code.

`__main__.py`

: The [`__main__`][__main__] module defines the entry point for the command-line interface.
  The command-line interface is implemented using the [Click] library,
  and supports `--help` and `--version` options.
  When the package is installed,
  a script named `<project>` is placed
  in the Python installation or virtual environment.
  This allows you to invoke the command-line interface using only the project name:

  ```console
  poetry run <project>  # during development
  <project>             # after installation
  ```

  The command-line interface can also be invoked
  by specifying a Python interpreter and the package name:

  ```console
  python -m <package> [<options>]
  ```

`functions.py`

: This file declares library functions, just as an example.

`py.typed`

: This is an empty marker file,
  which declares that your package supports typing
  and is distributed with its own type information
  ([PEP 561][pep 561]).
  This allows people using your package
  to type-check their Python code against it.

<!-- prettier-ignore-end -->

### The test suite {#the-test-suite}

Tests are written using the [pytest] testing framework,
the _de facto_ standard for testing in Python.

The test suite is located in the `tests` directory:

```
tests
├── __init__.py
├── test_functions.py
└── test_main.py
```

The test suite is [declared as a package][pytest layout],
and mirrors the source layout of the package under test.
The file `test_main.py` contains tests for the `__main__` module.

Initially, the test suite contains a single test case,
checking whether the program exits with a status code of zero.
It also provides a [test fixture] using [click.testing.CliRunner],
a helper class for invoking the program from within tests.

The file `test_functions.py` contains tests for the `functions` module.

For details on how to run the test suite,
refer to the section [The tests session](#the-tests-session).

### Documentation {#documentation}

The project documentation is written in [Markdown]
and processed by the [Zensical] static site generator.

The top-level directory contains several stand-alone documentation files:

<!-- prettier-ignore-start -->

`README.md`

: This file is your main project page and displayed on GitHub and PyPI.

`CONTRIBUTING.md`

: The Contributor Guide explains how other people can contribute to your project.

`CODE_OF_CONDUCT.md`

: The Code of Conduct outlines the behavior
  expected from participants of your project.
  It is adapted from the [Contributor Covenant], version 2.1.

`LICENSE.md`

: This file contains the text of your project's license.

!!! note

    The files above are also rendered on GitHub and PyPI.
    Keep them in plain Markdown, without Zensical-specific syntax extensions.

The documentation files in the `docs` directory are built using [Zensical],
and organised after the [Diátaxis] framework:

`index.md`

: This is the main documentation page.
  It includes the project description from `README.md`.

`.nav.yml`

: This file defines the navigation menu, using the [awesome-nav] syntax.
  Pages added to the `tutorials`, `how-to`, and `explanation` directories
  appear in the menu automatically.
  The *Changelog* menu entry
  links to the [GitHub Releases][github release] page of your project.

`how-to/contributing.md`

: This file includes the Contributor Guide from `CONTRIBUTING.md`.

`reference/api/index.md`

: The API reference for your project.
  It is generated from docstrings and type annotations in the source code,
  using the [mkdocstrings] plugin with Google-style docstrings.

`reference/glossary.md`

: A glossary of the terms used in your project.

`adr/`

: Architecture decision records, with a template in `adr-template.md`.

The top-level file `zensical.toml` contains the [Zensical configuration],
such as the site name, theme, navigation features, and Markdown extensions.
Other files are included into pages using the [snippets] syntax,
for example `--8<-- "README.md"`.

<!-- prettier-ignore-end -->

The project documentation is built and hosted on
[GitHub Pages](#github-pages-integration).

You can also build the documentation locally using Nox,
see [The docs session](#the-docs-session).

## Packaging

### The pyproject.toml file {#the-pyproject-toml-file}

The configuration file for the Python package is located
in the root directory of the project,
and named `pyproject.toml`.
It uses the [TOML] configuration file format,
and contains two sections---_tables_ in TOML parlance---,
specified in [PEP 517][pep 517] and [518][pep 518]:

- The `build-system` table
  declares the requirements and the entry point
  used to build a distribution package for the project.
  This template uses [Poetry] as the build system.
- The `tool` table contains sub-tables
  where tools can store configuration under their [PyPI] name.

**Tool configurations in pyproject.toml**

|                 |                                 |
| --------------- | ------------------------------- |
| `tool.coverage` | Configuration for [Coverage.py] |
| `tool.isort`    | Configuration for [isort]       |
| `tool.mypy`     | Configuration for [mypy]        |
| `tool.poetry`   | Configuration for [Poetry]      |

The `tool.poetry` table
contains the metadata for your package,
such as its name, version, and authors,
as well as the list of dependencies for the package.
Please refer to the [Poetry documentation][pyproject.toml]
for a detailed description of each configuration key.

### Version constraints {#version-constraints}

!!! note "TL;DR"

    This project template omits upper bounds from all version constraints.

    You are encouraged to manually remove upper bounds
    for dependencies you add to your project using Poetry:

    1. Replace `^1.2.3` with `>=1.2.3` in `pyproject.toml`
    2. Run `poetry lock --no-update` to update `poetry.lock`

[Version constraints][versions and constraints] express
which versions of dependencies are compatible with your project.
In the case of core dependencies,
they are also a part of distribution packages,
and as such affect end-users of your package.

!!! note

    Dependencies are Python packages used by your project,
    and they come in two types:

    - _Core dependencies_ are required by users running your code,
      and typically consist of third-party libraries imported by your package.
      When your package is distributed,
      the [package metadata] includes these dependencies,
      allowing tools like [pip] to automatically install them alongside your package.
    - _Development dependencies_ are only required by developers working on your code.
      Examples are applications used to run tests,
      check code for style and correctness,
      or to build documentation.
      These dependencies are not a part of distribution packages,
      because users do not require them to run your code.

For every dependency added to your project,
Poetry writes a version constraint to `pyproject.toml`.
Dependencies are kept in two TOML tables:

- `tool.poetry.dependencies`---for core dependencies
- `tool.poetry.group.dev.dependencies`---for development dependencies

By default, version constraints added by Poetry have both a lower and an upper bound:

- The lower bound requires users of your package to have at least the version
  that was current when you added the dependency.
- The upper bound allows users to upgrade to newer releases of dependencies,
  as long as the version number does not indicate a breaking change.

According to the [Semantic Versioning] standard,
only major releases may contain breaking changes,
once a project has reached version 1.0.0.
A major release is one that increments the major version
(the first component of the version identifier).
An example for such a version constraint would be `^1.2.3`,
which is a Poetry-specific shorthand equivalent to `>= 1.2.3, < 2`.

This project template omits upper bounds from all version constraints,
in a conscious departure from Poetry's defaults.
There are two separate reasons for removing version caps,
one principled, the other pragmatic:

1. Version caps lead to problems in the Python ecosystem due to its flat dependency management.
2. Version caps lead to frequent merge conflicts between dependency updates.

The first point is treated in detail in the following articles:

- [Should You Use Upper Bound Version Constraints?][schreiner constraints] and [Poetry Versions][schreiner poetry] by Henry Schreiner
- Semantic Versioning Will Not Save Yougit status by Hynek Schlawack
- [Version numbers: how to use them?][gabor version] by Bernát Gábor
- [Why I don't like SemVer anymore][cannon semver] by Brett Cannon

The second point is ultimately due to the fact that
every updated version constraint changes a hashsum in the `poetry.lock` file.
This means that PRs updating version constraints will _always_ conflict with each other.

!!! note

    The problem with merge conflicts is greatly exacerbated by a [Dependabot issue][dependabot issue 4435]:
    Dependabot updates version constraints in `pyproject.toml`
    even when the version constraint already covered the new version.
    This can be avoided using a configuration setting
    where only the lock file is ever updated, not the version constraints.
    Omitting version caps makes the lockfile-only strategy a viable alternative.

Poetry will still add `^1.2.3`-style version constraints whenever you add a dependency.
You should edit the version constraint in `pyproject.toml`,
replacing `^1.2.3` with `>=1.2.3` to remove the upper bound.
Then update the lock file by invoking `poetry lock --no-update`.

### The lock file {#the-lock-file}

Poetry records the exact version of each direct and indirect dependency
in its lock file, named `poetry.lock` and located in the root directory of the project.
The lock file does not affect users of the package,
because its contents are not included in distribution packages.

The lock file is useful for a number of reasons:

- It ensures that local checks run in the same environment as on the CI server,
  making the CI predictable and deterministic.
- When collaborating with other developers,
  it allows everybody to use the same development environment.
- When deploying an application, the lock file helps you
  keep production and development environments as similar as possible
  ([dev-prod parity]).

For these reasons, the lock file should be kept under source control.

### Dependencies

This project template has a core dependency on [Click],
a library for creating command-line interfaces.
The template also comes with various development dependencies.
See the table below for an overview of the dependencies of generated projects:

**Dependencies**

|                         |                                                                                      |
| ----------------------- | ------------------------------------------------------------------------------------ |
| [black]                 | The uncompromising code formatter.                                                   |
| [click]                 | Composable command line interface toolkit                                            |
| [coverage][coverage.py] | Code coverage measurement for Python                                                 |
| [isort]                 | A Python utility / library to sort Python imports.                                   |
| [mkdocstrings]          | Automatic API documentation from docstrings                                          |
| [mypy]                  | Optional static typing for Python                                                    |
| [pre-commit]            | A framework for managing and maintaining multi-language pre-commit hooks.            |
| [pre-commit-hooks]      | Some out-of-the-box hooks for pre-commit.                                            |
| [pydoclint]             | A utility for ensuring Google-style docstrings stay up to date with the source code. |
| [pygments]              | Pygments is a syntax highlighting package written in Python.                         |
| [pytest]                | pytest: simple powerful testing with Python                                          |
| [ruff]                  | A fast python linter, replacing several other tools.                                 |
| [safety]                | Checks installed dependencies for known vulnerabilities.                             |
| [typeguard]             | Run-time type checker for Python                                                     |
| [xdoctest]              | A rewrite of the builtin doctest module                                              |
| [zensical]              | A modern static site generator for project documentation                             |

## Using Poetry {#using-poetry}

[Poetry] manages packaging and dependencies for Python projects.

### Managing dependencies {#managing-dependencies}

Use the command [poetry show] to
see the full list of direct and indirect dependencies of your package:

```console
poetry show
```

Use the command [poetry add] to add a dependency for your package:

```console
poetry add foobar         # for core dependencies
poetry add -G dev foobar  # for development dependencies
```

!!! important

    It is recommended to remove the upper bound from the version constraint added by Poetry:

    1. Edit `pyproject.toml` to replace `^1.2.3` with `>=1.2.3` in the dependency entry
    2. Update `poetry.lock` using the command `poetry lock --no-update`

    See [Version constraints](#version-constraints) for more details.

Use the command [poetry remove] to remove a dependency from your package:

```console
poetry remove foobar
```

Use the command [poetry update] to upgrade the dependency to a new release:

```console
poetry update foobar
```

!!! note

    Dependencies in the *SSB PyPI Template* are managed by [Dependabot](#dependabot-integration).
    When newer versions of dependencies become available,
    Dependabot updates the `poetry.lock` file and submits a pull request.

### Installing the package for development

Poetry manages a virtual environment for your project,
which contains your package, its core dependencies, and the development dependencies.
All dependencies are kept at the versions specified by the lock file.

!!! note

    A [virtual environment] gives your project
    an isolated runtime environment,
    consisting of a specific Python version and
    an independent set of installed Python packages.
    This way, the dependencies of your current project
    do not interfere with the system-wide Python installation,
    or other projects you're working on.

You can install your package and its dependencies
into Poetry's virtual environment
using the command [poetry install].

```console
poetry install
```

This command performs a so-called [editable install] of your package:
Instead of building and installing a distribution package,
it creates a special `.egg-link` file that links to your local source code.
This means that code edits are directly visible in the environment
without the need to reinstall your package.

Installing your package implicitly creates the virtual environment
if it does not exist yet,
using the currently active Python interpreter,
or the first one found
which satisfies the Python versions supported by your project.

### Managing environments

You can create environments explicitly
with the [poetry env] command,
specifying the desired Python version.
This allows you to create an environment
for every Python version supported by your project,
and easily switch between them:

```console
poetry env use 3.12
poetry env use 3.13
poetry env use 3.14
```

Only one Poetry environment can be active at any time.
Note that `3.14` comes last,
to ensure that the current Python release is the active environment.
Install your package with `poetry install` into each environment after creating it.

Use the command `poetry env list` to list the available environments:

```console
poetry env list
```

Use the command `poetry env remove` to remove an environment:

```console
poetry env remove <version>
```

Use the command `poetry env info` to show information about the active environment:

```console
poetry env info
```

### Running commands

You can run an interactive Python session inside the active environment
using the command [poetry run]:

```console
poetry run python
```

The same command allows you to invoke the command-line interface of your project:

```console
poetry run <project>
```

You can also run developer tools, such as [pytest]:

```console
poetry run pytest
```

While it is handy to have developer tools available in the Poetry environment,
it is usually recommended to run these using Nox,
as described in the section [Using Nox](#using-nox).

### Building and distributing the package

!!! note

    With the *SSB PyPI Template*,
    building and distributing your package
    is taken care of by [GitHub Actions].
    For more information,
    see the section [The Release workflow](#the-release-workflow).

This section gives a short overview of
how you can build and distribute your package
from the command line,
using the following Poetry commands:

```console
poetry build
poetry publish
```

Building the package is done with the [python build] command,
which generates _distribution packages_
in the `dist` directory of your project.
These are compressed archives that
an end-user can download and install on their system.
They come in two flavours:
source (or _sdist_) archives, and
binary packages in the [wheel] format.

Publishing the package is done with the [python publish] command,
which uploads the distribution packages
to your account on [PyPI],
the official Python package registry.

### Installing the package

Once your package is on PyPI,
others can install it with [pip], [pipx], or Poetry:

```console
pip install <project>
pipx install <project>
poetry add <project>
```

While [pip] is the workhorse of the Python packaging ecosystem,
you should use higher-level tools to install your package:

- If the package is an application, install it with [pipx].
- If the package is a library, install it with [poetry add] in other projects.

The primary benefit of these installation methods is that
your package is installed into an isolated environment,
without polluting the system environment,
or the environments of other applications.
This way,
applications can use specific versions of their direct and indirect dependencies,
without getting in each other's way.

If the other project is not managed by Poetry,
use whatever package manager the other project uses.
You can always install your project into a virtual environment with plain [pip].

## Using Nox {#using-nox}

[Nox] automates testing in multiple Python environments.
Like its older sibling [tox],
Nox makes it easy to run any kind of job in an isolated environment,
with only those dependencies installed that the job needs.

Nox sessions are defined in a Python file
named `noxfile.py` and located in the project directory.
They consist of a virtual environment
and a set of commands to run in that environment.

While Poetry environments allow you to
interact with your package during development,
Nox environments are used to run developer tools
in a reliable and repeatable way across Python versions.

Most sessions are run with every supported Python version.
Other sessions are only run with the current stable Python version,
for example the session used to build the documentation.

### Running sessions

If you invoke Nox by itself, it will run the full test suite:

```console
nox
```

This includes tests, linters, type checks, and more.
For the full list, please refer to the table [below](#table-of-nox-sessions).

The list of sessions run by default can be configured
by editing `nox.options.sessions` in `noxfile.py`.
Currently the list only excludes the [docs session](#the-docs-session)
(which spawns an HTTP server)
and the [coverage session](#the-coverage-session)
(which is triggered by the [tests session](#the-tests-session)).

You can also run a specific Nox session, using the `--session` option.
For example, build the documentation like this:

```console
nox --session=docs
```

Print a list of the available Nox sessions
using the `--list-sessions` option:

```console
nox --list-sessions
```

Nox creates virtual environments from scratch on each invocation.
You can speed things up by passing the
[--reuse-existing-virtualenvs] option,
or the equivalent short option `-r`.
For example, the following may be more practical during development
(this will only run tests and type checks, on the current Python release):

```console
nox -p 3.11 -rs tests mypy
```

Many sessions accept additional options after `--` separator.
For example, the following command runs a specific test module:

```console
nox --session=tests -- tests/test_main.py
```

### Overview of Nox sessions

<a id="table-of-nox-sessions"></a>

The following table gives an overview of the available Nox sessions:

**Nox sessions**

| Session                               | Description                              | Python          | Default |
| ------------------------------------- | ---------------------------------------- | --------------- | ------- |
| [coverage](#the-coverage-session)     | Report coverage with [Coverage.py]       | `3.13`          | (✓)     |
| [docs](#the-docs-session)             | Build and serve [Zensical] documentation | `3.13`          |         |
| [docs-build](#the-docs-build-session) | Build [Zensical] documentation           | `3.13`          | ✓       |
| [mypy](#the-mypy-session)             | Type-check with [mypy]                   | `3.12` … `3.14` | ✓       |
| [pre-commit](#the-pre-commit-session) | Lint with [pre-commit]                   | `3.13`          | ✓       |
| [tests](#the-tests-session)           | Run tests with [pytest]                  | `3.12` … `3.14` | ✓       |
| [typeguard](#the-typeguard-session)   | Type-check with [Typeguard]              | `3.13`          | ✓       |
| [xdoctest](#the-xdoctest-session)     | Run examples with [xdoctest]             | `3.12` … `3.14` | ✓       |

### The docs session {#the-docs-session}

Build the documentation using the Nox session `docs`:

```console
nox --session=docs
```

The docs session runs the command `zensical serve`,
which is convenient when you are editing the documentation files:

- It rebuilds the documentation whenever a change is detected.
- It spins up a web server with live reloading.
- It opens the location of the web server in your browser.

Use the `--` separator to pass additional options to `zensical serve`.
For example, to serve on a different address without opening a browser:

```console
nox --session=docs -- --dev-addr=localhost:8001
```

This Nox session always runs with the current major release of Python.

### The docs-build session {#the-docs-build-session}

The `docs-build` session runs the command `zensical build --clean --strict`
to generate the HTML documentation in the `.generated/docs` directory.

This session is meant to be run as a part of automated checks.
Use the interactive `docs` session instead while you're editing the documentation.

This Nox session always runs with the current major release of Python.

### The mypy session {#the-mypy-session}

[mypy] is the pioneer and _de facto_ reference implementation of static type checking in Python.
Learn more about it in the section [Type-checking with mypy](#type-checking-with-mypy).

Run mypy using Nox:

```console
nox --session=mypy
```

You can also run the type checker with a specific Python version.
For example, the following command runs mypy
using the current stable release of Python:

```console
nox --session=mypy --python=3.11
```

Use the separator `--` to pass additional options and arguments to `mypy`.
For example, the following command type-checks only the `__main__` module:

```console
nox --session=mypy -- src/<package>/__main__.py
```

### The pre-commit session {#the-pre-commit-session}

[pre-commit] is a multi-language linter framework and a Git hook manager.
Learn more about it in the section [Linting with pre-commit](#linting-with-pre-commit).

Run pre-commit from Nox using the `pre-commit` session:

```console
nox --session=pre-commit
```

This session always runs with the current stable release of Python.

Use the separator `--` to pass additional options to `pre-commit`.
For example, the following command installs the pre-commit hooks,
so they run automatically on every commit you make:

```console
nox --session=pre-commit -- install
```

### The safety session {#the-safety-session}

[Safety] checks the dependencies of your project for known security vulnerabilities,
using a curated database of insecure Python packages.
The _SSB PyPI Template_ uses the [poetry export] command
to convert Poetry's lock file to a [requirements file],
for consumption by Safety.

Run [Safety] using the `safety` session:

```console
nox --session=safety
```

This session always runs with the current stable release of Python.

### The tests session {#the-tests-session}

Tests are written using the [pytest] testing framework.
Learn more about it in the section [The test suite](#the-test-suite).

Run the test suite using the Nox session `tests`:

```console
nox --session=tests
```

The tests session runs the test suite against the installed code.
More specifically, the session builds a wheel from your project and
installs it into the Nox environment,
with dependencies pinned as specified by Poetry's lock file.

You can also run the test suite with a specific Python version.
For example, the following command runs the test suite
using the current stable release of Python:

```console
nox --session=tests --python=3.11
```

Use the separator `--` to pass additional options to `pytest`.
For example, the following command runs only the test case `test_main_succeeds`:

```console
nox --session=tests -- -k test_main_succeeds
```

The tests session also installs [pygments], a Python syntax highlighter.
It is used by pytest to highlight code in tracebacks,
improving the readability of test failures.

### The coverage session {#the-coverage-session}

!!! note

    _Test coverage_ is a measure of the degree to which
    the source code of your program is executed
    while running its test suite.

The coverage session prints a detailed coverage report to the terminal,
combining the coverage data collected
during the [tests session](#the-tests-session).
If the total coverage is below 100%,
the coverage session fails.
Code coverage is measured using [Coverage.py].

The coverage session is triggered by the tests session,
and runs after all other sessions have completed.
This allows it to combine the coverage data for different Python versions.

You can also run the session manually:

```console
nox --session=coverage
```

Use the `--` separator to pass arguments to the `coverage` command.
For example, here's how you would generate an HTML report
in the `htmlcov` directory:

```console
nox -rs coverage -- html
```

[Coverage.py] is configured in the `pyproject.toml` file,
using the `tool.coverage` table.
The configuration informs the tool about your package name and source tree layout.
It also enables branch analysis and the display of line numbers for missing coverage,
and specifies the target coverage percentage.
Coverage is measured for the package as well as [the test suite itself][batchelder include].

During continuous integration,
coverage data is uploaded to the [SonarCloud] reporting service.
For details, see the sections about
[SonarCloud](#sonarcloud-integration) and
[The Tests workflow](#the-tests-workflow).

### The typeguard session {#the-typeguard-session}

[Typeguard] is a runtime type checker and [pytest] plugin.
It can type-check function calls during test runs via an [import hook].

Typeguard checks that arguments passed to functions
match the type annotations of the function parameters,
and that the return value provided by the function
matches the return type annotation.
In the case of generator functions,
Typeguard checks the yields, sends and the return value
against the `Generator` annotation.

Run [Typeguard] using Nox:

```console
nox --session=typeguard
```

The typeguard session runs the test suite with runtime type-checking enabled.
It is similar to the [tests session](#the-tests-session),
with the difference that your package is instrumented by Typeguard.

This session always runs with the current stable release of Python.

Use the separator `--` to pass additional options and arguments to pytest.
For example, the following command runs only tests for the `__main__` module:

```console
nox --session=typeguard -- tests/test_main.py
```

!!! note

    Typeguard generates a warning about missing type annotations for a Click object.
    This is due to the fact that `__main__.main` is wrapped by a decorator,
    and its type annotations only apply to the inner function,
    not the resulting object as seen by the test suite.

### The xdoctest session {#the-xdoctest-session}

The [xdoctest] tool
runs examples in your docstrings and
compares the actual output to the expected output as per the docstring.
This serves multiple purposes:

- The example is checked for correctness.
- You ensure that the documentation is up-to-date.
- Your codebase gets additional test coverage for free.

Run the tool using the Nox session `xdoctest`:

```console
nox --session=xdoctest
```

You can also run the test suite with a specific Python version.
For example, the following command runs the examples
using the current stable release of Python:

```console
nox --session=xdoctest --python=3.11
```

By default, the Nox session uses the `all` subcommand to run all examples.
You can also list examples using the `list` subcommand,
or run specific examples:

```console
nox --session=xdoctest -- list
```

## Linting with pre-commit {#linting-with-pre-commit}

[pre-commit] is a multi-language linter framework and a Git hook manager.
It allows you to
integrate linters and formatters into your Git workflow,
even when written in a language other than Python.

pre-commit is configured using the file `.pre-commit-config.yaml`
in the project directory.
Please refer to the [official documentation][pre-commit configuration]
for details about the configuration file.

### Running pre-commit from Nox

pre-commit runs in a Nox session every time you invoke `nox`:

```console
nox
```

Run the pre-commit session explicitly like this:

```console
nox --session=pre-commit
```

The session is described in more detail in the section [The pre-commit session](#the-pre-commit-session).

### Running pre-commit from git

When installed as a [Git hook],
pre-commit runs automatically every time you invoke `git commit`.
The commit is aborted if any check fails.
When invoked in this mode, pre-commit only runs on files staged for the commit.

Install pre-commit as a Git hook by running the following command:

```console
nox --session=pre-commit -- install
```

### Managing hooks with pre-commit

Hooks in languages other than Python, such as `prettier`,
run in isolated environments managed by pre-commit.
To upgrade these hooks, use the [autoupdate][pre-commit autoupdate] command:

```console
nox --session=pre-commit -- autoupdate
```

### Python-language hooks

!!! note

    This section provides some background information about
    how this project template integrates pre-commit with Poetry and Nox.
    You can safely skip this section.

Python-language hooks in the _SSB PyPI Template_ are not managed by pre-commit.
Instead, they are tracked as development dependencies in Poetry,
and installed into the Nox session alongside pre-commit itself.
As development dependencies, they are also present in the Poetry environment.

This approach has some advantages:

- All project dependencies are managed by Poetry.
- Hooks receive automatic upgrades from Dependabot.
- Nox can serve as a single entry point for all checks.
- Additional hook dependencies can be upgraded by a dependency manager.
  An example for this are Flake8 extensions.
  By contrast, `pre-commit autoupdate` does not include additional dependencies.
- Dependencies of dependencies (_subdependencies_) can be locked automatically,
  making checks more repeatable and deterministic.
- Linters and formatters are available in the Poetry environment,
  which is useful for editor integration.

There are also some drawbacks to this technique:

- This is not the officially supported way to integrate pre-commit hooks.
- The hook scripts installed by pre-commit do not activate the virtual environment
  in which pre-commit and the hooks are installed.
  To work around this limitation,
  the Nox session patches hook scripts on installation.
- Adding a hook is more work,
  including updating `pyproject.toml` and `noxfile.py`, and
  adding the hook definition to `pre-commit-config.yaml`.

You can always opt out of this integration method,
by removing the `repo: local` section from the configuration file,
and adding the official pre-commit hooks instead.
Don't forget to remove the hooks from Poetry's dependencies and from the Nox session.

!!! note

    Python-language hooks in the *SSB PyPI Template* are defined as [system hooks][pre-commit system hooks].
    System hooks don't have their environments managed by pre-commit;
    instead, pre-commit assumes that hook dependencies have already been installed
    and are available in its environment.
    The Nox session for pre-commit takes care of
    installing the Python hooks alongside pre-commit.

    Furthermore, the *SSB PyPI Template* defines Python-language hooks as [repository-local hooks][pre-commit repository-local hooks].
    As such, hook definitions are not supplied by the hook repositories,
    but by the project itself.
    This makes it possible to override the hook language to `system`, as explained above.

### Adding an official pre-commit hook

Adding the official pre-commit hook for a linter is straightforward.
Often you can simply copy a configuration snippet from the repository's `README`.
Otherwise, note the hook identifier from the `pre-commit-hooks.yaml` file,
and the git tag for the latest version.
Add the following section to your `pre-commit-config.yaml`, under `repos`:

```yaml
- repo: <hook repository>
  rev: <version tag>
  hooks:
    - id: <hook identifier>
```

While this technique also works for Python-language hooks,
it is recommended to integrate Python hooks with Nox and Poetry,
as shown in the next section.

### Adding a Python-language hook

Adding a Python-language hook to your project takes three steps:

- Add the hook as a Poetry development dependency.
- Install the hook in the Nox session for pre-commit.
- Add the hook to `pre-commit-config.yaml`.

For example, consider a linter named `awesome-linter`.

First, use Poetry to add the linter to your development dependencies:

```console
poetry add -G dev awesome-linter
```

Finally, add the hook to `pre-commit-config.yaml` as follows:

- Locate the `pre-commit-hooks.yaml` file in the `awesome-linter` repository.
- Copy the entry for the hook (not just the hook identifier).
- Change `language:` from `python` to `system`.
- Add the hook definition to the `repo: local` section.

Depending on the linter, the hook definition might look somewhat like the following:

```yaml
repos:
  - repo: local
    hooks:
      # ...
      - id: awesome-linter
        name: Awesome Linter
        entry: awesome-linter
        language: system # was: python
        types: [python]
```

### Running checks on modified files

pre-commit runs checks on the _staged_ contents of files.
Any local modifications are stashed for the duration of the checks.
This is motivated by pre-commit's primary use case,
validating changes staged for a commit.

Requiring changes to be staged allows for a nice property:
Many pre-commit hooks support fixing offending lines automatically,
for example `black`, `prettier`, and `isort`.
When this happens,
your original changes are in the staging area,
while the fixes are in the work tree.
You can accept the fixes by staging them with `git add`
before committing again.

If you want to run linters or formatters on modified files,
and you do not want to stage the modifications just yet,
you can also invoke the tools via Poetry instead.
For example, use `poetry run flake8 <file>` to lint a modified file with Flake8.

### Overview of pre-commit hooks

The _SSB PyPI Template_ comes with a pre-commit configuration consisting of the following hooks:

**pre-commit hooks**

|                           |                                                                    |
| ------------------------- | ------------------------------------------------------------------ |
| [black]                   | Run the [Black] code formatter                                     |
| [ruff]                    | Run the [Ruff] linter                                              |
| [isort]                   | Rewrite source code to sort Python imports                         |
| [prettier]                | Run the [Prettier] code formatter                                  |
| [check-added-large-files] | Prevent giant files from being committed                           |
| [check-toml]              | Validate [TOML] files                                              |
| [check-yaml]              | Validate [YAML] files                                              |
| [end-of-file-fixer]       | Ensure files are terminated by a single newline                    |
| [trailing-whitespace]     | Ensure lines do not contain trailing whitespace                    |
| [pydoclint]               | Ensure Google-style docstrings are up to date with the source code |

### The Black hook

[Black] is the uncompromising Python code formatter.
One of its greatest features is its lack of configurability.
Blackened code looks the same regardless of the project you're reading.

### The Prettier hook

[Prettier] is an opinionated code formatter for many languages,
including YAML, Markdown, and JavaScript.
Like Black, it has few options,
and the _SSB PyPI Template_ uses none of them.

### The Ruff hook {#the-flake8-hook}

[Ruff] is a fast linter framework for Python.

### The isort hook {#the-isort-hook}

[isort] reorders imports in your Python code.
Imports are separated into three sections,
as recommended by [PEP 8][pep 8]: standard library, third party, first party.
There are two additional sections,
one at the top for [future imports],
the other at the bottom for [relative imports].
Within each section, `from` imports follow normal imports.
Imports are then sorted alphabetically.

The _SSB PyPI Template_ activates the [Black profile][isort black profile] for compatibility with the Black code formatter.
Furthermore, the [force_single_line][isort force_single_line] setting is enabled.
This splits imports onto separate lines to avoid merge conflicts.
Finally, two blank lines are enforced after imports for consistency,
via the [lines_after_imports][isort lines_after_imports] setting.

### The pyupgrade hook

[pyupgrade] upgrades your source code
to newer versions of the Python language and standard library.
The tool analyzes the [abstract syntax tree] of the modules in your project,
replacing deprecated or legacy usages with modern idioms.

The minimum supported Python version is declared in the relevant section of `.pre-commit-config.yaml`.
You should change this setting whenever you drop support for an old version of Python.

### Hooks from pre-commit-hooks

The pre-commit configuration also includes several smaller hooks
from the [pre-commit-hooks] repository.

## Type-checking with mypy {#type-checking-with-mypy}

!!! note

    [Type annotations], first introduced in Python 3.5,
    are a way to annotate functions and variables with types.
    With appropriate tooling,
    they can make your programs easier to understand, debug, and maintain.

    _Type-checking_ refers to the practice of
    verifying the type correctness of a program,
    using type annotations and type inference.
    There are two kinds of type checkers:

    - _Static type checkers_ verify the type correctness of your program
      without executing it, using static analysis.
    - _Runtime type checkers_ find type errors by instrumenting your code to
      type-check arguments and return values in function calls.
      This is particularly useful during the execution of unit tests.

    There is also an increasing number of libraries
    that leverage type annotations at runtime.
    For example, you can use type annotations to generate serialization schemas
    or command-line parsers.

[mypy] is the pioneer and _de facto_ reference implementation of static type checking in Python.
Invoke mypy via Nox, as explained in the section [The mypy session](#the-mypy-session).

mypy is configured in the `pyproject.toml` file,
using the `tool.mypy` table. For details about supported configuration
options, see the [official reference][mypy configuration].

The _SSB PyPI Template_ enables several configuration options which are off by default.
The following options are enabled for strictness and enhanced output:

- [`strict`](https://mypy.readthedocs.io/en/stable/command_line.html#cmdoption-mypy-strict)
- [`warn_unreachable`](https://mypy.readthedocs.io/en/stable/command_line.html#cmdoption-mypy-warn-unreachable)
- [`pretty`](https://mypy.readthedocs.io/en/stable/command_line.html#cmdoption-mypy-pretty)
- [`show_column_numbers`](https://mypy.readthedocs.io/en/stable/command_line.html#cmdoption-mypy-show-column-numbers)
- [`show_error_context`](https://mypy.readthedocs.io/en/stable/command_line.html#cmdoption-mypy-show-error-context)

## Checking dependencies with deptry

[deptry] is a command line tool to check for issues with dependencies in a Python project, such as unused or missing dependencies.

Usage: `poetry run deptry .` from the root directory.

## External services {#external-services}

Your GitHub repository can be integrated with several external services
for continuous integration and delivery.
This section describes these external services,
what they do, and how to set them up for your repository.

### PyPI

[PyPI] is the official Python Package Index.
Uploading your package to PyPI allows others to
download and install it to their system.

Follow these steps to set up PyPI for your repository:

1. Sign up at [PyPI].
2. Go to the Account Settings on PyPI,
   generate an API token, and copy it.
3. Go to the repository settings on GitHub, and
   add a secret named `PYPI_TOKEN` with the token you just copied.

PyPI is integrated with your repository
via the [Release workflow](#the-release-workflow).

### TestPyPI

[TestPyPI] is a test instance of the Python package registry.
It allows you to check your release before uploading it to the real index.

Follow these steps to set up TestPyPI for your repository:

1. Sign up at [TestPyPI].
2. Go to the Account Settings on TestPyPI,
   generate an API token, and copy it.
3. Go to the repository settings on GitHub, and
   add a secret named `TEST_PYPI_TOKEN` with the token you just copied.

TestPyPI is integrated with your repository
via the [Release workflow](#the-release-workflow).

### SonarCloud {#sonarcloud-integration}

[SonarCloud] is a reporting service for code quality and code coverage.

Follow these steps to set up SonarCloud for your repository:

1. Sign up at [SonarCloud] with your GitHub account.
2. If you don't have an organization in SonarCloud yet, create one.
   1. Click the plus-sign at upper right and select _Create new organization_.
   2. If you have a GitHub organization, import it. Otherwise, create one manually.
   3. **Important**: Set the _key_-field equal to your GitHub username.
      The _name_-field can be whatever you like.
3. Click the plus-sign at upper right and select _Analyze new project_,
   select your organization and the new repo to analyze, and then click
   the _Set Up_ button.
4. Set _new code_ to be based on _Number of days_ and 60 days (suggestion).
   And then click the _Create project_ button.
5. Select _Administration_, _Analysis Method_ and choose method: _With GitHub Actions_.
6. Follow the description to add a GitHub repository secret for the `SONAR_TOKEN`.
7. That's it. The next time a pull request is opened or a branch or merged to main
   on GitHub, the code will be analysed by SonarCloud.

The configuration is included in the repository,
in the file [sonar-project.properties][sonarcloud configuration].

The [Tests workflow](#the-tests-workflow) uploads the coverage data.

### Dependabot {#dependabot-integration}

[Dependabot] creates pull requests with automated dependency updates.

Please refer to the [official documentation][dependabot docs] for more details.

The configuration is included in the repository, in the file [.github/dependabot.yml].

It manages the following dependencies:

| Type of dependency | Managed files                       | See also                                              |
| ------------------ | ----------------------------------- | ----------------------------------------------------- |
| Python             | `poetry.lock`                       | [Managing dependencies](#managing-dependencies)       |
| Python             | `.github/workflows/constraints.txt` | [Constraints file](#workflow-constraints)             |
| GitHub Action      | `.github/workflows/*.yml`           | [GitHub Actions workflows](#github-actions-workflows) |

### GitHub Pages {#github-pages-integration}

[GitHub Pages] hosts the project documentation.
The [Documentation workflow](#the-documentation-workflow)
builds the documentation and deploys it
whenever you push to the default branch.

Follow these steps to set up GitHub Pages for your repository:

1. Open the **Settings** tab of your repository on GitHub, and select **Pages**.
2. Under **Build and deployment**, select **GitHub Actions** as the source.

Your documentation now has a public URL like this:

> _https://\<organization>.github.io/\<project>/_

The documentation dependencies are declared in the `doc` dependency group in `pyproject.toml`,
and are managed together with the other development dependencies.

## GitHub Actions workflows {#github-actions-workflows}

The _SSB PyPI Template_ uses [GitHub Actions]
to implement continuous integration and delivery.
With GitHub Actions,
you define so-called workflows
using [YAML] files located in the `.github/workflows` directory.

A _workflow_ is an automated process
consisting of one or many jobs,
each of which executes a series of steps.
Workflows are triggered by events,
for example when a commit is pushed
or when a release is published.
You can learn more about
the workflow language and its supported keywords
in the [official reference][github actions syntax].

!!! note

    Real-time logs for workflow runs are available
    from the _Actions_ tab in your GitHub repository.

### Overview of workflows

The _SSB PyPI Template_ defines the following workflows:

**GitHub Actions workflows**

| Workflow                                     | File          | Description                                | Trigger               |
| -------------------------------------------- | ------------- | ------------------------------------------ | --------------------- |
| [Tests](#the-tests-workflow)                 | `tests.yml`   | Run the test suite with [Nox]              | Push, PR              |
| [Release](#the-release-workflow)             | `release.yml` | Upload the package to [PyPI]               | Push (default branch) |
| [Labeler](#the-labeler-workflow)             | `labeler.yml` | Manage GitHub project labels               | Push (default branch) |
| [Documentation](#the-documentation-workflow) | `docs.yml`    | Deploy the documentation to [GitHub Pages] | Push (default branch) |

### Overview of GitHub Actions

Workflows use the following GitHub Actions:

**GitHub Actions**

|                                             |                                                 |
| ------------------------------------------- | ----------------------------------------------- |
| [actions/cache]                             | Cache dependencies and build outputs            |
| [actions/checkout]                          | Check out the Git repository                    |
| [actions/download-artifact]                 | Download artifacts from workflows               |
| [actions/setup-python]                      | Set up workflows with a specific Python version |
| [actions/upload-artifact]                   | Upload artifacts from workflows                 |
| [sonarsource/sonarcloud-github-action]      | Upload coverage to SonarCloud                   |
| [crazy-max/ghaction-github-labeler]         | Manage labels on GitHub as code                 |
| [pypa/gh-action-pypi-publish]               | Upload packages to PyPI and TestPyPI            |
| [release-drafter/release-drafter]           | Draft and publish GitHub Releases               |
| [salsify/action-detect-and-tag-new-version] | Detect and tag new versions in a repository     |

!!! note

    GitHub Actions used by the workflows are managed by [Dependabot](#dependabot-integration).
    When newer versions of GitHub Actions become available,
    Dependabot updates the workflows that use them and submits a pull request.

### Constraints file {#workflow-constraints}

GitHub Actions workflows install the following tools:

- [pip]
- [virtualenv]
- [Poetry]
- [Nox]

These dependencies are pinned using a [constraints file]
located in `.github/workflow/constraints.txt`.

!!! note

    The constraints file is managed by [Dependabot](#dependabot-integration).
    When newer versions of the tools become available,
    Dependabot updates the constraints file and submits a pull request.

### The Tests workflow {#the-tests-workflow}

The Tests workflow runs checks using Nox.
It is triggered on every push to the repository,
and when a pull request is opened or receives new commits.

Each Nox session runs in a separate job,
using the current release of Python
and the [latest Ubuntu runner][github actions runners].
Selected Nox sessions also run on Windows and macOS,
and with older Python versions,
as shown in the table below:

**Jobs in the Tests workflow**

|                                       |          |                  |
| ------------------------------------- | -------- | ---------------- |
| Nox session                           | Platform | Python versions  |
| [pre-commit](#the-pre-commit-session) | Ubuntu   | 3.10             |
| [mypy](#the-mypy-session)             | Ubuntu   | 3.10, 3.11, 3.12 |
| [tests](#the-tests-session)           | Ubuntu   | 3.10, 3.11, 3.12 |
| [tests](#the-tests-session)           | Windows  | 3.12             |
| [tests](#the-tests-session)           | macOS    | 3.12             |
| [coverage](#the-coverage-session)     | Ubuntu   | 3.12             |
| [typeguard](#the-typeguard-session)   | Ubuntu   | 3.10             |
| [xdoctest](#the-xdoctest-session)     | Ubuntu   | 3.10             |
| [docs-build](#the-docs-build-session) | Ubuntu   | 3.10             |

The workflow uploads the generated documentation as a [workflow artifact][github actions artifacts].
Building the documentation only serves the purpose of catching issues in pull requests.
The [Documentation workflow](#the-documentation-workflow) deploys the documentation independently.

The workflow also uploads coverage data to [SonarCloud] after running tests.
It generates a coverage report in [Cobertura] XML format,
using the [coverage session](#the-coverage-session).
The report is uploaded
using the official [SonarSource GitHub Action][sonarsource/sonarcloud-github-action].

The Tests workflow uses the following GitHub Actions:

- [actions/checkout] for checking out the Git repository
- [actions/setup-python] for setting up the Python interpreter
- [actions/download-artifact] to download the coverage data of each tests session
- [actions/cache] for caching pre-commit environments
- [actions/upload-artifact] to upload the generated documentation and the coverage data of each tests session
- [sonarsource/sonarcloud-github-action] for uploading to [SonarCloud]

The Tests workflow is defined in `.github/workflows/tests.yml`.

### The Release workflow {#the-release-workflow}

The Release workflow publishes your package on [PyPI], the Python Package Index.
The workflow also creates a version tag in the GitHub repository,
and publishes a GitHub Release using [Release Drafter].
The workflow is triggered on every push to the default branch.

Release steps only run if the package version was bumped.
If the package version did not change,
the package is instead uploaded to [TestPyPI] as a prerelease,
and only a draft GitHub Release is created.
TestPyPI is a test instance of the Python Package Index.

The Release workflow uses API tokens to access [PyPI] and [TestPyPI].
You can generate these tokens from your account settings on these services.
The tokens need to be stored as secrets in the repository settings on GitHub:

**Secrets**

|                   |                      |
| ----------------- | -------------------- |
| `PYPI_TOKEN`      | [PyPI] API token     |
| `TEST_PYPI_TOKEN` | [TestPyPI] API token |

The Release workflow uses the following GitHub Actions:

- [actions/checkout] for checking out the Git repository
- [actions/setup-python] for setting up the Python interpreter
- [salsify/action-detect-and-tag-new-version] for tagging on version bumps
- [pypa/gh-action-pypi-publish] for uploading the package to PyPI or TestPyPI
- [release-drafter/release-drafter] for publishing the GitHub Release

Release notes are populated with the titles and authors of merged pull requests.
You can group the pull requests into separate sections
by applying labels to them, like this:

--8<-- "docs/quickstart.md:release-drafter-sections"

The workflow is defined in `.github/workflows/release.yml`.
The Release Drafter configuration is located in `.github/release-drafter.yml`.

### The Labeler workflow {#the-labeler-workflow}

The Labeler workflow manages the labels used in GitHub issues
and pull requests based on a description file `.github/labels.yaml`.
In this file each label is described with
a `name`,
a `description`
and a `color`.
The workflow is triggered on every push to the default branch.

The workflow creates or updates project labels if they are missing
or different compared to the `labels.yml` file content.

The workflow does not delete labels already configured in the GitHub UI
and not in the `labels.yml` file.
You can change this behavior and add ignore patterns
in the settings of the workflow (see [GitHub Labeler] documentation).

The Labeler workflow uses the following GitHub Actions:

- [actions/checkout] for checking out the Git repository
- [crazy-max/ghaction-github-labeler] for updating the GitHub project labels

The workflow is defined in `.github/workflows/labeler.yml`.
The GitHub Labeler configuration is located in `.github/labels.yml`.

### The Documentation workflow {#the-documentation-workflow}

The Documentation workflow builds the documentation with [Zensical]
and deploys it to [GitHub Pages](#github-pages-integration).
The workflow is triggered on every push to the default branch,
and can also be started manually from the Actions tab.

The Documentation workflow uses the following GitHub Actions:

- [actions/checkout] for checking out the Git repository
- [actions/upload-pages-artifact] for uploading the generated site
- [actions/deploy-pages] for deploying the site to GitHub Pages

The workflow is defined in `.github/workflows/docs.yml`.

## Tutorials {#tutorials}

First, make sure you have all the [requirements](#installation) installed.

### How to test your project {#how-to-test-your-project}

Run the test suite using [Nox](#using-nox):

```console
nox -r
```

### How to run your code

First, install the project and its dependencies to the Poetry environment:

```console
poetry install
```

Run an interactive session in the environment:

```console
poetry run python
```

Invoke the command-line interface of your package:

```console
poetry run <project>
```

### How to make code changes

1. Run the tests,
   [as explained above](#how-to-test-your-project).<br>
   All tests should pass.
2. Add a failing test
   [under the tests directory](#the-test-suite).<br>
   Run the tests again to verify that your test fails.
3. Make your changes to the package,
   [under the src directory](#the-initial-package).<br>
   Run the tests to verify that all tests pass again.

### How to push code changes

Create a branch for your changes:

```console
git switch --create my-topic-branch main
```

Create a series of small, single-purpose commits:

```console
git add <files>
git commit
```

Push your branch to GitHub:

```console
git push --set-upstream origin my-topic-branch
```

The push triggers the following automated steps:

- [The test suite runs against your branch](#the-tests-workflow).

### How to open a pull request

Open a pull request for your branch on GitHub:

1. Select your branch from the _Branch_ menu.
2. Click **New pull request**.
3. Enter the title for the pull request.
4. Enter a description for the pull request.
5. Apply a [label identifying the type of change](#the-release-workflow)
6. Click **Create pull request**.

Release notes are pre-filled with the titles of merged pull requests.

### How to accept a pull request

If all checks are marked as passed,
merge the pull request using the squash-merge strategy (recommended):

1. Click **Squash and Merge**.
   (Select this option from the dropdown menu of the merge button, if it is not shown.)
2. Click **Confirm squash and merge**.
3. Click **Delete branch**.

This triggers the following automated steps:

- [The test suite runs against the main branch](#the-tests-workflow).
- [The draft GitHub Release is updated](#the-release-workflow).
- [A pre-release of the package is uploaded to TestPyPI](#the-release-workflow).
- [The documentation is deployed to GitHub Pages](#the-documentation-workflow).

In your local repository,
update the main branch:

```console
git switch main
git pull origin main
```

Optionally, remove the merged topic branch
from the local repository as well:

```console
git remote prune origin
git branch --delete --force my-topic-branch
```

The original commits remain accessible from the pull request
(_Commits_ tab).

### How to make a release

Releases are triggered by a version bump on the default branch.
It is recommended to do this in a separate pull request:

1. Switch to a branch.
2. Bump the version using [poetry version].
3. Commit and push to GitHub.
4. Open a pull request.
5. Merge the pull request.

The individual steps for bumping the version are:

```console
git switch --create release main
poetry version <version>
git commit --message="<project> <version>" pyproject.toml
git push origin release
```

If you're not sure which version number to choose,
read about [Semantic Versioning].
Versioning rules for Python packages are laid down in [PEP 440][pep 440].

Before merging the pull request for the release,
go through the following checklist:

- The pull request passes all checks.
- The development release on [TestPyPI] looks good.
- All pull requests for the release have been merged.

Merging the pull request triggers the
[Release workflow](#the-release-workflow).
This workflow performs the following automated steps:

- Publish the package on PyPI.
- Publish a GitHub Release.
- Apply a Git tag to the repository.

## The Hypermodern Python blog

The project setup is described in detail in the [Hypermodern Python] article series:

- [Chapter 1: Setup][hypermodern python chapter 1]
- [Chapter 2: Testing][hypermodern python chapter 2]
- [Chapter 3: Linting][hypermodern python chapter 3]
- [Chapter 4: Typing][hypermodern python chapter 4]
- [Chapter 5: Documentation][hypermodern python chapter 5]
- [Chapter 6: CI/CD][hypermodern python chapter 6]

You can also read the articles on [this blog][hypermodern python blog].

[--reuse-existing-virtualenvs]: https://nox.thea.codes/en/stable/usage.html#reusing-virtualenvs
[.gitattributes]: https://git-scm.com/book/en/Customizing-Git-Git-Attributes
[.github/dependabot.yml]: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file
[.gitignore]: https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository#_ignoring
[2026.11.11]: https://github.com/cjolowicz/cookiecutter-hypermodern-python/releases/tag/2026.11.11
[__main__]: https://docs.python.org/3/library/__main__.html
[abstract syntax tree]: https://docs.python.org/3/library/ast.html
[actions/cache]: https://github.com/actions/cache
[actions/checkout]: https://github.com/actions/checkout
[actions/download-artifact]: https://github.com/actions/download-artifact
[actions/setup-python]: https://github.com/actions/setup-python
[actions/upload-artifact]: https://github.com/actions/upload-artifact
[bandit codes]: https://bandit.readthedocs.io/en/latest/plugins/index.html#complete-test-plugin-listing
[bandit]: https://github.com/PyCQA/bandit
[batchelder include]: https://nedbatchelder.com/blog/202008/you_should_include_your_tests_in_coverage.html
[black]: https://github.com/psf/black
[calendar versioning]: https://calver.org
[cannon semver]: https://snarky.ca/why-i-dont-like-semver/
[check-added-large-files]: https://github.com/pre-commit/pre-commit-hooks#check-added-large-files
[check-toml]: https://github.com/pre-commit/pre-commit-hooks#check-toml
[check-yaml]: https://github.com/pre-commit/pre-commit-hooks#check-yaml
[click.testing.clirunner]: https://click.palletsprojects.com/en/7.x/testing/
[click]: https://click.palletsprojects.com/
[cobertura]: https://cobertura.github.io/cobertura/
[constraints file]: https://pip.pypa.io/en/stable/user_guide/#constraints-files
[contributor covenant]: https://www.contributor-covenant.org
[cookiecutter]: https://github.com/cookiecutter/cookiecutter
[coverage.py]: https://coverage.readthedocs.io/
[crazy-max/ghaction-github-labeler]: https://github.com/crazy-max/ghaction-github-labeler
[cruft]: https://cruft.github.io/cruft/
[curl]: https://curl.se
[cyclomatic complexity]: https://en.wikipedia.org/wiki/Cyclomatic_complexity
[dependabot docs]: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates
[dependabot issue 4435]: https://github.com/dependabot/dependabot-core/issues/4435
[dependabot]: https://github.com/features/security/
[deptry]: https://deptry.com/
[dev-prod parity]: https://12factor.net/dev-prod-parity
[editable install]: https://pip.pypa.io/en/stable/cli/pip_install/#install-editable
[end-of-file-fixer]: https://github.com/pre-commit/pre-commit-hooks#end-of-file-fixer
[flake8 configuration]: https://flake8.pycqa.org/en/latest/user/configuration.html
[flake8-bandit]: https://github.com/tylerwince/flake8-bandit
[flake8-bugbear codes]: https://github.com/PyCQA/flake8-bugbear#list-of-warnings
[flake8-bugbear]: https://github.com/PyCQA/flake8-bugbear
[flake8-docstrings]: https://github.com/pycqa/flake8-docstrings
[flake8-rst-docstrings]: https://github.com/peterjc/flake8-rst-docstrings
[flake8]: http://flake8.pycqa.org
[future imports]: https://docs.python.org/3/library/__future__.html
[gabor version]: https://bernat.tech/posts/version-numbers/
[git hook]: https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks
[git]: https://www.git-scm.com
[github actions artifacts]: https://docs.github.com/en/actions/using-workflows/storing-workflow-data-as-artifacts
[github actions runners]: https://docs.github.com/en/actions/concepts/runners/about-github-hosted-runners
[github actions syntax]: https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions
[github actions]: https://github.com/features/actions
[github labeler]: https://github.com/marketplace/actions/github-labeler
[github release]: https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases
[github renaming]: https://github.com/github/renaming
[github]: https://github.com/
[google docstring style]: https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings
[hypermodern python blog]: https://blog.claudiojolowicz.com/posts/hypermodern-python-01-setup/
[hypermodern python chapter 1]: https://blog.claudiojolowicz.com/posts/hypermodern-python-01-setup/
[hypermodern python chapter 2]: https://blog.claudiojolowicz.com/posts/hypermodern-python-02-testing/
[hypermodern python chapter 3]: https://blog.claudiojolowicz.com/posts/hypermodern-python-03-linting/
[hypermodern python chapter 4]: https://blog.claudiojolowicz.com/posts/hypermodern-python-04-typing/
[hypermodern python chapter 5]: https://blog.claudiojolowicz.com/posts/hypermodern-python-05-documentation/
[hypermodern python chapter 6]: https://blog.claudiojolowicz.com/posts/hypermodern-python-06-ci-cd/
[hypermodern python cookiecutter]: https://github.com/cjolowicz/cookiecutter-hypermodern-python
[hypermodern python]: https://blog.claudiojolowicz.com/posts/hypermodern-python-01-setup/
[import hook]: https://docs.python.org/3/reference/import.html#import-hooks
[isort black profile]: https://isort.readthedocs.io/en/latest/configuration/black_compatibility.html
[isort force_single_line]: https://isort.readthedocs.io/en/latest/configuration/options.html#force-single-line
[isort lines_after_imports]: https://isort.readthedocs.io/en/latest/configuration/options.html#lines-after-imports
[isort]: https://pycqa.github.io/isort/
[jinja]: https://palletsprojects.com/p/jinja/
[json]: https://www.json.org/
[markdown]: https://spec.commonmark.org/current/
[mccabe codes]: https://github.com/PyCQA/mccabe#plugin-for-flake8
[mccabe]: https://github.com/PyCQA/mccabe
[mit license]: https://opensource.org/license/mit/
[mypy configuration]: https://mypy.readthedocs.io/en/stable/config_file.html
[mypy]: https://mypy-lang.org/
[nox-poetry]: https://nox-poetry.readthedocs.io/
[nox]: https://nox.thea.codes/
[package metadata]: https://packaging.python.org/en/latest/specifications/core-metadata/
[pep 257]: https://peps.python.org/pep-0257/
[pep 440]: https://peps.python.org/pep-0440/
[pep 517]: https://peps.python.org/pep-0517/
[pep 518]: https://peps.python.org/pep-0518/
[pep 561]: https://peps.python.org/pep-0561/
[pep 8]: https://peps.python.org/pep-0008/
[pep8-naming codes]: https://github.com/pycqa/pep8-naming#pep-8-naming-conventions
[pep8-naming]: https://github.com/pycqa/pep8-naming
[pip install]: https://pip.pypa.io/en/stable/reference/pip_install/
[pip]: https://pip.pypa.io/
[pipx]: https://pipxproject.github.io/pipx/
[poetry add]: https://python-poetry.org/docs/cli/#add
[poetry env]: https://python-poetry.org/docs/managing-environments/
[poetry export]: https://python-poetry.org/docs/cli/#export
[poetry install]: https://python-poetry.org/docs/cli/#install
[poetry remove]: https://python-poetry.org/docs/cli/#remove
[poetry run]: https://python-poetry.org/docs/cli/#run
[poetry show]: https://python-poetry.org/docs/cli/#show
[poetry update]: https://python-poetry.org/docs/cli/#update
[poetry version]: https://python-poetry.org/docs/cli/#version
[poetry]: https://python-poetry.org/
[pre-commit autoupdate]: https://pre-commit.com/#pre-commit-autoupdate
[pre-commit configuration]: https://pre-commit.com/#adding-pre-commit-plugins-to-your-project
[pre-commit repository-local hooks]: https://pre-commit.com/#repository-local-hooks
[pre-commit system hooks]: https://pre-commit.com/#system
[pre-commit-hooks]: https://github.com/pre-commit/pre-commit-hooks
[pre-commit]: https://pre-commit.com/
[prettier]: https://prettier.io/
[pydoclint]: https://github.com/jsh9/pydoclint
[pycodestyle codes]: https://pycodestyle.pycqa.org/en/latest/intro.html#error-codes
[pycodestyle]: https://pycodestyle.pycqa.org/en/latest/
[pydocstyle codes]: http://www.pydocstyle.org/en/stable/error_codes.html
[pydocstyle]: http://www.pydocstyle.org/
[pyenv wiki]: https://github.com/pyenv/pyenv/wiki/Common-build-problems
[pyenv]: https://github.com/pyenv/pyenv
[pyflakes codes]: https://flake8.pycqa.org/en/latest/user/error-codes.html
[pyflakes]: https://github.com/PyCQA/pyflakes
[pygments]: https://pygments.org/
[pypa/gh-action-pypi-publish]: https://github.com/pypa/gh-action-pypi-publish
[pypi]: https://pypi.org/
[pyproject.toml]: https://python-poetry.org/docs/pyproject/
[pytest layout]: https://docs.pytest.org/en/latest/explanation/goodpractices.html#choosing-a-test-layout
[pytest]: https://docs.pytest.org/en/latest/
[python build]: https://python-poetry.org/docs/cli/#build
[python package]: https://docs.python.org/3/tutorial/modules.html#packages
[python publish]: https://python-poetry.org/docs/cli/#publish
[python website]: https://www.python.org/
[pyupgrade]: https://github.com/asottile/pyupgrade
[relative imports]: https://docs.python.org/3/reference/import.html#package-relative-imports
[release drafter]: https://github.com/release-drafter/release-drafter
[release-drafter/release-drafter]: https://github.com/release-drafter/release-drafter
[requirements file]: https://pip.readthedocs.io/en/stable/user_guide/#requirements-files
[restructuredtext]: https://docutils.sourceforge.io/rst.html
[ruff]: https://docs.astral.sh/ruff/
[safety]: https://github.com/pyupio/safety
[salsify/action-detect-and-tag-new-version]: https://github.com/salsify/action-detect-and-tag-new-version
[schreiner constraints]: https://iscinumpy.gitlab.io/post/bound-version-constraints/
[schreiner poetry]: https://iscinumpy.gitlab.io/post/poetry-versions/
[semantic versioning]: https://semver.org/
[sonarcloud]: https://www.sonarsource.com/products/sonarcloud/
[sonarcloud configuration]: https://docs.sonarsource.com/sonarcloud/enriching/test-coverage/python-test-coverage/#add-the-coverage-analysis-parameter
[sonarsource/sonarcloud-github-action]: https://github.com/SonarSource/sonarcloud-github-action
[ssb pypi template]: https://github.com/statisticsnorway/ssb-pypitemplate
[statistics norway]: https://www.ssb.no/
[test fixture]: https://docs.pytest.org/en/latest/explanation/fixtures.html#about-fixtures
[testpypi]: https://test.pypi.org/
[toml]: https://github.com/toml-lang/toml
[tox]: https://tox.wiki/en/latest/
[trailing-whitespace]: https://github.com/pre-commit/pre-commit-hooks#trailing-whitespace
[type annotations]: https://docs.python.org/3/library/typing.html
[typeguard]: https://github.com/agronholm/typeguard
[unix-style line endings]: https://en.wikipedia.org/wiki/Newline
[uv]: https://docs.astral.sh/uv/
[versions and constraints]: https://python-poetry.org/docs/dependency-specification/
[virtual environment]: https://docs.python.org/3/tutorial/venv.html
[virtualenv]: https://virtualenv.pypa.io/
[wheel]: https://www.python.org/dev/peps/pep-0427/
[xdoctest]: https://github.com/Erotemic/xdoctest
[yaml]: https://yaml.org/
[actions/deploy-pages]: https://github.com/actions/deploy-pages
[actions/upload-pages-artifact]: https://github.com/actions/upload-pages-artifact
[awesome-nav]: https://lukasgeiter.github.io/mkdocs-awesome-nav/
[diátaxis]: https://diataxis.fr/
[mkdocstrings]: https://mkdocstrings.github.io/
[snippets]: https://facelessuser.github.io/pymdown-extensions/extensions/snippets/
[zensical configuration]: https://zensical.org/docs/setup/basics/
[zensical]: https://zensical.org/
[github pages]: https://pages.github.com/
