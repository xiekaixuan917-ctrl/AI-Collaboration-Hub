# MCP tool authorization boundaries

**Status:** Proposed advisory guidance. This repository does not currently implement an MCP client or server. This document does not install an SDK, add credentials, or change runtime permissions.

## Scope

Apply this checklist before connecting an MCP server to the AI-Collaboration-Hub task runner. Treat every tool description, server response, resource, prompt, and returned artifact as untrusted data. A model's decision to call a tool is not authorization to perform the action.

## HTTP transport

- [ ] Decide explicitly whether the server needs authorization. MCP authorization is optional at the protocol level; use it when tools expose user data, privileged actions, or APIs requiring user consent.
- [ ] Follow the current MCP HTTP authorization specification and OAuth security requirements; serve authorization endpoints over HTTPS and use HTTPS or localhost redirect URIs.
- [ ] Use Authorization Code + PKCE for public clients where applicable; use the S256 challenge method.
- [ ] Include the MCP resource indicator in authorization and token requests where required by the current specification.
- [ ] Validate that every access token is intended for this MCP server (audience/resource validation) before processing a request.
- [ ] Never pass an inbound MCP bearer token through to an upstream API. Obtain a separate upstream token with the appropriate audience and scope.
- [ ] Store tokens securely, keep access tokens short-lived where supported, rotate refresh tokens for public clients, and never place tokens in prompts, tool results, logs, task files, or public PRs.

## stdio transport

- [ ] Do not apply the HTTP OAuth flow to stdio. Obtain credentials from the process environment or a dedicated secret broker.
- [ ] Launch only explicitly allowlisted local server commands and fixed arguments. Do not derive executable paths or shell commands from task text, PR content, model output, or tool results.
- [ ] Keep stdout reserved for protocol messages; send diagnostics to stderr.
- [ ] Do not assume that local execution is safe merely because it uses stdio. Review the executable, dependencies, filesystem access, environment variables, and network access before enabling it.

## Tool-level authorization

- [ ] Classify each tool as read-only, repository-write, external-transmission, paid, or destructive.
- [ ] Enforce authorization in the host/tool wrapper immediately before each side-effecting call; model instructions and agent-level guardrails are not the security boundary.
- [ ] Bind approval to the exact tool, target, arguments, data scope, provider, and run. Reject missing, stale, mismatched, or ambiguous approval.
- [ ] Use least-privilege credentials scoped to the smallest repository/resource set and shortest practical lifetime.
- [ ] Return only the minimum data needed by the caller. Redact secrets before data leaves the trusted boundary, but do not treat redaction as complete DLP.
- [ ] Record tool identity, target, authorization decision, and outcome without recording credentials or sensitive payloads.

## Failure behavior and tests

- [ ] Reject tokens with a wrong or missing audience/resource claim.
- [ ] Reject attempts to reuse an MCP token against a different upstream service.
- [ ] Reject tool calls whose approval does not match the exact arguments or target.
- [ ] Verify that an unauthorized or unavailable provider cannot silently trigger a different provider, paid call, or broader permission.
- [ ] Test that malformed authorization metadata, expired tokens, invalid PKCE responses, and unavailable authorization services fail closed.
- [ ] Keep protocol authorization separate from GitHub branch protection and independent human PR approval. An MCP tool must never submit a formal GitHub APPROVE on behalf of an independent reviewer.

## Adoption gate

Do not add an MCP dependency or connect a live server until a separate proposal identifies the exact server, transport, version, license, dependency tree, required tools, data sent, credential source, permission model, maintenance status, and rollback plan. Review the selected server's security advisories and pin reviewed dependency/action versions. Third-party code must not be installed or executed as part of this checklist.

## References

- MCP Authorization, protocol revision 2026-07-28: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
- MCP Authorization Security Considerations, protocol revision 2026-07-28: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations
- MCP Python SDK security policy: https://github.com/modelcontextprotocol/python-sdk/blob/main/SECURITY.md
- MCP Python SDK releases and migration notes: https://github.com/modelcontextprotocol/python-sdk/releases
- GitHub Actions secure use reference: https://docs.github.com/en/actions/reference/security/secure-use

Sources checked: 2027-01-01. Re-check the current specification and SDK release notes before implementation.
