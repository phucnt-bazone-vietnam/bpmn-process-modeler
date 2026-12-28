# Security

## What the skill does on your machine

- `scripts/build_bpmn.py` reads one JSON file and writes one output file. It makes no network calls.
- `scripts/review_bpmn.py` reads one `.bpmn` file and writes one HTML file. It rejects files that declare `DOCTYPE` or `ENTITY`.
- Neither script runs other programs or reads credentials.

## Network access

| When | Destination | Protection |
|---|---|---|
| `--download-xsd`, first run only | `repo1.maven.org` (Camunda BPMN library, XSD files only; cached in `~/.cache/bpmn-assistant`) | pinned version and SHA-256 check |
| Opening a `.review.html` page | `unpkg.com` (bpmn-js 17.11.1) | pinned version and Subresource Integrity |

Your diagram is embedded in the HTML page and is not sent anywhere by the skill. Anyone you give that file to can read the whole model.

Optional Python packages (`lxml`, `cairosvg`) are not bundled. The skill instructions ask the agent to get your approval before installing them.

## Self-check, 28 December 2026

Run by the author with AI assistance on a fresh clone of commit `9592e19`. **This is not an independent third-party audit.**

| Check | Result |
|---|---|
| Static analysis of the Python scripts (`bandit`) | no findings (some lines are marked `nosec` after review) |
| Hardcoded secrets, including commit history (pattern search) | none found |
| `eval`, `exec`, shell commands, `pickle`, `innerHTML` (pattern search) | none found |
| Hidden or invisible Unicode, including the `.skill` package | none found |
| `.skill` package matches the source files | yes |
| Script injection through process and step names (`.bpmn`, `.drawio`, `.svg`, review page) | test payload did not run |
| `.bpmn` file declaring external entities | rejected |

You can repeat the main check yourself:

```bash
pip install bandit
bandit -r scripts
```

A clean result lowers the risk but does not prove there are no flaws. Read the two scripts before using the skill on sensitive work.

## Reporting a problem

Please open an issue in this repository. Do not include confidential process models.
