---
name: agent-safety-review
description: Reviews the design of an AI agent that can use tools or take actions, covering identity, permissions, approvals, prompt injection and audit. Use when asked to assess, threat model or approve an AI agent for production.
---

# Agent safety review

Assume the model will sometimes be wrong or manipulated. Judge what the system allows when that happens.

## Before you start

List every tool the agent can call, whether it reads or writes, and the identity it runs as. If this list does not exist, that is the first finding.

## Check

1. **Untrusted input.** Which content did someone outside the team write: email, tickets, web pages, documents, tool results?
2. **Dangerous combination.** Does one agent have private data, untrusted input and a way to send data out? Those three together allow data theft through prompt injection. Remove one, or require approval on the outbound step.
3. **Permissions.** A dedicated identity for each agent and environment, allow-listed actions and targets, no shared administrator account.
4. **Approval.** A person approves writes. They see the exact action and target, not only the model's summary. An approval covers one action.
5. **Enforcement.** Limits are enforced in code or by the platform. A rule that exists only in the prompt is not a control.
6. **Stopping.** Limits on steps, spend and rate, and a tested way to switch the agent off.
7. **Record.** Logs tie each action to the agent, the requester and the approver. Secrets and personal data are kept out of them.
8. **Ownership.** A named person is accountable, with a date for the next access review.

## Report

Give a table of tools with read or write, identity and approval. Then list findings, each with a concrete misuse example and a fix. Finish with the conditions that must be met before production. Say which controls you saw evidence for and which were only described.
