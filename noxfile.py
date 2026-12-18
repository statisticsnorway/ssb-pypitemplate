"""Nox sessions."""
from pathlib import Path

import nox
from nox.sessions import Session

owner, repository = "statisticsnorway", "ssb-pypitemplate"
labels = "cookiecutter", "documentation"
bump_paths = "README.md", "docs/guide.md", "docs/index.md", "docs/quickstart.md"


@nox.session(name="prepare-release")
def prepare_release(session: Session) -> None:
    """Prepare a GitHub release."""
    args = [
        f"--owner={owner}",
        f"--repository={repository}",
        *[f"--bump={path}" for path in bump_paths],
        *[f"--label={label}" for label in labels],
        *session.posargs,
    ]
    session.install("click", "github3.py")
    session.run("python", "tools/prepare-github-release.py", *args, external=True)


@nox.session(name="publish-release")
def publish_release(session: Session) -> None:
    """Publish a GitHub release."""
    args = [f"--owner={owner}", f"--repository={repository}", *session.posargs]
    session.install("click", "github3.py")
    session.run("python", "tools/publish-github-release.py", *args, external=True)


nox.options.sessions = ["docs-build", "linkcheck"]
site_dir = Path(".generated", "docs")


@nox.session(name="docs-build")
def docs_build(session: Session) -> None:
    """Build the documentation."""
    args = session.posargs or ["--clean", "--strict"]
    session.install("-r", "docs/requirements.txt")
    session.run("zensical", "build", *args)


@nox.session
def docs(session: Session) -> None:
    """Build and serve the documentation with live reloading on file changes."""
    args = session.posargs or ["--open"]
    session.install("-r", "docs/requirements.txt")
    session.run("zensical", "serve", *args)


@nox.session
def linkcheck(session: Session) -> None:
    """Check links in the built documentation with lychee."""
    if not site_dir.exists():
        session.error(f"{site_dir} does not exist; run the docs-build session first")
    args = session.posargs or [str(site_dir)]
    session.install("-r", "docs/requirements.txt")
    session.run("lychee", "--config", "lychee.toml", *args)


@nox.session(name="dependencies-table")
def dependencies_table(session: Session) -> None:
    """Print the dependencies table."""
    session.install("tomli")
    session.run("python", "tools/dependencies-table.py", external=True)
