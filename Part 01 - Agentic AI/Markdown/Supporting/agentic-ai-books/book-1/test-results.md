# Chapter 1 verification

14 December 2026 · CPython 3.12.16 · uv 0.13.13 · Pandoc 3.1.11.1

| Check | Result |
| --- | --- |
| pytest 8.4.2 | 14 passed |
| Ruff 0.13.2 | Lint and formatting passed |
| mypy 1.18.2 | Strict checking passed for all eight Python files |
| EPUBCheck 5.4.0 | No errors or warnings |
| Printed Python | All seven file listings matched the tested files. Maximum line length was 40 characters. |
| Navigation | All 13 internal navigation targets resolved, including the cover and contents landmarks |
| Notebook | Validated the document and ran all three cells in an in-process Jupyter kernel |
| Display | Previewed reflowed text, code and table at 370 × 650 in light and simulated dark mode |

The local workspace blocked the ordinary networked notebook kernel launch. An in-process kernel executed the cells successfully. The browser-based JupyterLab workflow and physical Kindle display still need device checks. No external model was called.
