---
name: agent-identity-review
description: Reviews an inventory of AI agents and their accounts for missing owners, shared identities, unused or excessive access and unsafe retirement. Use when asked to review agent access, find unmanaged agents, or retire an agent.
---

# Agent identity review

Every agent needs a person who answers for it and an identity of its own.

## Before you start

Ask for the agent list, sign-in or role exports, and a list of active staff. Ask that secrets are removed. Do not disable anything.

## Check

1. **Coverage.** Compare identities seen in logs with the list. An identity in the logs but not on the list comes first.
2. **Owner.** A named person who still works there, not a team mailbox.
3. **Own identity.** Two agents sharing one account cannot be told apart in logs, and cannot be switched off separately.
4. **Access against use.** List access that was never used, or not for 60 days. Flag wildcards and administrator roles.
5. **Changes.** Which agents can change something, and who approves it.
6. **Credentials.** Prefer federation or managed identity. Report the age of stored keys, never their value.
7. **End date.** Each agent has a review date and an expiry date.
8. **Retirement.** Revoke credentials, remove access, disable the identity, then watch for later use. Check first who else uses that identity.

## Report

List findings by risk, each with the agent, evidence, and one action for the owner. Then give a removal list that is safe to act on, separate from items that need an answer first. State which platforms were not covered.
