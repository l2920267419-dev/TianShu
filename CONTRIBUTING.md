# Contributing

Thanks for improving TianShu.

## Before opening a pull request

- Run `python test_hardening.py`, `python test_install.py`, `python test_match.py` and `python eval_match.py`.
- Check that the change does not write to a real user's skill directory. Use an isolated `LOCALAPPDATA` for UI and store tests.
- Keep `启动.bat` in GBK encoding with CRLF line endings.
- Do not commit `.exe`, build output, logs, caches, screenshots containing personal data, or local absolute paths.

## Code comments

- Put a short module or function docstring on public boundaries.
- Explain security invariants, failure paths and transactional behavior; do not restate obvious code.
- Comments and docstrings are written in English so the project remains accessible to external contributors.
- User-facing documentation is Chinese-first; keep the English summary in the README.

## Commits

Use focused commits with a conventional prefix, for example:

```text
fix(store): reject manifests without an integrity hash
docs: add open-source README and license
```
