---
name: integration-breach-scope
description: Helps respond when an integration, supplier, token or API key is compromised, by listing what it could reach, what to revoke first and what to preserve. Use when asked about a stolen token, leaked key, supplier breach or compromised connector.
---

# Integration breach scope

Speed and honesty matter more than a complete picture. Separate what is known from what is possible.

## Before you start

Record when the organization became aware, with the time zone. Ask that nobody pastes live secrets. Do not revoke anything yourself. Give the steps to the person in charge.

## Check

1. **Reach.** List every system the credential could enter, then what can be reached from there. Include other integrations that share it.
2. **Order.** If data is still leaving, stop that first. Otherwise save logs, then revoke the most sensitive access.
3. **Issued tokens.** Changing a key may leave existing tokens working. Include the step that ends sessions.
4. **Evidence.** For each system, say if logs show access, show none, or do not exist. Missing logs are not proof of safety.
5. **Leftovers.** Look for new keys, accounts, consent grants, mail rules and scheduled jobs created during the period.
6. **Second step.** Search the exposed data for other secrets, such as keys pasted into tickets.
7. **Deadlines.** Say that reporting deadlines may be running, some within 24 hours, and that a lawyer decides which apply. Do not decide this yourself.

## Report

Start with three lines: what is confirmed, what is possible, what to do in the next hour. Then give the revocation list in order, with what each step will break. Then list open questions with an owner. Never write that no data was accessed unless logs show it.
