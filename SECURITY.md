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

## Reporting a problem

Please open an issue in this repository. Do not include confidential process models.
