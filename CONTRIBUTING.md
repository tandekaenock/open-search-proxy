# Contributing

Thanks for helping build Open Search.

## Development setup

1. Install Python 3.11 or newer.
2. Clone the repository.
3. Create a virtual environment.
4. Install the project in editable mode:

```bash
python -m pip install -e .
```

## Running tests

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

## Style

- Keep the code dependency-light unless there is a clear product benefit.
- Prefer small, testable functions.
- Preserve cross-platform behavior for Linux, macOS, and Windows.
- Document any privacy tradeoffs in code or docs when they are user-facing.

## Pull requests

- Include tests for behavior changes when practical.
- Update documentation when flags or defaults change.
- Keep commits focused so review is easy.
