# enterprise-ops-skills

[![tests](https://github.com/shankarajan/enterprise-ops-skills/actions/workflows/tests.yml/badge.svg)](https://github.com/shankarajan/enterprise-ops-skills/actions/workflows/tests.yml)

Skills that teach your AI assistant to review infrastructure work the way a careful senior engineer would. One reads a Terraform plan and tells you what it will destroy. One checks an MCP server before you install it. One asks for proof that your disaster recovery plan was tested.

They work with Claude Code and GitHub Copilot. Free, MIT licensed, by [Shankar Rajan](https://github.com/shankarajan).

**Jump to:** [Start](#start) · [Three to try first](#three-to-try-first) · [Example](#what-a-review-looks-like) · [All skills](#all-skills) · [Architecture](#architecture) · [File tree](#file-tree) · [Add a skill](#add-your-own-skill) · [Troubleshooting](#troubleshooting) · [References](#references)

## Start

**Claude Code**

```text
/plugin marketplace add shankarajan/enterprise-ops-skills
/plugin install enterprise-ops-skills@shankarajan
```

**GitHub Copilot**, using GitHub CLI 2.90.0 or later (`gh skill` is in public preview)

```bash
gh skill install shankarajan/enterprise-ops-skills
```

**By hand:** copy any folder from `skills/` into `.claude/skills/` or `.github/skills/` in your project.

Then ask in plain words, such as "Review this Terraform plan before I apply it."

## Three to try first

- **change-review**, before you apply something. It finds deletes and replacements, checks for lockout and rollback, and gives a verdict.
- **iam-review**, before you approve access. It looks for privilege escalation, not only wildcards, and proposes a smaller policy.
- **mcp-server-review**, before you install an MCP server. It compares what each tool says with what it does.

## What a review looks like

Given a [short plan](examples/terraform-plan.txt) with two planted problems, a report looks like this:

```text
Verdict: Not ready

1. The orders database will be destroyed.
   "forces replacement" deletes it, and skip_final_snapshot = true
   means no final snapshot is taken.

2. Administrator access may be lost.
   The only SSH rule in this plan is being removed.
```

[See the full example](examples/change-review-output.md)

## All skills

| Area | Skill | Ask it to | You get |
|---|---|---|---|
| Security | [iam-review](skills/iam-review/SKILL.md) | Tighten access on AWS, Azure or Google Cloud | Ranked findings and a smaller policy |
| AI | [agent-safety-review](skills/agent-safety-review/SKILL.md) | Assess an AI agent before production | Tool table, misuse examples, release conditions |
| MCP | [mcp-server-review](skills/mcp-server-review/SKILL.md) | Check an MCP server before installing it | Install verdict with file and line evidence |
| Infrastructure | [change-review](skills/change-review/SKILL.md) | Check a plan, upgrade or cutover | Readiness verdict and go or no-go checklist |
| Infrastructure | [virtualization-migration](skills/virtualization-migration/SKILL.md) | Plan moves between VMware, Nutanix, Hyper-V and cloud | Wave plan, blockers and runbooks |
| Resilience | [dr-review](skills/dr-review/SKILL.md) | Compare recovery plans with test evidence | Gap table in the order to fix |
| Operations | [incident-triage](skills/incident-triage/SKILL.md) | Work from logs to a cause | Best explanation, evidence and next check |
| Cost | [cloud-cost-review](skills/cloud-cost-review/SKILL.md) | Rank savings by value and risk | Savings table with the arithmetic |

## Architecture

A skill is a folder with one `SKILL.md` file. The assistant always sees the name and description. It loads the full instructions only when your request matches, so unused skills cost little.

```mermaid
flowchart TD
    U[Your request] --> A[Claude Code or GitHub Copilot]
    D[(Skill names and descriptions<br/>always loaded)] --> A
    A --> M{Does a skill match?}
    M -- No --> N[Normal answer]
    M -- Yes --> S[Load that SKILL.md]
    S --> B[Before you start<br/>gather evidence, no live changes]
    B --> C[Check<br/>fixed list of risks]
    C --> R[Report<br/>verdict, evidence, unknowns]
    R --> H[A person decides]
```

Every skill has the same three parts, so reports are easy to compare:

| Part | Purpose |
|---|---|
| Before you start | What evidence is needed, and what must not be touched |
| Check, or Work through | The risks to look for, in order |
| Report | The format, including what was not checked |

### How the projects fit together

```mermaid
flowchart LR
    P[Design and plan] --> K[enterprise-ops-skills<br/>review with AI]
    K --> G[cloud-security-guardrails<br/>block bad changes]
    G --> O[agent-ops-guardrails<br/>control agents at run time]
    O --> D[dr-readiness-kit<br/>prove recovery works]
```

## File tree

```text
enterprise-ops-skills/
├── .claude-plugin/
│   ├── marketplace.json        lets Claude Code find the plugin
│   └── plugin.json             name, version and license
├── .github/workflows/tests.yml runs the tests on every change
├── examples/
│   ├── terraform-plan.txt      fictional input
│   └── change-review-output.md the report it leads to
├── skills/
│   ├── agent-safety-review/
│   ├── change-review/
│   ├── cloud-cost-review/
│   ├── dr-review/
│   ├── iam-review/
│   ├── incident-triage/
│   ├── mcp-server-review/
│   └── virtualization-migration/
├── tests/test_skills.py        checks every skill's metadata
├── CHANGELOG.md
└── LICENSE
```

## How they are written

- **Evidence first.** Every finding points to a line, a log entry or a test result.
- **Review only.** The skills tell the assistant not to make live changes. That is an instruction, not a technical block, so also limit the assistant's credentials.
- **Unknowns are stated.** Each report says what was not checked.
- **Small.** Claude Code estimates about 490 tokens for all eight descriptions, and 310 to 450 tokens when one skill loads.

## What we know so far

- Automated tests check that every skill has valid metadata and is listed here. They do not measure the quality of an AI model's answers.
- The plugin was installed in Claude Code 2.1.358, and all eight skills were found. The Copilot route follows GitHub's documentation and has not been tested by the author yet.
- No comparison has been run yet between using these skills and simply asking for a review.
- Results vary by model. A qualified person should make the final decision.

If a skill misses something, please [open an issue](https://github.com/shankarajan/enterprise-ops-skills/issues) with a cleaned-up example.

## Add your own skill

1. Create `skills/your-skill-name/SKILL.md`, using lowercase words and hyphens.
2. Start the file with a `name` that matches the folder and a `description` that includes "Use when".
3. Keep the three parts: Before you start, Check, Report.
4. Add it to the table above, then run `python -m pip install pytest` and `python -m pytest`.

## Troubleshooting

| Problem | Try |
|---|---|
| The skill is not used | Name it in your request, such as "use change-review on this plan" |
| Claude Code does not list it | Run `/plugin` to confirm it is installed, then restart the session |
| `gh skill` is unknown | Update GitHub CLI to 2.90.0 or later, or copy the folder by hand |
| The report is vague | Give it the actual plan, policy or log instead of a summary |

## Before you share data

Remove credentials, account IDs, internal addresses and customer names, and follow your organization's rules on AI tools.

## References

- [Agent Skills specification](https://agentskills.io)
- [Agent skills in GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)
- [Model Context Protocol](https://modelcontextprotocol.io)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [OWASP GenAI Security Project](https://genai.owasp.org)
- [NIST SP 800-34, contingency planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

## Related projects

- [agent-ops-guardrails](https://github.com/shankarajan/agent-ops-guardrails): enforce approval and allow lists in code
- [cloud-security-guardrails](https://github.com/shankarajan/cloud-security-guardrails): AWS and Azure policies, and an IAM checker for CI
- [dr-readiness-kit](https://github.com/shankarajan/dr-readiness-kit): runbook templates and a readiness checker
- [cloud-ai-reference-library](https://github.com/shankarajan/cloud-ai-reference-library): official vendor repositories worth knowing

## License and trademarks

[MIT](LICENSE). Changes are listed in the [changelog](CHANGELOG.md).

This is an independent project, not affiliated with or endorsed by any vendor named here. Product names are trademarks of their owners.
