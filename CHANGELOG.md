# Changelog

All notable changes to this project will be documented in this file.

## [1.0.1] - 2026-12-08

### Fixed
- Replaced deprecated `soup.findAll` with `soup.find_all`.
- Guarded live HTTP execution under `if __name__ == "__main__":` and added explicit `timeout=15` and browser headers.

### Added
- Deterministic offline unit tests in `tests/test_serp_links.py`.
- Runnable offline example in `examples/quickstart.py`.
- `docs/spec.md`, `CHANGELOG.md`, and updated `README.md`.
