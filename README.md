# BPMN Process Modeler · BA Zone

**English** · [Tiếng Việt](README.vi.md)

![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB)
![BPMN 2.0](https://img.shields.io/badge/BPMN-2.0-0B7285)
![Agent Skill](https://img.shields.io/badge/Agent-Skill-6741D9)
[![License: BA Zone Community 1.0](https://img.shields.io/badge/License-BA_Zone_Community_1.0-C2410C)](LICENSE)

**Describe a business process in plain language and get a BPMN 2.0 diagram you can keep editing.**

`bpmn-assistant` is an agent skill for Claude. It asks about anything unclear, agrees on pools and lanes with you, shows a preview, points out the business gaps it finds and then exports the files.

Free skill by **Phúc NT** · [BA Zone](https://bazone.org), a community of Business Analysts and Product Owners in Vietnam.

[![Part of a BPMN diagram for a recruitment process: offer approval, candidate reply and negotiation](docs/sample-hero.png)](docs/sample-recruitment.png)

*Part of the offer and onboarding stages of a recruitment process (labels in Vietnamese). The layout was refined by hand, so the first output of the skill will look simpler. View the [whole stage](docs/sample-recruitment.png) or the [end-to-end process](docs/sample-recruitment-full.png).*

## Contents

- [Quick start](#quick-start)
- [How it works](#how-it-works)
- [Business gap review](#business-gap-review)
- [Who it is for](#who-it-is-for)
- [Outputs](#outputs)
- [Run the scripts yourself](#run-the-scripts-yourself)
- [Limitations](#limitations)
- [Security](#security)
- [Feedback](#feedback)
- [License](#license)

## Quick start

### 1. Install

You need Python 3.8 or later. Generating diagrams needs no third-party packages, while XSD validation also needs `lxml` (`pip install lxml`). Install the whole folder, because the skill relies on all of its files.

**Claude Code on macOS or Linux:**

```bash
git clone https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler ~/.claude/skills/bpmn-assistant
```

**Claude Code on Windows (PowerShell):**

```powershell
git clone https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler "$HOME\.claude\skills\bpmn-assistant"
```

**Claude.ai:** download [`dist/bpmn-assistant.skill`](dist/bpmn-assistant.skill) and upload it in the Skills settings.

### 2. Describe a process

Start a new chat and try this:

> Draw a leave request process: an employee submits a request and a manager reviews it. If approved, HR updates the leave balance; if not, the employee is told.

### 3. Review the result

Answer the questions, confirm the pools and lanes, check the preview and choose which gaps to fix. Then open the `.review.html` file and walk through the diagram with someone who runs the process.

Begin with a small process of 5 to 10 steps, and add exceptions once the main path is right.

## How it works

Write the way you would message a colleague: who does what, where a decision is made and when the work is done. You do not need to know every BPMN symbol to get started.

1. **Clarify.** The skill asks about what is missing, such as what happens after a rejection or which team owns a step.
2. **Agree on roles.** You confirm the pools and lanes.
3. **Preview.** You see the diagram before any final file is written.
4. **Review.** The skill looks for business gaps and you decide what to fix.
5. **Export.** You get files that stay editable.

The follow-up questions often reveal holes in the requirements, so you can take them straight to your stakeholders.

## Business gap review

A diagram can follow the BPMN standard and still get the business wrong. The skill walks every branch and looks for places where the process can hang, end too early or miss a case. You can also give it an existing diagram and ask for a review.

It works through [a checklist of 10 questions](references/gap-review.md) (in Vietnamese), for example:

- Where does the process go if the candidate, customer or partner never replies?
- When one application or order is rejected, are the remaining ones still handled?
- Which loops have no way out?
- If someone cancels halfway, how is the finished work rolled back?

Each gap comes with its location, the scenario that exposes it, a suggested fix and a question for your stakeholders. The skill does not invent policy, such as how many days to wait or how many negotiation rounds to allow.

### Example

For the offer and onboarding diagram above, the skill found three serious gaps:

| Gap | Fix |
|---|---|
| The process waits forever if the candidate goes silent | A 5-day timeout on all three waiting points |
| The candidate is rejected when the Director declines a revised salary | Resend the original offer if one was already sent |
| Nothing handles a candidate who withdraws | A withdrawal branch that revokes accounts and equipment and tells the Hiring Manager |

![Offer and onboarding BPMN diagram after fixing the review findings](docs/sample-offer-onboarding-reviewed.png)

*The fixed version. The 5-day limit and keeping the original offer were the user's decisions, and the layout was adjusted by hand. Two gaps remain: a withdrawal while IT is preparing, and no limit on negotiation rounds.*

Treat the findings as questions to confirm. They do not replace a walkthrough with the people who run the process.

## Who it is for

| If you are a | The skill helps you |
|---|---|
| Business Analyst | turn messy interview notes into a draft you can take back for confirmation |
| Product Owner or Product Manager | see the flow, the roles and the likely missed exceptions before writing user stories |
| Team lead or process owner | document how people work today without learning BPMN first |
| Tester or QA | list test scenarios from the branches |
| Business analysis learner | see a familiar process in BPMN (double-check it, as the skill can pick the wrong element) |

## Outputs

| File | Open with | Use it to |
|---|---|---|
| `.bpmn` | Camunda Modeler, [demo.bpmn.io](https://demo.bpmn.io) | keep editing a standard BPMN model |
| `.drawio` | [draw.io](https://app.diagrams.net) | adjust shapes for a document |
| `.svg` | a web browser | preview or embed an image |
| `.review.html` | a web browser | view the diagram and its check results |

Diagrams can be horizontal or vertical, with pools, lanes, sequence flows, message flows and boundary events.

### The review page

![A leave request process diagram next to its BPMN check results](docs/preview.png)

It reports four things:

1. XML structure against the OMG BPMN 2.0 XSD.
2. A subset of BPMN 2.0 modeling rules, such as message flow endpoints and missing sequence flows.
3. Whether the bpmn.io viewer can open the file.
4. Layout problems such as overlapping labels (not part of the OMG standard).

A passing result is not an OMG certification, and it does not tell you whether the process is right for your business.

## Run the scripts yourself

From the skill folder:

```bash
python scripts/build_bpmn.py examples/xin-nghi-phep.json leave.bpmn
python scripts/build_bpmn.py examples/xin-nghi-phep.json leave.drawio --format drawio --orientation vertical
python scripts/review_bpmn.py leave.bpmn leave.review.html --download-xsd
```

The input format is documented in [`references/spec-schema.md`](references/spec-schema.md).

```
bpmn-process-modeler/
├── SKILL.md                  # how the skill works
├── scripts/build_bpmn.py     # generates .bpmn / .drawio / .svg
├── scripts/review_bpmn.py    # checks the file and builds the review page
├── references/               # modeling guide, gap checklist, JSON format
├── examples/                 # sample JSON input
├── docs/                     # images
└── dist/                     # packaged .skill file
```

## Limitations

- The skill instructions, the review page and the validation messages are written in Vietnamese. The skill is told to reply in your language.
- Each step gets its own column in the order listed, so diagrams with many branches can get wide.
- Some connectors still cross in complex processes.
- Sub-processes are drawn collapsed only.
- `.drawio` and `.svg` files have no task type icons.
- `--flavor camunda` only declares the file as Camunda 8. Job types, forms and expressions still need configuring before deployment.

## Security

The scripts make no network calls while generating diagrams. [SECURITY.md](SECURITY.md) describes the two cases that use the network, the latest self-check and how to repeat it.

## Feedback

BPMN is hard, even for experienced analysts, and this skill is still improving. It may pick the wrong element, miss an exception path or lay out a diagram badly, so treat its output as a first draft.

When that happens, please [open an issue](https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler/issues) with what you asked for, what you got and what you expected. Issues are public, so remove confidential and personal data first. For help, [message the BA Zone page](https://www.facebook.com/congdongbusinessanalyst.vietnam.bazone).

## License

Released under the [BA Zone Community License 1.0](LICENSE). In short:

- **You may** use it for free, including in paid work, modify it for yourself or your organization, and share it for free with the license, author credit and original link.
- **Without written permission you may not** sell it, include it in a paid course, product or service, republish it as someone else's work or remove the author credit.

The [LICENSE](LICENSE) file is the authoritative text. If you were charged for this skill, please [tell BA Zone](https://www.facebook.com/congdongbusinessanalyst.vietnam.bazone).
