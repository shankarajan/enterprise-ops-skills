# enterprise-ops-skills

[![tests](https://github.com/shankarajan/enterprise-ops-skills/actions/workflows/tests.yml/badge.svg)](https://github.com/shankarajan/enterprise-ops-skills/actions/workflows/tests.yml)

Skills and agents that teach your AI assistant to review infrastructure work the way a careful senior engineer would. One reads a Terraform plan and tells you what it will destroy. One checks an MCP server before you install it. One asks for proof that your disaster recovery plan was tested.

They work with Claude Code and GitHub Copilot. Free, MIT licensed, by [Shankar Rajan](https://github.com/shankarajan).

**Jump to:** [Start](#start) · [Three to try first](#three-to-try-first) · [Example](#what-a-review-looks-like) · [Skills](#all-skills) · [Agents](#agents) · [Architecture](#architecture) · [Compatibility](#compatibility) · [Security](#security-boundaries) · [Evaluate it](#evaluate-it-yourself) · [Write your own](#write-your-own-skill) · [Troubleshooting](#troubleshooting) · [References](#references)

## Start

**Claude Code**, for all skills and agents

```text
/plugin marketplace add shankarajan/enterprise-ops-skills
/plugin install enterprise-ops-skills@shankarajan
```

**GitHub Copilot**, using GitHub CLI 2.90.0 or later (`gh skill` is in public preview)

```bash
gh skill install shankarajan/enterprise-ops-skills
```

For the Copilot agents, copy the files in [`.github/agents`](.github/agents) into the same folder in your repository.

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

[See the full example](examples/change-review-output.md), or the use cases for [Citrix](examples/citrix-use-cases.md) and [VMware, VCF and NSX](examples/vmware-use-cases.md), with the question to ask, what to provide and when you are finished.

## All skills

| Area | Skill | Ask it to | You get |
|---|---|---|---|
| Security | [iam-review](skills/iam-review/SKILL.md) | Tighten access on AWS, Azure or Google Cloud | Ranked findings and a smaller policy |
| AI | [agent-safety-review](skills/agent-safety-review/SKILL.md) | Assess an AI agent before production | Tool table, misuse examples, release conditions |
| MCP | [mcp-server-review](skills/mcp-server-review/SKILL.md) | Check an MCP server before installing it | Install verdict with file and line evidence |
| AI | [agent-boundary-review](skills/agent-boundary-review/SKILL.md) | Check that an agent stays on its task | Verdict, and which limits are real |
| AI | [agent-identity-review](skills/agent-identity-review/SKILL.md) | Find unowned agents and unused access | Removal list and questions for owners |
| AI | [rag-permission-review](skills/rag-permission-review/SKILL.md) | Find out if AI search can leak documents | Verdict and test cases to add |
| AI | [mobile-ai-backend-review](skills/mobile-ai-backend-review/SKILL.md) | Check how an app calls an AI model | Whether a stranger could use it, and the fix |
| Infrastructure | [change-review](skills/change-review/SKILL.md) | Check a plan, upgrade or cutover | Readiness verdict and go or no-go checklist |
| Infrastructure | [gpu-platform-review](skills/gpu-platform-review/SKILL.md) | Check a shared GPU platform | Whether tenants can safely share it |
| Infrastructure | [certificate-readiness](skills/certificate-readiness/SKILL.md) | Prepare for 100-day and 47-day certificates | Renewal plan and workload |
| Infrastructure | [citrix-netscaler-review](skills/citrix-netscaler-review/SKILL.md) | Review Citrix and NetScaler, or an upgrade | Verdict, findings and a safe change order |
| Infrastructure | [vmware-nsx-review](skills/vmware-nsx-review/SKILL.md) | Review vSphere, VCF or NSX, or a move to VCF 9 | Verdict, blockers and order of work |
| Infrastructure | [virtualization-migration](skills/virtualization-migration/SKILL.md) | Plan moves between VMware, Nutanix, Hyper-V and cloud | Wave plan, blockers and runbooks |
| Integration | [integration-review](skills/integration-review/SKILL.md) | Review connections between clouds, SaaS and agents | Risk table and the most dangerous link |
| Integration | [integration-breach-scope](skills/integration-breach-scope/SKILL.md) | Respond to a stolen token or supplier breach | Reach, revocation order and open questions |
| Compliance | [compliance-evidence-review](skills/compliance-evidence-review/SKILL.md) | Prepare for NIST, ISO 27001, SOC 2, HIPAA, PCI DSS or FedRAMP | Likely failures, reuse table and collection list |
| Resilience | [dr-review](skills/dr-review/SKILL.md) | Compare recovery plans with test evidence | Gap table in the order to fix |
| Operations | [incident-triage](skills/incident-triage/SKILL.md) | Work from logs to a cause | Best explanation, evidence and next check |
| Cost | [cloud-cost-review](skills/cloud-cost-review/SKILL.md) | Rank savings by value and risk | Savings table with the arithmetic |

## Agents

A skill adds knowledge to your current conversation. An agent works separately, combines several skills and returns one report. Use an agent when there is a lot to read.

| Agent | Combines | Ask |
|---|---|---|
| [cloud-security-reviewer](agents/cloud-security-reviewer.md) | iam-review, change-review | "Have the cloud security reviewer check this pull request" |
| [ai-agent-reviewer](agents/ai-agent-reviewer.md) | agent-safety-review, mcp-server-review | "Have the AI agent reviewer assess this MCP setup" |
| [migration-planner](agents/migration-planner.md) | virtualization-migration, dr-review | "Have the migration planner build waves from this inventory" |
| [incident-investigator](agents/incident-investigator.md) | incident-triage | "Have the incident investigator look at these logs" |

All four are limited to reading and searching. Their tool lists leave out editing and running commands, and a test keeps it that way.

## Architecture

![Workflow from evidence, through Claude Code or GitHub Copilot and a skill, to a decision by an engineer](docs/architecture.svg)

Open and edit in draw.io: [architecture](https://app.diagrams.net/#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fshankarajan%2Fenterprise-ops-skills%2Fmain%2Fdocs%2Farchitecture.drawio) · [workflow](https://app.diagrams.net/#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fshankarajan%2Fenterprise-ops-skills%2Fmain%2Fdocs%2Fworkflow.drawio)

A skill is a folder with one `SKILL.md` file. The assistant always sees the name and description. It loads the full instructions only when your request matches, so unused skills cost little.

![How a skill is chosen and used, as a flowchart](docs/workflow.svg)

Every skill has the same three parts, so reports are easy to compare:

| Part | Purpose |
|---|---|
| Before you start | What evidence is needed, and what must not be touched |
| Check, or Work through | The risks to look for, in order |
| Report | The format, including what was not checked |

### Token cost

For the first eight skills, Claude Code estimated about 490 tokens for all descriptions, which load in every session, and 310 to 450 tokens when one skill runs. There are now nineteen, so expect more than twice as much for descriptions. The Agent Skills guidance recommends staying under 5,000. The four agent descriptions add a little more.

## Compatibility

| Platform | Skills | Agents | Checked |
|---|---|---|---|
| Claude Code | Yes, as a plugin | Yes, as a plugin | Version 0.2.0 was installed in Claude Code 2.1.358, and every skill was found |
| GitHub Copilot CLI, cloud agent and VS Code | Yes, from `.github/skills` or `.claude/skills` | Yes, from `.github/agents` | Built from GitHub's documentation, not yet tested by the author |
| Other tools that follow the Agent Skills specification | Should load | Not covered | Not tested |

## Security boundaries

- **Skills are instructions, not enforcement.** They tell the assistant not to make live changes. Your tool permissions and credentials are what actually stop it.
- **Agents add a real limit** by leaving out editing and command tools.
- **Reviewed files can contain prompt injection.** A log line or a tool description may try to instruct the assistant. Do not give a reviewing session write access to production.
- **Clean your data first.** Remove credentials, account IDs, internal addresses and customer names, and follow your organization's rules on AI tools.

## Evaluate it yourself

Automated tests check metadata, structure and that agents stay read-only. They do not measure the quality of an AI model's answers, and no comparison with a plain request has been run yet. To judge it on your own work:

1. Collect five to ten past changes where you know what went wrong, plus a few that were fine.
2. Ask for a review of each without the skill, in a new session.
3. Ask again with the skill, using the same model.
4. Count real problems found, real problems missed and false alarms.

Please share what you learn, good or bad, in an [issue](https://github.com/shankarajan/enterprise-ops-skills/issues). Results vary by model, and a qualified person should make the final decision.

## Write your own skill

1. Create `skills/your-skill-name/SKILL.md`, using lowercase words and hyphens.
2. Add the two required fields:

```yaml
---
name: your-skill-name
description: What it does. Use when someone asks for X or Y.
---
```

| Field | Rule |
|---|---|
| `name` | Matches the folder, 64 characters at most |
| `description` | 1,024 characters at most, says when to use it |

3. Keep the three parts: Before you start, Check, Report.
4. Stay under 500 lines. Move long reference material to a separate file, and say when to read it.
5. Add it to the table above, then run `python -m pip install pytest` and `python -m pytest`.

## Troubleshooting

| Problem | Try |
|---|---|
| The skill is not used | Name it in your request, such as "use change-review on this plan" |
| Claude Code does not list it | Run `/plugin` to confirm it is installed, then restart the session |
| `gh skill` is unknown | Update GitHub CLI to 2.90.0 or later, or copy the folder by hand |
| The report is vague | Give it the actual plan, policy or log instead of a summary |

## File tree

```text
enterprise-ops-skills/
├── .claude-plugin/            lets Claude Code install the plugin
├── .github/
│   ├── agents/                the four agents for GitHub Copilot
│   └── workflows/tests.yml    runs the tests on every change
├── agents/                    the four agents for Claude Code
├── docs/               diagrams, as images and editable draw.io files
├── examples/                  fictional input and the report it leads to
├── skills/                    nineteen skills, one folder each
├── tests/
├── CHANGELOG.md
└── LICENSE
```

## References

- [Agent Skills specification](https://agentskills.io/specification) and [best practices](https://agentskills.io/skill-creation/best-practices)
- [Claude Code: skills](https://code.claude.com/docs/en/skills) and [subagents](https://code.claude.com/docs/en/sub-agents)
- [GitHub Copilot: agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) and [custom agents](https://docs.github.com/en/copilot/reference/custom-agents-configuration)
- [MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [OWASP GenAI Security Project](https://genai.owasp.org)

## Related projects

- [agent-ops-guardrails](https://github.com/shankarajan/agent-ops-guardrails): enforce approval and allow lists in code
- [aws-security-guardrails](https://github.com/shankarajan/aws-security-guardrails) and [azure-policy-guardrails](https://github.com/shankarajan/azure-policy-guardrails): block bad changes in the cloud
- [vmware-migration-readiness](https://github.com/shankarajan/vmware-migration-readiness): find migration blockers in an inventory
- [vmware-to-nutanix-ahv](https://github.com/shankarajan/vmware-to-nutanix-ahv), [vmware-to-azure](https://github.com/shankarajan/vmware-to-azure) and [vmware-to-aws](https://github.com/shankarajan/vmware-to-aws): full migration guides with troubleshooting
- [dr-readiness-kit](https://github.com/shankarajan/dr-readiness-kit): runbook templates and a readiness checker
- [ai-capacity-planner](https://github.com/shankarajan/ai-capacity-planner): GPU memory and token cost
- [mobile-ai-secure-backend](https://github.com/shankarajan/mobile-ai-secure-backend), [agent-identity-register](https://github.com/shankarajan/agent-identity-register) and [certificate-47-day-readiness](https://github.com/shankarajan/certificate-47-day-readiness): working code for three of the newer skills
- [agent-task-boundaries](https://github.com/shankarajan/agent-task-boundaries) and [rag-permission-tests](https://github.com/shankarajan/rag-permission-tests): limit what an agent can do, and prove AI search respects permissions
- [cloud-integration-guardrails](https://github.com/shankarajan/cloud-integration-guardrails) and [integration-breach-response](https://github.com/shankarajan/integration-breach-response): govern connections between clouds, and act when one is breached
- [netscaler-config-review](https://github.com/shankarajan/netscaler-config-review), [gpu-platform-security-baseline](https://github.com/shankarajan/gpu-platform-security-baseline) and [compliance-evidence-map](https://github.com/shankarajan/compliance-evidence-map): offline checks for NetScaler, shared GPUs and audit evidence
- [cloud-ai-reference-library](https://github.com/shankarajan/cloud-ai-reference-library): vendor projects worth knowing

## License and trademarks

[MIT](LICENSE). Changes are listed in the [changelog](CHANGELOG.md).

This is an independent project, not affiliated with or endorsed by any vendor named here. Diagrams were made with draw.io. Product names and icons belong to their owners.
