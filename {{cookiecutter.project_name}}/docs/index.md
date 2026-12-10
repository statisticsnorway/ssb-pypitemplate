# Home

Welcome to the documentation for _{{cookiecutter.friendly_name}}_.

The documentation is organised according to [Diátaxis], which divides content
into four kinds, each serving a different need:

| Section           | Use it when you want to…                   | Folder              |
| ----------------- | ------------------------------------------ | ------------------- |
| **Tutorials**     | learn by following a guided lesson         | `docs/tutorials/`   |
| **How-to guides** | solve a specific problem or task           | `docs/how-to/`      |
| **Explanation**   | understand background, concepts and design | `docs/explanation/` |
| **Reference**     | look up precise technical facts            | `docs/reference/`   |

The [API reference](reference/api/index.md) is generated automatically from the
docstrings in the source code.

## Navigating the documentation

Use the navigation menu to browse each section.
Start with the [README](readme.md) for an overview of the project,
then pick the section that matches what you need.

## Adding documentation

Add a Markdown file to the matching folder under `docs/`.
It appears in the navigation automatically;
sections without any pages are hidden.
The navigation order is defined in `docs/.nav.yml`.

## Project policies

- [Contributor Guide][contributing]
- [Code of Conduct][code of conduct]
- [Security Policy][security]
- [License][license]
- [Changelog][changelog]

[diátaxis]: https://diataxis.fr/
[contributing]: https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/blob/main/CONTRIBUTING.md
[code of conduct]: https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/blob/main/CODE_OF_CONDUCT.md
[security]: https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/blob/main/SECURITY.md
[license]: https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/blob/main/LICENSE
[changelog]: https://github.com/{{cookiecutter.github_organization}}/{{cookiecutter.project_name}}/releases
