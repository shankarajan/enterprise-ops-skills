---
name: agent-boundary-review
description: Reviews whether an AI agent is held to the task a user asked for, including identity, tool scope, stop conditions and release tests, for chat agents and unattended ones. Use when asked if an agent can go off task, act for the wrong user, or run without supervision.
---

# Agent boundary review

Find out what the agent could do on its worst day. A rule in the prompt is a request. A rule in code is a boundary.

## Before you start

Ask for the tool list, the code that runs tool calls, the sign-in flow and the list of tasks. Read only. Do not call the tools.

## Check

1. **Identity.** The user comes from sign-in or a schedule. Flag any tool argument that lets the model name the user, tenant or account.
2. **Task scope.** Each task gets only the tools it needs. Flag one large tool list shared by every task.
3. **Data scope.** Every read and write is limited to the current user, and is checked again inside the tool.
4. **Changes.** A person approves the exact call, or policy allows it unattended with a count and a limit. Reviewing the final answer is not approval, because the action has already happened.
5. **Stopping.** There are limits on steps, repeated calls and refusals, and a person can stop a run. Check that a stopped run stays stopped.
6. **Untrusted text.** Trace what happens when a document or web page contains instructions. Assume the model follows them, then see what the code still blocks.
7. **Release test.** Tests cover useful behavior and unsafe behavior. One without the other proves little.

## Report

Start with a verdict: **Ready**, **Ready for supervised use only** or **Not ready**. Give a table of tools with the task, data reached, change made and what enforces the limit. Mark each limit as enforced in code, in the prompt, or missing. List what you could not check.
