# BPMN Process Modeler · BA Zone

> **Skill miễn phí của Phúc NT · BA Zone.** Không được bán lại (xem [LICENSE](LICENSE)). Nếu bạn phải trả tiền để có skill này, hãy [báo cho BA Zone](https://www.facebook.com/congdongbusinessanalyst.vietnam.bazone).
> Bạn cần cài **đủ toàn bộ thư mục**, thiếu file thì skill chạy không tối ưu. Cần hỗ trợ, hãy [inbox page BA Zone](https://www.facebook.com/congdongbusinessanalyst.vietnam.bazone).
>
> *Free skill by Phúc NT · BA Zone. Resale is not allowed. Install the whole folder; for help, message the page.*

BPMN là kỹ năng khá khó, nên skill chưa thể hoàn thiện ngay. Mong các bạn dùng thử và góp ý để mình cải thiện.

**English** · [Tiếng Việt](README.vi.md)

An agent skill (`bpmn-assistant`) that turns a plain-language description of a business process into an OMG BPMN 2.0 diagram. It is designed to ask about anything unclear, agree on pools and lanes with you, show a preview, point out the business gaps that remain, and only then export the files.

> Created by **Phúc NT** · [BA Zone](https://bazone.vn), a community of Business Analysts and Product Owners in Vietnam.

![BPMN diagram of a recruitment process, from the offer proposal to onboarding](docs/sample-recruitment.png)

*Sample: the offer and onboarding stages of a recruitment process, redrawn as a standalone diagram. The layout was refined by hand after drafting, so the first output of the skill will look simpler. [View the full diagram](docs/sample-recruitment-full.png).*

## What does this skill do?

**You describe the business process in words, and the skill helps you draw it in BPMN.**

Write it the way you would message a colleague: who does what, where a decision is made and when the work is done. You do not need to know every BPMN symbol to get started.

The skill then asks about anything unclear, such as what happens after a rejection or which team owns a step. You agree on the roles involved, check a preview, and export the files once it looks right.

The files stay editable. Open `.bpmn` in Camunda Modeler, open `.drawio` in draw.io, or drop the `.svg` image into a document. The `.bpmn` file is also checked against the OMG structure and common modeling rules.

The follow-up questions often point at gaps in the requirements, so you can take them straight to your stakeholders.

**Try this one:**

> Draw a leave request process: an employee submits a request and a manager reviews it. If approved, HR updates the leave balance; if not, the employee is told.

The first diagram is a draft. Review it with the people who actually run the process.

## The skill reviews the diagram with you

A diagram can follow the BPMN standard and still get the business wrong. After drawing the preview, the skill walks every branch and looks for places where the process can hang, end too early or miss a case. You can also hand it an existing diagram and ask for a review.

It works through [a checklist of 10 questions](references/gap-review.md) (written in Vietnamese), for example:

- Where does the process go if the candidate, customer or partner never replies?
- When one application or order is rejected, are the remaining ones still handled?
- Which loops have no way out?
- If someone cancels halfway, how is the finished work rolled back?

Each gap comes with its location, the scenario that exposes it, a suggested fix and a question for your stakeholders. You choose what to fix. The skill does not invent policy, such as how many days to wait or how many negotiation rounds to allow.

**Example:** for the offer and onboarding diagram at the top of this page, the skill found three serious gaps. Below is the fixed version (labels are in Vietnamese):

| Gap | Fix |
|---|---|
| The process waits forever if the candidate goes silent | A 5-day timeout on all three waiting points |
| The candidate is rejected when the Director declines a revised salary | Resend the original offer if one was already sent |
| Nothing handles a candidate who withdraws | A withdrawal branch that revokes accounts and equipment and tells the Hiring Manager |

![Offer and onboarding BPMN diagram after fixing the review findings](docs/sample-offer-onboarding-reviewed.png)

*The 5-day limit and keeping the original offer were the user's decisions in this example. The layout was adjusted after drawing. Some gaps remain: a withdrawal while IT is preparing, and no limit on negotiation rounds.*

Treat the findings as questions to confirm. They do not replace a walkthrough with the people who run the process.

## Who is it for?

- **Business Analysts:** you have just interviewed stakeholders and your notes are messy. Get a draft you can take back for confirmation.
- **Product Owners and Product Managers:** see the whole flow, who is involved and which exceptions are easy to miss before you write user stories.
- **Team leads and process owners:** you know the work well but not BPMN. Just write down how people do it today.
- **Testers and QA:** the branches in the diagram help you list the scenarios to test.
- **People learning business analysis:** describe a familiar process and see how it looks in BPMN. Double-check it, because the skill can pick the wrong element.

If your work involves asking "who does what, and what happens next?", give it a try.

## Start here (3 minutes)

1. Install the skill (see below).
2. Start a new chat and describe one process you know well: who is involved, what starts it, where it branches and how it can end.
3. Answer the questions, confirm the pools and lanes, check the preview, then choose which gaps to fix.
4. Open the `.review.html` file and go through the diagram with someone who runs the process.

**Tip:** begin with a small process of 5 to 10 steps. Add exceptions once the main path is right.

## BPMN is hard, so tell us what breaks

Good BPMN takes practice, even for experienced analysts. There are many symbols and rules, and one business process can often be modeled in several reasonable ways. This skill will get things wrong: it may pick the wrong element, miss an exception path or lay out a diagram badly. Treat its output as a first draft that you review.

Please [open an issue](https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler/issues) when that happens. The most useful reports include what you asked for, what you got and what you expected. Remove any confidential or personal data first, because issues are public.

## Outputs

| File | Open with | Use it to |
|---|---|---|
| `.bpmn` | Camunda Modeler, [demo.bpmn.io](https://demo.bpmn.io) | keep editing a standard BPMN model |
| `.drawio` | [draw.io](https://app.diagrams.net) | adjust shapes for a document |
| `.svg` | a web browser | preview or embed an image |
| `.review.html` | a web browser | view the diagram and its check results |

Diagrams can be horizontal or vertical, with pools, lanes, sequence flows, message flows and boundary events. Labels are placed clear of symbols, and connectors are routed around shapes.

The `.review.html` page shows the diagram next to its check results:

![A leave request process diagram next to its BPMN check results](docs/preview.png)

## Install

Requires Python 3.8 or later. Generating diagrams needs no third-party packages. XSD validation additionally needs `lxml` (`pip install lxml`).

**Claude Code:**

```bash
git clone https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler ~/.claude/skills/bpmn-assistant
```

**Claude.ai:** download [`dist/bpmn-assistant.skill`](dist/bpmn-assistant.skill) and upload it in the Skills settings.

## Usage

Describe your process, for example:

> Draw a BPMN diagram for order handling. The customer sends an order, sales checks it, the warehouse packs and ships it if it is in stock, otherwise the order is rejected.

You can also run the scripts directly:

```bash
python scripts/build_bpmn.py examples/xin-nghi-phep.json leave.bpmn
python scripts/review_bpmn.py leave.bpmn leave.review.html --download-xsd
```

The input format is documented in [`references/spec-schema.md`](references/spec-schema.md).

## What the review page checks

1. XML structure against the OMG BPMN 2.0 XSD.
2. A subset of BPMN 2.0 modeling rules, such as message flow endpoints and missing sequence flows.
3. Whether the bpmn.io viewer can open the file.
4. Layout problems such as overlapping labels (not part of the OMG standard).

A passing result is not an OMG certification, and it does not tell you whether the process is right for your business.

## Current limitations

- The skill instructions, the review page and the validation messages are written in Vietnamese. The skill is told to reply in your language.
- Each step gets its own column in the order listed, so diagrams with many branches can get wide.
- Some connectors still have to cross in complex processes.
- Sub-processes are drawn collapsed only.
- `.drawio` and `.svg` files have no task type icons.
- `--flavor camunda` only declares the file as Camunda 8. Job types, forms and expressions still need configuring before deployment.

## Security

The scripts make no network calls while generating diagrams. See [SECURITY.md](SECURITY.md) for the two cases that use the network, the latest self-check and how to repeat it.

## License

See [LICENSE](LICENSE). Redistribution must credit **Phúc NT / BA Zone**.
