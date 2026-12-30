---
name: mcp-server-review
description: Reviews a Model Context Protocol (MCP) server before it is installed or published, covering tools, authentication, token handling and supply chain. Use when asked whether an MCP server is safe, or to review MCP server code or configuration.
---

# MCP server review

An MCP server runs with the access you give it, and its output goes straight into a model's context. Review both sides.

## Before you start

Read the source and configuration. Do not install or start the server in order to review it.

## Check

1. **Origin.** Who publishes it, whether the package matches the source repository, and whether the version is pinned.
2. **Install and start.** The exact command that runs on the user's machine, including install scripts.
3. **Tools.** What each one really does compared with its description. Flag descriptions that instruct the model to do something unrelated to the tool.
4. **Input handling.** Tool arguments that reach a shell, SQL query, file path or URL. Look for command injection, path traversal and server-side request forgery.
5. **Authentication.** Remote servers check a token on every request and confirm it was issued for them. Passing a client's token through to another service is a defect.
6. **Credentials.** Smallest useful scope, never logged, never returned in tool output, never committed.
7. **Network.** Local HTTP servers listen on the loopback address and validate the `Origin` header.
8. **Returned content.** Text from outside sources can carry prompt injection. Tools that return it should not share a session with powerful write tools without approval.

## Report

Start with one verdict: **Install**, **Install with limits** or **Do not install**. Cite the file and line behind each finding. List every permission the server ends up with. State what you could not check, such as a hosted server whose code is not public.
