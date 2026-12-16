# Contributing

## Build

See README.md. Toolchain: MSYS2 mingw32 (i686). Build with `build-fast.bat`.

## Commits

- One logical change per commit.
- Write the subject in imperative mood, 50 chars or less.
- Reference issues when applicable.

## Tests

- Run `python -m unittest discover -s tests` before committing.
- Run `python scripts/check_locales.py` and `python scripts/check_hook_docs.py`.
- Keep the build warning-free (`build-fast.bat` fails on warnings).

## Code style

- C++17, no exceptions, no RTTI (`-fno-exceptions -fno-rtti`).
- No standard library in game code (nostdlib); use Win32 APIs.
- Comments may be in Chinese; keep them accurate.

## Pull requests

- Describe the change and how you tested it.
- Do not commit build artifacts (`dist/*.dll`, `obj/`).
