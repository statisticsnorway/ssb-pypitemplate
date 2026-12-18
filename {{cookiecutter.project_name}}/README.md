# {{ cookiecutter.friendly_name }}

[![PyPI](https://img.shields.io/pypi/v/{{cookiecutter.project_name}}.svg)][pypi status]
[![Status](https://img.shields.io/pypi/status/{{cookiecutter.project_name}}.svg)][pypi status]
[![Python Version](https://img.shields.io/pypi/pyversions/{{cookiecutter.project_name}})][pypi status]
[![License](https://img.shields.io/pypi/l/{{cookiecutter.project_name}})][license]

[![Documentation](https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/actions/workflows/docs.yml/badge.svg)][documentation]
[![Tests](https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/actions/workflows/tests.yml/badge.svg)][tests]
[![Coverage](https://sonarcloud.io/api/project_badges/measure?project={{cookiecutter.github_organization}}_{{cookiecutter.project_name}}&metric=coverage)][sonarcov]
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project={{cookiecutter.github_organization}}_{{cookiecutter.project_name}}&metric=alert_status)][sonarquality]

[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)][pre-commit]
[![Black](https://img.shields.io/badge/code%20style-black-000000.svg)][black]
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Poetry](https://img.shields.io/endpoint?url=https://python-poetry.org/badge/v0.json)][poetry]

[pypi status]: https://pypi.org/project/{{cookiecutter.project_name}}/
[documentation]: https://{{cookiecutter.github_organization}}.github.io/{{cookiecutter.project_name}}
[tests]: https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/actions?workflow=Tests
[sonarcov]: https://sonarcloud.io/summary/overall?id={{cookiecutter.github_organization}}_{{cookiecutter.project_name}}
[sonarquality]: https://sonarcloud.io/summary/overall?id={{cookiecutter.github_organization}}_{{cookiecutter.project_name}}
[pre-commit]: https://github.com/pre-commit/pre-commit
[black]: https://github.com/psf/black
[poetry]: https://python-poetry.org/
[zensical]: https://zensical.org/
[diátaxis]: https://diataxis.fr/

## Features

- TODO

## Requirements

- TODO

## Installation

You can install _{{cookiecutter.friendly_name}}_ via [pip] from [PyPI]:

```console
pip install {{cookiecutter.project_name}}
```

## Usage

Please see the [Reference Guide] for details.

## Documentation

The [documentation] is built with [Zensical] and organised after the [Diátaxis] framework,
which divides content into four kinds, each serving a different need:

| Section           | Use it when you want to…                   | Folder              |
| ----------------- | ------------------------------------------ | ------------------- |
| **Tutorials**     | learn by following a guided lesson         | `docs/tutorials/`   |
| **How-to guides** | solve a specific problem or task           | `docs/how-to/`      |
| **Explanation**   | understand background, concepts and design | `docs/explanation/` |
| **Reference**     | look up precise technical facts            | `docs/reference/`   |

The [Reference Guide] is generated from the docstrings in the source code.

Add a Markdown file to the matching folder under `docs/` and it appears in the navigation automatically.
The navigation order is defined in `docs/.nav.yml`.
This README is also the home page of the documentation site.

To preview the documentation locally with live reloading:

```console
nox -s docs
```

### Architecture decisions

Significant decisions are recorded as Architecture Decision Records (ADRs) in [`docs/adr/`][adr].
Any ADRs appear in the site navigation once they exist.
An ADR is written only when a choice is hard to reverse, would be surprising without context,
and is the result of a real trade-off between genuine alternatives.
To add one, copy the [ADR template] to `docs/adr/NNNN-short-slug.md`.

## Contributing

Contributions are very welcome.
To learn more, see the [Contributor Guide].

## License

Distributed under the terms of the [{{cookiecutter.license.replace("-", " ")}} license][license],
_{{cookiecutter.friendly_name}}_ is free and open source software.

## Issues

If you encounter any problems,
please [file an issue] along with a detailed description.

## Credits

This project was generated from [Statistics Norway]'s [SSB PyPI Template].

[statistics norway]: https://www.ssb.no/en
[pypi]: https://pypi.org/
[ssb pypi template]: https://github.com/statisticsnorway/ssb-pypitemplate
[file an issue]: https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/issues
[pip]: https://pip.pypa.io/
[license]: https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/blob/main/LICENSE
[contributor guide]: https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/blob/main/CONTRIBUTING.md
[reference guide]: https://{{cookiecutter.github_organization}}.github.io/{{cookiecutter.project_name}}/reference/api/
[adr]: https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/tree/main/docs/adr
[adr template]: https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/blob/main/docs/adr/adr-template.md
