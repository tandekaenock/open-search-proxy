# Publishing To PyPI

Open Search is prepared for PyPI Trusted Publishing through GitHub Actions.

## Local release checks

Build and validate the package locally:

```bash
python -m pip install -e ".[dev]"
python -m build
python -m twine check dist/*
```

## One-time PyPI setup

1. Create the `open-search-proxy` project on PyPI.
2. In PyPI project settings, add a Trusted Publisher for the GitHub repository.
3. Point it at the `release.yml` workflow.

## Release flow

1. Update the version in [pyproject.toml](/home/endnote/rand/Ideas/skill/pyproject.toml) and [__init__.py](/home/endnote/rand/Ideas/skill/src/open_search/__init__.py).
2. Commit and push to `main`.
3. Create and push a Git tag like `v0.1.0`.
4. GitHub Actions builds the package and publishes it to PyPI.

## Notes

- Trusted Publishing avoids storing a long-lived PyPI token in GitHub secrets.
- The release workflow also uploads build artifacts so failures are easier to inspect.
