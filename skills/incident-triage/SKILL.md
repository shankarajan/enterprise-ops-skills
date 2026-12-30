---
name: incident-triage
description: Guides evidence-based troubleshooting of infrastructure and cloud incidents. Use when given logs, errors, alerts or symptoms and asked to find the cause, assess impact or decide the next diagnostic step.
---

# Incident triage

Follow the evidence. Restore service first and explain it fully afterwards.

## Before you start

- Establish what is broken, for whom, since when, and what changed shortly before.
- Put all timestamps in one time zone. Mismatched zones create false causes.

## Work through

1. **Read the first error, not the loudest.** Later errors are often consequences.
2. **Build a timeline** from the logs supplied, and mark the gaps.
3. **Separate** what is observed, what is inferred and what is unknown.
4. **Form a hypothesis** that explains every observation, including why unaffected systems are fine. If one observation does not fit, say so.
5. **Pick the next check** that best separates the remaining hypotheses. Prefer read-only checks. Give the exact command and what each result would mean.
6. **Change one thing at a time**, with a way to undo it.

Do not suggest a fix that no evidence supports. If compromise is possible, preserve logs and memory before restarting or rebuilding, and involve the security team.

## Report

Lead with the current best explanation, your confidence in it and the evidence line behind it. Then give the impact, the next step and what would prove the explanation wrong. After recovery, list the root cause, contributing factors and follow-up work without blaming people.
