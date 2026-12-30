---
name: integration-review
description: Reviews connections between AWS, Azure, Azure Copilot, Google Cloud, VMware Cloud Foundation, SaaS and AI agents for weak authentication, shared keys and missing logs. Use when asked to review an integration, connector, webhook or cross-cloud connection.
---

# Integration review

Each platform is usually fine. Look at the line between them.

## Before you start

Ask for a list or diagram with direction, data, authentication and owner. If there is none, build one from the material first. Ask for names of credentials, not values.

## Check

1. **Purpose and owner.** Someone can say why it exists. If not, propose to remove it.
2. **Authentication.** Prefer federation or managed identity. Report stored keys with their age.
3. **Sharing.** One credential per integration. Trace what else breaks if it is revoked.
4. **Direction and access.** Read-only unless a change is needed. Flag administrator roles.
5. **Path.** Sensitive data uses a private connection, or a gateway with strict rules.
6. **Agent tools.** MCP connections name the allowed tools, and changes need approval. A user’s token is never passed on to another service.
7. **Copilot.** It acts with the user’s own permissions, so too much user access becomes too much Copilot access.
8. **Events.** Failed events are kept and seen. Handling one twice does no harm.
9. **Logs.** Both sides record who called and what for, with matching times.

## Report

Give a table with integration, data, authentication, access, main risk and fix. Then name the one integration that would do most damage if stolen, and what it would reach. List connections you suspect but could not confirm.
